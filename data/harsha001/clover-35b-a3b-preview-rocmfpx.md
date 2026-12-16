# Harsha001/Clover-35B-A3B-Preview-ROCmFPX

## Resumen

Clover-35B-A3B-Preview-ROCmFPX es una cuantización en formato GGUF del modelo Clover-35B-A3B-Preview, desarrollado por DiffuSpace. El modelo original es un modelo de lenguaje de difusión por bloques (block diffusion) con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con 256 expertos (8 activos por token más un experto compartido). Parte de Qwen3.6-35B-A3B como modelo base, es solo texto y soporta una ventana de contexto de 128K tokens.

Esta variante concreta, publicada por el usuario Harsha001, aplica los formatos de cuantización ROCmFPX (un fork de llama.cpp con tipos de peso de baja precisión orientados a GPUs AMD mediante Vulkan y HIP/ROCm). El repositorio ofrece cuatro archivos GGUF: 8 bits (35,8 GB), 6 bits (28,7 GB, recomendado por el autor), y dos variantes de 4 bits (18,8 GB y 18,5 GB) optimizadas para Strix Halo y para velocidad, respectivamente.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B con contexto de 128K en hardware AMD de gama alta o en equipos con memoria unificada (Strix Halo), aunque el propio autor advierte de que los archivos no han sido probados aún en hardware AMD real y requieren un fork específico de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion transformer con mezcla de expertos (MoE), 256 expertos, 8 activos por token + 1 experto compartido |
| Parametros totales | 34.661.381.759 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | ROCmFPX: Q8_0_ROCMFPX, Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST. También existen cuantizaciones estándar de llama.cpp (Q8_0, Q6_K, Q4_K_M) del mismo modelo base |
| Idiomas soportados | No disponible (el modelo base es solo texto; no se detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo base Clover-35B-A3B-Preview es un modelo de difusión por bloques (block diffusion) con arquitectura MoE. Cuenta con 256 expertos, de los cuales 8 se activan por token, más un experto compartido, lo que da un total de aproximadamente 35B parámetros con unos 3B activos por token. Parte de Qwen3.6-35B-A3B como inicialización y es un modelo solo de texto con 128K de contexto.

La variante ROCmFPX no modifica la arquitectura del modelo, sino que aplica cuantización de pesos de baja precisión mediante el fork ROCmFPX de llama.cpp. Todos los archivos llevan escalas por tensor: cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se almacena como `<name>.scale`, que el fork vuelve a multiplicar tras el producto de matrices. Esto preserva los pesos pequeños. Los archivos ROCmFP4 usan pesos de 4 bits con embeddings a 8 bits en la receta Strix Halo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo autorregresivo estándar (el modelo puede ejecutarse como modelo next-token en llama-server, sin difusión por bloques).
- Razonamiento matemático: en la prueba GSM8K con 100 preguntas y modo thinking desactivado, el BF16 obtuvo 97/100 y las cuantizaciones entre 97 y 99/100.
- Modo thinking: el modelo soporta un modo de razonamiento (`enable_thinking`), que en las pruebas se desactivó.
- Capacidad de difusión por bloques en su forma nativa (el modelo base es de difusión; en las pruebas se usó como next-token).
- Conversacional (tag `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de texto conversacional en local sobre hardware AMD: el modelo puede desplegarse con el fork ROCmFPX de llama.cpp en GPUs AMD (Vulkan o HIP/ROCm) o en equipos con memoria unificada como Strix Halo, aprovechando el archivo de 6 bits (28,7 GB) para mantener buena fidelidad al BF16 con menor huella de memoria.
- Razonamiento matemático asistido: con el modo thinking activado o desactivado, el modelo resuelve problemas aritméticos y de razonamiento multi-paso; en GSM8K mantiene 97-99% de acierto tras cuantizar, lo que lo hace adecuado para asistentes de cálculo y tutoring.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer información o responder preguntas sobre documentos extensos (informes, contratos, código) en una sola pasada.
- Investigación en modelos de difusión para lenguaje: al ser un modelo de difusión por bloques, sirve como banco de pruebas para experimentar con decodificación no autorregresiva y comparar con modelos next-token equivalentes.
- Despliegue en equipos con memoria unificada (Strix Halo): la variante Q4_0_ROCMFP4_STRIX_O8 (18,8 GB) está específicamente receta-optimizada para esta plataforma, permitiendo ejecutar un MoE de 35B en un equipo de consumo de gama alta.
- Evaluación de cuantizaciones de baja precisión: los archivos incluyen métricas de divergencia KL frente a BF16, lo que permite a investigadores comparar el impacto de distintas cuantizaciones en calidad y velocidad.
- Prototipado de asistentes de código y texto en entornos sin GPU NVIDIA: al funcionar sobre ROCm/Vulkan, cubre un nicho de despliegue en hardware AMD donde muchas alternativas no están soportadas.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a BF16 (wikitext-2, 40 chunks de 512 tokens, CPU) y resultados en GSM8K (100 preguntas, thinking off, greedy, máx. 1024 tokens):

| Archivo | Tamano | KL a BF16 | Mismo top token | PPL | GSM8K (de 100) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | — | 0.000000 | 99.99% | 9.45 | 97 |
| Q8_0_ROCMFPX | 35.8 GB | 0.0622 | 89.3% | 9.49 | 99 |
| Q6_K_ROCMFPX (recomendado) | 28.7 GB | 0.0652 | 88.9% | 9.36 | 38/39 (parcial) |
| Q4_0_ROCMFP4_STRIX_O8 | 18.8 GB | 0.1848 | 80.9% | 9.92 | 97 |
| Q4_0_ROCMFP4_FAST | 18.5 GB | 0.1865 | 80.4% | 9.69 | 98 |
| Q8_0 estándar | 36.9 GB | 0.0539 | 89.7% | 9.42 | — |
| Q6_K estándar | 28.5 GB | 0.0727 | 88.0% | 9.67 | — |
| Q4_K_M estándar | 21.2 GB | 0.1191 | 84.3% | 9.54 | 97 |

En 200 preguntas de GSM8K: BF16 192, Q4_K_M estándar 190, Q8_0_ROCMFPX 195. El autor señala que todos los archivos cuantizados de este modelo divergen más del BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6 (por ejemplo, un Q8_0 estándar tiene KL 0,054 aquí frente a 0,008 en Groot-19B-A3B), pero que la perplejidad y la prueba matemática apenas se ven afectadas.

Velocidad medida en CPU ARM (NVIDIA DGX Spark, 20 núcleos), no en GPU AMD:

| Archivo | Prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Q4_K_M estándar | 99.8 | 22.8 |
| Q8_0_ROCMFPX | 90.3 | 17.3 |
| Q6_K_ROCMFPX | 2.8 | 0.8 |
| Q4_0_ROCMFP4_STRIX_O8 | 21.9 | 2.2 |
| Q4_0_ROCMFP4_FAST | 21.4 | 2.2 |

No hay datos de velocidad en GPU AMD.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q8_0_ROCMFPX, 29 GB para Q6_K_ROCMFPX, y 19 GB para las variantes de 4 bits (más overhead de contexto KV).
- GPU recomendadas: no hay datos específicos de GPU AMD probadas; el autor indica que los archivos están orientados a GPUs AMD (Vulkan y HIP/ROCm) y a Strix Halo (memoria unificada, 128 GB en la plataforma mencionada).
- Cabe en GPU de consumo: las variantes de 4 bits (18,5-18,8 GB) podrían caber en GPUs con 24 GB de VRAM, aunque no hay pruebas publicadas en hardware AMD real; el Q6_K (28,7 GB) requiere más de 32 GB.
- Opciones de despliegue: requiere el fork ROCmFPX de llama.cpp (HarshaVardhan3002/ROCmFPX, compilación del 29 de octubre de 2026 o posterior, commit `642acd395`); llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos. El modelo base DiffuSpace ofrece backends SGLang y llama.cpp propios.
- Latencia y throughput: solo medidos en CPU ARM (ver tabla anterior); no hay datos en GPU AMD. En CPU, el autor recomienda usar el archivo de 8 bits o una cuantización estándar, ya que el código del fork para los tipos ROCmFPX de 6 y 4 bits es lento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview (ROCmFPX) | 35B totales / ~3B activos | 128K | Apache-2.0 | GGUF en HF (este repo) | Cuantización ROCmFPX para AMD; sin probar en GPU AMD |
| Clover-35B-A3B-Preview (original, DiffuSpace) | 35B totales / ~3B activos | 128K | Apache-2.0 | HF + GitHub con backends SGLang y llama.cpp | Modelo base de difusión por bloques; cuantizaciones estándar disponibles |
| Qwen3.6-35B-A3B (modelo del que parte) | 35B totales / ~3B activos | No disponible en la información | No disponible | No disponible | Base de inicialización de Clover |
| Groot-19B-A3B | 19B totales / ~3B activos | No disponible | No disponible | No disponible | Mencionado como referencia de divergencia KL en cuantización |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD real; todas las pruebas se realizaron en CPU ARM (NVIDIA DGX Spark), por lo que el rendimiento real en GPU AMD es desconocido.
- Requieren una build específica del fork ROCmFPX de llama.cpp (29 de octubre de 2026 o posterior); llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Todos los archivos cuantizados de este modelo divergen más del BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6; la deriva se reparte en tokens poco relevantes, pero existe.
- Para calidad a 4 bits, el autor recomienda una Q4_K_M estándar (21,2 GB) en lugar de las ROCmFP4, que priorizan velocidad y tamaño.
- En CPU, los tipos ROCmFPX de 6 y 4 bits son muy lentos (0,8-2,2 tok/s de generación); usar el archivo de 8 bits o una cuantización estándar en CPU.
- No es una release oficial de Clover; el crédito del modelo corresponde a DiffuSpace.
- Riesgo de alucinación: no se documenta explícitamente, pero es un modelo de lenguaje generativo sin datos de mitigación publicados.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el modelo es solo texto.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El repositorio ocupa 101,8 GB en total (incluye todos los archivos); descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Clover-35B-A3B-Preview-ROCmFPX
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Código del modelo base (SGLang y llama.cpp): https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX (referencia del formato): https://github.com/charlie12345/ROCmFPX
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
