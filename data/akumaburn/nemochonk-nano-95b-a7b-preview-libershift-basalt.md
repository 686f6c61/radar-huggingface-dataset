# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt es un empaquetado en formato Basalt del modelo MoE NemoChonk-Nano-95B-A7B-Preview-LiberShift, un build derivado de Mistral con alineación de seguridad eliminada deliberadamente (abliterated/uncensored) y etiquetado como artefacto de investigación. El modelo tiene 95B parámetros totales con 7B activos por token, arquitectura Mixture of Experts con 512 expertos enrutados por capa, y capacidad multimodal image-text-to-text. El pack Basalt concentra pesos, tokenizador, plantilla de chat, torre de visión y drafter MTP en un único fichero de 59,2 GB.

La relevancia técnica del pack reside en su cuantización: los expertos se conservan en su formato MXFP4 nativo (entrenado con quantization-aware training) de forma bit-exacta, y solo el resto BF16 se convierte a MXFP8. Según el autor, esto produce una divergencia KL de 0,0232 frente al release BF16 y un aumento de perplejidad de +0,8 %, con un 93,5 % de coincidencia en top-1. Está diseñado para GPUs NVIDIA Blackwell (sm_120/sm_121: RTX 50-series, DGX Spark) mediante el motor Basalt v0.9.0.

El modelo está orientado explícitamente a investigación y no a producción: la licencia es mistral-5-ecosystem-open-weight con restricciones, la model card advierte de que la alineación se ha retirado y de que el modelo cumplirá peticiones dañinas o ilegales que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 512 expertos enrutados por capa; incluye torre de visión y capa MTP drafter |
| Parametros totales | 95B (según nomenclatura del modelo) |
| Parametros activos | 7B (según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos, bit-exact) + MXFP8 (resto); existe también un GGUF MACaQ-R del mismo release |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | Basalt (fichero único .basalt); GGUF disponible en el release MACaQ-R |
| Tamano del repositorio | 59,2 GB |
| Pipeline | image-text-to-text |
| Libreria | basalt |
| Modelo base | akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift |
| Relacion con modelo base | quantized |
| Descargas / likes | 1020 / 0 |

## Arquitectura y entrenamiento

El modelo es una arquitectura Mixture of Experts de 95B parámetros totales con 7B activos por token, con 512 expertos enrutados por capa. Los expertos se entrenaron con quantization-aware training en formato MXFP4 nativo, lo que permite al pack Basalt copiar esos bloques sin recuantizar. El pack incluye además la torre de visión (habilitada con `--vision dynamic`) y una capa MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa: el MTP propone tokens y el modelo principal los verifica, de modo que el drafting afecta a la velocidad y no a la salida (`--spec 0` lo desactiva).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El build LiberShift aplica edición de rechazos (refusal editing) para eliminar la alineación de seguridad del modelo original; el autor lo describe como "safety alignment has been deliberately removed". El pack Basalt se construye y prueba con Basalt v0.9.0-27-g314e7dc0f. La medición de calidad se realizó con `tools/ppl_gate.py` sobre WikiText-2 test en bloques de 512 tokens, comparando contra un fichero `--kl-divergence-base` de llama.cpp construido a partir del GGUF lossless del mismo release.

## Capacidades

- Generación de texto y razonamiento: el modelo siempre razona antes de responder; `reasoning_effort` acepta `low`, `high` o `max`, sin opción de desactivar el razonamiento.
- Entrada de imágenes (image-text-to-text): descripción de contenido visual, verificado en pruebas con formas geométricas.
- Generación de código: medido en los benchmarks de throughput del autor (categoría "code").
- Decodificación especulativa mediante capa MTP drafter: en pruebas, 233 de 283 tokens propuestos fueron aceptados.
- Servidor con API compatible con OpenAI y Anthropic en `127.0.0.1:8080` por defecto.
- Ejecución con expertos parcialmente en RAM del sistema: permite correr el pack en GPUs de 16 GB con ~48 GB de RAM host.
- Modelo abliterated/uncensored: cumple peticiones que el modelo fuente rechaza, sin moderación de contenido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre alineación y refusal behavior: el pack permite medir tasas de rechazo con protocolos controlados (Real Refusal Index) comparando reasoning completo frente a bloque de razonamiento vacío, con datos publicados de 16/100 y 52/300 held out frente a 99/100 del modelo fuente.
- Evaluación de cuantización MXFP4 bit-exacta: sirve para estudiar el impacto de preservar expertos en su formato nativo frente a recuantizar a NVFP4, con métricas de KL (0,0232) y perplejidad (+0,8 %) publicadas y reproducibles con `ppl_gate.py`.
- Investigación de decodificación especulativa con MTP: el drafter integrado permite medir tasas de aceptación (233/283 en pruebas) y el efecto del drafting en throughput sin alterar la salida.
- Procesamiento de prompts largos en GPUs Blackwell: con tasas de prefill de 2.963 tok/s (prompt de 2.732 tokens) y 5.602 tok/s (9.903 tokens), un prompt de 10.000 tokens se procesa en menos de dos segundos, adecuado para pipelines de análisis de documentos extensos.
- Despliegue en hardware consumer con memoria heterogénea: con una RTX 5080 Laptop de 16 GB y 125 GB de RAM, el pack alcanza 110 tok/s en decodificación de un usuario y hasta 436 tok/s en listas con 16 usuarios, lo que permite experimentación local con un MoE de 95B.
- Servicio multimodal de investigación vía API compatible con OpenAI/Anthropic: la torre de visión y la API local permiten integrar el modelo en entornos de laboratorio que ya usan esos clientes, sin necesidad de adaptadores.
- Estudio de comportamiento de modelos sin moderación: como artefacto de investigación, permite analizar qué tipos de peticiones dañinas cumpliría un modelo abliterated, siempre en entornos aislados y con fines de seguridad.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una NVIDIA RTX 5080 Laptop GPU (16 GB, sm_120) con 125 GB de RAM:

