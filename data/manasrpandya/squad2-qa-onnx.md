# manasrpandya/squad2-qa-onnx

## Resumen

squad2-qa-onnx es un modelo extractivo de respuesta a preguntas (question answering) publicado por manasrpandya. Se trata de un MiniLMv2-L12-H384, un transformer destilado de RoBERTa-large, afinado sobre el conjunto de datos SQuAD 2.0 mediante destilacion de conocimiento desde el modelo profesor deepset/roberta-large-squad2. El resultado se ha exportado a formato ONNX para su uso con transformers.js, lo que permite ejecutar la inferencia directamente en el navegador o en entornos JavaScript sin depender de Python.

El modelo resuelve la tarea de localizar un fragmento de texto (span) dentro de un contexto que responde a una pregunta formulada en lenguaje natural, con la particularidad de que tambien detecta preguntas sin respuesta (la caracteristica principal de SQuAD 2.0). Su relevancia actual radica en su tamano reducido (39 MB en cuantizacion int8) y su empaquetado listo para web, lo que lo hace adecuado para aplicaciones de busqueda documental o asistentes ligeros que se ejecutan en el cliente.

No se dispone de informacion sobre el numero exacto de parametros totales en la model card, aunque por la nomenclatura MiniLMv2-L12-H384 se infiere una arquitectura de 12 capas y dimension oculta de 384, tipica de los modelos MiniLM. La longitud maxima de contexto no se especifica en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L12-H384, destilado de RoBERTa-large) |
| Parametros totales | no disponible (la nomenclatura sugiere 12 capas y dimension oculta 384) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (model_quantized.onnx, 39 MB), fp16 (model_fp16.onnx, para WebGPU), fp32 (model.onnx) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (safetensors no disponible; pesos PyTorch en el repo squad2-qa-student) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo MiniLMv2 con 12 capas y dimension oculta 384, destilado originalmente de RoBERTa-large. Sobre esa base se realizo un ajuste fino para question answering extractivo sobre SQuAD 2.0, empleando destilacion de conocimiento desde deepset/roberta-large-squad2 como modelo profesor. El conjunto de datos SQuAD 2.0 incluye preguntas sin respuesta, lo que entrena al modelo para decidir cuando el contexto no contiene la informacion solicitada.

La innovacion practica reside en el proceso de exportacion y calibracion: el modelo produce logits de inicio y fin de span, y la respuesta se selecciona como el span con la mejor puntuacion combinada de inicio y fin. La pregunta se considera sin respuesta cuando esa puntuacion no supera la puntuacion nula (logits de la clase CLS para inicio y fin) por un umbral `thr` definido en el archivo `calib.json`, que tambien contiene los coeficientes para convertir puntuaciones en probabilidades. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de SQuAD 2.0.

## Capacidades

- Respuesta a preguntas extractiva: localiza el fragmento exacto del contexto que responde a una pregunta.
- Deteccion de preguntas sin respuesta: gracias al entrenamiento con SQuAD 2.0, puede indicar que el contexto no contiene la respuesta.
- Ejecucion en navegador y entornos JavaScript mediante transformers.js y ONNX Runtime Web.
- Soporte de cuantizacion int8, fp16 y fp32 para distintos compromisos de rendimiento y precision.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Busqueda documental en el navegador: el modelo puede integrarse en una aplicacion web que reciba un documento y una pregunta del usuario y devuelva el fragmento relevante, sin enviar datos a un servidor, gracias a la inferencia ONNX en el cliente.
- Asistentes de soporte en paginas de ayuda: se puede usar para responder preguntas frecuentes extrayendo la respuesta directamente de la documentacion cargada, con la ventaja de que el modelo detecta cuando la respuesta no esta en el texto.
- Procesamiento de formularios y contratos: extraccion de campos concretos (fechas, importes, nombres) a partir de preguntas predefinidas sobre el texto, util en pipelines de automatizacion documental.
- Extension de navegador para lectura asistida: resaltar la respuesta a una pregunta del usuario sobre el contenido de la pagina actual, con latencia baja y sin conexion.
- Prototipado rapido de sistemas QA: al estar disponible en transformers.js, permite validar ideas de producto en JavaScript antes de migrar a un modelo mayor en servidor.
- Educacion y autoaprendizaje: herramienta que responde preguntas sobre apuntes o articulos, indicando cuando la respuesta no aparece en el material proporcionado.
- Moderacion o verificacion de contenido: comprobar si una afirmacion aparece respaldada en un texto de referencia mediante preguntas dirigidas.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto de desarrollo de SQuAD 2.0 (mitad reservada para ajuste, modelo int8):

| Metrica | Valor |
|---|---|
| Exact Match (EM) | 80.1 |
| F1 | 83.1 |
| HasAns F1 | 81.2 |
| NoAns accuracy | 85.0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo int8 ocupa 39 MB, el fp16 y fp32 son mayores pero siguen siendo ligeros (el repo completo pesa 0.3 GB).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para WebGPU se recomienda el modelo fp16 en navegadores compatibles.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: transformers.js con ONNX Runtime Web (CPU o WebGPU), ONNX Runtime en servidor, y potencialmente llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| squad2-qa-onnx (este) | no disponible (MiniLMv2-L12-H384) | no disponible | MIT | ONNX | Destilado, int8 39 MB, enfocado a web |
| deepset/roberta-large-squad2 | no disponible | no disponible | no disponible | PyTorch | Modelo profesor, mayor tamano y precision esperada |
| squad2-qa-student | no disponible | no disponible | no disponible | PyTorch | Version estudiante en PyTorch del mismo autor |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para preguntas o contextos en castellano u otros idiomas.
- Es un modelo extractivo: no genera respuestas, solo selecciona fragmentos del contexto, por lo que no puede sintetizar informacion de varias partes del texto.
- Riesgo de alucinacion limitado por su naturaleza extractiva, pero puede seleccionar spans incorrectos o marcar como respondible una pregunta sin respuesta si el umbral `thr` no esta bien calibrado.
- La longitud de contexto no esta documentada; contextos muy largos pueden truncarse y perder informacion relevante.
- Aunque la licencia es MIT, el uso comercial debe verificarse tambien respecto a las licencias de los modelos base y del dataset SQuAD 2.0.
- El modelo esta pensado para transformers.js; su uso en otros entornos requiere adaptar la logica de calibracion y el manejo de logits.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/squad2-qa-onnx
- Pesos PyTorch (estudiante): https://huggingface.co/manasrpandya/squad2-qa-student
- Modelo profesor: https://huggingface.co/deepset/roberta-large-squad2
- Demo en vivo: https://nlp-cv-lab.vercel.app/p/question-answering
- Codigo: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/04-question-answering
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
