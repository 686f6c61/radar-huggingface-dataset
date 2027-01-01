# keptn/nemotron-3.5-bolt-e4b-exl3

## Resumen

Nemotron 3.5 Bolt E4B es un modelo multimodal de NVIDIA (familia Nemotron 3.5, variante Bolt E4B) que procesa entradas de texto, imagen, vídeo y audio, con salida de texto. Este repositorio concreto, `keptn/nemotron-3.5-bolt-e4b-exl3`, no contiene los pesos originales en BF16, sino una cuantización mixta denominada KTQ-v1 (Knapsack Trellis Quant) preparada por el usuario keptn para el runtime Radiance 2.14.0 o superior y el plugin `radiance-ktq` r0.7.18 o superior.

La cuantización reduce el modelo base de 14,52 GiB en BF16 a contenedores de 9,29 GiB (tier `m630`) y 9,60 GiB (tier `m700`), manteniendo intactas las torres de visión, vídeo y audio en BF16, los embeddings de tokens sin pérdida y el borrador especulativo DFlash de cinco capas. El objetivo es ejecutar el modelo completo en una única GPU de 16 a 32 GiB con aceleración ROCm sobre AMD RDNA 4 (por ejemplo, Radeon AI PRO R9700), sin sacrificar fidelidad de distribución: el tier `m630` alcanza un KLD medio de 0,004562 sobre `eval160_v2` con un 97,89 % de Top-1 frente a la referencia BF16.

