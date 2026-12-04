# KhanisonKNS/portfolio-intent

## Resumen

portfolio-intent es un clasificador de intenciones de dominio muy restringido, desarrollado por el usuario KhanisonKNS para su sitio web personal. Su funcion es etiquetar la pregunta de un visitante en una de ocho categorias tematicas (about, skills, experience, education, projects, contact, greeting, off_topic) para que el chatbot del sitio recupere unicamente la seccion del perfil relevante antes de invocar al LLM. No es un modelo generativo ni un asistente: es un enrutador de consultas de baja latencia pensado para reducir el coste y el ruido de un pipeline RAG.

Tecnicamente es un fine-tuning de intfloat/multilingual-e5-small, un encoder BERT-like multilingue de 117,6 millones de parametros, reentrenado durante 30 epocas sobre 356 preguntas escritas a mano en tailandes e ingles. El autor reporta un 95,00% de accuracy y un 94,91% de macro F1 sobre un conjunto de test de 80 preguntas, con el mismo resultado para el fichero ONNX int8 que sirve en produccion.

Su relevancia es acotada pero ilustrativa: demuestra como un modelo pequeno (menos de 512 MB en RAM segun el autor) puede sustituir a un encoder mayor como xlm-roberta-base en una tarea de clasificacion cerrada, con mejor precision y una huella de despliegue mucho menor. Es un ejemplo de modelo de proposito unico, no una pieza de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), base intfloat/multilingual-e5-small |
| Parametros totales | 117.656.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_length de entrenamiento 64 tokens; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 (ONNX, 119 MB); safetensors en precision original |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder transformer con pooling sobre la representacion del token de clasificacion, adaptado aqui como cabecera de clasificacion de 8 clases. El entrenamiento se realizo durante 30 epocas con learning rate 0,0001, batch size 16 y longitud maxima de 64 tokens, en una unica GPU RTX 2050. El dataset es enteramente sintetico y escrito a mano: 356 preguntas en tailandes e ingles para entrenamiento y 80 para test (10 por etiqueta, redactadas de forma independiente al set de entrenamiento, sin solapamiento de texto).

No se menciona uso de RLHF, DPO ni tecnicas de alineacion; es un fine-tuning supervisado convencional sobre una tarea cerrada. La innovacion practica es la eleccion del modelo base: el autor probo primero xlm-roberta-base (88,75% de accuracy, 1,1 GB) y lo descarto porque e5-small obtenia mejor resultado con un consumo de memoria mucho menor (512 MB en servicio, segun la model card). El artefacto desplegado es una version int8 exportada a ONNX (119 MB) servida con onnxruntime, una peticion de texto por vez.

## Capacidades

- Clasificacion de texto en 8 etiquetas cerradas: about, skills, experience, education, projects, contact, greeting y off_topic.
- Enrutamiento de consultas para RAG: selecciona la seccion del perfil que debe recuperarse antes de llamar al LLM.
- Soporte bilingue tailandes-ingles en la misma cabecera de clasificacion.
- Inferencia de baja latencia y bajo consumo de memoria (int8 ONNX, una peticion por vez).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de un chatbot de portfolio: dado un mensaje del visitante, el modelo devuelve la etiqueta tematica y el sistema recupera solo el fragmento del perfil correspondiente, reduciendo el contexto enviado al LLM.
- Filtrado previo en pipelines RAG de bajo coste: al clasificar la intencion antes de la recuperacion, se evitan busquedas vectoriales completas sobre todo el indice.
- Deteccion de saludos y small talk: la etiqueta greeting permite responder con una plantilla sin invocar al LLM, ahorrando coste por token.
- Marcado de consultas fuera de dominio: la etiqueta off_topic sirve como senal para que una capa posterior decida si declinar o redirigir; en el sitio del autor no bloquea, solo informa.
- Clasificacion bilingue de consultas de soporte en tailandes e ingles: el mismo modelo atiende ambos idiomas sin pipeline separado.
- Prototipado rapido de clasificadores de intencion en dominios cerrados: sirve como plantilla metodologica (fine-tuning de e5-small, exportacion a ONNX int8) para tareas con pocas clases y vocabulario acotado.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (80 preguntas, 10 por etiqueta), segun la model card:

| Metrica | PyTorch | ONNX int8 |
|---|---|---|
| Accuracy | 95,00% | 95,00% |
| Macro F1 | 94,91% | no disponible |

Comparacion interna reportada por el autor con el modelo base alternativo:

| Modelo | Accuracy en test | Tamano |
|---|---|---|
| portfolio-intent (e5-small) | 95,00% | 119 MB (int8 ONNX) |
| Fine-tuning sobre xlm-roberta-base | 88,75% | 1,1 GB |

Matriz de confusion destacada: los errores se concentran en preguntas de proyectos que nombran una tecnologia (2 casos etiquetados como skills) y en about (1 caso como projects, 1 como off_topic). El resto de clases son perfectas en este test.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; aproximadamente 512 MB de RAM en servicio con el ONNX int8, segun el autor.
- GPU recomendadas: no requiere GPU; el autor entreno en una RTX 2050 y sirve el modelo con onnxruntime en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: onnxruntime (artefacto oficial en onnx/), transformers pipeline en PyTorch, y exportacion a otros runtimes ONNX compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno es de una peticion de texto por vez, sin batching reportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| portfolio-intent | 117,6 M | 64 tokens (entrenamiento) | 95,00% | MIT | Hugging Face, ONNX incluido |
| Fine-tuning sobre xlm-roberta-base (mismo autor) | no disponible | no disponible | 88,75% | no disponible | no disponible |
| intfloat/multilingual-e5-small (base sin fine-tuning) | 117,6 M | no disponible | no aplica (no es clasificador de intenciones) | MIT | Hugging Face |

No se dispone de comparaciones con otros clasificadores de intenciones publicos en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test es muy pequeno (80 preguntas) y el autor reconoce que las cifras son optimistas: se anadieron ejemplos de entrenamiento tras revisar los errores del primer modelo y se compararon dos bases sobre el mismo test.
- El dominio es extremadamente cerrado: solo 8 etiquetas y vocabulario de un portfolio personal; no generaliza a otros dominios sin reentrenamiento.
- Errores conocidos: preguntas de proyectos que nombran tecnologias se clasifican como skills; "elevator pitch" se clasifica como off_topic.
- La etiqueta off_topic no bloquea la consulta en el sitio del autor; el LLM decide si declina, por lo que el clasificador no actua como filtro de seguridad.
- Solo cubre tailandes e ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento fuera de su caso de uso.
- No es un modelo generativo: no debe emplearse para responder preguntas, solo para etiquetarlas.
- Longitud maxima de 64 tokens en entrenamiento; consultas mas largas pueden degradar la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhanisonKNS/portfolio-intent
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
