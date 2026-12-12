# flyingturtleboop/ministral-3-8b-libero-t2

## Resumen

Ministral 3 8B LIBERO policy (T2) es un ajuste fino de Ministral-3-8B-Instruct-2512-BF16, el modelo de lenguaje de 8.900 millones de parametros desarrollado por Mistral AI. Lo publica el usuario flyingturtleboop como participacion en la competicion White Circle Halo (pista ft-mistral). El modelo no es un asistente conversacional generico: esta especializado en control de un brazo robotico simulado sobre el benchmark LIBERO mediante un bucle de texto, donde en cada turno lee dos fotogramas de camara y el estado del brazo, razona y emite una accion en formato JSON.

El ajuste se realizo con LoRA fusionado en los pesos sobre el modelo base, entrenado con los turnos de FlashRobo-27B sobre 16 tareas de LIBERO-90 que no comparten objetivo con las tareas de evaluacion. El resultado es un modelo de politica robotica que pasa de 0 a 26 episodios exitosos sobre 480 ejecuciones en LIBERO retenido (5,4 %) y a 13 sobre 288 en LIBERO-Pro (4,5 %), manteniendo ademas las capacidades generales del modelo base con perdidas minimas en GSM8K y MMLU-Pro.

Es relevante ahora porque demuestra que un modelo de lenguaje de 8B con vision puede actuar como politica de control de robots en entornos simulados mediante tool calling y razonamiento multi-paso, sin necesidad de arquitecturas especificas de robotica. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Mistral 3 con ajuste LoRA fusionado |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa un tope de 8.192 tokens por turno) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 17,9 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Pipeline | robotics |
| Dataset de entrenamiento | flyingturtleboop/ministral-3-8b-libero-t2-data |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer multimodal de Mistral AI que procesa texto e imagen. Sobre el se aplico un ajuste fino con LoRA que se fusiono posteriormente en los pesos, de modo que el repositorio contiene un unico conjunto de safetensors listo para cargar con transformers. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su origen.

El entrenamiento se realizo con la herramienta Halo y los datos consisten en los turnos de FlashRobo-27B sobre 16 tareas de LIBERO-90 disjuntas de las de evaluacion: episodios exitosos propios y tomas de control (takeovers) de episodios iniciados por un modelo estudiante anterior. Se realizo una segunda pasada sobre las respuestas correctas del propio modelo base para preservar sus capacidades generales. Cada turno de inferencia sigue el bucle de texto de FlashRobo: lectura de dos fotogramas de camara y del estado del brazo, razonamiento y emision de una accion JSON. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Control de un brazo robotico simulado en el entorno LIBERO mediante emision de acciones en JSON a partir de dos fotogramas de camara y el estado del brazo.
- Razonamiento multi-paso dentro del bucle de texto de FlashRobo: observa, razona y actua en cada turno.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo base.
- Soporte de tool calling y uso de herramientas: la evaluacion "Arithmetic with tools" pasa de 0,477 a 0,996, lo que indica uso efectivo de herramientas aritmeticas.
- Capacidades generales de lenguaje preservadas: GSM8K en 0,926 e IFEval prompt-level strict en 0,619.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think: la model card menciona que el modelo razona antes de emitir la accion, aunque no se detalla el formato exacto de las etiquetas.

## Casos de uso

- Investigacion en robotica simulada: usar el modelo como politica de control en LIBERO para reproducir o comparar resultados del benchmark, cargandolo con transformers y siguiendo el bucle de FlashRobo documentado en el repositorio de Halo.
- Evaluacion de modelos de lenguaje como politicas: servir de referencia para medir cuanto puede aportar un LLM de 8B con vision al control de un brazo robotico frente a arquitecturas especificas de robotica.
- Generacion de datos sinteticos de interaccion: los turnos JSON generados pueden registrarse para construir datasets de entrenamiento de politicas mas pequenas o para analisis de errores.
- Prototipado de agentes con tool calling: el modelo demuestra uso fiable de herramientas aritmeticas (0,996 en la evaluacion de 300 casos), lo que permite integrarlo en pipelines de agentes que combinen razonamiento y calculo.
- Benchmark de robustez multimodal: al leer dos fotogramas por turno, sirve para estudiar como afecta la informacion visual parcial a la toma de decisiones secuencial.
- Base para ajustes posteriores: al estar en safetensors con licencia Apache 2.0, puede reentrenarse con LoRA sobre otras tareas de LIBERO-90 o sobre nuevos entornos simulados.
- Educacion y divulgacion: ejemplo reproducible de como un modelo de 8B se convierte en politica robotica mediante ajuste fino con LoRA fusionado.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo |
|---|---|---|
| LIBERO retenido, semillas 0-5 (480 ejecuciones) | 0 | 26 (5,4 %) |
| LIBERO-Pro, semillas 0-5 (288 ejecuciones) | 0 | 13 (4,5 %) |
| LIBERO retenido, semillas 0-8 (720 ejecuciones) | no ejecutado en 6-8 | 44 (6,1 %) |
| LIBERO-Pro, semillas 0-8 (432 ejecuciones) | no ejecutado en 6-8 | 19 (4,4 %) |
| IFEval prompt-level strict | 0,597 | 0,619 |
| Aritmetica con herramientas (300) | 0,477 | 0,996 |
| GSM8K (1.319) | 0,927 | 0,926 |
| MMLU-Pro subset (500) | 0,644 | 0,620 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,9B parametros, en BF16 se necesitan aproximadamente 18 GB de VRAM solo para los pesos; en FP8 unos 9 GB; en cuantizaciones de 4 bits en torno a 5-6 GB (estimacion, no confirmada en la informacion disponible).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) suficiente para BF16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 con BF16 y en tarjetas de 8-12 GB con cuantizacion de 4-8 bits (no se confirman formatos GGUF en el repositorio).
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion aplica un tope de 8.192 tokens por turno y aproximadamente 1 de cada 5 ejecuciones termina con una respuesta cortada por ese limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B LIBERO (T2) | 8,9B | no disponible | Politica robotica LIBERO | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9B | no disponible | Asistente general multimodal | Apache 2.0 | Hugging Face |
| FlashRobo-27B | 27B (segun nombre) | no disponible | Politica robotica LIBERO | no disponible | no disponible |

La comparacion directa con otras politicas roboticas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: el modelo no se ha probado en un robot real.
- Tasa de exito baja: 5,4-6,1 % en LIBERO retenido y 4,4-4,5 % en LIBERO-Pro, insuficiente para uso autonomo sin supervision.
- Corte de turno: aproximadamente 1 de cada 5 ejecuciones termina con una respuesta truncada por el limite de 8.192 tokens por turno de la evaluacion.
- Entrenado sobre 16 tareas de LIBERO-90 disjuntas de las de evaluacion; el rendimiento en tareas u objetivos nuevos no esta caracterizado.
- Ligera degradacion en capacidades generales respecto al base: MMLU-Pro baja de 0,644 a 0,620.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede arrastrar sus sesgos.
- Riesgo de alucinacion: no evaluado especificamente en el contexto de control robotico.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta pensado para investigacion en robotica simulada; no se ofrecen garantias de seguridad fisica.
- Repositorio con 0 descargas y 0 likes: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flyingturtleboop/ministral-3-8b-libero-t2
- Writeup: https://huggingface.co/spaces/flyingturtleboop/ministral-3-8b-libero-t2-writeup
- Dataset: https://huggingface.co/datasets/flyingturtleboop/ministral-3-8b-libero-t2-data
- Codigo y receta de evaluacion (rama ft-mistral-submit): https://github.com/Ehdunhackme/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
