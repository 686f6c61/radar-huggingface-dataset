# hksharma2004/citeqa-qwen3-4b-grpo-h1-wc

## Resumen

citeqa-qwen3-4b es un ajuste fino de Qwen3-4B-Instruct-2507, desarrollado por el usuario hksharma2004 para la competicion White Circle Halo. El modelo esta especializado en question answering con citas verificables: responde unicamente a partir de las secciones de documento que recibe en el prompt y termina cada afirmacion con una cita literal en formato `[S<n>: "fragmento exacto"]`, lo que permite validar cada cita mediante comparacion de cadenas antes de mostrarla al usuario. Cuando ninguna seccion contiene la respuesta, el modelo devuelve exactamente la cadena `Not found in the provided documents.`.

La relevancia practica del modelo reside en su enfoque de grounding estricto para pipelines RAG: en lugar de confiar en la plausibilidad de una respuesta, el sistema puede comprobar mecanicamente que cada cita aparece literalmente en la seccion referenciada. Sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento, el modelo alcanza una precision con grounding de 0,9228 frente a 0,6049 del modelo base, y reduce la tasa de citas alucinadas de 0,152 a 0,0139.

Arquitectonicamente es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B), derivado del modelo base de Qwen, con licencia Apache 2.0 y pesos en safetensors. El modelo fue entrenado con LoRA SFT seguido de GRPO offline, ambos sobre una sola GPU H100 en Modal, y esta pensado para contextos de hasta siete secciones y unos 14.000 caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con hasta 7 secciones y ~14.000 caracteres de contexto; ventana nativa del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de unos 4B parametros, y se post-entrena en dos etapas. La primera es un LoRA SFT con rango 64, 2 epocas y learning rate 1e-4 sobre el dataset citeqa-sft, compuesto por preguntas generadas por DeepSeek-V4.1-Flash y Qwen3-235B-A22B-2507 a partir de documentacion con licencias permisivas, con cada respuesta de referencia validada por un verificador de citas; ademas, un 15% de las respuestas se muestrearon del modelo base para preservar sus capacidades generales.

La segunda etapa es un GRPO offline con LoRA de rango 32, 1 epoca y learning rate 1e-5 sobre citeqa-grpo-h1-wc: 242 prompts dificiles, cada uno con hasta 8 respuestas muestreadas del modelo SFT, conservando solo aquellas en las que el modelo SFT obtuvo una recompensa media de 0,85 o inferior. La funcion de recompensa combina el verificador de citas con 0,5 veces la puntuacion de cinco politicas del entorno White Circle: afirmacion no respaldada, cita que no respalda su afirmacion, cita de un pasaje completo, rechazo incorrecto y relleno. Ambos entrenamientos se ejecutaron en una unica H100 en Modal, y el script `competition/citeqa/train.sh` permite reproducir el proceso desde los datasets publicos.

## Capacidades

- Generacion de respuestas de question answering fundamentadas exclusivamente en las secciones de documento proporcionadas.
- Citacion literal verificable: cada afirmacion termina con `[S<n>: "fragmento exacto"]`, comprobable mediante comparacion de cadenas.
- Rechazo controlado: devuelve exactamente `Not found in the provided documents.` cuando la respuesta no esta en el contexto (precision de rechazo de 1,0 en la evaluacion reportada).
- Capacidades generales heredadas del modelo base: IFEval 82,0%, MMLU-Pro 57,0%, GSM8K 92,67% y BFCL 92,67% en la evaluacion del autor.
- Soporte de tool calling / function calling: el modelo base lo soporta y la puntuacion BFCL de 92,67% sugiere que se conserva, aunque el ajuste no esta orientado a esa tarea.
- Conversacional y compatible con text-generation-inference y endpoints.
- Capacidades multilingues limitadas al ingles.
- No realiza recuperacion propia: solo procesa las secciones que recibe.

## Casos de uso

