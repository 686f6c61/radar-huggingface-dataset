# lafalce/qwen3-1.7b-caveman

## Resumen

Qwen3-1.7B Caveman es un adaptador LoRA desarrollado por lafalce sobre el modelo base Qwen/Qwen3-1.7B (revisión `70d244c`). Su objetivo es reducir el número de tokens generados en preguntas de matematicas y razonamiento paso a paso: segun el autor, escribe un 73 % menos de tokens en GSM8K sin una perdida de precision detectable estadisticamente (87,9 % frente a 88,6 % del modelo base con razonamiento activado). El adaptador aprende el estilo "caveman", que recorta articulos, muletillas y formulas para dejar solo la informacion esencial en la respuesta final.

El adaptador tiene 17,4 millones de parametros (un 1 % del modelo base), pesa unos 70 MB y se distribuye como pesos PEFT en safetensors. El modelo base es un transformer causal de 1.700 millones de parametros con soporte de modo de razonamiento interno; la longitud de contexto del adaptador no se especifica en la informacion disponible y hereda la del base. La relevancia del proyecto es economica y de latencia: reduce coste de salida y tiempo de generacion en despliegues donde el largo de la respuesta penaliza el presupuesto.

Nota importante del autor: el adaptador solo funciona de forma fiable con el razonamiento activado. Con el razonamiento desactivado pierde casi 20 puntos de precision en GSM8K (62,1 % frente a 82,0 % del base), por lo que su uso en produccion debe restringirse a escenarios con modo think habilitado. Solo declara ingles y datasets de entrenamiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre Qwen/Qwen3-1.7B, transformer causal con modo de razonamiento |
| Parametros totales | 17,4 M en el adaptador (1 % del base de 1,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye sin cuantizar; el base admite las de Qwen3) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un adaptador LoRA acoplado a Qwen/Qwen3-1.7B. El autor indica que se entrenó mediante SFT (supervised fine-tuning) sobre el modelo base fijado en la revision `70d244c`. El adaptador aprende dos comportamientos: acortar la cadena de razonamiento manteniendola en ingles normal y eliminar articulos, relleno y formulas en la respuesta final siguiendo las reglas del proyecto caveman; como el estilo se aprende en los pesos, no es necesario incluirlo en el prompt, lo que ahorra unos 480 tokens de entrada por peticion respecto a usar el prompt caveman.

Los datasets declarados son databricks/databricks-dolly-15k, sahil2801/CodeAlpaca-20k y openai/gsm8k. El entrenamiento se realizó con una sola GPU NVIDIA A40 durante 0,46 horas (1.643 segundos), segun la estimacion de emisiones declarada (50,4 kg CO2e, calculos de ML CO2 Impact con factor eGRID de us-east-1, no una medicion). No se documenta en la informacion proporcionada si hubo fases de RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles con foco en matematicas y razonamiento paso a paso.
- Modo de razonamiento (think) funcional y compactado: el adaptador reduce la longitud de la cadena de razonamiento sin romperla.
- Estilo de respuesta conciso (reglas caveman) aprendido en los pesos, sin necesidad de prompt de estilo.
- Respuestas de matematicas con formato compacto (`\boxed{}` para el resultado final cuando se pide en el prompt).
- Conversacion de un turno y preguntas directas; el autor no ha medido conversaciones largas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Sistemas de tutoria o resolucion de problemas matematicos: el adaptador reduce la salida un 73 % en GSM8K, por lo que baja el coste y la latencia de cada respuesta en plataformas con muchos usuarios.
- Evaluacion automatica a gran escala: al ser un LoRA ligero (70 MB), permite procesar miles de preguntas con menos tokens de salida y reducir el gasto en APIs o inferencia autogestionada.
- Chatbot de soporte tecnico basado en calculos sencillos: con el razonamiento activado, responde con pasos breves y un resultado final en formato `\boxed{}`, facil de parsear por un sistema posterior.
- Integracion en pipelines de CI/CD para pruebas de modelos: el adaptador sirve como cabecera de comparacion de eficiencia (tokens por respuesta, precision) frente al base sin necesidad de reentrenar.
- Prototipado en Google Colab o entornos con una sola GPU: la huella del adaptador (17,4 M de parametros) permite cargarlo en bfloat16 sobre el base sin requerir VRAM adicional significativa.
- Reduccion de coste en inferencia edge o con presupuesto de tokens: en aplicaciones donde la longitud de la respuesta penaliza el precio, este ajuste mantiene la precision base con menos tokens generados.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre GSM8K test (1.319 preguntas, una muestra por pregunta):

