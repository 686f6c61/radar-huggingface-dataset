# DRDOOM5378/Itihasa

## Resumen

Itihasa es un modelo en desarrollo creado por Vijay Kumar Reddy (usuario DRDOOM5378 en Hugging Face) orientado a la respuesta de preguntas sobre las dos grandes epopeyas de la tradicion india: el Mahabharata y el Ramayana. Su propuesta diferencial es que las respuestas esten fundamentadas en los textos fuente y citen el pasaje concreto del que proceden, de modo que el usuario pueda verificar la informacion. El modelo esta pensado para estudiantes y publico infantil, con respuestas en lenguaje claro y sencillo.

Segun la model card, acepta preguntas en ingles, hindi, telugu, sanscrito y tamil, y puede generar ilustraciones de escenas al estilo de libros de texto escolares. El modelo se distribuye bajo licencia Apache 2.0 y no tiene descargas ni likes registrados en el momento de la consulta. No se publican datos de arquitectura, tamano, contexto ni resultados de evaluacion: la propia model card indica explicitamente que el modelo aun no se ha publicado y que las puntuaciones de precision se anadiran solo cuando se midan sobre un conjunto de test.

Por tanto, esta ficha recoge unicamente lo declarado por el autor y marca como "no disponible" todo lo que no figura en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, te, sa, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento (numero de tokens, composicion del corpus, tecnicas de ajuste como RLHF o DPO). La unica informacion tecnica implicita en la model card es que el modelo debe ser capaz de fundamentar sus respuestas en pasajes de los textos fuente y citarlos, y de generar imagenes de escenas al estilo de un libro de texto, lo que sugeriria un componente multimodal o una integracion con un generador de imagenes, pero el autor no detalla como se implementa.

Tampoco se especifica el mecanismo de recuperacion o grounding empleado para citar los pasajes, ni si el modelo incorpora los textos en sus pesos o los consulta mediante un sistema de recuperacion externo. Todos estos datos figuran como no disponibles.

## Capacidades

- Respuesta a preguntas sobre el Mahabharata y el Ramayana en ingles, hindi, telugu, sanscrito y tamil.
- Generacion de respuestas en lenguaje claro y sencillo, orientado a estudiantes y ninos.
- Grounding en los textos fuente con cita del pasaje de origen para permitir la verificacion.
- Generacion de ilustraciones de escenas al estilo de libros de texto escolares.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de vision o audio: no disponible (solo se menciona generacion de imagenes, sin detallar el mecanismo).

## Casos de uso

- Apoyo educativo para estudiantes de primaria y secundaria: el modelo responde preguntas sobre episodios, personajes y moralejas del Mahabharata y el Ramayana en un lenguaje adaptado a ninos, y cita el pasaje fuente para que el docente pueda comprobar la respuesta.
- Herramienta de consulta para investigadores y curiosos: al citar el pasaje de origen, permite localizar rapidamente versiculos o episodios concretos dentro de las epopeyas, aunque el modelo esta en desarrollo y no se han publicado metricas de precision.
- Generacion de material didactico ilustrado: la capacidad declarada de crear ilustraciones de escenas al estilo de libro de texto escolar permite acompanar explicaciones con imagenes, por ejemplo para fichas de lectura o presentaciones de aula.
- Aplicaciones multilingues para el publico indio: al cubrir ingles, hindi, telugu, sanscrito y tamil, puede servir en entornos escolares y familiares donde conviven varias lenguas, respondiendo en la lengua del usuario.
- Asistente de lectura en bibliotecas o plataformas culturales: integrado en una web o aplicacion de una biblioteca, puede resolver dudas sobre las epopeyas a medida que el lector avanza en el texto.
- Prototipos de narracion interactiva: la combinacion de respuesta fundamentada y generacion de imagenes permite construir experiencias de narracion guiada para ninos, siempre que el modelo se publique y se validen sus respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no se ha publicado y que las puntuaciones de precision se anadiran solo cuando se midan sobre un conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (se desconoce el tamano del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (asistentes especializados en las epopeyas indias con grounding y citas), ni el autor ofrece referencias a alternativas.

## Limitaciones y advertencias

- Estado en desarrollo: la model card declara explicitamente que el modelo no se ha publicado y que no existen puntuaciones de precision.
- Riesgo de alucinacion: aunque el modelo promete citar el pasaje fuente, no hay evaluaciones publicadas que verifiquen la fidelidad de las citas ni la tasa de errores.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: se desconocen la longitud de contexto y el nivel real de dominio de los cinco idiomas declarados (en, hi, te, sa, ta).
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; no obstante, al no haber pesos publicados ni documentacion tecnica, no es posible evaluar su idoneidad para produccion.
- Caveat para produccion: sin datos de arquitectura, tamano, cuantizacion ni benchmarks, no es posible planificar requisitos de hardware ni estimar costes de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DRDOOM5378/Itihasa
