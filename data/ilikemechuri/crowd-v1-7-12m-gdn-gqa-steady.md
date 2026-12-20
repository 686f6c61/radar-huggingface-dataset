# Ilikemechuri/Crowd-v1.7-12M-GDN-GQA-Steady

## Resumen

Crowd-v1.7-12M-GDN-GQA-Steady es un checkpoint experimental de preentrenamiento de tipo random-init con 11.935.960 parametros, publicado por el usuario Ilikemechuri como adaptacion de la arquitectura CrowdGPT/Crowd-v1.7. Se trata de un modelo de generacion de texto de escala muy reducida (12M) orientado a experimentacion arquitectonica, no a uso productivo. Combina bloques Gated DeltaNet (una familia de modelos de estado recurrente con atencion lineal) con bloques de atencion GQA clasica en un diseno hibrido con nucleo compartido y aplicado en bucle (looped transformer).

El checkpoint se entrena sobre 10 millones de tokens de un subconjunto de FineWeb-Edu (sample-10BT) con un tokenizador de 8.192 tokens y una longitud de secuencia de 256. La variante "Steady" se refiere a un esquema de learning rate constante tras el calentamiento, que en la model card obtiene mejor perdida y perplejidad que la variante coseno. Es relevante como referencia reproducible para estudiar arquitecturas hibridas DeltaNet/GQA y el efecto del schedule de LR a escala pequena, pero no es un modelo competitivo en tareas reales.

El modelo se distribuye bajo licencia Apache 2.0 con codigo personalizado (`trust_remote_code`) y pesos en safetensors. No se declaran idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloques Gated DeltaNet (atencion lineal) y GQA, nucleo compartido aplicado dos veces (looped), FFN SwiGLU, tabla Engram de 2/3-gramas |
| Parametros totales | 11.935.960 (11.935.956 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencia de 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone esta formado por dos bloques de entrada GQA, cuatro bloques de nucleo compartido (tres Gated DeltaNet y uno GQA) aplicados dos veces, y dos bloques de salida GQA. Los FFN usan activacion SwiGLU y se anade una tabla Engram de 2/3-gramas. Gated DeltaNet es una variante de atencion lineal con estado recurrente que permite procesar secuencias con coste lineal; el uso de un nucleo compartido aplicado en bucle reduce el numero de parametros unicos frente a un apilamiento estandar. La implementacion de DeltaNet usa la ruta chunkwise de PyTorch, y se puede forzar con la variable de entorno `CROWD_V1_7_DISABLE_FLA=1`.

El entrenamiento se realizo sobre 10.000.000 de tokens de entrada del flujo FineWeb-Edu sample-10BT, con Muon+AdamW, longitud de secuencia 256 y batch nominal de 32. Tras 50 pasos de calentamiento, el LR se mantuvo en 1.5e-3 para Muon y 6e-4 para AdamW (esquema "Steady"); la tabla Engram tuvo weight decay cero. La evaluacion held-out uso 261.120 posiciones predichas del shard 0013 de FineWeb-Edu sample-10BT. En la model card se reportan las siguientes metricas para el schedule Steady frente a Cosine:

| Schedule | Perdida de train (ultimos 50 pasos) | NLL held-out | Perplejidad held-out |
|---|---:|---:|---:|
| Cosine | 6.2045 | 5.0244 | 152.07 |
| Steady | 5.9470 | 4.8338 | 125.69 |

## Capacidades

- Generacion de texto autoregresiva basica a escala de 12M de parametros.
- Razonamiento complejo, codigo y matematicas: no disponible (el presupuesto de entrenamiento de 10M de tokens es insuficiente para estas capacidades).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales: ninguna documentada; no hay modo thinking, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas hibridas DeltaNet/GQA: el checkpoint sirve como punto de partida reproducible para comparar Gated DeltaNet frente a atencion GQA clasica en un modelo de 12M, gracias a que el codigo y los hiperparametros estan documentados.
- Estudio del efecto del schedule de learning rate: la comparacion Cosine frente a Steady con metricas held-out explicitas permite analizar el impacto del LR constante tras warmup en modelos pequenos.
- Pruebas de integracion de codigo personalizado en transformers: permite validar el flujo `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y la ruta PyTorch chunkwise de DeltaNet en entornos de desarrollo.
- Experimentos de tokenizacion a 8.192 tokens: util para evaluar el comportamiento de un vocabulario reducido en tareas de modelado de lenguaje a pequena escala.
- Docencia y formacion en arquitecturas de atencion lineal: el tamano de 12M permite ejecutar el modelo en CPU y analizar sus componentes sin requisitos de hardware.
- Validacion de pipelines de evaluacion de perplejidad: el checkpoint y su conjunto held-out documentado (261.120 posiciones del shard 0013) sirven para comprobar la reproducibilidad de metricas NLL y perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son las de la model card:

| Metrica | Cosine | Steady |
|---|---:|---:|
| Perdida de train (ultimos 50 pasos) | 6.2045 | 5.9470 |
| NLL held-out | 5.0244 | 4.8338 |
| Perplejidad held-out | 152.07 | 125.69 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,9M de parametros ocupan unos 48 MB en fp32); el modelo cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente, y la ejecucion en CPU es viable.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la disponibilidad de formatos GGUF no esta indicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables publicadas para este checkpoint. Como referencia estructural, se indica la relacion con su modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Crowd-v1.7-12M-GDN-GQA-Steady | 11.935.960 | no disponible (entrenado a 256) | Apache 2.0 | Hugging Face |
| CrowdGPT/Crowd-v1.7 (base) | no disponible | no disponible | no disponible | Hugging Face |

No se identifican alternativas comparables de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con inicializacion aleatoria y presupuesto de preentrenamiento muy reducido (10M de tokens): no es apto para uso en produccion ni para tareas reales de generacion.
- Riesgo elevado de alucinacion y de texto incoherente; la perplejidad held-out de 125.69 refleja un modelado de lenguaje muy limitado.
- Longitud de contexto efectiva muy corta: el entrenamiento se realizo con secuencias de 256 tokens y no se declara ventana de contexto soportada.
- Idioma no especificado; no hay garantia de cobertura multilingue ni de calidad en castellano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de cargarlo.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen inviable ese escenario en la practica.
- No se documentan sesgos conocidos, pero al entrenarse sobre FineWeb-Edu hereda los sesgos del corpus sin filtrado adicional documentado.
- No se dispone de cuantizaciones publicadas ni de soporte documentado en motores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Ilikemechuri/Crowd-v1.7-12M-GDN-GQA-Steady
- Modelo base: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
