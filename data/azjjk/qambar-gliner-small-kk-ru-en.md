# azjjk/qambar-gliner-small-kk-ru-en

## Resumen

Qambar GLiNER small (kk / ru / en) es un modelo de reconocimiento de entidades nombradas (NER) de tipo zero-shot basado en la arquitectura GLiNER, afinado por el usuario azjjk a partir de `ardakshalkar/kazakh-trilingual-gliner-small`. Su tarea concreta es localizar tres tipos de datos personales en texto en kazajo, ruso e ingles: `person` (nombres de personas), `address` (direcciones postales) y `organization` (empresas y organizaciones, incluida la forma juridica como TOO, ZhShS, AO o LLP).

El modelo tiene 208.989.184 parametros y se distribuye en dos formatos: pesos safetensors para la libreria Python `gliner` y una exportacion ONNX de 297 MB (`onnx/model_web.onnx`) con pesos MatMul en fp16 para `onnxruntime-web` y `transformers.js`. Esta ultima variante es la que consume la extension de Chrome Qambar, que enmascara datos personales antes de enviar texto a ChatGPT, Claude o Gemini, de modo que el texto analizado no sale del dispositivo del usuario.

Su relevancia actual es practica: demuestra un flujo completo de NER multilingue desplegable integramente en navegador con licencia Apache-2.0, entrenado con datos sinteticos (1.067 frases) y sin datos personales reales. No obstante, el propio autor advierte de que los conjuntos de evaluacion son pequenos (133 frases en total) y escritos por los autores, por lo que los resultados indican direccion de mejora pero no constituyen un benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot basado en transformer encoder; arquitectura exacta del backbone no disponible) |
| Parametros totales | 208.989.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en pesos MatMul de la exportacion ONNX; cuantizacion adicional no disponible |
| Idiomas soportados | kk (kazajo), ru (ruso), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/gliner), ONNX (`onnx/model_web.onnx`, 297 MB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GLiNER (Zaratiana et al., 2023): un encoder tipo transformer que recibe el texto y una lista de etiquetas de entidad en lenguaje natural, y produce spans con puntuacion, lo que permite reconocer entidades sin un conjunto cerrado de clases predefinido. La cadena de derivacion es `urchade/gliner_multi-v2.1` -> `ardakshalkar/kazakh-trilingual-gliner-small` (afinado sobre KazNERD) -> este modelo. El backbone concreto no se detalla en la informacion disponible.

El afinado se realizo sobre 1.067 frases sinteticas (500 en kazajo, 345 en ruso y 222 en ingles), generadas con `openai/gpt-oss-120b` (906 frases con entidades) y `qwen/qwen3.8-27b` (161 frases sin entidades) a traves de Groq, y filtradas por reglas. No se emplearon datos personales reales y se eliminaron las frases que repetian un valor o el texto de una frase de test. El entrenamiento fue de 3 epocas en una unica GPU Colab T4, en unos 90 segundos. No se menciona RLHF ni DPO. La exportacion ONNX fue validada contra PyTorch, con salidas coincidentes en todas las frases de test.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot con etiquetas arbitrarias en lenguaje natural, aunque solo las tres etiquetas `person`, `address` y `organization` han sido entrenadas y probadas tras el afinado.
- Deteccion de nombres de personas, direcciones postales y organizaciones, incluyendo la forma juridica en la entidad (TOO, ZhShS, AO, LLP, etc.).
- Soporte multilingue en kazajo, ruso e ingles, incluyendo texto mixto entre los tres idiomas.
- Inferencia en navegador mediante `onnxruntime-web` y `transformers.js` con el archivo ONNX de 297 MB.
- Integracion con la libreria Python `gliner` mediante `GLiNER.from_pretrained` y `predict_entities` con umbral configurable.
- Capacidad de devolver frases sin entidades (el conjunto de entrenamiento incluye 161 frases negativas).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Enmascarado de PII en extensiones de navegador: el modelo se ejecuta en el cliente via ONNX y detecta nombres, direcciones y empresas antes de que el prompt se envie a un LLM externo; es el caso de uso original de Qambar.
- Cumplimiento de privacidad en pipelines de datos: preprocesado de textos en kazajo, ruso o ingles para anonimizar entidades antes de almacenarlos o enviarlos a servicios de terceros, con umbral ajustable para controlar precision y exhaustividad.
- Redaccion de documentos legales y contractuales: identificacion de partes (`person`, `organization`) y domicilios (`address`) en contratos y escrituras para revision o extraccion estructurada.
- Enriquecimiento de CRM y bases de datos: extraccion de nombres de contacto, empresa y direccion desde correos o formularios en texto libre para normalizar registros.
- Filtrado de datos para entrenamiento de modelos: eliminacion de entidades personales de corpus multilingues antes de publicarlos o reutilizarlos, reduciendo riesgo de fuga de informacion.
- Moderacion y auditoria de registros: revision de tickets de soporte o chats para localizar datos personales antes de compartirlos con equipos externos o almacenarlos en logs.
- Prototipado rapido de NER en frontend: uso con `transformers.js` para demos o herramientas internas sin backend, aprovechando el ONNX de 297 MB y la verificacion SHA-256 de los archivos.

## Benchmarks y rendimiento

Los datos disponibles provienen de cuatro conjuntos de test escritos a mano por el autor (eval 55 frases, holdout 24, blind 24, blind2 30). "Hidden" indica que todos los caracteres de cada entidad fueron cubiertos; "after expand()" aplica el ensanchamiento de spans por reglas de la extension; F1 cuenta limites exactos de span.

| Conjunto | Hidden solo modelo, base -> afinado | After expand(), base -> afinado | Spans falsos tras expand() |
|---|---|---|---|
| eval | 52% -> 100% | 100% -> 100%, F1 1.00 -> 0.99 | 0 -> 0 |
| holdout | 52% -> 100% | 100% -> 100%, F1 0.98 -> 0.95 | 1 -> 0 |
| blind | 52% -> 95% | 95% -> 100%, F1 0.93 -> 1.00 | 2 -> 0 |
| blind2 | 55% -> 93% | 93% -> 100%, F1 0.83 -> 0.81 | 3 -> 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor senala que los conjuntos son pequenos (133 frases en total) y escritos por los propios autores, por lo que no deben interpretarse como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 208,99 M de parametros, en fp32 los pesos ocupan aproximadamente 0,84 GB y en fp16 unos 0,42 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: no se especifican. El entrenamiento se realizo en una Colab T4, lo que indica que el modelo cabe comodamente en GPU consumer.
- Cabe en GPU consumer: si, por tamano de parametros; no se detallan modelos concretos.
- Opciones de despliegue: `gliner` (Python, con safetensors), `onnxruntime-web` y `transformers.js` (navegador, con `onnx/model_web.onnx` de 297 MB). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo de 3 epocas sobre 1.067 frases tardo unos 90 segundos en una T4, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| azjjk/qambar-gliner-small-kk-ru-en | 208.989.184 | no disponible | kk, ru, en | Apache-2.0 | Afinado para `person`, `address`, `organization`; exportacion ONNX para navegador |
| ardakshalkar/kazakh-trilingual-gliner-small | no disponible | no disponible | kk, ru, en | no disponible en la informacion | Modelo base; afinado de gliner_multi-v2.1 sobre KazNERD |
| urchade/gliner_multi-v2.1 | no disponible | no disponible | multilingue | no disponible en la informacion | Modelo GLiNER multilingue original de la cadena de derivacion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a linaje y licencia.

## Limitaciones y advertencias

- Los conjuntos de evaluacion son pequenos (133 frases en total) y escritos por los autores; muestran la direccion de la mejora, no un benchmark.
- Solo se han entrenado y probado las etiquetas `person`, `address` y `organization`; el comportamiento con otras etiquetas tras el afinado no ha sido evaluado.
- Es una ayuda de privacidad, no una garantia: el autor recomienda revisar lo que se envia.
- El entrenamiento se realizo con datos sinteticos generados por LLM, lo que puede introducir sesgos de los generadores y no cubrir la distribucion real de nombres, direcciones y empresas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de etiquetado de spans y no generativo, el riesgo se manifiesta como spans falsos; en blind2 quedan 1 span falso tras expand(), y en el resto de conjuntos 0.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto; el soporte se limita a kazajo, ruso e ingles.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene verificar las condiciones de los modelos base de la cadena de derivacion.
- Caveat para produccion: la exportacion ONNX se distribuye con pesos MatMul en fp16; la extension verifica SHA-256 de `onnx/model_web.onnx` y `tokenizer.json`, por lo que cualquier redistribucion debe mantener la integridad de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/azjjk/qambar-gliner-small-kk-ru-en
- Modelo base: https://huggingface.co/ardakshalkar/kazakh-trilingual-gliner-small
- Modelo GLiNER multilingue original: https://huggingface.co/urchade/gliner_multi-v2.1
- Dataset KazNERD: https://huggingface.co/datasets/issai/kaznerd
- Referencia GLiNER: Zaratiana et al., 2023 (enlace no disponible en la informacion proporcionada)