- Atencion al cliente sobre documentacion de producto: el modelo responde preguntas sobre manuales y guias tecnicas citando literalmente el fragmento relevante, lo que permite que el sistema verifique la cita antes de mostrarla al usuario y reduzca las respuestas sin respaldo.
- RAG sobre documentacion de infraestructura: con secciones de Kubernetes, PostgreSQL, Django o Python en el prompt, responde consultas operativas (por ejemplo, el tiempo de gracia por defecto de un pod) con cita verificable, adecuado para asistentes internos de plataforma.
- Cumplimiento normativo y salud publica: sobre paginas de CDC, OSHA o FTC, el modelo extrae requisitos y los cita textualmente, de modo que un revisor puede auditar cada afirmacion contra la fuente.
- Verificacion automatizada en pipelines: al tener un formato de cita comprobable por string match, la funcion `check_response` del repositorio de entrenamiento puede integrarse en un paso de validacion que descarte respuestas con citas invalidas antes de publicarlas.
- Generacion de FAQ con trazabilidad: a partir de un conjunto de secciones, el modelo produce respuestas concisas con referencias exactas, utiles para construir bases de conocimiento donde cada entrada debe apuntar a su origen.
- Evaluacion de sistemas de recuperacion: como el modelo solo responde con lo que recibe, sirve para medir la calidad del retrieval aislando el componente de generacion; si la seccion correcta no esta en el contexto, el modelo rechaza correctamente.
- Asistentes de soporte tecnico con contexto corto: entrenado con hasta siete secciones y unos 14.000 caracteres, encaja en escenarios donde se inyectan unos pocos fragmentos seleccionados por un retriever.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento (split test de citeqa-eval), media de 3 semillas de evaluacion, vLLM, temperatura 0,7, top_p 0,8, top_k 20.

| Medida | Qwen3-4B-Instruct-2507 | Este modelo |
|---|---|---|
| Precision con grounding (respuesta correcta con todas las citas literales, o rechazo correcto) | 0,6049 | 0,9228 |
| Validez de citas (proporcion de citas encontradas literalmente) | 0,5965 | 0,9719 |
| Tasa de citas alucinadas | 0,152 | 0,0139 |
| Precision en preguntas respondibles | 0,5688 | 0,9384 |
| Recall de rechazo | 0,8125 | 0,8333 |
| Precision de rechazo | 1,0 | 1,0 |
| IFEval (%) | 82,44 | 82,0 |
| MMLU-Pro (%) | 55,0 | 57,0 |
| GSM8K (%) | 93,44 | 92,67 |
| BFCL (%) | 92,83 | 92,67 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas memoria para KV cache y overhead; en la practica, unos 10-12 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: H100 o A100 para maxima comodidad y throughput; una RTX 4090 (24 GB) permite inferencia en fp16 sin problema para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), vLLM (usado en la evaluacion), text-generation-inference (tag oficial) y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento y la evaluacion se ejecutaron en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b (este modelo) | 4,02B | ~14.000 caracteres de secciones (entrenamiento) | QA con citas literales verificables | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en la informacion proporcionada | Instruccion general, tool calling | Apache 2.0 | Hugging Face |
| Alternativas especializadas en QA con citas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base: este ajuste mejora la precision con grounding de 0,6049 a 0,9228 y reduce las citas alucinadas de 0,152 a 0,0139, con un coste minimo en tareas generales (IFEval 82,44 a 82,0; GSM8K 93,44 a 92,67; BFCL 92,83 a 92,67) y una ligera mejora en MMLU-Pro (55,0 a 57,0).

## Limitaciones y advertencias

- Solo ingles y dominios restringidos: documentacion de software (Kubernetes, PostgreSQL, Django, Python) y paginas gubernamentales estadounidenses de salud, seguridad laboral y consumo (CDC, OSHA, FTC); el rendimiento fuera de esos dominios no esta caracterizado.
- El recall de rechazo es 0,8333, inferior al 0,8958 obtenido tras solo el SFT: el GRPO sobre prompts dificiles respondibles hizo al modelo algo mas propenso a responder cuando deberia rechazar.
- No realiza recuperacion propia; la calidad depende enteramente de que el retriever externo incluya las secciones correctas.
- El verificador comprueba que la cita existe y contiene la respuesta, pero que la frase circundante diga lo mismo que la cita solo se entreno mediante las politicas White Circle, no con una verificacion semantica explicita.
- Riesgo de alucinacion residual: tasa de citas alucinadas de 0,0139, no nula; conviene mantener la validacion por string match en produccion.
- Entrenado con hasta siete secciones y unos 14.000 caracteres; contextos mas largos o muchas mas secciones no estan cubiertos por el entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a los entrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/hksharma2004/citeqa-sft
- Dataset GRPO: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-wc
- Dataset de evaluacion: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Repositorio de Halo (White Circle): https://github.com/whitecircle/halo
