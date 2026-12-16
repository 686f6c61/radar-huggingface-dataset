# jesdga/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es una cuantización empaquetada del modelo Qwen4-35B-A3B de Qwen, preparada por el usuario jesdga para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B del identificador.

El paquete se distribuye como un único archivo autocontenido que incluye pesos, tokenizador, protocolo de chat, torre de visión, un drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk. La cuantización reduce el modelo a unos 4,7 bits por peso de media (expertos en NVFP4 calibrado, proyecciones densas en int8, tabla n-gram en IQ4_NL), lo que permite ejecutar todos los expertos en una tarjeta Blackwell de 32 GB y mantener en RAM del sistema los expertos que no caben en una tarjeta de 16 GB.

Su relevancia radica en que demuestra inferencia MoE de gran tamaño en hardware consumer Blackwell con decodificación especulativa verificada (la salida greedy es idéntica con o sin drafting) y contexto de hasta 1.048.576 tokens. El repositorio acumula más de 4 millones de descargas y 884 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GDN, QSA, hyper-connections (4 streams, rango 256) y tabla n-gram por capa |
| Parametros totales | 35B (aproximado, según nomenclatura del identificador); 20,5B corresponden a la tabla n-gram |
| Parametros activos | 3B aproximados (nomenclatura A3B); top-8 de 256 expertos enrutados por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas y cabeza de salida), Q8_0 (embeddings), IQ4_NL (tabla n-gram), FP8 E4M3 (hyper-connections); media ~4,7 bits/peso |
| Idiomas soportados | No disponible (la suite de calidad incluye conversaciones multilingües, pero no se lista el conjunto de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único propio del motor Basalt); tamaños: NVFP4 34,4 GB (32,0 GiB), MXFP8 61,9 GB (57,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa y top-8 activos, complementado con mecanismos GDN, QSA, hyper-connections de 4 streams con rango 256 y una tabla n-gram por capa que actúa como embedding consultado por los últimos tres tokens: cada n-gram se hashea en 16 cabezas de unos 10 millones de filas y las filas se suman a la entrada de esa capa. Esta tabla concentra 20,5B de parámetros del modelo pero es una búsqueda, no un producto de matrices, por lo que solo se leen unas pocas filas por token y puede residir en RAM o en SSD.

La cuantización parte del checkpoint oficial BF16 de Qwen. Los expertos se redondean a NVFP4 con escalas UE4M3 de mínimo error cuadrático ponderadas por la media cuadrática de las entradas de cada columna, y las columnas se redondean en orden con realimentación de error (GPTQ). La calibración usa conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, excluidas de la suite de calidad. El paquete incluye además el drafter MTP propio de Qwen (con pesos MTP actualizados el 2026-12-07) y el drafter DFlash 2 de RadixArk, que propone bloques de 7 tokens por pasada; los tokens propuestos se verifican, de modo que la salida greedy es bit a bit idéntica con o sin decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Generación de código y razonamiento matemático (la suite de calidad separa code y reasoning con top-1 superior al 97%).
- Soporte multilingüe (la suite de calidad incluye un bloque multilingüe de 33.823 tokens).
- Tool calling y uso de herramientas (bloque tools de la suite de calidad).
- Procesamiento de imágenes y vídeo mediante torre de visión BF16: imágenes hasta 16.384 tokens fusionados y vídeo hasta 12.288 tokens por defecto (`--video-max-tokens` hasta 262.144).
- Contexto largo de hasta 1.048.576 tokens con caché KV cuantizable a int8 (`--kv int8`).
- Decodificación especulativa con dos drafters seleccionables (DFlash 2 por defecto en una tarjeta, MTP en modo multi-tarjeta o con `--drafter mtp`).
- Servidor local con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.
- No se mencionan capacidades de audio ni modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto y caché KV int8, lo que permite mantener historiales largos y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: con tool calling y un top-1 del 97,62% frente a la referencia BF16 en el bloque de código de la suite de calidad, es adecuado para asistentes de programación integrados en pipelines de CI/CD mediante la API compatible con OpenAI.
- Análisis de documentos largos y razonamiento sobre ellos: el bloque long de la suite de calidad (4.011 tokens, top-1 94,32%) y el contexto de un millón de tokens permiten resumir contratos, informes o bases de código completas.
- Asistentes con acceso a herramientas y agentes multi-paso: el soporte de tool calling (top-1 96,45% en el bloque tools) y la API compatible con Anthropic facilitan integrar el modelo en frameworks de agentes existentes.
- Procesamiento de imágenes y vídeo en local: la torre de visión incluida en el archivo único permite describir imágenes de hasta 16.384 tokens fusionados y vídeo de hasta 262.144 tokens, sin depender de servicios externos.
- Despliegue en estación de trabajo con una sola GPU Blackwell: el archivo NVFP4 de 32,0 GiB cabe entero en una tarjeta de 32 GB con todos los expertos en VRAM, y en una de 16 GB los expertos restantes se quedan en RAM del sistema, lo que habilita prototipado y demos locales.
- Servicio multi-cliente de baja concurrencia: hasta 64 peticiones simultáneas con decodificación especulativa verificada (DFlash 2 propone bloques de 7 tokens) para reducir latencia en un único servidor.
- Evaluación comparativa de cuantizaciones: el paquete ofrece dos variantes (NVFP4 e MXFP8) y métricas KLD frente a BF16, útil para decidir el compromiso entre calidad y memoria antes de pasar a producción.

## Benchmarks y rendimiento

La model card publica métricas de calidad de la cuantización frente al mismo modelo en vLLM a BF16 como referencia, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente puntuados), `--kv int8` y `--ple-io ram`:

| Tipo | Tokens | KLD media | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| multilingual | 33.823 | 0,1236 | 91,19% | 1,080 |
| code | 59.558 | 0,0144 | 97,62% | 1,009 |
| reasoning | 10.732 | 0,0187 | 97,79% | 1,011 |
| tools | 5.211 | 0,0549 | 96,45% | 1,029 |
| long | 4.011 | 0,0558 | 94,32% | 1,042 |
| all | 205.459 | 0,0711 | 93,67% | 1,047 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para NVFP4: 32,0 GiB (34,4 GB) para tener todos los expertos en una tarjeta Blackwell de 32 GB; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- VRAM para MXFP8: 57,6 GiB (61,9 GB); una tarjeta de 96 GB aloja todos los expertos. Es más cercano a BF16 pero más lento.
- Tabla n-gram: por defecto se lee del SSD; con `--ple-io ram` ocupa unos 11 GiB de RAM del sistema y las búsquedas son más rápidas.
- GPU: exclusivamente NVIDIA Blackwell (sm_120) por ahora, dado que Basalt es un motor para esa arquitectura.
- Cabe en GPU consumer Blackwell de 16 GB y 32 GB; no hay soporte indicado para A100, H100 ni RTX 4090 (arquitecturas anteriores a sm_120).
- Despliegue: motor Basalt (versión 0.7.0 o posterior para NVFP4; 0.7.2 o posterior para MXFP8), con API compatible con OpenAI y Anthropic y hasta 64 peticiones concurrentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 (bloques de 7 tokens) o MTP está orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | Archivo `.basalt` para motor Basalt en Blackwell |
| Qwen4-35B-A3B-Basalt (MXFP8) | 35B totales, ~3B activos | 1.048.576 tokens | Apache-2.0 | Archivo `.basalt`, 61,9 GB, para tarjetas de 96 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | No disponible en la información | No disponible en la información | Checkpoint oficial BF16 de Qwen |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la calidad respecto a BF16: KLD media de 0,0711 y top-1 del 93,67% sobre la suite completa; chat y multilingüe son los puntos débiles (top-1 en torno al 91%), mientras que código y razonamiento superan el 97%.
- Riesgo de alucinación inherente a un modelo de lenguaje; no se publican evaluaciones específicas de factualidad.
- El formato `.basalt` solo es utilizable con el motor Basalt y requiere GPU NVIDIA Blackwell (sm_120); no hay conversión indicada a GGUF ni a otros formatos.
- La tabla n-gram de 20,5B parámetros se lee del SSD por defecto, lo que puede penalizar la latencia si no se dispone de RAM suficiente para `--ple-io ram` (unos 11 GiB).
- En tarjetas de 16 GB parte de los expertos residen en RAM del sistema, con la penalización de rendimiento correspondiente.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla restricciones adicionales del modelo base Qwen4-35B-A3B; conviene revisar la licencia del checkpoint original.
- Los idiomas soportados no están listados explícitamente; la evaluación multilingüe muestra la mayor degradación de calidad de la cuantización.
- Los datos de la model card indican fechas de 2026 y el repositorio tiene un tamaño de 302,0 GB, coherente con alojar ambas variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basaltllm.com
