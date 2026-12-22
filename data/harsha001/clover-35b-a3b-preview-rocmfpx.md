# Harsha001/Clover-35B-A3B-Preview-ROCmFPX

## Resumen

Clover-35B-A3B-Preview-ROCmFPX es una cuantización en formato GGUF del modelo Clover-35B-A3B-Preview de DiffuSpace, un modelo de lenguaje de difusión por bloques con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La arquitectura es de mezcla de expertos (MoE) con 256 expertos, 8 activos por token y un experto compartido, y parte de Qwen3.6-35B-A3B. El modelo es solo de texto y soporta una longitud de contexto de 128K tokens.

Esta ficha corresponde concretamente al repositorio de cuantizaciones ROCmFPX publicado por Harsha001, un fork de llama.cpp orientado a GPU AMD (Vulkan y HIP/ROCm) con tipos de peso de baja precisión. El repositorio contiene dos archivos activos: `Q8_0_ROCMFPX` (35,8 GB) y `Q4_0_ROCMFP4_STRIX_O8` (18,8 GB), además de mediciones de archivos retirados. Su relevancia radica en que ofrece alternativas de cuantización optimizadas para hardware AMD y para equipos con memoria limitada como Strix Halo, aunque el autor advierte de que los archivos no se han probado todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusión por bloques (block diffusion), 256 expertos, 8 activos por token, 1 experto compartido |
| Parametros totales | 34.661.381.759 (35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4_STRIX_O8 (4 bits con embeddings a 8 bits); también existen cuantizaciones estándar Q8_0, Q6_K y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp fork ROCmFPX) |
| Modelo base | Diffuspace/Clover-35B-A3B-Preview |
| Tamano del repositorio | 101,8 GB |
| Escalas por tensor | Sí, cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar |

## Arquitectura y entrenamiento

Clover-35B-A3B-Preview es un modelo de lenguaje de difusión por bloques (block diffusion) desarrollado por DiffuSpace. Se construye a partir de Qwen3.6-35B-A3B y emplea una arquitectura de mezcla de expertos con 256 expertos, de los cuales 8 se activan por token más un experto compartido, lo que da lugar a unos 3.000 millones de parámetros activos sobre un total de 34.661.381.759. El modelo es únicamente de texto y alcanza una ventana de contexto de 128K tokens.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de difusión por bloques en lugar de la generación autorregresiva clásica, aunque las mediciones del repositorio se realizaron ejecutando el modelo como un modelo normal de predicción del siguiente token en `llama-server` (un token cada vez, sin difusión por bloques). Las cuantizaciones ROCmFPX emplean escalas por tensor (multiplicación por potencias de dos antes de cuantizar) y un fork específico de llama.cpp con tipos de peso de baja precisión para GPU AMD.

## Capacidades

- Generación de texto en modo autorregresivo convencional (un token cada vez) y en modo de difusión por bloques propio del modelo.
- Razonamiento matemático: el modelo obtiene 97/100 en las primeras 100 preguntas de GSM8K en BF16 con decodificación greedy y modo thinking desactivado.
- Soporte de etiquetas think para activar o desactivar el modo de razonamiento (`enable_thinking`).
- Conversación multi-turno (tag `conversational`).
- No dispone de capacidades de visión ni audio (modelo solo de texto).
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción: el modelo resuelve problemas de aritmética de varios pasos (97/100 en GSM8K) y puede integrarse en pipelines que necesiten verificación numérica o resolución de problemas cuantitativos con decodificación greedy y modo thinking desactivado.
- Despliegue en equipos Strix Halo con memoria limitada: el archivo `Q4_0_ROCMFP4_STRIX_O8` (18,8 GB) está diseñado específicamente para recetas de Strix Halo, lo que permite ejecutar un modelo de 35B en equipos con 128 GB de memoria unificada.
- Inferencia en GPU AMD con Vulkan o HIP/ROCm: los tipos ROCmFPX están pensados para acelerar la inferencia en GPU AMD mediante el fork de llama.cpp, útil en entornos donde no hay GPU NVIDIA disponibles.
- Generación de texto conversacional: el modelo está etiquetado como conversacional y puede gestionar diálogos multi-turno con una ventana de 128K tokens, adecuado para asistentes con contexto largo.
- Sustitución de cuantizaciones estándar en entornos con restricciones de memoria: el archivo Q8_0_ROCMFPX ocupa 35,8 GB frente a los 36,9 GB del Q8_0 estándar, con una calidad cercana (KL 0,0622 frente a 0,0539), lo que permite ahorrar espacio manteniendo precisión.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye mediciones de KL, perplejidad y GSM8K que pueden servir como referencia para comparar técnicas de cuantización en modelos MoE basados en Qwen3.6.
- Experimentación con modelos de difusión por bloques: el modelo base permite investigar generación no autorregresiva con los backends SGLang y llama.cpp publicados por DiffuSpace.

## Benchmarks y rendimiento

Mediciones de calidad de cuantización (llama.cpp `llama-perplexity --kl-divergence` frente a BF16, 40 fragmentos de 512 tokens de wikitext-2, en CPU):

