# FreedomIntelligence/HuatuoGPT-Vision-2-Grader

## Resumen

HuatuoGPT-Vision-2-Grader es un modelo multimodal especializado en la evaluacion automatica de respuestas medicas mediante rubricas. Lo desarrolla FreedomIntelligence, el grupo de investigacion de la Universidad China de Hong Kong (CUHK), y se construye como un fine-tuning de Qwen3-VL-8B-Instruct. Su funcion no es generar respuestas medicas, sino puntuar respuestas existentes: recibe la imagen medica, la conversacion y una lista de criterios con puntuacion, y devuelve una lista JSON de booleanos que indica que criterios se cumplen.

El modelo resuelve un problema concreto dentro del pipeline de entrenamiento por refuerzo (RL) de HuatuoGPT-Vision-2: la necesidad de una funcion de recompensa fiable y barata para preguntas abiertas de caracter medico. Para ello se entrena sobre juicios de rubrica generados por GPT-4.1, alcanzando un 91,5 % de acuerdo con dichos juicios en datos de test reservados. Ademas de su uso en RL, puede emplearse como evaluador autonomo de conversaciones medicas, tanto multimodales como de solo texto.

Tecnicamente es un transformer multimodal de 8.767 millones de parametros (aproximadamente 8,8 B), con vision encoder integrado y ventana de contexto no especificada en la informacion disponible. Su relevancia actual radica en que ofrece una alternativa open source y reproducible a los evaluadores propietarios tipo LLM-as-a-judge en el dominio clinico, donde la evaluacion objetiva de respuestas abiertas es especialmente dificil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language model |
| Parametros totales | 8.767.123.696 (aproximadamente 8,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/vLLM/SGLang) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tamano del repositorio | 17,5 GB |
| Resolucion de imagen de entrenamiento | hasta 921.600 pixeles |
| Salida | lista JSON de booleanos, una por rubrica |
| Descargas en Hugging Face | 161 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal con encoder de vision que procesa imagenes redimensionadas por el procesador a un maximo de 921.600 pixeles, la misma resolucion usada durante el entrenamiento. Sobre esta base se realiza un fine-tuning supervisado orientado a una tarea unica: dado un caso clinico (imagenes y conversacion) junto con una lista numerada de rubricas con puntuaciones firmadas, producir una lista JSON de booleanos en el mismo orden que las rubricas.

El entrenamiento se apoya en juicios de rubrica generados por GPT-4.1, que actuan como etiquetas de referencia. La innovacion principal es el diseno del formato de evaluacion: el modelo evalua todas las rubricas en una sola generacion, distingue criterios positivos (comportamiento deseado) de negativos (comportamiento indeseado con puntos negativos) y garantiza una salida JSON valida de la longitud correcta. En el protocolo de RL de HuatuoGPT-Vision-2 se elimina la parte de razonamiento (etiquetas think) y se evaluan los primeros 10.000 caracteres de la respuesta final. La recompensa se calcula como la suma de puntos cumplidos dividida entre el total de puntos positivos, recortada al intervalo [0, 1]. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Evaluacion multimodal de rubricas medicas: procesa imagen clinica, conversacion y criterios en una sola pasada y devuelve un booleano por criterio.
- Evaluacion de solo texto: admite conversaciones sin imagenes enviando el prompt formateado como texto plano.
- Manejo de criterios negativos: detecta comportamientos indeseados (por ejemplo, reportar un pneumotorax inexistente) y los marca como `true` para que se descuenten puntos.
- Salida estructurada garantizada: genera siempre una lista JSON valida con el numero exacto de elementos que corresponde a las rubricas.
- Procesamiento por lotes: incluye `score.py` con soporte de `--batch-size` para puntuar lotes de registros.
- Integracion con servidores OpenAI-compatibles: funciona con SGLang y vLLM mediante el endpoint `/v1/chat/completions`.
- Funcion de recompensa para RL: el repositorio incluye `grading.py` con el protocolo exacto usado en el entrenamiento por refuerzo de HuatuoGPT-Vision-2.
- No se documentan capacidades de tool calling, agentes o audio en la informacion disponible.

## Casos de uso

