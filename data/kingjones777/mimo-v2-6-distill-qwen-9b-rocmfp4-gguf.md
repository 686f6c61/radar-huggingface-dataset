# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario kingjones777. Se trata de un modelo denso de aproximadamente 8.950 millones de parámetros, derivado de la familia Qwen y destilado por Xiaomi, que combina capacidades de visión y lenguaje (pipeline image-text-to-text) con soporte para uso agéntico y llamadas a herramientas.

La particularidad de esta publicación es su formato de cuantización ROCmFP4, diseñado específicamente para GPUs AMD con arquitectura RDNA 3.5 (gfx1151), en particular el chip Strix Halo (Ryzen AI Max+ 395 con gráficos Radeon 8060S). El autor publica dos variantes de pesos (STRIX_LEAN y FAST) más un proyector multimodal mmproj en F16, con métricas de rendimiento medidas sobre hardware real.

Es relevante ahora porque ofrece una vía práctica para ejecutar un modelo multimodal de 9B en GPUs integradas AMD con memoria unificada, un nicho donde el soporte de cuantizaciones de 4 bits optimizadas para ROCm era limitado. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen destilada por Xiaomi); no se especifica el detalle interno en la informacion disponible |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (configurado y cargado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (tipos ggml 100-106); variantes Q4_0-ROCmFP4-STRIX_LEAN (ftype 106) y Q4_0-ROCmFP4-FAST (ftype 103); proyector visual en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj GGUF para la torre de visión |

## Arquitectura y entrenamiento

El modelo base es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo denso de ~9B parámetros con torre de visión, destilado a partir de la familia Qwen. La model card de esta cuantización no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no están incluidos en la información disponible.

La innovación técnica de esta publicación reside en la cuantización: el autor aplica formatos ROCmFP4 (desarrollados por el equipo ROCmFPX sobre llama.cpp/ggml) que requieren un build de llama.cpp con soporte para los tipos ggml 100-106, ya que el llama.cpp estándar rechaza estos tipos de tensor. La variante STRIX_LEAN protege la cabeza de salida con q6_K, lo que añade 0,45 GB y reduce la velocidad de decodificación un 6,1 % a cambio de mejorar la perplejidad un 4,9 % (8,2378 frente a 8,6603 en wikitext-2). El proyector multimodal se exporta por separado como mmproj en F16.

## Capacidades

- Generación de texto y razonamiento conversacional en formato chat (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector mmproj; no obstante, la build medida por el autor indica "vision: unsupported by this build", por lo que el soporte visual depende de la build de llama.cpp utilizada.
- Soporte de tool calling / function calling: el autor reporta 6/8 llamadas correctas en modo required y 5/8 en modo auto.
- Capacidades agénticas y de razonamiento multi-paso (etiquetadas como agentic y tool-use).
- Modo de razonamiento ("thinking") activable por petición mediante chat_template_kwargs.enable_thinking; en el comando de ejemplo se desactiva con --think off.
- Capacidades multilingües: no disponible (los idiomas no están listados en la información).

## Casos de uso

- Asistente local en Ryzen AI Max+ 395: el modelo cabe en la memoria unificada de 128 GB del chip y ofrece ~42 tok/s de generación con 131.072 tokens de contexto, adecuado para un asistente personal offline con historial largo.
- Automatización agéntica con herramientas: el soporte de tool calling (5-6 de 8 llamadas correctas según el autor) permite integrarlo en flujos que consultan APIs o ejecutan funciones, aunque la tasa de acierto aconseja validación en producción.
- Generación de código asistida: el autor mide 42,9 tok/s en prompts de código, suficiente para autocompletado y generación de fragmentos en entornos de desarrollo locales.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer información de documentos extensos en una sola pasada, con caché de prompt (6.962 de 6.986 tokens reutilizados en el segundo turno).
- Análisis de imágenes en local: con el mmproj F16 y una build compatible, el modelo puede describir o responder preguntas sobre imágenes sin salir del equipo, útil para privacidad de datos.
- Despliegue en servidor compatible con OpenAI: la etiqueta endpoints_compatible y el uso de llama-server permiten exponer el modelo en 127.0.0.1:8080 y conectarlo a clientes existentes.
- Integración con Lemonade: el autor documenta comandos para descargar y usar el modelo desde Lemonade, orientado a usuarios de escritorio AMD.

## Benchmarks y rendimiento

Métricas medidas por el autor en un Ryzen AI Max+ 395 (Radeon 8060S, 128 GiB unificados), Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1937,6 |
| Prompt tok/s (p8k) | 2014,9 |
| Generacion tok/s (p1k) | 42,64 |
| Generacion tok/s (p8k) | 39,4 |
| Generacion de codigo tok/s | 42,9 (media de 2 prompts) |
| Tool calls (required / auto) | 6/8 / 5/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por esta build |
| Drafter | off |

Comparativa de ficheros (perplejidad en wikitext-2, muestra de 40 chunks):

| Fichero | Bytes | ftype | decode tok/s | prefill tok/s | PPL |
|---|---:|---:|---:|---:|---:|
| Q4_0-ROCmFP4-STRIX_LEAN | 5.251.552.384 | 106 | 40,97 | 650,6 | 8,2378 ±0,079 |
| Q4_0-ROCmFP4-FAST | 4.771.353.728 | 103 | 43,46 | 681,4 | 8,6603 ±0,084 |
| BF16 fuente (referencia) | 17.920.693.376 | — | — | — | 8,4921 ±0,084 |

Backend y decodificación especulativa (nivel FAST, generaciones de 256 tokens):

| Backend | --spec-type | decode tok/s | prefill tok/s |
|---|---|---:|---:|
| ROCm0 | none | 43,48 | 687,6 |
| ROCm0 | ngram-map-k | 43,48 | 688,4 |
| ROCm0 | ngram-simple | 43,23 | 689,6 |
| ROCm0 | ngram-mod | 43,42 | 682,6 |
| ROCm0 | ngram-cache | 42,19 | 681,3 |
| Vulkan0 | none | 42,14 | 509,9 |
| Vulkan0 | ngram-simple | 41,66 | 519,5 |
| Vulkan0 | ngram-cache | 41,69 | 509,4 |
| Vulkan0 | ngram-map-k | 41,59 | 517,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero STRIX_LEAN ocupa ~5,25 GB y el FAST ~4,77 GB; el mmproj F16 añade ~0,92 GB. Con 131.072 tokens de contexto se necesita memoria adicional para la caché KV.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S) con 128 GB de memoria unificada; es el chip para el que están afinadas las velocidades publicadas.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. En GPUs con menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no disponible (los formatos ROCmFP4 requieren soporte específico; el llama.cpp estándar rechaza estos tipos de tensor).
- Despliegue: Super Roc (motor del autor), llama-server con build de llama.cpp con soporte ROCmFP4 (tipos ggml 100-106), Lemonade. Con Vulkan0 funciona pero con prefill más lento (~510 frente a ~688 tok/s).
- Latencia y throughput: carga en 7 s; ~42,6 tok/s de generación y ~1938 tok/s de prompt a 1k de contexto; ~39,4 tok/s y ~2015 tok/s a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF (esta ficha) | ~8,95 B | 131.072 | ~42 tok/s gen en Ryzen AI Max+ 395; PPL 8,24 (STRIX_LEAN) | MIT | Hugging Face, GGUF para llama.cpp/Super Roc |
| MiMo-V2.6-Distill-Qwen-9B (base, BF16) | ~8,95 B | no disponible | PPL 8,49 en wikitext-2 (referencia) | MIT (según modelo base) | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF | ~8,95 B | no disponible | no disponible | MIT | Hugging Face (repo del mismo autor) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Requiere un build de llama.cpp con soporte ROCmFP4 (tipos ggml 100-106); el llama.cpp estándar rechaza estos tensores.
- La build medida no soporta visión ("vision: unsupported by this build"), aunque el proyector mmproj se distribuye; el soporte visual depende de la build empleada.
- Las velocidades publicadas están medidas exclusivamente en Strix Halo (gfx1151); en otras GPUs AMD no hay datos y el rendimiento puede degradarse si parte de las capas residen en memoria del sistema.
- La tasa de tool calling medida es de 6/8 en modo required y 5/8 en modo auto, insuficiente para producción sin validación.
- La mejora de perplejidad de STRIX_LEAN frente al BF16 fuente (8,2378 frente a 8,4921) se midió en una muestra estrecha de 40 chunks con ±0,08 de error; el autor advierte que no debe interpretarse como que 4 bits superen a 16.
- La cuantización de 4 bits introduce ruido; la variante FAST es un 6,1 % más rápida pero empeora la perplejidad un 4,9 %.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no hay evaluación publicada).
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial con atribución; verificar las condiciones del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repo imatrix del mismo autor: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
