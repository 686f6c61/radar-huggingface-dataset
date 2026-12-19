# Harsha001/Clover-35B-A3B-Preview-ROCmFPX

## Resumen

Clover-35B-A3B-Preview-ROCmFPX es un conjunto de cuantizaciones en formato GGUF del modelo Clover-35B-A3B-Preview, un modelo de lenguaje de difusión por bloques (block diffusion) desarrollado por DiffuSpace. El modelo original parte de Qwen3.6-35B-A3B y cuenta con 34.661.381.759 parámetros totales, con una arquitectura de mezcla de expertos (MoE) de 256 expertos, 8 activos por token más un experto compartido, lo que deja unos 3.000 millones de parámetros activos por token. Es un modelo solo de texto con una ventana de contexto de 128K.

Esta variante concreta, publicada por el usuario Harsha001, no es una versión oficial de Clover: es una cuantización comunitaria en los formatos ROCmFPX y ROCmFP4, tipos de peso de bajo bit pensados para GPUs AMD (Vulkan y HIP/ROCm) mediante un fork de llama.cpp. El repositorio ofrece cuatro ficheros (8, 6 y 4 bits) con métricas de divergencia KL frente a BF16, perplejidad y una prueba de matemáticas sobre GSM8K, además de avisos explícitos de que los ficheros aún no se han probado en hardware AMD real.

Su relevancia ahora mismo es doble: por un lado, permite ejecutar un MoE de 35B en equipos con memoria limitada (por ejemplo, Strix Halo) gracias a las cuantizaciones de 4 y 6 bits; por otro, documenta con bastante rigor el coste de calidad de cada cuantización, algo poco habitual en repositorios comunitarios de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block diffusion transformer con mezcla de expertos (MoE), 256 expertos, 8 activos por token más 1 experto compartido; base Qwen3.6-35B-A3B |
| Parámetros totales | 34.661.381.759 (35B) |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K_ROCMFPX), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST; escalas por tensor con potencias de dos |
| Idiomas soportados | No disponible (la model card no los detalla; el modelo base es de texto y se evaluó con texto en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf), con tipos de peso ROCmFPX/ROCmFP4 específicos del fork HV3002/ROCmFPX de llama.cpp |

Tamaños de los ficheros disponibles:

| Fichero | Tamaño | KL a BF16 | Mismo token top | PPL |
|---|---:|---:|---:|---:|
| `Clover-35B-A3B-Preview-Q8_0_ROCMFPX.gguf` | 35,8 GB | 0,0622 | 89,3 % | 9,49 |
| `Clover-35B-A3B-Preview-Q6_K_ROCMFPX.gguf` | 28,7 GB | 0,0652 | 88,9 % | 9,36 |
| `Clover-35B-A3B-Preview-Q4_0_ROCMFP4_STRIX_O8.gguf` | 18,8 GB | 0,1848 | 80,9 % | 9,92 |
| `Clover-35B-A3B-Preview-Q4_0_ROCMFP4_FAST.gguf` | 18,5 GB | 0,1865 | 80,4 % | 9,69 |

## Arquitectura y entrenamiento

El modelo base es un modelo de difusión por bloques (block diffusion) con arquitectura MoE de 256 expertos, de los cuales se activan 8 por token más un experto compartido, lo que da unos 3B de parámetros activos sobre 35B totales. Parte de los pesos de Qwen3.6-35B-A3B, es solo de texto y soporta 128K de contexto. La model card del repositorio de cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo original de DiffuSpace y no están disponibles en la información proporcionada.

Como innovación técnica destacable, el modelo puede funcionar en modo difusión por bloques (generación de varios tokens a la vez) o como un modelo autorregresivo convencional de siguiente token. De hecho, las evaluaciones de este repositorio se hicieron en modo autorregresivo en `llama-server`, un token cada vez, sin difusión por bloques. Las cuantizaciones ROCmFPX añaden escalas por tensor: cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se guarda como `<nombre>.scale`, que el fork vuelve a aplicar tras la multiplicación de matrices. Los ficheros requieren el fork HV3002/ROCmFPX de llama.cpp en una versión del 29 de octubre de 2026 o posterior (commit `642acd395`), ya que el soporte de Clover se añadió el 28 de octubre.

## Capacidades

