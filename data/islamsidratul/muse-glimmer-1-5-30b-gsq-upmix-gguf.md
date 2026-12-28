# islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF

## Resumen

Muse Glimmer 1.5 30B GSQ-UPMIX es una cuantización mixta en formato GGUF de 15,49 GB del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario `islamsidratul`. No es un modelo nuevo, sino una reconstrucción a nivel de tensor: parte de la cuantización IQ3_S de ISTA-DASLab (tag GSQ-RCO) como suelo de precisión y sustituye 207 de los 731 tensores por versiones de mayor precisión procedentes de otras cuantizaciones publicadas del mismo modelo base, sin rebajar ninguno. El objetivo declarado es llenar por completo una tarjeta de 16 GB manteniendo un contexto de 256k, un draft model para decodificación especulativa y el codificador de visión fuera de la GPU.

El paquete incluye tres ficheros: el modelo principal (3,86 bits por peso en GPU, con la tabla de tokens en BF16 en RAM), un drafter DFlash2 cuantizado a Q2_K-selQ4 de 0,97 GB y el `mmproj` de visión en Q8_0 de 2,06 GB que se ejecuta en RAM del sistema. El pipeline declarado es `image-text-to-text`, la licencia es Apache 2.0 y el autor reporta un pico medido de 15.736 MiB sobre 16.311 MiB disponibles con una prompt de 251.649 tokens.

Su relevancia es práctica: propone una configuración concreta de llama.cpp (caché KV en 8 bits, `-b 512 -ub 256`, `--no-mmproj-offload`, `-np 1`) que permite ejecutar un modelo de 27,85 mil millones de parámetros con ventana de 262.144 tokens en una GPU de 16 GB de gama de consumo, a cambio de que esa GPU quede dedicada y sin escritorio gráfico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de tipo transformer; el README no detalla la arquitectura interna) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub; el nombre comercial indica 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantización | GGUF con precisión mixta por tensor (207 tensores elevados sobre IQ3_S; media de 3,86 bits/peso en GPU); drafter Q2_K-selQ4; mmproj Q8_0 |
| Idiomas soportados | No disponibles en metadatos; el autor evalúa en bengalí, código y inglés, y etiqueta `bangla` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más drafter GGUF y mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal con pipeline `image-text-to-text`, es decir, con codificador de visión separado que se carga mediante un fichero `mmproj`. La información disponible no documenta la arquitectura interna (tipo de atención, número de capas, dimensiones) ni los datos de entrenamiento: no hay cifras de tokens, composición del dataset ni mención a RLHF o DPO en la model card proporcionada.

La innovación técnica de esta publicación está en el proceso de cuantización, no en el entrenamiento. El autor construye el fichero copiando byte a byte cada tensor desde una de tres cuantizaciones publicadas del mismo modelo original (la IQ3_S de ISTA-DASLab GSQ-RCO como base, más fuentes de mayor precisión para los tensores elevados) y verifica los 731 tensores contra su origen. Los tensores se seleccionan mediante un método denominado GSQ-UPMIX, guiado por imatrix y con un criterio de mezcla por precisión orientado a minimizar la perplejidad en bengalí, código y inglés. No se recuantiza ni se reentrena ningún peso del modelo principal. El drafter DFlash2, por su parte, es un modelo de decodificación especulativa reducido por debajo de 1 GB con una selección de tensores en Q4.

## Capacidades

