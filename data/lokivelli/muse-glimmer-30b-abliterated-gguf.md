# Lokivelli/Muse-Glimmer-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-30B-Abliterated-GGUF es una distribucion en formato GGUF del modelo multimodal Muse-Glimmer-30B, un VLM (vision-language model) de caracter agentico desarrollado originalmente por meta-models. Esta version concreta la publica el usuario Lokivelli y aplica una tecnica de "abliteration" sobre el modelo base: se elimina la direccion de rechazo en el espacio de activaciones del transformer lingüistico mediante la herramienta Heretic, de modo que el modelo deja de negarse a responder ante determinadas peticiones. La ablacion afecta unicamente al flujo residual del modelo de lenguaje, no al tower de vision, que permanece intacto.

El modelo base cuenta con 27.854.794.240 parametros (unos 27,85 mil millones) y una ventana de contexto horneada de 32.768 tokens. Se distribuye bajo licencia Apache 2.0 y en tres cuantizaciones GGUF (Q3_K_M, Q4_K_M y Q8_0), ademas de un proyector de vision en BF16 que debe acompanar obligatoriamente a los pesos para conservar la capacidad multimodal. El repositorio ocupa 64,1 GB en total y acumula 1.834 descargas desde su publicacion.

Su relevancia practica reside en que permite ejecutar un VLM de ~28B con capacidades de razonamiento, tool calling y vision en entornos locales mediante Ollama, sin depender de APIs propietarias. La contrapartida es que se trata de un modelo modificado para eliminar salvaguardas, lo que exige una evaluacion de riesgos cuidadosa antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con tower de vision y modelo de lenguaje; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor horneado en `num_ctx`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj` BF16 para vision) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B: se sabe que es un VLM (pipeline `image-text-to-text`) con capacidades agenticas y de razonamiento, pero no se especifican la composicion de capas, el tipo de atencion ni la naturaleza exacta del tower de vision. El modelo emplea un canal interno de razonamiento denominado `to=self`, que el parser de Ollama separa en el campo `thinking` de la respuesta; segun la model card, el modelo consume aproximadamente un millar de tokens en ese canal antes de emitir la respuesta final.

El proceso de abliteration se realizo con Heretic y actua exclusivamente sobre la direccion de rechazo del flujo residual del modelo de lenguaje. El tower de vision no se modifica, por lo que el proyector incluido es identico al del modelo original. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con canal interno de pensamiento (`to=self`), separado por el parser en el campo `thinking`.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision incluido.
- Tool calling y function calling, gestionados por los handlers `RENDERER glimmer` y `PARSER glimmer` de Ollama.
- Comportamiento agentico y razonamiento multi-paso.
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extenso: requiere contexto suficiente para no truncar la respuesta.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con imagenes adjuntas (capturas, productos, documentos) gracias a su ventana de 32.768 tokens y a su capacidad de vision, lo que permite resolver incidencias que requieren interpretar contenido visual.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de diagramas, capturas de pantalla o fotografias combinada con razonamiento textual, adecuado para tareas de soporte interno.
- Agentes de automatizacion con tool calling: integracion en flujos donde el modelo decide que herramienta invocar (APIs, busquedas, calculos) y encadena varios pasos, aprovechando los handlers nativos de Ollama.
- Asistencia a desarrolladores en local: despliegue en una estacion de trabajo con GPU consumer para consultas de codigo y explicaciones, sin enviar datos a servicios externos.
- Procesamiento por lotes de imagenes con descripcion o clasificacion: al ejecutarse via Ollama con la cuantizacion Q4_K_M (16,9 GB), puede procesar lotes de imagenes en hardware de gama alta consumer.
- Investigacion sobre alineacion y seguridad: la version abliterated sirve como objeto de estudio para analizar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparandolo con el base.
- Prototipado de asistentes multimodales: entorno controlado para validar pipelines de vision + lenguaje antes de migrar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q3_K_M ~13,7 GB de pesos; Q4_K_M ~16,9 GB; Q8_0 ~29,6 GB. A estas cifras hay que sumar el proyector de vision BF16 (3,85 GB) y el espacio para el contexto KV cache (32.768 tokens horneados).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta ajustada pero viable; para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU consumer: si, en Q3_K_M y Q4_K_M con GPUs de 24 GB o mas; Q8_0 requiere VRAM profesional.
- Opciones de despliegue: Ollama (via las etiquetas publicadas o construccion con los `Modelfile` incluidos), llama.cpp y cualquier runtime compatible con GGUF y `mmproj`. El modelo se anuncia como compatible con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles. La model card advierte que el canal de razonamiento consume aproximadamente 1.000 tokens antes de responder, lo que incrementa la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated (este) | ~27,85B | 32.768 | Si | Apache 2.0 | GGUF |
| Muse-Glimmer-30B (base) | ~27,85B | 32.768 | Si | Apache 2.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo suprime las salvaguardas del modelo base, por lo que puede generar contenido que el original rechazaria. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fiabilidad para esta variante.
- Contexto limitado a 32.768 tokens: la model card advierte que un contexto pequeno trunca la respuesta a vacio, lo que puede interpretarse erroneamente como un rechazo. El valor de `num_ctx` esta horneado y no puede elevarse por peticion en endpoints compatibles con OpenAI.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Requisito de doble `FROM` en la construccion: usar un unico `FROM` elimina silenciosamente la capacidad de vision.
- Proyector de vision: debe usarse el BF16 incluido (3,85 GB); el proyector Q4_K_M publicado upstream corresponde a un tower de vision cuantizado distinto y produce un modelo diferente al de las etiquetas publicadas.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin salvaguardas recae en el desplegador.
- No se dispone de informacion sobre sesgos especificos, evaluaciones de seguridad ni resultados de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lokivelli/Muse-Glimmer-30B-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de referencia de la variante abliterated: https://huggingface.co/saracen9/muse-glimmer-30b-abliterated-GGUF
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Etiquetas de Ollama: https://ollama.com/saracen9/amoral-muse-glimmer-30b-abliterated
