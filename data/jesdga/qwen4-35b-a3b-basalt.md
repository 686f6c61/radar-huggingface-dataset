# jesdga/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un fichero de pesos cuantizados del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el desarrollador jesdga para su motor de inferencia local Basalt. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial en BF16 a formatos de precisión reducida (NVFP4 y MXFP8) optimizados para GPUs NVIDIA Blackwell (sm_120). El objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros totales en una única tarjeta de consumo o profesional, incluyendo tarjetas de 16 GB que descargan a RAM del sistema los expertos que no caben en VRAM.

El modelo base Qwen4-35B-A3B es una arquitectura Mixture of Experts con 256 expertos enrutados por capa y top-8 activos, además de innovaciones como hyper-connections, GDN, QSA y una tabla n-gram por capa de 20.500 millones de parámetros. El fichero Basalt integra en un solo contenedor los pesos, el tokenizador, el protocolo de chat, la torre de visión, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk para decodificación especulativa. Soporta contextos de hasta 1.048.576 tokens y hasta 64 peticiones concurrentes.

La relevancia actual del fichero radica en que demuestra que un MoE de este tamaño puede servirse en local con pérdida de calidad controlada (KLD media de 0,0711 y top-1 del 93,67% frente a BF16 en vLLM) y con licencia Apache-2.0, lo que lo hace atractivo para despliegues on-premise sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados por capa (top-8), hyper-connections (4 streams, rank 256), GDN, QSA y tabla n-gram por capa |
| Parametros totales | 35B aproximados (modelo base); la tabla n-gram aporta 20,5B de parametros |
| Parametros activos | top-8 expertos por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas y cabeza de salida), IQ4_NL (tabla n-gram), Q8_0 (embedding), FP8 E4M3 (hyper-connections), Q2_0 (expertos del drafter MTP), MXFP8 (variante alternativa) |
| Idiomas soportados | no disponible (la suite de calidad incluye conversaciones multilingues, pero no se listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt); variantes NVFP4 (34,4 GB) y MXFP8 (61,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos enrutados por capa y activación top-8, combinada con mecanismos GDN (probablemente gated delta network) y QSA, además de hyper-connections de 4 streams con rank 256. Una innovación destacable es la tabla n-gram por capa: en una capa concreta, el modelo consulta un embedding indexado por los últimos tres tokens, donde cada n-grama se hashea en 16 cabezas de unos 10 millones de filas cada una, y las filas se suman a la entrada de esa capa. Esta tabla supone 20,5B de parámetros pero no requiere multiplicación matricial, solo lecturas de filas dispersas.

El fichero Basalt no reentrena el modelo: parte del checkpoint oficial BF16 de Qwen y aplica cuantización calibrada. Los expertos enrutados se redondean a NVFP4 usando estadísticas de las entradas de cada experto (escalas ponderadas y retroalimentación de error GPTQ), con calibración sobre conversaciones de smoltalk, filas no inglesas de aya_dataset y self-oss-instruct-sc2. Las proyecciones densas, atención, GDN, QSA y expertos compartidos se almacenan en int8 con una escala FP32 por fila; el router y los parámetros alpha/beta de GDN quedan en BF16. El drafter MTP incorpora los pesos MTP actualizados de Qwen del 2026-12-07. La decodificación especulativa usa DFlash 2 (bloques de 7 tokens por pasada) o el drafter MTP, con verificación de tokens que garantiza salida idéntica a la decodificación sin drafting en modo greedy.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y matemáticas (la suite de calidad incluye categoría reasoning con top-1 del 97,79%).
- Generación de código (categoría code con top-1 del 97,62% y KLD de 0,0144).
- Capacidades multilingües (categoría multilingual evaluada con 33.823 tokens).
- Tool calling y function calling (categoría tools con top-1 del 96,45%).
- Procesamiento de imágenes: la torre de visión admite imágenes de hasta 16.384 tokens fusionados.
- Procesamiento de vídeo: hasta 12.288 tokens por defecto, configurable hasta 262.144 con `--video-max-tokens`.
- Decodificación especulativa con drafter MTP propio y DFlash 2 de RadixArk.
- Servicio concurrente de hasta 64 peticiones simultáneas.
- API compatible con OpenAI y Anthropic a través del motor Basalt.
- Modo de contexto largo (categoría long con top-1 del 94,32%).

## Casos de uso

- Asistencia de código en local: el modelo mantiene top-1 del 97,62% frente a BF16 en la categoría code, por lo que puede integrarse en editores o pipelines de CI/CD mediante la API compatible con OpenAI, sin enviar código a servicios externos.
- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto, permite resumir o consultar contratos, informes o bases de código completas en una sola pasada, usando `--kv int8` para reducir la caché KV.
- Agentes autónomos con tool calling: la categoría tools mantiene top-1 del 96,45%, lo que habilita bucles de razonamiento multi-paso con llamadas a funciones en entornos controlados.
- Atención al cliente on-premise: el motor soporta hasta 64 peticiones concurrentes y API compatible con OpenAI/Anthropic, adecuado para desplegar un chatbot multi-turno en infraestructura propia con datos sensibles.
- Procesamiento de imágenes y vídeo: la torre de visión en BF16 y el soporte de vídeo hasta 262.144 tokens permiten tareas de descripción, moderación o extracción de información de contenido audiovisual.
- Despliegue en estaciones de trabajo con GPU Blackwell de 16 GB: los expertos que no caben en VRAM se mantienen en RAM del sistema, lo que permite ejecutar el modelo en hardware de gama alta de consumo sin GPUs de centro de datos.
- Evaluación e investigación de cuantización: al publicarse métricas KLD y top-1 por categoría frente a BF16, sirve como referencia para estudiar el impacto de NVFP4 e IQ4_NL en modelos MoE.

## Benchmarks y rendimiento

Calidad frente al mismo modelo en vLLM a BF16 como referencia, evaluado con teacher forcing sobre 417 conversaciones (205.459 tokens de asistente), con `--kv int8` y `--ple-io ram`:

| Categoria | Tokens | KLD media | Top-1 | Ratio PPL |
|---|---:|---:|---:|---:|
| chat | 92.124 | 0,0962 | 91,36% | 1,066 |
| multilingual | 33.823 | 0,1236 | 91,19% | 1,080 |
| code | 59.558 | 0,0144 | 97,62% | 1,009 |
| reasoning | 10.732 | 0,0187 | 97,79% | 1,011 |
| tools | 5.211 | 0,0549 | 96,45% | 1,029 |
| long | 4.011 | 0,0558 | 94,32% | 1,042 |
| **total** | **205.459** | **0,0711** | **93,67%** | **1,047** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU Blackwell (sm_120) obligatoria; el motor Basalt está diseñado específicamente para esta arquitectura.
- Fichero NVFP4: 34,4 GB (32,0 GiB); cabe completo en una tarjeta de 32 GB o más.
- Fichero MXFP8: 61,9 GB (57,6 GiB); requiere tarjetas con espacio suficiente (una de 96 GB aloja todos los expertos).
- Tarjetas de 16 GB: los expertos que no caben en VRAM se mantienen en RAM del sistema.
- Tabla n-gram: unos 11 GiB en el fichero; `--ple-io ram` la mantiene en RAM del sistema (más rápida) o se lee desde SSD por defecto.
- Versiones mínimas del motor: Basalt 0.7.0 para NVFP4 y 0.7.2 para MXFP8.
- Despliegue mediante el motor Basalt (no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato).
- Hasta 64 peticiones concurrentes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt (NVFP4) | ~35B totales, top-8 activos | 1.048.576 tokens | Apache-2.0 | `.basalt`, motor Basalt en Blackwell |
| Qwen4-35B-A3B (BF16 original) | ~35B totales, top-8 activos | no disponible en la informacion | Apache-2.0 | safetensors, vLLM u otros |
| Qwen4-35B-A3B-MXFP8 (misma familia) | ~35B totales, top-8 activos | 1.048.576 tokens | Apache-2.0 | `.basalt`, 61,9 GB, mas cercano a BF16 y mas lento |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de GPUs NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores ni en AMD.
- Pérdida de calidad medible frente a BF16: KLD media de 0,0711 y top-1 del 93,67%; chat y multilingüe son los puntos débiles (top-1 en torno al 91%), con mayor riesgo de degradación en conversación y en idiomas distintos del inglés.
- El formato `.basalt` es propietario y requiere el motor Basalt en versiones concretas (0.7.0 o 0.7.2 según variante); no es directamente compatible con vLLM, llama.cpp u Ollama.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la calibración incluye filas no inglesas de aya_dataset, pero no se detalla cobertura.
- En tarjetas de 16 GB, la descarga de expertos a RAM del sistema puede degradar la latencia; no se publican cifras de throughput.
- La tabla n-gram leída desde SSD por defecto puede ser más lenta que en RAM; requiere memoria suficiente para `--ple-io ram`.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el fichero cuantizado.

## Enlaces

- [Hugging Face: jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Sitio web de Basalt](https://basalt.jgulfo.com)
- [Repositorio del motor Basalt en GitHub](https://github.com/jesdga95/basalt)
- [Drafter DFlash 2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