- Generación de texto conversacional (tag `conversational`, plantilla manejada con `--jinja`).
- Comprensión de imagen y texto combinados (`image-text-to-text`), mediante el codificador de visión en Q8_0.
- Ventana de contexto de 256k tokens en una sola ranura (`-np 1`), apta para documentos muy largos.
- Decodificación especulativa con drafter DFlash2 (`--spec-type draft-dflash2`, hasta 7 tokens de borrador).
- Multilingüe, con evaluación específica en bengalí, inglés y código TypeScript/JavaScript.
- Inferencia en llama.cpp con caché KV cuantizada en 8 bits tanto para el modelo principal como para el drafter.
- Soporte de visión sin ocupar VRAM: el `mmproj` se mantiene en RAM del sistema con `--no-mmproj-offload`.
- No se documentan en la información disponible capacidades de tool calling, function calling, modo razonamiento ni audio.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 262.144 tokens de contexto y una única ranura, el modelo puede procesar libros completos, expedientes o bases de código enteras sin trocear, manteniendo el pico de memoria plano (el autor midió el mismo pico con una prompt de 251.649 tokens).
- Asistencia sobre código con contexto de repositorio: el autor evalúa perplejidad en fuentes TypeScript/JavaScript (1,6034 con el modelo en GPU), lo que respalda su uso en tareas de autocompletado y explicación de código dentro de proyectos grandes.
- Atención al cliente en bengalí y en inglés: el modelo se optimizó explícitamente para bengalí (perplejidad 3,3955 en texto de evaluación no visto), lo que lo hace adecuado para despliegues multilingües en esa lengua en hardware de consumo.
- Procesamiento de capturas y documentos escaneados en equipos sin GPU dedicada a visión: al dejar el codificador de visión en RAM (`--no-mmproj-offload`), se puede extraer información de imágenes mientras toda la VRAM se reserva para el modelo de lenguaje.
- Despliegue en estaciones de trabajo o servidores con una única RTX de 16 GB (por ejemplo, una 4080 o 4060 Ti de 16 GB) que deban servir una API local compatible con llama-server en modo headless.
- Generación acelerada con decodificación especulativa: el drafter de menos de 1 GB permite reducir la latencia de generación en intercambios conversacionales, manteniendo el total dentro de los 16 GB.
- Evaluación e investigación en cuantización: es un caso de estudio reproducible sobre cómo asignar presupuesto de bits por tensor con criterios de perplejidad multilingüe frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

El autor publica dos tablas de perplejidad (menor es mejor), medidas con `llama-perplexity` de llama.cpp v1.2.0. La primera tabla usa texto que no intervino en la selección de tensores (contexto de 16k, 4 fragmentos, caché KV de 16 bits):

| Modelo | VRAM en GPU | Bengalí | Código | Inglés |
|---|---:|---:|---:|---:|
| AtomicChat IQ3_S | 11,93 GB | 3,5012 | 1,6138 | 5,2479 |
| **GSQ-UPMIX (este)** | **12,79 GB** | **3,3955** | **1,6034** | **5,1317** |
| Unsloth UD-IQ4_XS | 14,95 GB | 3,3759 | 1,5999 | 5,0972 |

La segunda tabla compara frente a la base GSQ-RCO IQ3_S y UD-IQ4_XS, cada uno con la caché KV con la que operaría (contexto de 4k, 16 fragmentos); es el texto empleado para elegir los tensores, por lo que favorece ligeramente a este build:

| Modelo | Caché KV | Bengalí | Código | Inglés |
|---|---|---:|---:|---:|
| ISTA GSQ-RCO IQ3_S (base) | 16 bits | 4,0410 | 1,7501 | 6,2698 |
| **GSQ-UPMIX (este)** | 8 bits | **3,8677** (−4,3%) | **1,7231** (−1,5%) | **6,1185** (−2,4%) |
| Unsloth UD-IQ4_XS | 4 bits | 3,8824 (−3,9%) | 1,7238 (−1,5%) | 6,1016 (−2,7%) |

