# flintglass/Inkling-2-Mini-PrismNumPy-GGUF

## Resumen
Inkling-2-Mini-PrismNumPy-GGUF es la version cuantizada en formato GGUF del ajuste fino flintglass/Inkling-2-Mini-PrismNumPy, un especialista en computacion cientifica con NumPy y SciPy derivado de thinkingmachines/Inkling-2-Mini. Lo publica el usuario flintglass y esta pensado para generar codigo numerico vectorizado que se ejecuta y verifica contra suites de pruebas visibles y ocultas. El modelo base tiene 26.070.385.152 parametros y, segun la model card, emplea una arquitectura MoE con 3.000 millones de parametros activos (denominacion 26B-A3B).

El problema que ataca es la fiabilidad del codigo cientifico generado por LLM: la model card reporta que el ajuste eleva el Pass@1 de 16,20% a 61,60% sobre un conjunto hard_test de 500 casos con verificacion ejecutada, y reduce la media de tokens de salida de 1581,8 a 860,0. Es relevante ahora porque el repo se publica el 29 de diciembre de 2026 y ofrece un checkpoint de 16,28 GB en Q4_K_M ejecutable en llama.cpp y Ollama bajo licencia Apache-2.0.

La distribucion es un unico archivo GGUF Q4_K_M (17,5 GB de repo). La model card no documenta longitud de contexto, idiomas soportados ni datos de arquitectura detallados mas alla del tamano y la condicion MoE.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (denominacion 26B-A3B en la model card); detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 3.000 millones (segun denominacion 26B-A3B) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: 16,28 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del base thinkingmachines/Inkling-2-Mini, descrito en la model card como MoE 26B-A3B. El ajuste se publica como adaptador PEFT LoRA (flintglass/Inkling-2-Mini-PrismNumPy) y esta versión GGUF es la conversion cuantizada a Q4_K_M. La seleccion de checkpoint se hizo estrictamente sobre el split de validacion (best_epoch=1), sin usar el conjunto de test para elegir.

El entrenamiento se realizo integramente sobre el dataset sintetico flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado en ejecucion con arneses de NumPy y SciPy. Las soluciones cubren rutinas vectorizadas de computo numerico sin I/O de disco, sin bindings de GPU y sin librerias de ploteo externas. La model card no indica numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de codigo Python con NumPy y SciPy para computo numerico vectorizado (broadcasting, dtypes, casos borde).
- Verificacion de ejecucion: el ajuste penaliza salidas que no superan las pruebas visibles y ocultas del corpus.
- Razonamiento numerico y algebraico de tipo cientifico, orientado a precisión numerica.
- Reduccion de verbosidad: media de 860,0 tokens de salida frente a 1581,8 del base en hard_test.
- Conversacional (tag conversational en el Hub).
- Compatible con endpoints y con despliegue via llama.cpp y Ollama.
- Tool calling, modo thinking, vision, audio y capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de funciones vectorizadas en produccion: el modelo produce rutinas NumPy/SciPy que el pipeline puede ejecutar y validar antes de fusionar, reduciendo el coste de revision manual en tareas de computo numerico.
- Migracion de codigo con bucles a operaciones vectorizadas: se le pide reescribir funciones Python lentas usando broadcasting y se comprueba la equivalencia numerica con tests de tolerancia.
- Procesado de senales y series temporales: implementacion de filtros, interpolacion, FFT y estadisticos con SciPy para scripts de analisis sin dependencias de GPU.
- Algebra lineal y estadistica aplicada: resolucion de sistemas, descomposiciones SVD/QR, regresiones y calculo de metricas con verificacion de forma y dtype.
- Asistente de codigo integrado en IDE o notebooks: autocompletado y correccion de errores de broadcasting o de tipos en entornos de ciencia de datos, con respuestas mas cortas que el modelo base.
- Evaluacion de modelos para entornos restringidos: al ser Q4_K_M de 16,28 GB y Apache-2.0, sirve como linea base en pipelines que comparan calidad de codigo numerico sin salida a red.
- Generacion de tests numericos: a partir de una implementacion, proponer casos visibles y casos limite para un arnes de verificación en CI.

## Benchmarks y rendimiento
Datos reportados por el autor sobre hard_test (n=500, comparativa identica base vs entrenado). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Modelo | All-NumPy+SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| Inkling-2-Mini-PrismNumPy (26B-A3B MoE) | 61,60% | 90,6% | 76,6% | 61,6% | 860,0 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |
| Base identico (thinkingmachines/Inkling-2-Mini) | 16,20% | 29,8% | 17,4% | 16,2% | 1581,8 |

Ganancia del ajuste frente al base: +45,40 puntos en Pass@1 y -45,6% en tokens de salida.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_K_M ocupa 16,28 GB, por lo que se necesitan aproximadamente 17-20 GB de VRAM o memoria unificada contando la cache KV.
- GPU recomendadas: A100 40 GB, H100, RTX A6000 48 GB o GPU con 24 GB o mas; con -c 8192 la cache KV se anade a los 16,28 GB del peso.
- Consumer GPU: encaja en RTX 4090 / 3090 (24 GB) con contexto moderado; en GPUs de 16 GB es necesario reducir contexto o usar offload parcial.
- CPU y Apple Silicon: viable con memoria unificada de 24 GB o mas via llama.cpp; el ser 26B-A3B con 3B activos reduce el coste por token frente a un denso de 26B.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/...), y compatibilidad con endpoints; no se documenta soporte especifico para vLLM o TGI en esta informacion.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan llama-server -hf ... --port 8080 -c 8192.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismNumPy (GGUF) | 26B totales / 3B activos | No disponible | 61,60% | Apache-2.0 | GGUF en Hub |
| Thinkingmachines/Inkling-2-Mini (base) | 26B totales | No disponible | 16,20% | No disponible | Hub |
| Qwen3.6-35B-A3B | 35B totales / activos no disponibles | No disponible | 41,00% | No disponible | Referenciado como qwen/qwen3.5-35b-a3b |
| Qwen3.8-27B | 27B | No disponible | 51,60% | No disponible | Referenciado como qwen/qwen3.5-27b |
| DeepSeek-V3.2 | No disponible | No disponible | 66,40% | No disponible | Referenciado |
| Gemma-4-31B-IT | No disponible | No disponible | 77,00% | No disponible | Referenciado como google/gemma-4-31b-it |

## Limitaciones y advertencias
- Dominio muy acotado: el ajuste esta entrenado solo con codigo NumPy/SciPy y no garantiza rendimiento en otras tareas de programacion o de lenguaje general.
- Corpus sintetico: el dataset se genero con google/gemma-4-26b-a4b-it; el autor lo declara de forma explicita y puede introducir sesgos del generador.
- Alcance limitado de las pruebas: los benchmarks excluyen I/O de disco, bindings de GPU y librerias de ploteo externas; no miden esas capacidades.
- Riesgo de alucinacion en APIs poco comunes de NumPy/SciPy: la higiene reportada es 90,6%, inferior a Gemma-4-31B-IT (99,2%) y DeepSeek-V3.2 (99,6%).
- El Pass@1 oculto (61,6%) es inferior al visible (76,6%), lo que indica sobreajuste a los casos visibles y menor generalizacion a casos adversarios.
- Licencia Apache-2.0 para pesos y adaptador; no se documentan restricciones adicionales, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, no disponible en esta informacion.
- Sin datos publicados de longitud de contexto, idiomas ni sesgos; en produccion conviene fijar -c a un valor conservador y validar con el propio arnes.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y reportes practicos muy limitados.

## Enlaces
- GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismNumPy-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/Inkling-2-Mini-PrismNumPy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