- Generación de texto en modo autorregresivo y, en el modelo original, generación por difusión de bloques.
- Razonamiento matemático: la model card reporta 97/100 en las primeras 100 preguntas de GSM8K con BF16 y modo thinking desactivado (`enable_thinking: false`), con decodificación greedy.
- Modo thinking opcional, controlable mediante el parámetro `enable_thinking`.
- Capacidades conversacionales (etiqueta `conversational` en el repositorio).
- Ejecución en `llama-server` como modelo de siguiente token estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes y visión: no disponible en la información proporcionada (el modelo es solo de texto).

## Casos de uso

- Inferencia local en equipos con GPU AMD y memoria limitada: los ficheros de 4 bits (18,5-18,8 GB) y 6 bits (28,7 GB) permiten cargar un MoE de 35B en máquinas como Strix Halo mediante el fork HV3002/ROCmFPX de llama.cpp, algo inviable con los pesos BF16.
- Razonamiento matemático en local: el modelo mantiene 97-99 respuestas correctas de 100 en GSM8K según el fichero, por lo que es apto para resolver problemas aritméticos de varios pasos en entornos sin conexión.
- Asistente conversacional de contexto largo: con 128K de ventana, puede gestionar conversaciones multi-turno o documentos extensos en un único prompt, siempre que la memoria disponible lo permita.
- Evaluación de calidad de cuantizaciones: el repositorio incluye métricas de KL, perplejidad y coincidencia de token top frente a BF16, lo que lo convierte en una referencia práctica para decidir entre 4, 6 u 8 bits en función del presupuesto de memoria y la tolerancia a la pérdida de calidad.
- Prototipado de modelos de difusión de lenguaje: al estar disponible en GGUF y en el fork de llama.cpp, permite experimentar con la familia Clover en flujos de trabajo basados en llama.cpp sin montar SGLang.
- Pruebas de despliegue en pipelines de generación de texto con endpoints compatibles: el repositorio está marcado como `endpoints_compatible`, por lo que puede servirse tras una API compatible con OpenAI mediante `llama-server`.
- Investigación sobre cuantización de bajo bit en MoE: los datos de deriva (KL 0,054 en Q8_0 frente a 0,008 en Groot-19B-A3B) sirven para estudiar la sensibilidad de los modelos de difusión a la cuantización.

## Benchmarks y rendimiento

Prueba de matemáticas (GSM8K, primeras 100 preguntas, thinking desactivado, greedy, máximo 1024 tokens por respuesta, CPU):

| Fichero | Correctas (de 100) |
|---|---:|
| BF16 | 97 |
| stock Q4_K_M | 97 |
| `Q8_0_ROCMFPX` | 99 |
| `Q4_0_ROCMFP4_STRIX_O8` | 97 |
| `Q4_0_ROCMFP4_FAST` | 98 |

Con 200 preguntas: BF16 obtuvo 192, stock Q4_K_M 190 y el fichero de 8 bits 195. El fichero de 6 bits acertó 38 de sus primeras 39 preguntas antes de detener la ejecución por lentitud en la CPU de la máquina de pruebas.

Métricas de fidelidad frente a BF16 (llama.cpp `llama-perplexity --kl-divergence`, 40 fragmentos de 512 tokens de wikitext-2 en inglés, CPU):

| Fichero | Tamaño | KL a BF16 | Mismo token top | PPL |
|---|---:|---:|---:|---:|
| ROCmFPX Q8_0 | 35,8 GB | 0,0622 | 89,3 % | 9,49 |
| ROCmFPX Q6_K | 28,7 GB | 0,0652 | 88,9 % | 9,36 |
| ROCmFP4 Q4_0 STRIX O8 | 18,8 GB | 0,1848 | 80,9 % | 9,92 |
| ROCmFP4 Q4_0 FAST | 18,5 GB | 0,1865 | 80,4 % | 9,69 |
| Stock Q8_0 | 36,9 GB | 0,0539 | 89,7 % | 9,42 |
| Stock Q6_K | 28,5 GB | 0,0727 | 88,0 % | 9,67 |
| Stock Q4_K_M | 21,2 GB | 0,1191 | 84,3 % | 9,54 |

Velocidad medida en CPU ARM (DGX Spark, 20 núcleos, `llama-bench`, prompt de 512 tokens, 128 tokens generados, 20 hilos):

| Fichero | Prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| stock Q4_K_M | 99,8 | 22,8 |
| `Q8_0_ROCMFPX` | 90,3 | 17,3 |
| `Q6_K_ROCMFPX` | 2,8 | 0,8 |
| `Q4_0_ROCMFP4_STRIX_O8` | 21,9 | 2,2 |
| `Q4_0_ROCMFP4_FAST` | 21,4 | 2,2 |