Es relevante ahora porque demuestra que es posible servir un modelo multimodal de NVIDIA con torres de visión y audio completas, más decodificación especulativa, en hardware de consumo profesional AMD, con métricas de fidelidad verificadas sobre dos corpus independientes y ganancias de prefill del 26-30 % en el tier recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión, vídeo, audio) con torres BF16 dedicadas y borrador especulativo DFlash de 5 capas; cuantización KTQ-v1 híbrida `cub` + `mad` |
| Parametros totales | no disponible (el nombre E4B sugiere aproximadamente 4B activos; el dato exacto no figura en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; se han verificado pruebas con 82K tokens (needle) y se publican métricas de prefill hasta 64K |
| Tipos de cuantizacion | KTQ-v1 con pasos fraccionarios de 1/8 bpp: `mad` a8g128 (INT8, K3.0-K6.0) y `cub` FP16 (K5.0-K8.0); embeddings de tokens en BF16 sin pérdida; embeddings por capa `ktq_hpack i8 g=256` residentes en host |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | Contenedores `.rad` de Radiance (KTQ-v1), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con torres separadas de visión, vídeo y audio que se conservan íntegramente en BF16 en la cuantización. La cuantización KTQ-v1 emplea una asignación de precisión por matriz resuelta mediante programación dinámica lagrangiana sobre la envolvente convexa, con pasos continuos de 1/8 y curvas de distorsión medidas por matriz para `mad` (K3.0 a K6.0, refit=1) y `cub` (K5.0 a K8.0, refit=0). El tier `m630` asigna `mad <= K6.0` (`a8g128`, apto para WMMA de RDNA 4) al 100 % de las proyecciones FFN y `cub` FP16 sin pérdida (K6.5 a K8.0) a todas las proyecciones de atención y a la cabeza LM; el tier `m700` usa `cub` FP16 puro.

La calibración se realizó con 1.516.611 tokens de texto con plantilla nativa sin solapamiento con los conjuntos de evaluación, combinados con 96 pasadas de imagen PNG en BF16 y 64 pasadas de audio WAV a 16 kHz en BF16, obteniendo 169/169 Hessians exactos con WMMA en BF16. Una auditoría de curtosis comprobó que las 42 proyecciones `ffn_down` superaban el umbral sin capas atípicas (mediana `amp128` de 46,07, máximo `rms_max/med` de 142,33), lo que habilitó la asignación INT8 completa en FFN para `m630`. Se incluye además el borrador especulativo DFlash de cinco capas empaquetado por NVIDIA. No se dispone de información sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto multimodal: entradas de texto, imagen, vídeo y audio (`image-text-to-text`).
- OCR sobre imágenes PNG verificado en BF16 (prueba incluida en las puertas de completitud del runtime).
- Procesamiento de audio: sonda verificada con WAV a 16 kHz.
- Modo de razonamiento ("Thinking ON/OFF"), verificado en ambas configuraciones.
- Llamada estructurada a herramientas (structured tool call) verificada.
- Recuperación de aguja en 82K tokens de contexto, verificada.
- Decodificación especulativa integrada mediante el borrador DFlash de NVIDIA, con paridad comprobada.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos del producto junto con texto y responder en modo razonamiento; las pruebas de 82K tokens en needle y el modo Thinking lo hacen adecuado para hilos largos con historial extenso.
- Automatización de documentación con OCR: extracción de texto de imágenes PNG en NaN pasadas BF16 sin degradación de la torre de visión, útil para digitalizar facturas o tickets en una única GPU de 16-32 GiB.
- Análisis de audio para soporte y transcripción asistida: la torre de audio se mantiene en BF16, por lo que la transcripción y el resumen sobre WAV de 16 kHz no sufren la cuantización aplicada al LLM.
- Asistentes agénticos con llamada a herramientas: el soporte de tool calling estructurado y el modo Thinking permiten orquestar cadenas de acciones en producción sobre un modelo de alrededor de 9,3 GiB.
- RAG de contexto largo en servidor único: con prefill de 6.372 tok/s a 64K y 9.822 tok/s a 16K en el tier `m630` sobre una R9700, es viable indexar y consultar corpus extensos en una sola tarjeta.
- Evaluación comparativa de cuantizaciones: los dos tiers `m630` y `m700` con KLD, PPL y Top-1 medidos sobre `eval160_v2` y `wikitext-2` sirven como banco de pruebas reproducible de cuantización mixta para investigación.
- Despliegue en estaciones de trabajo AMD: el soporte ROCm y RDNA 4 abre el uso de modelos multimodales NVIDIA en equipos con GPU AMD sin CUDA.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16 (14,52 GiB, `top-512 + tail`, softmax exacta), medidas en una AMD Radeon AI PRO R9700 (gfx1201, TP1, KV en bf16, `spec=0`):

| Conjunto | Tier | Tamano | KLD medio | Delta vs BF16 | Top-1 | Delta Top-1 | PPL |
|---|---|---:|---:|---:|---:|---:|---:|
| `eval160_v2` (160 docs, 267.823 posiciones, Ref PPL 29,6099) | `m700` | 9,60 GiB | 0,002359 | +0,002359 | 98,51 % | -1,49 pp | 29,6290 |
| `eval160_v2` | `m630` | 9,29 GiB | 0,004562 | +0,004562 | 97,89 % | -2,11 pp | 29,6299 |
| `wikitext-2-raw-v1` (488 docs, 292.281 posiciones, Ref PPL 161,5293) | `m700` | 9,60 GiB | 0,002957 | +0,002957 | 98,03 % | -1,97 pp | 161,3772 |
| `wikitext-2-raw-v1` | `m630` | 9,29 GiB | 0,006096 | +0,006096 | 97,10 % | -2,90 pp | 161,9071 |

Rendimiento en vivo (1x R9700, Radiance 2.14.0 + r0.7.18, KV i8, DFlash activado, caché de prefijo en frío):

| Tier | Tamano | FFN a8g128 | Prefill 2K | Prefill 8K | Prefill 16K | Prefill 32K | Prefill 64K | Decode c=1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `m630` | 9,29 GiB | 100 % | 11.232 tok/s | 10.827 tok/s | 9.822 tok/s | 8.440 tok/s | 6.372 tok/s | 79,5 tok/s |
| `m700` | 9,60 GiB | 0 % | 8.659 tok/s | 8.349 tok/s | 7.794 tok/s | 6.874 tok/s | 5.507 tok/s | 76,8 tok/s |

Ganancia de prefill de `m630` frente a `m700`: +29,7 % a 2K, +26,0 % a 16K y +15,7 % a 64K. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores evalúan fidelidad de la cuantización, no calidad de tareas.

## Requisitos de hardware

- VRAM: los contenedores pesan 9,29 GiB (`m630`) y 9,60 GiB (`m700`); con KV en i8 y margen de activaciones, el rango objetivo declarado es de 16 a 32 GiB en una sola GPU. Los embeddings por capa `ktq_hpack i8 g=256` se alojan en host con 0 GiB de VRAM adicional.
- GPU recomendada en la documentación: 1x AMD Radeon AI PRO R9700 (gfx1201, RDNA 4). No se publican cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo o profesional con 16 GiB o más según el autor (por ejemplo, dentro de la familia RDNA 4 objetivo); no se detallan otros modelos concretos soportados.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.14.0 o superior (imagen `stilldeadcode/radiance:2.14.0`) con el plugin `ktquant/radiance-ktq` r0.7.18 o superior. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.rad` es propietario de Radiance.
- Latencia y throughput: ver la tabla de la sección anterior; en la R9700 se alcanzan 11.232 tok/s de prefill a 2K y 79,5 tok/s de decode con DFlash en `m630`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación disponible es interna entre los dos tiers cuantizados del mismo modelo base:

| Modelo | Tamano | Prefill 16K | KLD `eval160` | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `keras` tier `m630` | 9,29 GiB | 9.822 tok/s | 0,004562 | NVIDIA Open Model License | Repo Hugging Face del cuantizador |
| tier `m700` | 9,60 GiB | 7.794 tok/s | 0,002359 | NVIDIA Open Model License | Repo Hugging Face del cuantizador |
| Referencia BF16 (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`) | 14,52 GiB | no disponible | 0 (referencia) | NVIDIA Open Model License | Hugging Face oficial de NVIDIA |

