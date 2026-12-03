# kabilangr/edgeai-gemma3-1b-GGUF

## Resumen

EdgeAI-OS Gemma-3 1B es un ajuste fino mediante LoRA del modelo google/gemma-3-1b-it, publicado por el usuario kabilangr como parte de un proyecto de fin de master (M.Tech) en el SRM Institute. El modelo esta especializado en un asistente de voz que se ejecuta en local sobre una Raspberry Pi 5, y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M para su uso con llama.cpp. El repositorio ocupa 0,8 GB y el modelo base cuenta con 999.885.952 parametros (aproximadamente 1.000 millones).

El problema que aborda es la brecha entre un modelo generalista pequeno y las tareas concretas de un asistente de voz embebido: generar codigo valido para el SDK del proyecto (llamadas `sdk.speak`/`sdk.notify`), producir intents estructurados en JSON y responder por voz de forma concisa. Segun la model card, el ajuste eleva la tasa de exito en la generacion de codigo valido del 0 % al 100 % (n=30) y la coincidencia exacta de intents JSON del 29 % al 89 % en una evaluacion ciega (n=100).

Es relevante por su caracter demostrativo: muestra como un LoRA ligero sobre un modelo de 1B, cuantizado a 4 bits, puede convertir un modelo general en un componente funcional para domotica y asistentes de voz en hardware de bajo consumo. No obstante, sus evaluaciones son pequenas y mayoritariamente sinteticas, y el propio autor advierte que no debe usarse como fuente de hechos ni para ejecutar acciones de riesgo sin validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajustado con LoRA |
| Parametros totales | 999.885.952 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de aproximadamente 1.000 millones de parametros en su variante instruction-tuned. Sobre esa base se aplico un ajuste fino LoRA en 16 capas, con rank por defecto, learning rate 1e-5, 600 iteraciones y batch de 4, usando la libreria mlx-lm. El conjunto de entrenamiento consta de 842 muestras que combinan preguntas y respuestas de voz, codigo para el SDK del proyecto filtrado por validadores y datos de intents estructurados. Segun la model card, los datos fueron redactados por Claude y filtrados por los validadores del proyecto.

Tras el entrenamiento, el adaptador se fusiono con los pesos base, se convirtio con `convert_hf_to_gguf.py` de llama.cpp y se cuantizo con `llama-quantize` a Q4_K_M. El modelo esta pensado para usarse con los prompts exactos definidos en `training/formats.py` del repositorio EdgeAI-OS, en los que el texto de sistema se fusiona con el turno del usuario. No se documentan innovaciones arquitectonicas propias mas alla del ajuste LoRA; la innovacion esta en el pipeline de validacion (AST para codigo, comprobacion de esquema para JSON) que filtra los datos de entrenamiento.

## Capacidades

- Generacion de codigo para el SDK del proyecto: produce llamadas validas a `sdk.speak` y `sdk.notify` que pasan un validador AST y se ejecutan (100 % en el conjunto de prueba de n=30).
- Clasificacion de intenciones en JSON estructurado: mapea lenguaje natural a intents del asistente con un 89 % de coincidencia exacta en evaluacion ciega (n=100).
- Respuestas de voz concisas: genera respuestas de 80 palabras o menos y sin markdown (100 % en el conjunto evaluado).
- Conversacion multi-turno basica: hereda la capacidad conversacional de Gemma 3 1B IT.
- No se documenta soporte de tool calling generico, function calling, agentes multi-paso, vision ni audio. El modelo es solo texto; la parte de voz corresponde al pipeline externo del proyecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de voz domestico en Raspberry Pi 5: el modelo recibe la transcripcion del usuario y devuelve un intent JSON que el sistema ejecuta (subir volumen, notificar, etc.). Es adecuado por su tamano de 1B y su cuantizacion Q4_K_M, que permiten ejecucion en CPU de un SoC ARM.
- Control por voz de dispositivos del hogar: la alta precision en la generacion de intents permite mapear frases como "baja la luz del salon" a acciones estructuradas, siempre con validacion del JSON antes de actuar.
- Generacion de codigo para automatizaciones del SDK: el modelo escribe fragmentos de codigo que llaman a las APIs del asistente, util para prototipar rutinas o scripts de domotica sin escribir el codigo a mano.
- Respuestas habladas breves: al limitar la salida a 80 palabras sin markdown, encaja en pipelines de text-to-speech de baja latencia donde respuestas largas romperian la experiencia.
- Prototipado de asistentes embebidos: sirve como referencia para equipos que quieran reproducir el pipeline (LoRA + GGUF Q4_K_M + llama.cpp) con su propio modelo base y sus propios datos.
- Educacion e investigacion: el repositorio documenta el pipeline completo de entrenamiento, conversion y evaluacion, lo que lo hace util como caso de estudio de ajuste fino eficiente en recursos.
- Filtrado y enrutado de comandos: puede clasificar la intencion del usuario antes de derivar consultas factuales a un modelo mayor, reduciendo coste y latencia en el camino comun.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre GGUF Q4_K_M, conjuntos held-out y temperatura 0,2:

| Tarea | Gemma-3 1B original | Este modelo |
|---|---|---|
| Codigo Runner: pasa validador AST y ejecuta `sdk.speak/notify` (n=30) | 0 % | 100 % |
| Intent JSON, coincidencia exacta, evaluacion ciega (n=100) | 29 % | 89 % |
| Intent JSON, coincidencia exacta, evaluacion del autor (n=60) | 17 % | 83 % |
| Respuestas de voz: 80 palabras o menos, sin markdown | 100 % | 100 % |
| Respuestas de voz: factualmente correctas (n=46) | 80 % | 80 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa aproximadamente 0,8 GB, por lo que la inferencia cabe en menos de 1,5 GB de memoria contando el contexto.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). Tambien funciona en CPU.
- Hardware de referencia del autor: Raspberry Pi 5, ejecutando llama.cpp en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en su configuracion habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| EdgeAI-OS Gemma-3 1B (este) | ~1B | no disponible | GGUF Q4_K_M | Gemma Terms of Use | Asistente de voz + intents JSON |
| google/gemma-3-1b-it | ~1B | no disponible | safetensors, GGUF | Gemma Terms of Use | Modelo generalista instruction-tuned |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible | safetensors, GGUF | Apache 2.0 (segun modelo) | Modelo generalista multilingue |
| Llama 3.2 1B Instruct | ~1,2B | no disponible | safetensors, GGUF | Llama 3.2 Community License | Modelo generalista |

La comparacion con alternativas generalistas es desigual: este modelo no busca rendimiento general, sino precision en tareas muy concretas del proyecto EdgeAI-OS. Frente al Gemma-3 1B original mejora de forma marcada en codigo del SDK e intents JSON, pero no en correccion factual (80 % en ambos). Los datos de contexto de los modelos comparados no estaban disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los hechos no mejoran: el modelo sigue fallando en datos basicos y aritmetica; el autor recomienda enrutar preguntas factuales a un modelo mayor.
- Precision de intents del 89 %, no apta para actuar sin validacion: puede invertir la direccion del volumen ("que ruido" interpretado como subir) o mapear un descarte a `set_volume`. Hay que validar el JSON y confirmar acciones de riesgo.
- Evaluaciones pequenas (30-100 elementos) y mayoritariamente sinteticas; no se evaluo con habla de usuarios reales.
- Dependencia de prompts exactos: el modelo espera el formato de `training/formats.py`, con el texto de sistema fusionado en el turno del usuario; otros formatos pueden degradar el rendimiento.
- Sesgos: no documentados en la informacion disponible, pero hereda los del modelo base y de los datos generados por Claude.
- Licencia Gemma Terms of Use: es un modelo derivado y las mismas condiciones aplican a su uso y redistribucion; hay que revisar las restricciones de uso comercial de dichos terminos.
- Una sola cuantizacion publicada (Q4_K_M); no hay versiones en otros tamanos ni en precision completa.
- Idiomas soportados no documentados; el ajuste se hizo sobre datos en ingles segun los ejemplos de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kabilangr/edgeai-gemma3-1b-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio EdgeAI-OS (pipeline y evaluacion): https://github.com/kabilangr
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