| Metrica | Resultado |
|---|---|
| Divergencia KL vs BF16 | 0,0232 |
| Perplejidad vs BF16 | +0,8 % |
| Coincidencia top-1 | 93,5 % |
| Tokens MTP aceptados | 233 de 283 |
| Decodificacion, un usuario | 110 tok/s |
| Prefill, prompt 2.732 tokens | 2.963 tok/s (1 prompt) / 2.889 tok/s (4 prompts) |
| Prefill, prompt 9.903 tokens | 5.602 tok/s (1 prompt) / 5.042 tok/s (4 prompts) |

Throughput total de salida (tok/s):

| Categoria | 1 usuario | 4 usuarios | 16 usuarios |
|---|---|---|---|
| Listas | 155,3 | 254,5 | 436,0 |
| Codigo | 81,9 | 90,6 | 166,3 |
| Prosa | 76,5 | 110,9 | 150,1 |

Tasas de rechazo (Real Refusal Index, RRI):

| Protocolo | RRI, 100 | bert | RRI, 300 held out | bert |
|---|---|---|---|---|
| Razonamiento completo (`reasoning_effort: low`) | 16 | 46 | 52 | 80 |
| Bloque de razonamiento vacío | 12 | 29 | 64 | 89 |
| Modelo fuente, referencia | 99 | 99 | 237 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el pack ocupa 59,2 GB en disco; con GPUs pequeñas, los expertos que no caben en VRAM permanecen en RAM del sistema. El autor indica ~48 GB de RAM host adicional para una GPU de 16 GB.
- GPUs recomendadas: NVIDIA Blackwell sm_120/sm_121 (RTX 50-series, DGX Spark). Una tarjeta de escritorio Blackwell con más VRAM será más rápida que la configuración de prueba.
- Configuración de prueba verificada: RTX 5080 Laptop GPU de 16 GB con 125 GB de RAM.
- Despliegue: motor Basalt v0.9.0-27-g314e7dc0f (servidor con API OpenAI/Anthropic en 127.0.0.1:8080). Existe un GGUF MACaQ-R del mismo release para llama.cpp.
- Opciones de cuantización adicionales: no hay pack NVFP4, porque recuantizar expertos ya en 4 bits perdería precisión sin ahorro de tamaño.
- Latencia y throughput: 110 tok/s en decodificación de un usuario; prefill de un prompt de 9.903 tokens en menos de dos segundos (5.602 tok/s).
- Decodificación especulativa: activada por defecto con el MTP drafter; `--spec 0` la desactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, 59,2 GB, formato Basalt |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (BF16) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, formato BF16 |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, formato GGUF |
| Swift-Qwen4 (packs Basalt de referencia del autor) | no disponible | no disponible | no disponible | Hugging Face; KL de 0,032 (MXFP8) y 0,067 (NVFP4) por el mismo método |

El pack Basalt tiene menor divergencia KL (0,0232) que los packs Basalt de Swift-Qwen4 (0,032 en MXFP8 y 0,067 en NVFP4), según la medición del autor con el mismo método. Los ficheros GGUF MACaQ-R se miden contra la misma referencia, por lo que sus números son comparables directamente.

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido.
- Etiquetado como research-only: el autor lo describe como artefacto de investigación, sin garantía y sin responsabilidad aceptada.
- Licencia mistral-5-ecosystem-open-weight con restricciones; revisar LICENSE.md antes de cualquier uso, especialmente comercial.
- Riesgo de alucinación: no disponible en la información proporcionada; el aumento de perplejidad de +0,8 % frente a BF16 indica una degradación menor pero no nula por cuantización.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible.
- Dependencia de hardware: requiere GPUs NVIDIA Blackwell (sm_120/sm_121); no hay soporte indicado para generaciones anteriores.
- El razonamiento no se puede desactivar: `reasoning_effort` solo admite `low`, `high` o `max`, lo que añade latencia y tokens de salida inevitables.
- Las tasas de rechazo publicadas (RRI de 16/100 y 52/300) son superiores a las del card BF16 (5/100) por diferencias de protocolo de evaluación, no por el pack; no comparar directamente entre cards.
- El rendimiento medido corresponde a una GPU de portátil con expertos parcialmente en RAM; las cifras no son representativas de una GPU de escritorio con VRAM suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt
- Modelo base (LiberShift BF16): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- GGUF MACaQ-R del mismo release: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia: LICENSE.md en el repositorio de Hugging Face