| Modo | Modelo | Tokens de salida (media) | Cambio | Precision |
|---|---|---|---|---|
| Razonamiento activado | Base | 2.399 | - | 88,6 % |
| Razonamiento activado | Base + prompt "Answer briefly." | 1.192 | -50 % | 89,5 % |
| Razonamiento activado | Base + prompt caveman | 662 | -72 % | 88,1 % |
| Razonamiento activado | Este adaptador | 650 | -73 % | 87,9 % |
| Razonamiento desactivado | Base | 273 | - | 82,0 % |
| Razonamiento desactivado | Base + prompt "Answer briefly." | 138 | -50 % | 74,4 % |
| Razonamiento desactivado | Base + prompt caveman | 103 | -62 % | 61,2 % |
| Razonamiento desactivado | Este adaptador | 105 | -62 % | 62,1 % |

La caida de precision del adaptador con razonamiento activado es de -0,7 puntos con intervalo de confianza al 95 % de [-2,4; +0,9], que incluye el cero; el autor la describe como una perdida no detectable estadisticamente. Con razonamiento desactivado la caida es de -19,9 puntos, por lo que este modo no es recomendable.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador apenas anade memoria (17,4 M de parametros, 70 MB); el consumo lo determina el modelo base Qwen3-1.7B, que en bfloat16 ronda los 3,4 GB de pesos, mas cache KV segun contexto.
- GPU recomendadas: una NVIDIA A40 (la usada para el entrenamiento), H100, A100 o cualquier GPU de 8-16 GB; el adaptador no impone requisitos adicionales.
- Compatible con GPU de consumo (RTX 3060/3090/4090 y similares) siempre que quepa el base en cuantizacion o bfloat16.
- Despliegue: se uso con la libreria `peft` y `transformers`; compatible con vLLM y TGI si aceptan adaptadores LoRA (no se ha probado en la informacion disponible); no se menciona compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no se documentan mediciones de latencia; la reduccion de tokens de salida (-73 %) deberia traducirse en un menor tiempo de generacion, pero no hay cifras publicadas.
- Ajustes recomendados: temperatura 0,6, top_p 0,95, top_k 20 y max_new_tokens 4.096; no usar decodificacion greedy (el autor advierte de repeticiones infinitas con el razonamiento activado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B Caveman (este) | 17,4 M adaptador sobre 1,7 B | no disponible | activado y compactado | Apache-2.0 | 650 tokens/88,6 % en GSM8K con razonamiento |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | activado | Apache-2.0 | 2.399 tokens/88,6 % en GSM8K |
| Qwen3-1.7B + prompt "Answer briefly." | 1,7 B | no disponible | activado | Apache-2.0 | 1.192 tokens/89,5 %, requiere prompt |
| Qwen3-1.7B + prompt caveman | 1,7 B | no disponible | activado | Apache-2.0 | 662 tokens/88,1 %, 560 tokens de entrada extra |

La comparativa se limita a variantes del propio modelo base: no hay en la informacion proporcionada datos de otros adaptadores o modelos de la misma categoria (reduccion de tokens de razonamiento en modelos de ~1,7 B).

## Limitaciones y advertencias

- El adaptador solo es fiable con el razonamiento activado; con razonamiento desactivado pierde 19,9 puntos de precision en GSM8K.
- Solo se declara ingles; los resultados en otros idiomas no se han medido.
- No se ha medido su comportamiento en preguntas generales, codigo ni conversaciones largas (el autor lo indica expresamente).
- El estilo de respuesta es deliberadamente telegrafico y no apto para texto que deba leerse como prosa pulida.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad; al ser un ajuste de un modelo base, hereda los sesgos del base Qwen3-1.7B.
- Los benchmarks son declarados por el autor y no estan verificados; la medicion de emisiones es una estimacion, no una medicion.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda no usar el modo sin razonamiento en produccion.
- La revision del modelo base fijada (`70d244c`) es critica: usar otra revision puede cambiar el comportamiento del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lafalce/qwen3-1.7b-caveman
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo de fine-tuning: https://github.com/mateolafalce/fine-tuning
- Reglas de estilo caveman: https://github.com/JuliusBrussee/caveman
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Notebook de ejemplo (dentro del repo del modelo): https://huggingface.co/lafalce/qwen3-1.7b-caveman/blob/main/notebook.ipynb
- Licencia: https://huggingface.co/lafalce/qwen3-1.7b-caveman/blob/main/LICENSE
