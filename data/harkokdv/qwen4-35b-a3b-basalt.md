# harkokdv/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es una cuantización empaquetada del modelo Qwen4-35B-A3B de Qwen, distribuida por el usuario harkokdv en un único fichero autocontenido para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El paquete incluye pesos cuantizados, tokenizador, protocolo de chat, torre de visión y dos borradores de decodificación especulativa (el MTP propio del modelo y el DFlash 2 de RadixArk).

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, 256 expertos enrutados por capa con top-8, y una ventana de contexto de hasta 1.048.576 tokens. La cuantización reduce el peso del fichero a 34,4 GB en NVFP4 (apto para una tarjeta Blackwell de 32 GB) o 61,9 GB en MXFP8 (para tarjetas de 96 GB), con un promedio de aproximadamente 4,7 bits por peso en el modelo de lenguaje.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de un millón de tokens y capacidad de visión en una sola GPU de consumo profesional Blackwell, manteniendo una fidelidad alta respecto al BF16 de referencia (KLD medio de 0,0711 y top-1 del 93,67% sobre 205.459 tokens evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, GDN, QSA, hyper-connections (4 streams, rango 256), tabla n-gram por capa y torre de vision |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, 256 expertos por capa, top-8) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (atencion, GDN, QSA, expertos compartidos, cabeza de salida), Q8_0 (embedding), IQ4_NL (tabla n-gram), FP8 E4M3 (hyper-connections), BF16 (router, GDN alpha/beta, torre de vision) |
| Idiomas soportados | No disponible (la model card menciona conversaciones multilingues en la suite de calidad) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados por capa y top-8 activos, complementado con matrices de atención, GDN (gated delta network), QSA y expertos compartidos. Qwen4 añade una innovación destacable: una tabla n-gram por capa que actúa como embedding consultado por los últimos tres tokens, con cada n-grama hasheado en 16 cabezas de aproximadamente 10 millones de filas cada una. Esta tabla supone 20,5B de parámetros del modelo, pero es una búsqueda directa (lookup) y no una multiplicación de matrices, por lo que solo se leen unas pocas filas por token y no necesita residir en VRAM.

La cuantización se realizó desde el checkpoint oficial BF16 de Qwen. Los expertos enrutados se cuantizaron a NVFP4 con escalas calibradas mediante estadísticas de las entradas de cada experto (escalas ponderadas y retroalimentación de error GPTQ), usando conversaciones de calibración (smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2) que no forman parte de la suite de evaluación de calidad. Las matrices densas y la cabeza de salida usan int8 con una escala FP32 por fila; el embedding usa Q8_0; las hyper-connections usan FP8 con escala BF16; y la tabla n-gram usa IQ4_NL con escala de mínimo error cuadrático por bloque de 32 valores.

El paquete incluye dos borradores de decodificación especulativa: el MTP propio del modelo (con los pesos MTP actualizados de Qwen del 2026-12-07) y el DFlash 2 de RadixArk, que genera bloques de 7 tokens por pasada. Los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (la suite de calidad evalúa conversaciones de chat, multilingüe, código, razonamiento, herramientas y contexto largo).
- Soporte de tool calling / function calling (categoría "tools" en la evaluación de calidad).
- Razonamiento multi-paso y uso de agentes (categoría "reasoning" con top-1 del 97,79%).
- Capacidades multilingües (categoría "multilingual" evaluada con 33.823 tokens).
- Procesamiento de imágenes y vídeo: imágenes de hasta 16.384 tokens fusionados; vídeo de 12.288 tokens por defecto, configurable hasta 262.144.
- Decodificación especulativa integrada con verificación de tokens (MTP y DFlash 2).
- Contexto largo de hasta 1.048.576 tokens con caché KV cuantizable a int8 (`--kv int8`).
- Servidor con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos y documentación de producto en el mismo prompt sin truncar.
- Generación de código en producción: con top-1 del 97,62% en la categoría de código y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión, generación de pruebas o corrección automática de errores.
- Asistentes de razonamiento y agentes: la categoría de razonamiento alcanza un top-1 del 97,79%, y el soporte de herramientas y multi-paso lo hace adecuado para agentes que encadenan llamadas a funciones.
- Análisis de documentos largos: el contexto de un millón de tokens permite procesar libros, expedientes o repositorios completos en una sola pasada, con caché KV en int8 para reducir memoria.
- Procesamiento de imágenes y vídeo: la torre de visión integrada admite imágenes de hasta 16.384 tokens fusionados y vídeo configurable hasta 262.144 tokens, útil para inspección visual, subtitulado o análisis de contenido audiovisual.
- Despliegue local en estación de trabajo: con el fichero NVFP4 de 34,4 GB cabe en una tarjeta Blackwell de 32 GB (todos los expertos en VRAM) o en una de 16 GB manteniendo los expertos que no caben en RAM del sistema.
- Servicio multiusuario de baja latencia: hasta 64 peticiones concurrentes con decodificación especulativa y API compatible con OpenAI/Anthropic facilita migrar aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