## Limitaciones y advertencias

- El repositorio forma parte del proyecto `keptn/nemotron-3.5-bolt-e4b-exl3` y no es la distribución oficial de NVIDIA; el autor de la cuantización es un tercero (keptn) y su licencia aplicable es la NVIDIA Open Model License heredada del modelo base.
- Solo funciona con el runtime Radiance y el plugin `radiance-ktq`; no hay conversión a GGUF ni a safetensors documentada, lo que limita la portabilidad.
- Las cifras de rendimiento están medidas en una única configuración (1x R9700, TP1, KV i8, DFlash activado); no se garantizan en otro hardware ni con KV en BF16.
- Los benchmarks publicados miden fidelidad de cuantización (KLD, PPL, Top-1 sobre dos corpus), no calidad en tareas agénticas o de razonamiento; no hay MMLU, HumanEval ni GSM8K.
- El tier `m630` introduce un KLD medio 1,9 veces mayor que `m700` en `eval160` y un p99 de 0,0516 frente a 0,0252; en producción sensible a la precisión conviene usar `m700`.
- La máxima desviación de un solo token en `eval160` es de 5,159 (`m700`) y 12,820 (`m630`), señal de colas de error localizadas que pueden afectar a tareas muy dependientes de tokens concretos.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben consultarse en la model card oficial del modelo base de NVIDIA.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificación.
- El tamaño del repo (47,0 GiB) supera con creces el tamaño de los contenedores (9,29-9,60 GiB), probablemente por versiones auxiliares o historial; conviene descargar únicamente los ficheros deseados con descarga selectiva.
- Requiere directorio de trabajo compatible con `ktquant/radiance-ktq` r0.7.18 o superior; versiones anteriores no cargan los contenedores.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-e4b-exl3
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-services/nvidia-open-model-license/
- Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin `radiance-ktq`: https://git.stilldeadco.de/ktquant/radiance-ktq
- Releases del plugin: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Créditos y reconocimientos: https://git.stilldeadco.de/ktquant/radiance-ktq#credits-and-acknowledgments
- Contacto del cuantizador: mail@ktquant.org
