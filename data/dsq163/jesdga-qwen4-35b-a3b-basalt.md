# dsq163/jesdga-Qwen4-35B-A3B-Basalt

## Resumen

`dsq163/jesdga-Qwen4-35B-A3B-Basalt` es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B de Qwen, preparado específicamente para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No es un modelo entrenado desde cero: es una conversión del checkpoint oficial en BF16 a formatos de baja precisión (NVFP4 y MXFP8) junto con el tokenizador, el protocolo de chat, la torre de visión y dos borradores de decodificación especulativa (MTP propio del modelo y DFlash 2 de RadixArk) en un único archivo autocontenido.

El interés del paquete está en que comprime un MoE de 35.000 millones de parámetros totales hasta unos 4,7 bits por peso de media en la variante NVFP4 (34,4 GB), lo que permite ejecutar todos los expertos en una sola tarjeta Blackwell de 32 GB, o mantener en RAM del sistema los expertos que no caben en una tarjeta de 16 GB. El contexto declarado alcanza 1.048.576 tokens y el motor admite hasta 64 peticiones concurrentes. La licencia es Apache-2.0 y el repositorio ocupa 96,3 GB.

La relevancia actual es de despliegue: demuestra una ruta de cuantización calibrada (GPTQ con escalas NVFP4 por experto) con métricas de fidelidad frente a BF16 publicadas por el autor, además de decodificación especulativa verificada que, según la model card, produce salida idéntica bit a bit en modo greedy con y sin borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GDN, QSA, hyper-connections (4 streams, rango 256) y tabla n-gram por capa; torre de visión incluida |
| Parametros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B; 20,5B corresponden a la tabla n-gram) |
| Parametros activos | No disponible (la model card indica 256 expertos por capa, top-8, pero no cifra los activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas, cabeza de salida), Q8_0 (embeddings, proyecciones del borrador DFlash 2), IQ4_NL (tabla n-gram), FP8 E4M3 (hyper-connections), BF16 (router, GDN alpha/beta, torre de visión); variante MXFP8 para expertos |
| Idiomas soportados | No disponibles (la model card menciona filas no inglesas de aya_dataset en la calibración, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); dos ficheros: NVFP4 (34,4 GB) y MXFP8 (61,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 256 expertos enrutados por capa y top-8 activos. Sobre esa base, la model card describe componentes adicionales: GDN, QSA, hyper-connections de 4 streams y rango 256, y una tabla n-gram por capa que se consulta con los tres últimos tokens: cada n-grama se hashea en 16 cabezas de unas 10 millones de filas cada una y las filas se suman a la entrada de esa capa. Esa tabla supone 20,5B parámetros del total, pero es una búsqueda, no una multiplicación de matrices, y solo se leen unas pocas filas por token, por lo que puede residir en RAM del sistema o leerse directamente del SSD.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es el proceso de cuantización: los expertos se redondean desde BF16 con escalas NVFP4 UE4M3 de mínimo error cuadrático ponderadas por la media cuadrática de las entradas de cada columna, y las columnas se redondean en orden con realimentación de error (GPTQ). La calibración usa conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, excluidas del conjunto de evaluación de calidad. La tabla n-gram usa IQ4_NL con escala con signo por bloque de 32 valores; las proyecciones densas y la cabeza de salida usan int8 con una escala FP32 por fila.

Como innovación de inferencia, el paquete incluye dos borradores de decodificación especulativa: el MTP del propio modelo (con vocabulario de borrador y pesos MTP actualizados a 2026-12-07) y DFlash 2 de RadixArk, que propone bloques de 7 tokens por pasada. Los tokens propuestos se verifican, de modo que la salida es la del modelo; en greedy es idéntica bit a bit con y sin borrador.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento evaluado en el conjunto de calidad (10.732 tokens de razonamiento).
- Generación de código: es la categoría con mejor fidelidad de cuantización según la tabla del autor (top-1 del 97,62%).
- Uso de herramientas (tool calling): categoría evaluada con 5.211 tokens y top-1 del 96,45%; la API del motor es compatible con OpenAI y Anthropic.
- Capacidades de agente y razonamiento multi-paso: el motor admite hasta 64 peticiones concurrentes y contexto de hasta 1.048.576 tokens.
- Capacidades multilingües: evaluadas en el conjunto de calidad (33.823 tokens), aunque la lista de idiomas no está declarada.
- Visión: torre de visión incluida en el archivo, con imágenes de hasta 16.384 tokens fusionados y vídeo de 12.288 tokens por defecto (`--video-max-tokens` hasta 262.144).
- Decodificación especulativa integrada (MTP y DFlash 2) con verificación de tokens.
- Caché KV cuantizable a int8 mediante `--kv int8`.

## Casos de uso

- Asistente de código en local: el modelo muestra la mejor fidelidad de cuantización en código (top-1 del 97,62%, ratio de perplejidad 1,009 frente a BF16) y cabe en una Blackwell de 32 GB, lo que permite integrarlo en un flujo de autocompletado y revisión sin salida a la nube.
- Agentes con uso de herramientas: la API compatible con OpenAI y Anthropic facilita conectar el modelo a funciones externas; el soporte de tool calling está evaluado y el motor gestiona hasta 64 peticiones concurrentes para varios agentes en paralelo.
- Análisis de documentos largos: con hasta 1.048.576 tokens de contexto y `--kv int8` para reducir la caché, es adecuado para resumir o consultar expedientes, contratos o bases de código extensas en una sola pasada.
- Procesamiento de imagen y vídeo: la torre de visión integrada permite describir capturas, extraer texto de documentos escaneados o analizar fotogramas de vídeo (hasta 262.144 tokens de vídeo configurable).
- Atención al cliente multi-turno: la categoría de chat es el punto débil de la cuantización (top-1 del 91,36%), por lo que conviene usarlo con prompts bien acotados o comparar con la variante MXFP8 si la calidad conversacional es crítica.
- Despliegue en estación de trabajo con 16 GB de VRAM: el motor mantiene en RAM del sistema los expertos que no caben, lo que permite ejecutar el modelo en tarjetas Blackwell de 16 GB a cambio de latencia adicional por los accesos a memoria.
- Evaluación e investigación de cuantización: el paquete publica KLD, top-1 y ratio de perplejidad por categoría frente a BF16 en vLLM, lo que lo convierte en un caso de estudio reproducible para métodos NVFP4 con GPTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al mismo modelo en vLLM a BF16, con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente evaluados), `--kv int8` y `--ple-io ram`:

| Categoría | Tokens | KLD media | Top-1 | Ratio de perplejidad |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| multilingüe | 33.823 | 0,1236 | 91,19% | 1,080 |
| código | 59.558 | 0,0144 | 97,62% | 1,009 |
| razonamiento | 10.732 | 0,0187 | 97,79% | 1,011 |
| herramientas | 5.211 | 0,0549 | 96,45% | 1,029 |
| largo | 4.011 | 0,0558 | 94,32% | 1,042 |
| **total** | 205.459 | **0,0711** | **93,67%** | 1,047 |

El autor señala que chat y multilingüe son los puntos débiles (en torno al 91% de top-1) y que código y razonamiento se mantienen por encima del 97%.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). El fichero NVFP4 (34,4 GB, 32,0 GiB) está pensado para una tarjeta de 32 GB con todos los expertos en VRAM; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- El fichero MXFP8 (61,9 GB, 57,6 GiB) requiere una tarjeta con espacio suficiente; según la model card, una tarjeta de 96 GB aloja todos los expertos. Es más cercano a BF16 pero más lento.
- La tabla n-gram (unos 11 GiB en este fichero) puede residir en RAM del sistema con `--ple-io ram` o leerse del SSD por defecto; la RAM es más rápida para las búsquedas.
- Versiones mínimas del motor: Basalt 0.7.0 para el fichero NVFP4 y 0.7.2 para el MXFP8.
- Despliegue: exclusivamente mediante el motor Basalt (no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.basalt`). El motor expone API compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificación especulativa está activa por defecto en una tarjeta (DFlash 2) y en modo multi-tarjeta (MTP), y que `--spec 0` la desactiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| dsq163/jesdga-Qwen4-35B-A3B-Basalt (NVFP4) | 35B (MoE, 256 expertos, top-8) | 1.048.576 | Apache-2.0 | `.basalt`, motor Basalt | 34,4 GB; requiere Blackwell |
| dsq163/jesdga-Qwen4-35B-A3B-Basalt (MXFP8) | 35B (MoE) | 1.048.576 | Apache-2.0 | `.basalt`, motor Basalt | 61,9 GB; más fiel a BF16, más lento |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (MoE) | No disponible en esta ficha | No disponible en esta ficha | Checkpoint BF16 oficial | Referencia de calidad usada en la evaluación del autor |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador de decodificación especulativa | No aplica | Apache-2.0 | BF16 (0,8 GB) | Incluido dentro del fichero Basalt con proyecciones Q8_0 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la calidad conversacional y multilingüe: top-1 del 91,36% y 91,19% respectivamente frente a BF16, con ratios de perplejidad de 1,066 y 1,080. Para cargas sensibles a matices en chat o en idiomas distintos del inglés conviene evaluar la variante MXFP8 o el checkpoint BF16.
- Dependencia fuerte del ecosistema: los ficheros `.basalt` solo se ejecutan en el motor Basalt y en GPU Blackwell (sm_120); no hay rutas de despliegue alternativas documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado; es un artefacto reciente sin validación comunitaria.
- Riesgo de alucinación: no hay datos específicos publicados para este paquete; es una característica general de los modelos de lenguaje y debe mitigarse con verificación externa en producción.
- Sesgos conocidos: no disponibles. La calibración usa smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2, pero no se documenta un análisis de sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B, que no se detalla en la información disponible.
- La tabla n-gram añade 20,5B parámetros y depende de E/S: leerla del SSD o de RAM introduce latencia variable según el hardware.
- El contexto máximo de 1.048.576 tokens es una capacidad del motor; no hay datos publicados sobre la calidad efectiva a longitudes extremas más allá de los 4.011 tokens de la categoría "largo" evaluada.
- Los borradores especulativos (MTP y DFlash 2) están incluidos en el fichero; su desactivación (`--spec 0`) reduce el rendimiento pero no cambia la salida en modo greedy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsq163/jesdga-Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Sitio web de Basalt: https://basaltllm.com
