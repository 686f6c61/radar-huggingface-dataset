# florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp

## Resumen

DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp es una cuantización experimental del modelo DeepSeek-V4.1-Flash-1214, desarrollada por el usuario florian862-art y empaquetada para el motor Basalt. Se trata de un modelo de arquitectura MoE multimodal (image-text-to-text) con capacidades de razonamiento, código y tool calling, diseñado para ejecutarse en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) o en equipos de sobremesa con 96-128 GB de RAM y 16 GB o más de GPU dedicada.

El pack emplea una cuantización STQ (PAIR1 v8) de 1.550 bits por peso (bpw) en promedio en los expertos enrutados, con asignación mixta por experto (desde 1.125 hasta 2.625 bpw). El autor prioriza la precisión en código, razonamiento, matemáticas, tool calling en inglés y alemán, comprimiendo más los expertos especializados en CJK (zh/ja/ko), español, francés y ruso. El resultado es un paquete activo de 109,4 GiB (107,0 GiB sin decodificación especulativa DSpark) que cabe en el límite de memoria de un solo nodo Spark.

Es relevante ahora porque permite ejecutar un modelo MoE de gran tamaño —con hasta 384 expertos enrutados— en hardware compacto de una sola máquina con memoria unificada, reduciendo el requisito de VRAM habitual para modelos de esta categoría. El repositorio acumula 17.142 descargas y fue actualizado por última vez el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, base transformer; número de expertos enrutados: 40×384 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta throughput a `pp32768`, sin confirmar el máximo de contexto) |
| Tipos de cuantizacion | STQ PAIR1 v8 a 1.550 bpw promedio (rango 1.125-2.625 bpw por experto); MXFP8/BF16 nativo en backbone denso; Q8_0 en drafter DSpark; Q6_K en tabla Engram |
| Idiomas soportados | en, zh (la model card menciona también alemán, japonés, coreano, español, francés y ruso, con mayor compresión en estos) |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, librería `basalt`), pack activo de 109.44 GiB; disco total 286.5 GB con tabla Engram de 150.21 GiB |
| Tamaño del repo | 286.5 GB |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Descargas | 17.142 |
| Likes | 4 |
| Creado | 2026-12-23 |
| Actualizado | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE multimodal con 40×384 expertos enrutados, un backbone denso de atención y expertos compartidos denominado "MXFP8/BF16 Dense Backbone" (8,32 GiB activos, 9,55 GiB en disco), un proyector de visión BF16 (`mmproj`, 0,91 GiB en disco, desactivado por omisión y activado con `--vision dynamic`) y una tabla Engram (Q6_K, 768M filas) de 150,21 GiB en disco que se lee directamente desde SSD NVMe mediante `--ple-io direct`, sin ocupar RAM en reposo.

La cuantización STQ PAIR1 v8 reduce el tamaño mediante asignación de bitrate mixto por experto, en lugar de aplicar un bitrate uniforme de 1.55 bpw a todos los expertos. El autor indica que el quant se realizó directamente desde los pesos oficiales sin modificar de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y que la verificación se realizó con la herramienta Skalith (puntuación FP64 sobre el vocabulario completo), que reporta el pack oficial como número 1 en QuantMark para el bracket de 128 GB y una sola Spark. Adicionalmente, el pack incluye un drafter DSpark en Q8_0 (32/128 expertos) de 2,40 GiB activos (7,41 GiB en disco) para decodificación especulativa, que puede desactivarse con `--spec 0`. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento (think mode) según la model card del modelo base.
- Generación de código y matemáticas, con mayor énfasis de precisión en la asignación de bitrate.
- Capacidades multimodales image-text-to-text mediante el proyector de visión BF16 (`mmproj`), que se carga dinámicamente con `--vision dynamic` solo durante la codificación de imágenes.
- Soporte de tool calling y function calling, orientado a uso agéntico multi-turno.
- Razonamiento multi-paso y salida estructurada (JSON).
- Multilingüe: inglés y chino (etiquetas oficiales), con alemán, japonés, coreano, español, francés y ruso adicionales; los expertos de CJK, español, francés y ruso están comprimidos a menor bitrate, manteniendo fluidez pero con mayor KLD que el tier `STQ-1.750bpw-v2`.
- Decodificación especulativa mediante drafter DSpark opcional.
- Los 6 idiomas evaluados en pruebas en vivo pasan los 6/6 quality/stability gates, según la model card.

## Casos de uso

