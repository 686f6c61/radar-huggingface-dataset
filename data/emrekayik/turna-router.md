# emrekayik/turna-router

## Resumen

Turna Router 0.3.0 es un sistema de enrutamiento de tool calling para turco desarrollado por el usuario emrekayik. No es un modelo de lenguaje generativo al uso: se compone de dos clasificadores lineales entrenados sobre los vectores de tokens congelados de Bilge-embedding-1B (BILGEM-AI), un modelo de embeddings turco de 1B parametros. El objetivo es convertir un comando en turco en una unica llamada JSON a una herramienta, sin generar texto libre ni depender de un LLM generativo adicional.

El repositorio de Hugging Face no contiene el modelo base ni un checkpoint Transformers autonomo, sino unicamente los pesos de dos cabezas lineales (fichero heads.safetensors). El uso real se realiza a traves del paquete Python turna-router, que descarga Bilge-embedding-1B desde Hugging Face y aplica las cabezas sobre las representaciones congeladas. La primera cabeza selecciona entre seis herramientas integradas y la clase de no llamada; la segunda etiqueta cada token como ciudad, hora, etiqueta, destinatario, mensaje, expresion aritmetica, lista de numeros o fuera de dominio.

El modelo es relevante por su enfoque minimalista: 30.735 parametros entrenados sobre 252 comandos sinteticos, con extraccion de parametros basada en reglas y validacion final mediante JSON Schema. Esta disenado para escenarios de agentes en turco donde se necesita baja latencia y ejecucion local, con un alcance deliberadamente acotado a herramientas predefinidas o registradas mediante esquemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos clasificadores lineales sobre embeddings congelados de Bilge-embedding-1B (2048 dimensiones) |
| Parametros totales | 30.735 (solo las cabezas de clasificacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por peticion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (turna_slots/heads.safetensors) |

## Arquitectura y entrenamiento

La arquitectura mantiene congelados los pesos de Bilge-embedding-1B y utiliza la media de los vectores de token de 2.048 dimensiones como representacion de la frase. Sobre esa representacion, una primera cabeza lineal decide entre seis herramientas integradas (get_weather, set_alarm, send_message, calculate, mean, median) y la clase de no llamada. Una segunda cabeza lineal opera a nivel de token y asigna cada token a una de ocho clases de ranura (ciudad, hora, etiqueta, destinatario, mensaje, expresion aritmetica, lista de numeros o fuera de dominio). Los parametros se extraen de las posiciones de caracteres del texto original, con reglas auxiliares para comillas, sufijos turcos, negacion y formatos numericos, y JSON Schema actua como validacion final.

El entrenamiento se realizo sobre 252 comandos sinteticos y 1.841 tokens, con un total de 30.735 parametros entrenados. El dataset es reproducible mediante dataset.py. Para herramientas personalizadas, la seleccion se realiza comparando la descripcion del esquema con el comando mediante similitud coseno sobre Bilge, mientras que las herramientas integradas usan softmax. Los umbrales por defecto son 0,46 para herramientas personalizadas, que baja a 0,40 si se extraen al menos dos campos y el margen frente al rival es de al menos 0,10; el constructor Agent(threshold=0.5) desactiva esta flexibilidad. Estos umbrales se ajustaron sobre pequenos conjuntos de desarrollo y las puntuaciones no estan calibradas.

## Capacidades

- Enrutamiento de comandos en turco a una unica llamada JSON de herramienta.
- Seleccion entre seis herramientas integradas: get_weather, set_alarm, send_message, calculate, mean y median.
- Registro de herramientas personalizadas mediante decorador @agent.tool con docstring o descripcion explicita.
- Extraccion de parametros a partir de patrones turcos y nombres de campo (origin, destination, date, city, days, recipient, message, time, count).
- Resolucion de expresiones temporales relativas (hoy, manana, pasado manana) segun la hora de Turquia.
- Soporte de tipos en parametros: str, int, float, bool, list[T], Literal y uniones.
- Tres estados de salida: call (sugerencia validada), clarify (informacion faltante o ambigua) y no_call.
- Soporte del formato explicito `istek :: {"alan":"deger"}` para todas las herramientas.
- Ejecucion local sin servicios remotos de inferencia ni LLM generativo adicional.
- Calculo local de media y mediana con la opcion --stats.

## Casos de uso

- Asistentes de voz o chat en turco para consultas meteorologicas: el router identifica get_weather y extrae la ciudad del comando, devolviendo una llamada JSON lista para que la aplicacion consulte el servicio meteorologico.
- Gestion de recordatorios y alarmas: comandos como "Alarm kur" se resuelven en una llamada a set_alarm, con extraccion de hora y etiqueta mediante las reglas de ranura y resolucion de fechas relativas en hora turca.
- Envio de mensajes automatizados: el router extrae destinatario y mensaje del texto y genera la llamada a send_message, adecuado para integraciones de mensajeria con validacion previa del esquema.
- Calculadoras conversacionales: comandos con expresiones aritmeticas se enrutan a calculate, y las listas de enteros separadas por espacios a mean o median, con calculo local mediante --stats.
- Orquestacion de agentes con herramientas propias: registro de funciones como search_flights mediante @agent.tool, con seleccion por similitud coseno entre la descripcion y el comando, util para catalogos pequenos y estables de herramientas de dominio.
- Clasificacion de intenciones en pipelines de backend: el estado no_call permite descartar comandos fuera de dominio antes de invocar servicios externos, y clarify permite solicitar los campos obligatorios que faltan.
- Procesamiento por lotes en local: el modo interactivo de la CLI mantiene el modelo en memoria y procesa multiples comandos por linea, adecuado para entornos con requisitos de privacidad y sin acceso a APIs externas.

## Benchmarks y rendimiento

| Conjunto | Herramienta y todos los campos correctos | Informacion faltante o sin llamada | Total |
|---|---:|---:|---:|
| cases.jsonl (desarrollo) | 9/9 | 7/7 | 16/16 |
| unseen.jsonl (validacion) | 24/24 | 8/8 | 32/32 |
| final.jsonl (test final) | 12/12 | 4/4 | 16/16 |

En validacion el primer resultado fue 31/32; se anadio una regla al parser porque se perdia una etiqueta de alarma entre comillas, y el test final se preparo despues de ese cambio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el coste dominante es la inferencia de Bilge-embedding-1B (1B parametros) sobre secuencias de hasta 256 tokens, mas las cabezas lineales de 30.735 parametros, cuyo coste es despreciable.
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo base, una GPU consumer con suficiente memoria para un modelo de 1B en precision de inferencia es suficiente en principio.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo base de 1B; no se detallan requisitos exactos de memoria.
- Opciones de despliegue: paquete Python turna-router (Python 3.11-3.13), CLI turna, uso programatico mediante Router y Agent; el modelo base se descarga desde Hugging Face en el primer uso o se referencia con la variable TURNA_MODEL. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turna Router 0.3.0 | 30.735 (cabezas) + Bilge-embedding-1B congelado | 256 tokens | Clasificadores lineales sobre embeddings, tool calling en turco | no disponible | Hugging Face y PyPI |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un checkpoint Transformers autonomo; requiere el paquete turna-router y la descarga de Bilge-embedding-1B, cuyo acceso exige aceptar condiciones en Hugging Face.
- Solo soporta turco; no hay capacidades multilingues.
- Alcance funcional muy acotado: seis herramientas integradas y extraccion de parametros basada en patrones turcos y nombres de campo; el aprendizaje de nuevos campos desde texto libre y las llamadas multiples no estan soportados.
- El modelo no ejecuta acciones: solo sugiere llamadas JSON; la aplicacion debe validar y ejecutar.
- Las puntuaciones no estan calibradas y los umbrales se ajustaron sobre conjuntos de desarrollo pequenos, lo que limita la fiabilidad fuera de dominios similares.
- Riesgo de alucinacion en el sentido de seleccion incorrecta de herramienta o extraccion erronea de parametros cuando el comando se aleja de los patrones cubiertos.
- Limite de 256 tokens por peticion.
- La licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso comercial. El proyecto declara no ser un producto oficial aprobado por TUBITAK.
- El autor advierte que solo deben registrarse funciones de confianza, ya que las anotaciones de tipo se resuelven en Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emrekayik/turna-router
- Modelo base Bilge-embedding-1B: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Paquete en PyPI: https://pypi.org/project/turna-router/0.3.0/
- Licencia Bilge: https://bilge.gov.tr/license