Evaluación de calidad frente al mismo modelo en vLLM a BF16 como referencia, teacher-forced sobre 417 conversaciones (205.459 tokens de asistente puntuados), con `--kv int8` y `--ple-io ram`:

| Categoría | Tokens | KLD medio | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| multilingual | 33.823 | 0,1236 | 91,19% | 1,080 |
| code | 59.558 | 0,0144 | 97,62% | 1,009 |
| reasoning | 10.732 | 0,0187 | 97,79% | 1,011 |
| tools | 5.211 | 0,0549 | 96,45% | 1,029 |
| long | 4.011 | 0,0558 | 94,32% | 1,042 |
| **all** | 205.459 | **0,0711** | **93,67%** | 1,047 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: fichero NVFP4 de 34,4 GB (32,0 GiB) para una tarjeta Blackwell de 32 GB con todos los expertos en VRAM; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema. Fichero MXFP8 de 61,9 GB (57,6 GiB) para tarjetas de 96 GB.
- GPU recomendadas: NVIDIA Blackwell (sm_120); una tarjeta de 32 GB para NVFP4 y una de 96 GB para MXFP8.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB con expertos parcialmente en RAM del sistema, y en tarjetas de 32 GB con todo en VRAM.
- Opciones de despliegue: motor Basalt (versión 0.7.0 o posterior para NVFP4, 0.7.2 o posterior para MXFP8); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles; la model card indica hasta 64 peticiones concurrentes y decodificación especulativa con bloques de 7 tokens (DFlash 2) o MTP.
- La tabla n-gram (aproximadamente 11 GiB en este fichero) puede mantenerse en RAM del sistema con `--ple-io ram` o leerse desde SSD por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | `.basalt`, motor Basalt en Blackwell |
| Qwen4-35B-A3B (base, BF16) | 35B totales, 3B activos | No disponible | Apache-2.0 | Checkpoint BF16 en Hugging Face |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | Borrador de decodificación especulativa | No aplica | Apache-2.0 | 0,8 GB en BF16 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los puntos débiles de la cuantización son chat y multilingüe, con un top-1 de aproximadamente 91% frente al BF16 de referencia; código y razonamiento superan el 97%.
- El formato `.basalt` requiere el motor Basalt y GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores de inferencia.
- El fichero MXFP8 es más fiel al BF16 pero más lento y exige una tarjeta de 96 GB.
- En tarjetas de 16 GB, parte de los expertos residen en RAM del sistema, lo que puede aumentar la latencia.
- La tabla n-gram de 20,5B parámetros se lee desde SSD por defecto; el rendimiento depende del almacenamiento, y `--ple-io ram` requiere aproximadamente 11 GiB adicionales de RAM.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-18; no hay evidencia de validación comunitaria en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/harkokdv/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basaltllm.com