- **Asistente de código en local sobre DGX Spark**: el pack preserva alta precisión en expertos de programación y soporta una ventana equivalente a `pp32768`, lo que permite integrar el modelo en un flujo de revisión de código o generación de tests sin salir del nodo Spark.
- **Agentes de tool calling multi-turno**: el modelo mantiene tool calling en inglés y alemán a buena precisión y está empaquetado para funcionar con throughput de generación de 61,2 t/s estructural y 29,4 t/s conversacional en un GB10, suficiente para pipelines agénticos en producción interna.
- **Generación y validación de salida estructurada JSON**: útil en pipelines de extracción de datos o revisión de contratos donde se requiere salida JSON fiable; el sesgo del cuantizado hacia razonamiento y código hace de este un caso natural.
- **Procesamiento multimodal de documentos en escritorio**: con el proyector `mmproj` activado en modo dinámico, el modelo puede procesar imágenes de capturas o fotografías de documentos en equipos con 96-128 GB de RAM y 16 GB+ de GPU dedicada.
- **Prototipado agéntico de bajo coste en equipos de sobremesa**: la variante `--spec 0` baja el footprint a 107,04 GiB y permite correr el modelo en PCs de escritorio de gama alta sin necesidad de DGX Spark.
- **Atención multilingüe en inglés y alemán con soporte CJK de calidad menor**: útil como asistente bilingüe alemán/inglés o para usuarios que aceptan mayor KLD en respuestas en chino, japonés, coreano o español a cambio de reducir memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en cuanto a MMLU, HumanEval o GSM8K. La model card reporta únicamente métricas de rendimiento del runtime en una NVIDIA DGX Spark (GB10, 128 GB UMA):

| Metrica | Valor |
|---|---|
| VRAM hit | 100.0% (0.0% spill) |
| Prompt processing (`pp32768`) | 1.226 t/s |
| Generación estructural (tg struct) | 61.2 t/s (97.4% DSpark) |
| Generación conversacional (tg conv) | 29.4 t/s |
| Quality/stability gates | 6/6 PASS |
| Posición QuantMark 128 GB 1× Spark | Oficial #1 (según el autor) |

## Requisitos de hardware

- **DGX Spark (GB10, 128 GB UMA)**: requisito principal del empaquetado; 109,44 GiB activos con DSpark y 107,04 GiB con `--spec 0`, sin spill a VRAM.
- **PC de escritorio**: funciona de forma fluida en equipos con 96-128 GB de RAM y GPU dedicada de 16 GB o más.
- **Activos en memoria**: backbone denso 8,32 GiB; expertos enrutados 98,72 GiB; drafter DSpark 2,40 GiB (opcional); proyector de visión 0 GiB en reposo; tabla Engram 0 GiB en RAM (streameada desde NVMe SSD).
- **Almacenamiento**: 286,5 GB totales en disco, incluyendo 150,21 GiB de tabla Engram y 7,41 GiB del drafter DSpark.
- **Despliegue**: requiere una build del motor Basalt desde `main` upstream (o la siguiente release oficial de Basalt); soporte sub-24 PAIR1 ya incluido upstream. No se mencionan vLLM, llama.cpp, Ollama o TGI para este pack `.basalt`.
- **Latencia/throughput**: medido en GB10: 1.226 t/s de prompt a 32K y 61,2 t/s estructural; no hay datos de latencia en GPU RTX o A100/H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp (1.550 bpw) | MoE 40×384 expertos (total no disponible) | no disponible (razonamiento verificado a 32K) | 109,4 GiB activos en 128 GB UMA; 61,2/29,4 t/s | MIT | Hugging Face, motor Basalt `main` |
| DeepSeek-V4.1-Flash-1214 (base oficial) | MoE 40×384 expertos (total no disponible) | no disponible | Peso completo sin cuantizar, fuera del límite de un Spark | no disponible en la información | Hugging Face oficial |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (1.750bpw-v2) | MoE 40×384 expertos | no disponible | 122,1 GiB activos, mayor fidelidad CJK/multilingüe | MIT (según pack) | Hugging Face (mismo autor) |

No se dispone de datos para comparar con otros modelos de la misma categoría (por ejemplo, variantes MoE de otros fabricantes) al no aparecer en la información proporcionada.

## Limitaciones y advertencias

- **Compresión deliberada de idiomas**: el autor comprime más los expertos de CJK (zh/ja/ko), español, francés y ruso y la trivia enciclopédica de cola larga. La calidad es inferior a la del tier `STQ-1.750bpw-v2` en esos idiomas, aunque siguen siendo fluidos y sin bucles.
- **Riesgo de degradación silenciosa**: el autor advierte que repacks de terceros no verificados o packs STQ parcheados de forma selectiva sin mediciones de KLD y de drift de logits pueden degradar la calidad o reducir la aceptación del drafter especulativo.
- **Motor propietario**: los pesos `.basalt` requieren Basalt `main` (o una release posterior); no son directamente compatibles con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- **Almacenamiento significativo**: el repo ocupa 286,5 GB en disco, de los que la tabla Engram (150,21 GiB) requiere lectura directa desde NVMe, por lo que un SSD lento penalizará el throughput.
- **Alucinación**: no hay métricas de hallucination ni de KLD publicadas en la información; el riesgo de alucinación del modelo base debe heredarse sin cuantificación conocida.
- **Licencia MIT en el pack**: la licencia MIT del repositorio puede no cubrir automáticamente los derechos del modelo base oficial, cuyo régimen de uso no aparece en la información proporcionada.
- **Contexto máximo no documentado**: no se confirma el límite máximo de ventana; el test de prompt se realizó a 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio tier superior `STQ-Basalt` (1.750bpw-v2): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Skalith (specs y benchmarks): https://florian862-art.github.io/skalith/
- Repo Skalith: https://github.com/florian862-art/skalith
- Perfil del autor en Hugging Face: https://huggingface.co/florian862-art
- Licencia en el repo: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
