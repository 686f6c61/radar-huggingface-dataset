# msuiche/Inkling-2-Mini-abliterated-cyber-GLP-48-L1-48

## Resumen

Inkling-2-Mini-abliterated-cyber-GLP-48-L1-48 es una variante experimental del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario msuiche en Hugging Face. Se trata de un artefacto de investigacion que combina tres tecnicas: "abliteration" (eliminacion o atenuacion de las capas de rechazo del modelo original), un control vector de tipo "weightless" asociado a la etiqueta "cyber" y una modificacion arquitectonica denominada GLP (presumiblemente Guided Looped Processing) con parametros 48 y L1-48. El resultado se distribuye en formato GGUF, lo que sugiere que esta pensado para inferencia local con llama.cpp o herramientas compatibles.

El modelo hereda la arquitectura del Inkling-2-Mini original, del que no se dispone de documentacion publica detallada en la informacion proporcionada. El tag "looped-transformer" indica que el modelo base emplea una arquitectura de transformer con bucles recurrentes en lugar de un apilamiento estandar de capas, una tecnica que busca aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El dato de parametros totales reportado en safetensors es de 110.592, una cifra anomala que probablemente corresponde a un recuento parcial o a un error de metadatos, no a un modelo de 110 mil parametros.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el ecosistema de derivados comunitarios que aplican tecnicas de modificacion de comportamiento (abliteration, control vectors) sobre modelos base, con fines de investigacion en seguridad, alineacion y control de estilo. La licencia Apache 2.0 del modelo base se mantiene, pero el acceso esta restringido (gated) y el repositorio tiene un tamano de 0.0 GB, lo que indica que los pesos podrian no estar efectivamente alojados o que el repositorio solo contiene metadatos y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer), segun tags; modificacion GLP-48-L1-48 |
| Parametros totales | 110.592 (dato reportado en safetensors; posible recuento parcial o error de metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0.0 GB; pesos posiblemente no alojados) |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini emplea, segun los tags del repositorio, una arquitectura de transformer con bucles ("looped-transformer"). En este tipo de diseno, un bloque de capas se reutiliza varias veces en pasadas sucesivas, lo que incrementa la profundidad efectiva de computo sin multiplicar el numero de parametros. El tag "GLP" (probablemente Guided Looped Processing) y los sufijos "48-L1-48" sugieren una configuracion concreta de este mecanismo: posiblemente 48 iteraciones o pasos de bucle y una capa de entrada/salida especifica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Sobre el derivado, la informacion disponible indica tres intervenciones: (1) abliteration, tecnica que identifica y proyecta fuera las direcciones de activacion asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder; (2) un control vector "weightless", un vector de direccion aplicado en tiempo de inferencia para modular el comportamiento sin modificar los pesos; y (3) la etiqueta "cyber", que sugiere un sesgo hacia contenido o terminologia de ciberseguridad. No se documentan los datos de entrenamiento ni el procedimiento exacto de estas modificaciones en la informacion proporcionada.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, por lo que el modelo genera texto autoregresivo.
- Modificacion de comportamiento: la abliteration reduce los rechazos, lo que puede aumentar la tasa de respuestas a peticiones que el modelo base declinaria.
- Control de estilo mediante control vector: el vector "weightless" permite modular la salida en tiempo de inferencia sin reentrenar.
- Sesgo tematico "cyber": el modelo esta orientado, segun su nombre, hacia contenido de ciberseguridad.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve para estudiar como la abliteration altera la tasa de rechazo y la calidad de las respuestas, comparando con el modelo base en un entorno controlado. Es adecuado porque expone explicitamente la variable modificada (eliminacion de direcciones de rechazo).
- Analisis de control vectors: permite experimentar con la aplicacion de vectores de direccion "weightless" en inferencia y medir su efecto en el estilo y el contenido de las salidas, sin necesidad de reentrenar.
- Pruebas de robustez de filtros de seguridad: al ser un modelo con rechazos atenuados, se puede usar como caso de prueba para evaluar clasificadores de contenido y sistemas de moderacion.
- Experimentacion con arquitecturas looped-transformer: el modelo base permite estudiar el comportamiento de transformers con bucles en tareas de generacion, comparando su eficiencia frente a transformers estandar del mismo tamano.
- Generacion de contenido tecnico de ciberseguridad en local: gracias al formato GGUF, puede ejecutarse con llama.cpp en hardware de consumo para generar texto sobre vulnerabilidades, configuraciones o procedimientos, siempre con revision humana.
- Docencia y demostraciones sobre modificacion de modelos: sirve para ilustrar en un curso o taller como la abliteration y los control vectors alteran el comportamiento de un LLM, con un ejemplo reproducible en local.
- Evaluacion de riesgos en pipelines de despliegue: permite comprobar como se comporta un modelo con salvaguardas atenuadas dentro de un sistema de moderacion o de filtrado previo, para calibrar las defensas necesarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision, dado que el recuento de parametros reportado (110.592) es inconsistente con un modelo funcional y el repositorio no aloja pesos (0.0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato GGUF sugiere que el modelo esta pensado para ejecucion local, pero sin pesos verificables no se puede confirmar.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, koboldcpp) por el formato declarado; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-cyber-GLP-48-L1-48 | 110.592 (reportado, inconsistente) | no disponible | GGUF | Apache 2.0 | Gated |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 (segun derivado) | no disponible |
| Otros derivados abliterated de la comunidad | variable | variable | GGUF / safetensors | variable | variable |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base, del que no se detallan especificaciones publicas.

## Limitaciones y advertencias

- La abliteration elimina o atenua las capas de rechazo, lo que incrementa el riesgo de que el modelo genere contenido danino, ofensivo o inseguro sin las salvaguardas del modelo original.
- El sesgo tematico "cyber" puede derivar en respuestas tecnicamente plausibles pero incorrectas en materia de ciberseguridad, con riesgo elevado de alucinacion en procedimientos, comandos o vulnerabilidades.
- El recuento de parametros reportado (110.592) es inconsistente con un modelo de lenguaje funcional; los metadatos del repositorio no son fiables y deben verificarse antes de cualquier uso.
- El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos podrian no estar alojados o que el artefacto esta incompleto; la inferencia podria no ser posible con el contenido actual.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade una dependencia de la plataforma para su uso.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano es desconocido y no puede asumirse.
- La licencia Apache 2.0 permite uso comercial, pero el autor del derivado no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad legal del uso recae en el desplegador.
- No se dispone de informacion sobre sesgos demograficos, de genero o culturales introducidos por el modelo base o por las modificaciones.
- No apto para produccion sin una evaluacion exhaustiva de seguridad y calidad, dado su caracter experimental y la falta de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msuiche/Inkling-2-Mini-abliterated-cyber-GLP-48-L1-48
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
