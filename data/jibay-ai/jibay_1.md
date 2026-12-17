# Jibay-Ai/Jibay_1

## Resumen

Jibay 1 es un modelo de generacion de texto presentado por el equipo Jibay-Ai, liderado por Parsa Kazemi, y orientado a tareas de pregunta y respuesta (QA) en persa y en ingles. Segun su model card, el modelo se ha entrenado sobre aproximadamente 70 MB de datos de caracter educativo y publico, y se distribuye bajo licencia Apache 2.0. El repositorio de Hugging Face no contiene pesos en formatos convencionales: la propia documentacion indica que el uso se realiza cargando ficheros JSON numerados (`model-jibay1-0001.json` a `model-jibay1-0008.json`), lo que sugiere una implementacion ligera basada en recuperacion o reglas mas que una red neuronal densa de gran escala.

La ficha resulta relevante para desarrolladores que evaluan modelos pequenos y ligeros para asistentes conversacionales bilingues persa-ingles, pero debe leerse con cautela: la model card no documenta arquitectura, numero de parametros, longitud de contexto ni resultados de benchmarks, y el tamano del repositorio figura como 0.0 GB. La informacion disponible es, por tanto, escasa y mayoritariamente descriptiva.

El proyecto declara una version posterior, Jibay 2, y menciona un modelo propietario llamado Jibay 5 con una puntuacion del 97 % en GPQA Diamond; estas afirmaciones proceden unicamente del autor y no van acompanadas de evidencia verificable en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros JSON (`model-jibay1-0001.json` a `model-jibay1-0008.json`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo. La model card lo describe como un "bot avanzado" de tipo pregunta y respuesta, entrenado sobre 70 MB de datos de caracter educativo y publico, con capacidad de responder en persa y en ingles. No se indica si se trata de un transformer, de un sistema basado en recuperacion, de un modelo de n-gramas o de otra familia, ni se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

El unico detalle operativo relevante es el formato de carga: ocho ficheros JSON numerados que se cargan para enviar preguntas a traves de una API o interfaz de usuario. Este esquema es atipico frente a los formatos habituales (safetensors, GGUF, PyTorch binario) y sugiere una implementacion ligera, posiblemente con tablas de respuestas o indices de similitud, aunque no puede confirmarse sin acceso al contenido de los ficheros. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto orientada a pregunta y respuesta en dominios generales, cientificos, historicos, culturales y tecnicos, segun la model card.
- Soporte bilingue persa e ingles.
- Respuestas con "alta similitud" a la pregunta del usuario, lo que apunta a un mecanismo de emparejamiento por similitud mas que a generacion libre.
- Inclusión de formulas conversacionales y saludos para una interaccion mas natural.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- No se documenta ventana de contexto ni capacidad de conversaciones multi-turno largas.

## Casos de uso

- Asistente de preguntas frecuentes en persa: el modelo puede responder consultas generales y educativas en persa gracias a su entrenamiento sobre datos persas, aunque la ausencia de contexto documentado limita su uso a intercambios cortos.
- Atencion al cliente bilingue de bajo coste: para consultas simples en persa e ingles, el modelo puede servir como primera linea de respuesta antes de escalar a un agente humano, siempre que se valide la calidad de las respuestas.
- Soporte educativo ligero: respuestas rapidas a preguntas de cultura general, historia o ciencia, adecuado para entornos con recursos de computo muy limitados.
- Prototipado de interfaces conversacionales: al cargarse desde ficheros JSON y no requerir GPU, permite montar demos de chatbot en entornos de desarrollo sin infraestructura de inferencia pesada.
- Filtrado y enrutamiento de consultas: su mecanismo de similitud con la pregunta del usuario puede emplearse para clasificar consultas entrantes antes de derivarlas a un modelo mayor.
- Experimentacion academica sobre modelos ligeros en lenguas de bajos recursos: util como linea base para comparar aproximaciones de QA en persa frente a modelos transformer convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra mencionada en la model card es una puntuacion del 97 % en GPQA Diamond atribuida a un modelo distinto, Jibay 5, propietario y no open source, por lo que no es aplicable a Jibay 1 ni verificable con los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye como ficheros JSON de 70 MB de datos, sin pesos en formato tensor, por lo que no se puede estimar VRAM de forma convencional.
- GPU recomendadas: no disponible; por el formato y el tamano descritos, no parece requerir GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido de los datos, aunque no se documenta oficialmente.
- Opciones de despliegue: la model card indica carga de ficheros JSON mediante API o interfaz de usuario propia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jibay 1 | no disponible | no disponible | persa, ingles | Apache 2.0 | Hugging Face (ficheros JSON) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para identificar modelos comparables de la misma categoria, ya que no se conocen parametros, contexto ni rendimiento de Jibay 1. La comparativa queda por tanto como no disponible.

## Limitaciones y advertencias

- Ausencia total de datos tecnicos: no se documentan arquitectura, parametros, contexto ni cuantizaciones, lo que impide evaluar su idoneidad en produccion.
- Riesgo elevado de alucinacion: un modelo de QA entrenado sobre 70 MB de datos y con respuestas por similitud tiende a devolver la respuesta mas parecida aunque no sea correcta.
- La model card advierte explicitamente de que los datos son publicos y educativos y de que debe consultarse siempre fuentes oficiales para decisiones criticas.
- Limitacion idiomatica: solo persa e ingles; no hay soporte documentado de castellano ni de otras lenguas.
- Sin contexto documentado: no es adecuado para tareas que requieran ventanas largas, documentos extensos o conversaciones multi-turno complejas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen y los derechos de los datos de entrenamiento.
- Formato de distribucion atipico (JSON): la integracion con herramientas estandar de inferencia no esta documentada y puede requerir desarrollo propio.
- Afirmaciones no verificables: la comparacion con GPT-6 y la puntuacion del 97 % en GPQA Diamond corresponden a otro modelo propietario y no cuentan con respaldo en la informacion disponible.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB: no hay evidencia de uso comunitario ni de mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibay-Ai/Jibay_1
- Sitio web del equipo: http://jibay.ir
- Version posterior mencionada: JibayAi/Jibay_2 (referenciada en la model card, sin URL directa en la informacion disponible)