| Archivo | Tamano | KL a BF16 | Mismo top token | PPL |
|---|---:|---:|---:|---:|
| `Q8_0_ROCMFPX` | 35,8 GB | 0,0622 | 89,3% | 9,49 |
| `Q4_0_ROCMFP4_STRIX_O8` | 18,8 GB | 0,1848 | 80,9% | 9,92 |
| Q8_0 estándar | 36,9 GB | 0,0539 | 89,7% | 9,42 |
| Q6_K estándar | 28,5 GB | 0,0727 | 88,0% | 9,67 |
| Q4_K_M estándar | 21,2 GB | 0,1191 | 84,3% | 9,54 |
| BF16 (referencia) | — | — | — | 9,45 |

Prueba de matemáticas (GSM8K, primeras 100 preguntas, thinking desactivado, greedy, máximo 1024 tokens):

| Archivo | Correctas (de 100) |
|---|---:|
| BF16 | 97 |
| Q4_K_M estándar | 97 |
| `Q8_0_ROCMFPX` | 99 |
| `Q4_0_ROCMFP4_STRIX_O8` | 97 |

Velocidad medida en CPU ARM (DGX Spark, 20 hilos, `llama-bench`, prompt de 512 tokens, 128 tokens generados):

| Archivo | Prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Q4_K_M estándar | 99,8 | 22,8 |
| `Q8_0_ROCMFPX` | 90,3 | 17,3 |
| `Q4_0_ROCMFP4_STRIX_O8` | 21,9 | 2,2 |

No hay mediciones de velocidad en GPU AMD. El autor señala que todos los archivos cuantizados de este modelo se alejan más de BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6 (por ejemplo, KL 0,054 frente a 0,008 en Groot-19B-A3B), aunque la perplejidad y la prueba de matemáticas apenas cambian.

## Requisitos de hardware

- VRAM estimada: `Q8_0_ROCMFPX` requiere unos 35,8 GB de memoria; `Q4_0_ROCMFP4_STRIX_O8` requiere unos 18,8 GB.
- GPU recomendadas: no hay datos de rendimiento en GPU AMD; el formato está orientado a GPU AMD con Vulkan y HIP/ROCm. El archivo de 4 bits está pensado para Strix Halo (128 GB de memoria unificada).
- GPU de consumo: el archivo de 4 bits (18,8 GB) puede caber en GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090), aunque no se han publicado mediciones en esas GPU.
- Opciones de despliegue: requiere el fork HV3002/ROCmFPX de llama.cpp (compilación del 29 de octubre de 2026 o posterior, commit `642acd395`); llama.cpp estándar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar los archivos. El modelo base dispone de backends SGLang y llama.cpp propios de DiffuSpace.
- Latencia y throughput: en CPU ARM, `Q8_0_ROCMFPX` alcanza 90,3 tok/s de prompt y 17,3 tok/s de generación; `Q4_0_ROCMFP4_STRIX_O8` alcanza 21,9 tok/s de prompt y 2,2 tok/s de generación. No hay datos en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clover-35B-A3B-Preview-ROCmFPX (esta ficha) | 35B totales, ~3B activos | 128K | Apache-2.0 | GGUF ROCmFPX en Hugging Face |
| Diffuspace/Clover-35B-A3B-Preview | 35B totales, ~3B activos | 128K | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible | No disponible en la información proporcionada |
| Groot-19B-A3B | 19B totales, ~3B activos | No disponible | No disponible | No disponible en la información proporcionada |

El repositorio incluye una comparación indirecta con las cuantizaciones estándar del mismo modelo (Q8_0, Q6_K y Q4_K_M), donde el Q8_0 estándar mantiene una KL ligeramente menor (0,0539 frente a 0,0622) y el Q4_K_M estándar es claramente más fiel a BF16 que el archivo ROCmFP4 (KL 0,1191 frente a 0,1848) a cambio de 2,4 a 2,7 GB más de tamaño.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD; las mediciones de velocidad son en CPU ARM y no reflejan el rendimiento en GPU AMD.
- Requieren una compilación específica del fork HV3002/ROCmFPX de llama.cpp; las herramientas estándar (llama.cpp, LM Studio, Ollama) pueden no cargarlos.
- Todos los archivos cuantizados de este modelo se alejan más de BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6, aunque el impacto en perplejidad y matemáticas es pequeño.
- El archivo ROCmFP4 de 4 bits es menos fiel a BF16 que un Q4_K_M estándar; el autor recomienda Q4_K_M cuando la calidad importa más que la velocidad.
- En CPU, los tipos ROCmFPX de 6 y 4 bits son muy lentos (0,8 y 2,2 tok/s de generación); en CPU conviene usar el archivo de 8 bits o una cuantización estándar.
- No es una versión oficial de Clover; el crédito del modelo corresponde a DiffuSpace.
- No se documentan sesgos conocidos, riesgo de alucinación ni idiomas soportados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los términos del modelo base y del fork de llama.cpp utilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Clover-35B-A3B-Preview-ROCmFPX
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Código del modelo base: https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Fork HV3002/ROCmFPX: https://github.com/HV3002/ROCmFPX
- Repositorio relacionado (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