Advertencias metodológicas del propio autor: los corpus de bengalí y código son privados y no reproducibles; las muestras son pequeñas y diferencias de unas décimas de porcentaje deben tratarse como empate. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo principal ocupa 12,79 GB en GPU (3,86 bits/peso); el drafter DFlash2 ocupa aproximadamente 0,97 GB y, con caché KV en 8 bits para ambos, el pico medido es de 15.736 de 16.311 MiB a 256k de contexto.
- RAM del sistema: 2,69 GB de la tabla de tokens BF16 más 2,06 GB del `mmproj` de visión, en total unos 4,75 GB, además del sistema operativo.
- GPU objetivo: tarjeta de 16 GB (clase RTX 4080, RTX 4060 Ti 16 GB, RTX 5080, o GPUs de datacenter con 16 GB o más como A4000). Con 24 GB (RTX 4090, A5000) se puede dejar margen para escritorio y bajar la cuantización de la caché.
- Condición de uso: la tarjeta debe quedar libre de escritorio gráfico; el autor indica conectar el monitor a la gráfica integrada o a una segunda GPU, o ejecutar en modo headless, y desactivar la aceleración por hardware del navegador.
- Ajustes para encajar si no cabe: `-ctk q8_0 -ctv q4_0` libera unos 0,4 GB; `-ctk q4_0 -ctv q4_0`, unos 0,9 GB; `-c 131072` con caché de 8 bits, unos 0,9 GB; omitir el drafter libera 1 GB o más a costa de velocidad.
- Despliegue: llama.cpp build b13550 o superior (necesaria para el fichero de visión) mediante `llama-server`; no se mencionan otras opciones de despliegue (vLLM, TGI, Ollama) en la información disponible.
- Rendimiento: no se publican cifras de latencia ni de throughput; el autor solo indica que `-b 512 -ub 256` fue aproximadamente igual de rápido que con lotes mayores, y que el drafter acelera las respuestas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | VRAM en GPU | Perplejidad bengalí / código / inglés (16k) | Licencia |
|---|---|---:|---|---:|---:|---|
| **GSQ-UPMIX (este)** | GGUF mixto GGUF (207 tensores elevados) | 27,85 MM | 262.144 | 12,79 GB | 3,3955 / 1,6034 / 5,1317 | Apache 2.0 |
| ISTA-DASLab GSQ-RCO IQ3_S | GGUF IQ3_S | mismo base | mismo base | 10,74 GB | no disponible en la tabla de 16k; 4,0410 / 1,7501 / 6,2698 en la de 4k con KV 16 bits | Apache 2.0 |
| AtomicChat IQ3_S | GGUF IQ3_S | mismo base | mismo base | 11,93 GB | 3,5012 / 1,6138 / 5,2479 | no disponible |
| Unsloth UD-IQ4_XS | GGUF IQ4_XS dinámico | mismo base | mismo base | 14,95 GB | 3,3759 / 1,5999 / 5,0972 | no disponible |

Todos los comparables son cuantizaciones del mismo modelo base `meta-models/Muse-Glimmer-1.5-30B`, por lo que no hay diferencias de arquitectura ni de entrenamiento. El autor sitúa este build a un 0,7% de la perplejidad de UD-IQ4_XS usando 2,2 GB menos de VRAM, lo que deja espacio para el drafter y la caché de 256k.

## Limitaciones y advertencias

- Los datos de evaluación propios usan corpus privados de bengalí y código, no reproducibles, y muestras pequeñas; diferencias de décimas de porcentaje no son concluyentes.
- La tabla de comparación frente a la base GSQ-RCO se midió sobre el mismo texto usado para elegir los tensores, así que está sesgada a favor de este build.
- La ficha del Hub no declara idiomas soportados; la evaluación solo cubre bengalí, inglés y código, y no hay datos sobre español ni sobre otros idiomas.
- No hay información sobre sesgos, alineamiento, RLHF ni riesgos de alucinación en la información disponible.
- El despliegue exige dedicar por completo la GPU de 16 GB, sin escritorio gráfico ni aceleración hardware del navegador; si el sistema no es headless, el modelo no cabrá en los ajustes por defecto.
- Se requiere llama.cpp build b13550 o superior; versiones anteriores no cargarán correctamente el fichero de visión.
- La decodificación especulativa depende de un drafter cuantizado a Q2_K con selección selectiva de tensores; no se documenta su tasa de aceptación ni la ganancia real de velocidad.
- El hilo tiene 0 descargas y 0 likes en el momento de la captura, y el README está truncado en la sección de fuentes de tensores, por lo que falta parte de la metodología.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la del modelo base y la de las cuantizaciones de origen antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/islamsidratul/Muse-Glimmer-1.5-30B-GSQ-UPMIX-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización de referencia ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- arXiv referenciado en las etiquetas (2604.18556): https://arxiv.org/abs/2604.18556
- arXiv referenciado en las etiquetas (2605.00649): https://arxiv.org/abs/2605.00649
