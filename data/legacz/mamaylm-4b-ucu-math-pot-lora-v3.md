# Legacz/mamaylm-4b-ucu-math-pot-lora-v3

## Resumen

MamayLM-4b-ucu-math-pot-lora-v3 es un adaptador LoRA de tipo PEFT publicado por el usuario Legacz sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4.000 millones de parametros ajustada para instrucciones. El adaptador especializa el modelo en la resolucion de problemas matematicos de quinto curso mediante la tecnica de program-of-thought (PoT), es decir, generando codigo Python intermedio que se ejecuta para obtener el resultado final en lugar de calcular directamente en lenguaje natural.

El entrenamiento se realizo sobre 1.565 trazas verificadas: 1.220 trazas PoT generadas por Qwen/Qwen3-4B y 345 problemas sinteticos de matematicas de quinto curso generados con Python, sin fuga de datos entre entrenamiento y validacion. Segun la model card, el adaptador alcanza un 99,67% de acierto en un split estratificado fijo de 306 problemas, frente al 81,37% de la mejor linea base de prompting sobre el modelo sin adaptar.

El modelo es relevante como ejemplo de destilacion de capacidades de razonamiento (desde Qwen3-4B) hacia un modelo mas pequeno mediante LoRA y datos sinteticos verificados, aplicado a un idioma de recursos limitados como el ucraniano. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | aproximadamente 4.000 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ucraniano (etiqueta de la model card); el modelo base es multilingue segun Gemma 3, sin confirmacion detallada |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado para instrucciones en ucraniano por INSAIT-Institute. El LoRA modifica un subconjunto de pesos del modelo base; el repositorio solo contiene los pesos del adaptador (0,2 GB), por lo que es necesario descargar el modelo base por separado para la inferencia.

El entrenamiento combina 1.220 trazas de program-of-thought verificadas generadas por Qwen/Qwen3-4B con 345 problemas sinteticos de matematicas de quinto curso generados mediante Python, sumando 1.565 ejemplos con verificacion automatica y sin solapamiento con el conjunto de validacion. La tecnica PoT implica que el modelo produce un programa Python que se ejecuta para calcular la respuesta, lo que reduce errores aritmeticos frente al razonamiento puramente textual. No se detalla en la informacion disponible el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Resolucion de problemas matematicos de nivel de quinto curso en ucraniano mediante generacion de codigo Python ejecutable (program-of-thought).
- Generacion de trazas de razonamiento paso a paso con codigo intermedio verificable.
- Comprension y generacion de texto en ucraniano, heredada del modelo base ajustado para instrucciones.
- Capacidad multilingue residual del modelo base Gemma 3, no validada especificamente en este adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al patron PoT de un solo programa por problema; no se documentan flujos agenticos.
- Modo thinking explicito: no disponible.
- Vision y audio: no disponible (el adaptador no anade capacidades multimodales).

## Casos de uso

- Evaluacion academica automatizada de matematicas de primaria en ucraniano: el adaptador genera codigo Python que se ejecuta para obtener la respuesta, lo que permite corregir ejercicios con verificacion objetiva del resultado.
- Tutoria educativa con explicaciones verificables: el modelo produce una traza PoT que muestra los pasos intermedios y el programa usado, util para que un alumno o docente revise el razonamiento.
- Generacion de datasets de matematicas en ucraniano: sirve como generador de problemas resueltos con verificacion automatica para ampliar corpus de entrenamiento en un idioma de recursos limitados.
- Investigacion en destilacion de razonamiento: permite estudiar como transferir capacidades PoT de un modelo mayor (Qwen3-4B) a uno menor mediante LoRA y datos sinteticos.
- Prototipado de asistentes de resolucion de problemas en entornos de bajo presupuesto: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en hardware modesto con cuantizacion del modelo base.
- Benchmark de referencia para PoT en ucraniano: el split fijo de 306 problemas y las cifras reportadas permiten comparar futuras variantes de adaptadores sobre el mismo modelo base.
- Integracion en pipelines de evaluacion con ejecucion de codigo: el patron PoT encaja en sistemas que ejecutan el codigo generado en un sandbox y validan la salida numericamente.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un split estratificado fijo de 306 problemas:

| Configuracion | Precision |
|---|---|
| MamayLM-4B con PoT y self-consistency @5 (linea base de prompting) | 81,37% |
| LoRA v1 (1.204 trazas reales) | 99,02% (LB publico: 0,98595) |
| LoRA v3 (1.220 trazas reales + 345 sinteticas) | 99,67% (plantillas no vistas: 100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; el modelo base de 4B requiere aproximadamente 8 GB en FP16, unos 5-6 GB en cuantizacion de 8 bits y unos 3-4 GB en 4 bits (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 para despliegues de mayor throughput o lotes grandes.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base en GPUs de 6-8 GB o superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa en configuraciones recientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4b-ucu-math-pot-lora-v3 (este) | 4B (base) + LoRA | no disponible | PoT matematico en ucraniano | no disponible | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Instrucciones en ucraniano | no disponible | Hugging Face (INSAIT-Institute) |
| Qwen3-4B | 4B | no disponible | Razonamiento general y matematicas | no disponible | Hugging Face (Qwen) |

La comparacion con alternativas equivalentes de PoT en ucraniano no esta disponible en la informacion proporcionada. El modelo base y Qwen3-4B son los referentes mas directos por tamano y por ser la fuente de las trazas de entrenamiento.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio no esta documentado y probablemente degrade las capacidades generales del modelo base.
- El 99,67% reportado corresponde a un split fijo de 306 problemas generado por el propio autor; no hay validacion independiente ni resultados en benchmarks publicos estandar.
- Los datos de entrenamiento combinan trazas de Qwen3-4B y problemas sinteticos, lo que puede introducir sesgos de estilo y distribucion respecto a problemas reales.
- Riesgo de alucinacion en la generacion del codigo Python: si el programa generado es incorrecto pero ejecuta sin error, la respuesta final puede ser erronea sin senal clara.
- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Gemma 3 y de MamayLM antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o validacion por parte de la comunidad.
- El modelo base es de 4B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores.
- No se documentan limitaciones de contexto ni de idioma mas alla de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Legacz/mamaylm-4b-ucu-math-pot-lora-v3
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Fuente de las trazas PoT: https://huggingface.co/Qwen/Qwen3-4B