- Entrenamiento por refuerzo de modelos medicos: el grader actua como funcion de recompensa en pipelines de RL para preguntas abiertas, sustituyendo a evaluadores propietarios y permitiendo iteraciones mas rapidas y economicas.
- Evaluacion de asistentes clinicos multimodales: dado un caso con radiografia, TAC o imagen dermatologica y la respuesta del asistente, el modelo verifica criterio a criterio si la respuesta es correcta, completa y sin errores graves.
- Control de calidad en produccion: integrado como servidor vLLM o SGLang, permite puntuar de forma automatizada lotes de respuestas generadas por un sistema en produccion antes de publicarlas o escalarlas a revision humana.
- Benchmarking interno de modelos medicos: permite comparar varios LLM sobre el mismo conjunto de casos y rubricas con una metrica objetiva y reproducible, en lugar de depender de juicios subjetivos.
- Evaluacion de conversaciones de solo texto: en triaje, anamnesis o educacion sanitaria, el grader puntua respuestas sin necesidad de imagen, lo que amplia su uso a escenarios puramente textuales.
- Investigacion en evaluacion medica: al ser open source y estar entrenado sobre juicios de GPT-4.1, sirve como referencia reproducible en estudios sobre LLM-as-a-judge en el dominio clinico.
- Filtrado de datos de entrenamiento: puede usarse para descartar respuestas de baja calidad en la construccion de datasets medicos sinteticos o aumentados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acuerdo con juicios de rubrica de GPT-4.1 (test reservado) | 91,5 % |
| Validez de la salida JSON | siempre valida y de longitud correcta (segun model card) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, con margen adicional para contexto e imagenes.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, aunque la informacion disponible no confirma soporte oficial de GGUF.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en produccion; RTX 4090 (24 GB) es suficiente para BF16 en inferencia individual.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en GPUs de 16-24 GB; no se documenta soporte en GPUs de menos de 12 GB.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM (`vllm serve`), SGLang (`sglang.launch_server`) y cualquier servidor OpenAI-compatible. El repositorio incluye `score.py` para puntuacion por lotes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HuatuoGPT-Vision-2-Grader | 8,8 B | no disponible | Evaluador de rubricas medicas multimodal | no disponible | Hugging Face (161 descargas) |
| Qwen3-VL-8B-Instruct (base) | aproximadamente 8 B | no disponible | VLM generalista | no disponible | Hugging Face |
| GPT-4.1 (referencia de etiquetado) | no disponible | no disponible | Evaluador generalista propietario | propietaria | API de OpenAI |

No se dispone de datos de benchmarks comparativos con otros evaluadores medicos open source en la informacion proporcionada. La comparacion con GPT-4.1 se limita al 91,5 % de acuerdo reportado por el autor, sin que se detallen las metricas del modelo de referencia.

## Limitaciones y advertencias

- El modelo es un evaluador, no un generador de respuestas medicas; no debe usarse como asistente clinico ni para diagnostico.
- El 91,5 % de acuerdo con GPT-4.1 implica que aproximadamente 1 de cada 11 juicios puede diferir del evaluador de referencia; en entornos de alto riesgo se recomienda revision humana.
- El acuerdo se mide contra GPT-4.1, no contra juicio clinico humano, por lo que hereda los sesgos y errores del evaluador de referencia.
- La licencia no esta disponible en la informacion proporcionada; es imprescindible verificarla antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el entrenamiento parece orientado al ingles y su comportamiento en castellano no esta validado.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos con conversaciones o rubricas muy extensas.
- La resolucion de imagen esta limitada a 921.600 pixeles por el procesador; imagenes de alta resolucion se reescalan y pueden perder detalle diagnostico.
- El protocolo de RL trunca la evaluacion a los primeros 10.000 caracteres de la respuesta final; respuestas mas largas pueden no evaluarse por completo.
- Riesgo de alucinacion en la interpretacion de imagenes medicas, especialmente con modalidades poco representadas en el entrenamiento.
- El modelo no garantiza calibracion de las puntuaciones; la recompensa se recorta a [0, 1] y puede saturar en casos extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-Grader
- Repositorio GitHub: https://github.com/FreedomIntelligence/HuatuoGPT-Vision-2
- Codigo de RL: https://github.com/FreedomIntelligence/HuatuoGPT-Vision-2/tree/main/rl
- Paper (NeurIPS 2026): https://openreview.net/pdf?id=0BXKsjKlFJ
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
