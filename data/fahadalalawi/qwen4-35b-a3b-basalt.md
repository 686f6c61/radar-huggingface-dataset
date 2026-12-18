# FahadAlAlawi/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es una cuantización del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token) publicada por FahadAlAlawi en formato `.basalt`, un contenedor propietario diseñado para el motor de inferencia Basalt-RTX40. El objetivo es ejecutar un modelo MoE de gran tamaño en una única GPU de la serie RTX 40 (Ada Lovelace, sm_89), incluidas tarjetas de 16 GB de VRAM, mediante gestión de memoria que mantiene los expertos no residentes en RAM del sistema y datos respaldados en SSD.

El archivo integra en un único contenedor los pesos cuantizados, el tokenizador, el protocolo de chat, la torre de visión, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk para decodificación especulativa. Se ofrecen dos variantes: NVFP4 (34,4 GB, expertos en NVFP4 calibrado y matrices densas en int8) y MXFP8 (61,9 GB, más cercana a BF16 y pensada para GPUs de 96 GB). La relevancia actual radica en que demuestra que un MoE de 35B con contexto de hasta 1.048.576 tokens puede desplegarse en hardware de consumo, algo inviable con pesos BF16 completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con atención, GDN, QSA, shared experts, hyper-connections (4 streams, rank 256) y tabla n-gram por capa |
| Parametros totales | 35B (aproximado; 20,5B corresponden a la tabla n-gram) |
| Parametros activos | 3B (top 8 de 256 expertos enrutados por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (matrices densas y cabeza de salida), IQ4_NL (tabla n-gram), Q8_0 (embeddings), FP8 E4M3 (hyper-connections), BF16 (router, GDN alpha/beta, torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor único; variantes NVFP4 y MXFP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa y top-8 activos, complementado por shared experts. Incorpora mecanismos GDN (atención lineal), QSA y hyper-connections de 4 streams con rango 256. Una innovación destacable es la tabla n-gram por capa: un embedding indexado por los últimos tres tokens, con cada n-grama hasheado en 16 cabezas de aproximadamente 10 millones de filas, cuyas filas se suman a la entrada de una capa concreta. Aunque supone 20,5B de los parámetros totales, solo se leen unas pocas filas por token, por lo que no requiere residir en VRAM.

La cuantización de este archivo se realizó a partir del checkpoint oficial BF16 de Qwen/Qwen4-35B-A3B. Los expertos enrutados se cuantizan a NVFP4 con escalas UE4M3 por bloque de 16 valores, ponderadas por la media cuadrática de las entradas de cada columna y con redondeo GPTQ (error feedback). Las estadísticas de calibración provienen de conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, excluidas del conjunto de evaluación de calidad. El drafter MTP incorpora los pesos actualizados de Qwen del 7 de diciembre de 2026. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo thinking mediante etiquetas think.
- Generación de código, matemáticas y razonamiento estructurado.
- Capacidades multimodales: la torre de visión en BF16 procesa imágenes (hasta 16.384 tokens fusionados) y vídeo (12.288 tokens por defecto, configurable hasta 262.144 con `--video-max-tokens`).
- Tool calling y function calling, con un conjunto de evaluación específico de herramientas en la suite de calidad.
- Soporte multilingüe (la suite de calidad incluye una categoría multilingual).
- Decodificación especulativa con dos drafters: DFlash 2 (bloques de 7 tokens por pasada, activo por defecto en una sola tarjeta) y MTP propio (`--drafter mtp`). Los tokens redactados se verifican, por lo que la salida greedy es idéntica bit a bit con o sin drafting.
- Contexto largo: hasta 1.048.576 tokens, con caché KV cuantizable a int8 (`--kv int8`).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o pipeline de CI/CD con tool calling y una ventana de contexto de hasta 1M de tokens para revisar repositorios completos, ejecutándose en una RTX 4090 o similar sin depender de la nube.
- Atención al cliente multi-turno: la ventana de 1M de tokens permite mantener historiales extensos y documentación de producto en contexto, con calidad de chat medida (KLD 0,0962 frente a BF16, top-1 91,36%).
- Análisis de documentos largos y multimodal: la torre de visión admite imágenes de hasta 16.384 tokens fusionados y vídeo hasta 262.144 tokens, útil para extracción de información de PDFs escaneados, capturas o grabaciones.
- Agentes autónomos con razonamiento multi-paso: el modo thinking y el soporte de herramientas permiten cadenas de llamadas a funciones verificadas, con la ventaja de que el drafting especulativo no altera la salida greedy.
- Procesamiento multilingüe: la categoría multilingual de la suite de calidad (KLD 0,1236, top-1 91,19%) respalda tareas de traducción y atención en varios idiomas, aunque la lista exacta de idiomas no está disponible.
- Prototipado e investigación en hardware de consumo: investigadores con una RTX 40 de 16 GB pueden ejecutar un MoE de 35B con expertos en RAM del sistema, lo que facilita experimentos de evaluación y fine-tuning ligero sin clústeres.
- Despliegue en entornos con requisitos de soberanía de datos: al ser Apache-2.0 y ejecutarse en local, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye una evaluación de calidad de la cuantización frente a la misma versión del modelo en vLLM a BF16, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente puntuados), `--kv int8` y `--ple-io ram`:

| Categoría | Tokens | KLD media | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| multilingual | 33.823 | 0,1236 | 91,19% | 1,080 |
| code | 59.558 | 0,0144 | 97,62% | 1,009 |
| reasoning | 10.732 | 0,0187 | 97,79% | 1,011 |
| tools | 5.211 | 0,0549 | 96,45% | 1,029 |
| long | 4.011 | 0,0558 | 94,32% | 1,042 |

## Requisitos de hardware

- VRAM estimada: la variante NVFP4 ocupa 34,4 GB en disco (32,0 GiB); la MXFP8 ocupa 61,9 GB (57,6 GiB). En tarjetas de 16 GB, los expertos que no caben en VRAM permanecen en RAM del sistema.
- GPU recomendadas: RTX 40-Series (Ada, sm_89) en cualquier configuración; una GPU de 96 GB puede alojar todos los expertos con el archivo MXFP8.
- Cabe en GPU de consumo: sí, en tarjetas RTX 40 de 16 GB o más, con apoyo de RAM del sistema y SSD para la tabla n-gram.
- Opciones de despliegue: motor Basalt-RTX40 (compatible con este archivo, layout 0.7.0+); la referencia de calidad usa vLLM en BF16.
- Memoria adicional: la tabla n-gram puede mantenerse en RAM con `--ple-io ram` (unos 11 GiB en este archivo) o leerse directamente del SSD por defecto; la caché KV puede reducirse con `--kv int8`.
- Latencia y throughput: no disponibles; la decodificación especulativa (DFlash 2 o MTP) reduce el número de pasadas, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible en la información | Apache-2.0 | Hugging Face, safetensors BF16 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter auxiliar (0,8 GB BF16) | No aplica | Apache-2.0 | Hugging Face |

La comparativa con otros MoE de tamaño similar (por ejemplo, alternativas de 30-40B con 3B activos de otros fabricantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia frente a BF16: la KLD media llega a 0,1236 en multilingual y el ratio de perplejidad a 1,080, con top-1 del 91,19% en esa categoría; en code y reasoning la pérdida es mucho menor (top-1 superior al 97%).
- La tabla n-gram representa 20,5B de parámetros y su lectura desde SSD puede afectar la latencia; se recomienda `--ple-io ram` si hay memoria suficiente.
- El formato `.basalt` es propietario y solo es compatible con el motor Basalt-RTX40; no se puede cargar directamente en vLLM, llama.cpp u Ollama.
- La variante MXFP8 requiere una GPU de 96 GB para alojar todos los expertos y es más lenta que NVFP4.
- No se dispone de la lista de idiomas soportados ni de datos de sesgos; como todo modelo generativo, existe riesgo de alucinación, mitigado parcialmente por la verificación de tokens en decodificación especulativa pero no eliminado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización en dominios fuera de la suite evaluada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Qwen4-35B-A3B-Basalt
- Repositorio del motor Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
