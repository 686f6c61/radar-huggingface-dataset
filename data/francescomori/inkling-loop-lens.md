# Francescomori/inkling-loop-lens

## Resumen

Inkling Loop Lens es un conjunto de pesos de interpretabilidad (un *token lens*) para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Francescomori en el marco del Looped Lens Challenge. No se trata de un modelo generativo autonomo, sino de un artefacto de analisis que permite leer los estados ocultos intermedios del modelo base y proyectarlos al espacio de vocabulario, de forma que un investigador puede inspeccionar que "piensa" el modelo en cada visita a una capa.

Tecnicamente, el lens define una transformacion de bajo rango sobre el estado normalizado `x = h / rms(h)`: `z = x + (x P) Q + b`, que despues se decodifica con la normalizacion final y el *unembedding* propios del modelo. Se proporciona un mapa por cada visita a capa, con claves `v{visit}.P` de forma [2304, r], `v{visit}.Q` de [r, 2304] y `v{visit}.b` de [2304], lo que fija la dimension oculta del modelo base en 2304.

Su relevancia es acotada pero concreta: sirve para estudiar modelos con arquitecturas en bucle (*looped*), donde el mismo bloque se reutiliza varias veces, y aporta etiquetas de supervision (palabras plantadas frente a primeras palabras del razonamiento propio del modelo) en las visitas 32, 36 y 46. El repositorio ocupa 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas lineales de bajo rango (token lens) sobre el modelo base Inkling-2-Mini |
| Parametros totales | No disponible (el lens consta de tres matrices por visita; el tamano del modelo base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (claves `v{visit}.P`, `v{visit}.Q`, `v{visit}.b`; el formato de serializacion no se indica) |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado de extremo a extremo, sino un conjunto de proyecciones de bajo rango ajustadas sobre los estados ocultos del modelo base. Para cada visita a capa se aprende una matriz `P` de [2304, r], una matriz `Q` de [r, 2304] y un sesgo `b` de [2304], de modo que la proyeccion actua como una correccion de rango r sobre la identidad (`x + (x P) Q + b`). La decodificacion reutiliza la normalizacion final y el *unembedding* originales de Inkling-2-Mini, lo que evita entrenar una cabeza de salida nueva y mantiene la comparabilidad con el comportamiento nativo del modelo.

El ajuste se realizo sobre prompts escritos especificamente para la tarea, con entidades nuevas y sin incluir la pregunta del reto ni elementos de WorkspaceBench. Las etiquetas son de dos tipos: "planted" (las palabras objetivo del autor) y "thought" (las primeras palabras nuevas del razonamiento del propio modelo). Se proporcionan mapas etiquetados para las visitas 32, 36 y 46, y los hiperparametros de entrenamiento se seleccionaron sobre un conjunto de desarrollo separado. No se documentan el numero de pasos, el valor de r, la funcion de perdida ni el volumen de prompts de entrenamiento.

## Capacidades

- Lectura de estados ocultos intermedios del modelo base Inkling-2-Mini en visitas concretas a capa (32, 36 y 46).
- Proyeccion de estados al espacio de vocabulario mediante el *unembedding* nativo del modelo, sin cabeza adicional.
- Analisis de modelos con arquitectura en bucle, donde el mismo bloque se reutiliza en varias visitas.
- Deteccion de palabras plantadas en el prompt frente a palabras generadas por el razonamiento del modelo.
- Soporte para experimentos de interpretabilidad comparables entre visitas gracias a disponer de un mapa independiente por visita.
- No incluye generacion de texto, tool calling, agentes, vision ni audio por si mismo: depende en todo momento del modelo base.

## Casos de uso

- Investigacion de circuitos en modelos en bucle: aplicar el lens a las visitas 32, 36 y 46 para trazar como evoluciona la representacion de una entidad a lo largo de las reutilizaciones del bloque.
- Auditoria de fidelidad del razonamiento: comparar la decodificacion del estado en cada visita con la salida final para detectar si el modelo "sabe" una respuesta antes de verbalizarla.
- Deteccion de informacion plantada: verificar en que visita el modelo incorpora palabras del prompt que no aparecen en la respuesta, util para estudiar recuperacion y olvido de contexto.
- Reproduccion del Looped Lens Challenge: usar los mapas como linea base para comparar metodos alternativos de lens sobre el mismo modelo y las mismas visitas.
- Analisis de seguridad y fuga de informacion: inspeccionar si datos sensibles del prompt persisten en estados intermedios decodificables, con vistas a disenar mitigaciones.
- Docencia y formacion en interpretabilidad: material listo para usar en ejercicios practicos de logit lens y tuned lens sobre un modelo pequeno y con licencia permisiva.
- Validacion de tecnicas de bajo rango: evaluar si una correccion de rango r sobre la identidad basta para alinear estados intermedios con el vocabulario, frente a tuned lens de rango completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del lens: despreciable; el repositorio completo ocupa 0,1 GB.
- VRAM para el modelo base: no disponible, al no especificarse el numero de parametros de Inkling-2-Mini. Con una dimension oculta de 2304, el modelo base es de escala pequena o media, pero no se puede acotar con los datos aportados.
- GPU recomendadas: no disponible. Cualquier GPU capaz de ejecutar el modelo base en el framework elegido deberia bastar para aplicar el lens, dado su tamano minimo.
- Cabe en GPU de consumo: el lens si; el modelo base, no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El uso previsto es cargar los pesos en Python junto al modelo base para extraer estados ocultos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Visitas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Loop Lens (este) | thinkingmachines/Inkling-2-Mini | Lens de bajo rango | 32, 36, 46 | MIT | Hugging Face, 0 descargas |
| Logit lens clasico | Cualquiera | Proyeccion directa con unembedding | Todas | Depende del modelo | Implementaciones abiertas en librerias de interpretabilidad |
| Tuned lens | Cualquiera | Proyeccion afin por capa | Todas | Depende del modelo | Publicaciones y codigo abierto |
| Alternativas especificas para Inkling-2-Mini | thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder prompts por si mismo ni sustituir a Inkling-2-Mini.
- Solo cubre las visitas 32, 36 y 46; no hay mapas para el resto de visitas ni para todas las capas.
- El ajuste se hizo sobre prompts disenados por el autor; el rendimiento fuera de esa distribucion (texto real, dominios tecnicos, otros idiomas) no esta validado.
- Las etiquetas "planted" y "thought" son heuristicas definidas por el autor, lo que introduce subjetividad en la supervision.
- No se documentan el rango r, la perdida, el numero de pasos ni el conjunto de desarrollo, lo que dificulta la reproducibilidad exacta.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue; cualquier conclusion sobre el modelo base a partir del lens debe tratarse con cautela.
- La licencia MIT permite uso comercial del artefacto, pero el uso comercial del modelo base depende de la licencia de `thinkingmachines/Inkling-2-Mini`, que no se detalla aqui.
- Sin descargas ni validacion externa: no existen evaluaciones independientes que confirmen la calidad de los mapas.

## Enlaces

- Hugging Face: https://huggingface.co/Francescomori/inkling-loop-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