No hay cifras de velocidad en GPU AMD en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 18,5-18,8 GB para los ficheros de 4 bits, 28,7 GB para el de 6 bits y 35,8 GB para el de 8 bits, más el espacio de contexto KV.
- GPU recomendadas: no hay datos específicos de GPU AMD en la información proporcionada; el formato está pensado para GPUs AMD (Vulkan y HIP/ROCm) y para equipos tipo Strix Halo. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: los ficheros de 4 bits (18,5-18,8 GB) podrían caber en GPUs con 24 GB o más, aunque no hay pruebas publicadas en ese hardware.
- Opciones de despliegue: fork HV3002/ROCmFPX de llama.cpp (commit `642acd395` o posterior), `llama-server` y `llama-bench`. El llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos ficheros. El modelo original de DiffuSpace dispone de backends SGLang y llama.cpp propios.
- Latencia y throughput: solo hay cifras en CPU ARM (ver tabla de benchmarks); en generación van de 0,8 tok/s (Q6_K ROCmFPX) a 22,8 tok/s (stock Q4_K_M). En CPU se recomienda usar el fichero de 8 bits o un fichero stock, porque el código del fork para los tipos de 6 y 4 bits es lento en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-ROCmFPX (esta ficha) | 35B totales, ~3B activos (MoE) | 128K | GSM8K 97-99/100; PPL 9,36-9,92; KL 0,0622-0,1865 | Apache 2.0 | GGUF en Hugging Face, requiere fork ROCmFPX |
| Clover-35B-A3B-Preview (stock llama.cpp, Q8_0/Q6_K/Q4_K_M) | 35B totales, ~3B activos | 128K | GSM8K 97/100 (Q4_K_M); PPL 9,42-9,67; KL 0,0539-0,1191 | Apache 2.0 | GGUF en llama.cpp estándar |
| Diffuspace/Clover-35B-A3B-Preview (BF16, modelo base) | 35B totales, ~3B activos | 128K | GSM8K 97/100 (100 preguntas) y 192/200 (200 preguntas); PPL 9,45 | Apache 2.0 | Pesos originales con backends SGLang y llama.cpp |
| Groot-19B-A3B | No disponible | No disponible | KL 0,008 en stock Q8_0 (referencia de la model card) | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros no se han probado en hardware AMD: todas las mediciones se hicieron en CPU ARM (DGX Spark), por lo que el rendimiento real en GPU AMD es desconocido.
- Requieren una versión concreta del fork HV3002/ROCmFPX de llama.cpp (29 de octubre de 2026 o posterior, commit `642acd395`); llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos.
- No es una versión oficial de Clover; el crédito del modelo corresponde a DiffuSpace.
- Todos los ficheros cuantizados, stock o ROCmFPX, se alejan más de BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6 (por ejemplo, KL 0,054 en Q8_0 aquí frente a 0,008 en Groot-19B-A3B). La model card atribuye la deriva al propio modelo, no al ruido de la prueba, y señala que está repartida en tokens poco relevantes.
- En 4 bits, un Q4_K_M stock queda claramente más cerca del modelo completo que los ficheros ROCmFP4 de este repositorio, a cambio de 2,4-2,7 GB más; los ROCmFP4 están orientados a velocidad en GPU AMD.
- En CPU, los tipos de 6 y 4 bits del fork son muy lentos (0,8-2,2 tok/s de generación); se recomienda el fichero de 8 bits o un fichero stock.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; al ser un modelo de 35B con ~3B activos, conviene validar sus salidas en tareas críticas.
- Idiomas soportados: no disponible; las evaluaciones publicadas usan texto en inglés.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una cuantización comunitaria conviene revisar también la licencia del modelo base y del fork de llama.cpp utilizado.
- El repositorio ocupa 101,8 GB en total y no tiene likes ni documentación de idiomas; la información sobre el entrenamiento del modelo base no está incluida.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Harsha001/Clover-35B-A3B-Preview-ROCmFPX
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Código del modelo base (SGLang y llama.cpp): https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Fork ROCmFPX requerido: https://github.com/HV3002/ROCmFPX
- Fork ROCmFPX (enlace citado en la model card): https://github.com/charlie12345/ROCmFPX
- Otro modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
