# MercanAI/NedoLM-0.8B-GRPO-Yargi-Mercan

## Resumen

NedoLM-0.8B-GRPO-Yargi-Mercan es un modelo de lenguaje de aproximadamente 0,8 mil millones de parametros desarrollado por MercanAI. Se presenta como un "response-composer": un modelo especializado en transformar los resultados de un ejecutor o de herramientas (observaciones de tool calling) en una respuesta final en lenguaje natural dirigida al usuario. El checkpoint de origen es `yargi_best.pt`, afinado mediante GRPO (Group Relative Policy Optimization) sobre una etapa previa denominada "Yargi".

El modelo se distribuye en un contenedor fisico GGUF v3 con cuantizacion Q4_K_M, dentro de un fichero propietario llamado `model.mercan`, y ocupa unos 0,5 GB en el repositorio de Hugging Face. Declara un vocabulario de 32.002 tokens y una longitud de contexto de 32.768 tokens. Su enfoque es claramente turco ("turkish" en los tags) y esta pensado para integrarse en un runtime que separa la ejecucion de herramientas de la composicion de la respuesta final.

Es relevante por su patron de diseno: en lugar de un modelo generalista, apuesta por un componente pequeno y especializado dentro de una arquitectura de agentes, donde el JSON estructurado se gestiona programaticamente y el modelo solo produce el texto natural final. La informacion publica disponible es muy escasa (sin pipeline declarado, sin idiomas listados y sin benchmarks mas alla de una evaluacion interna de referencia), por lo que esta ficha se limita a lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint derivado de `yargi_best.pt`, sin detalle de arquitectura) |
| Parametros totales | 0,8B (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | no disponible (tag "turkish" sugiere enfoque en turco) |
| Licencia | other (licencia personalizada, sin terminos publicados) |
| Formato de pesos | GGUF v3, fichero propietario `model.mercan` |
| Vocabulario | 32.002 tokens |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

No se publica la arquitectura interna del modelo (tipo de transformer, atencion, capas o dimensiones ocultas). Lo que si se documenta es el proceso de entrenamiento: parte de un checkpoint `yargi_best.pt` y se afina con GRPO, un algoritmo de optimizacion por politica con recompensas relativas dentro de grupos de muestras, habitual en el ajuste de modelos de razonamiento y en tareas donde existe una senal de recompensa verificable. La etapa resultante se etiqueta como "GRPO -> Yargi".

El objetivo funcional es concreto: el modelo ha sido entrenado para generar la respuesta final en lenguaje natural a partir de resultados reales de ejecucion y observaciones de herramientas. La model card indica explicitamente que, si el runtime necesita un sobre JSON, la respuesta natural producida debe envolverse programaticamente, es decir, el modelo no se encarga del formato estructurado. No se detallan volumen de tokens de entrenamiento, composicion del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Composicion de respuestas finales en lenguaje natural a partir de observaciones de herramientas y resultados de un ejecutor.
- Integracion en pipelines de agentes donde el modelo actua como capa de sintesis tras el tool calling.
- Generacion de texto en turco (segun el tag "turkish" de la model card).
- Soporte de contexto largo de hasta 32.768 tokens, util para incorporar historial de conversacion y multiples observaciones.
- No se documentan capacidades de vision, audio, codigo especializado ni modo de razonamiento explicito con etiquetas think.
- No se documenta soporte nativo de function calling en el propio modelo; el autor delega el formato estructurado al runtime.

## Casos de uso

- Agentes con ejecutor de herramientas: el modelo recibe las observaciones devueltas por APIs o funciones y redacta la respuesta final al usuario, mientras el runtime gestiona el JSON. Es adecuado por su entrenamiento especifico en esta tarea de composicion.
- Asistentes de atencion al cliente en turco: con 32.768 tokens de contexto puede incorporar el historial de la conversacion y los datos recuperados de un backend antes de responder.
- Sintesis de resultados de busqueda o consultas a bases de datos: el ejecutor devuelve registros y el modelo los convierte en una explicacion legible y coherente.
- Automatizacion de informes operativos: a partir de salidas estructuradas de sistemas internos, el modelo genera resumenes en lenguaje natural para el usuario final.
- Capa de respuesta en asistentes de voz o chat con backend agentico: al ser un modelo de 0,8B cuantizado en Q4_K_M, puede desplegarse en hardware modesto y mantener baja latencia en la fase de redaccion.
- Prototipado de arquitecturas "executor + composer": permite separar la logica de herramientas del texto final y sustituir el componente de redaccion sin reentrenar todo el sistema.
- Entornos con restricciones de memoria: el fichero de 0,5 GB permite ejecucion local en equipos de gama media para tareas de composicion de respuestas.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Strict Yargi reference eval | 15/21 (71,43%) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato es la evaluacion interna de referencia del autor, sin detalle del conjunto de pruebas ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB con Q4_K_M, mas el overhead del runtime y la cache KV para 32.768 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4060); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 4 GB o mas de memoria.
- Opciones de despliegue: el fichero es GGUF v3 pero con extension propietaria `model.mercan`, por lo que no se garantiza compatibilidad directa con llama.cpp, Ollama, vLLM o TGI; requiere verificacion o conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La licencia es "other" y no se publican los terminos: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- El formato `model.mercan` no es un GGUF estandar con extension `.gguf`; puede requerir herramientas o conversion especifica del autor.
- El modelo esta disenado como compositor de respuestas, no como modelo generalista; su uso fuera de ese rol puede degradar la calidad.
- No gestiona el sobre JSON por si mismo: el runtime debe envolver la salida si se necesita estructura.
- No se documentan idiomas soportados oficialmente; el tag "turkish" sugiere un enfoque en turco y un rendimiento limitado en otros idiomas.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente al sintetizar observaciones de herramientas.
- El unico benchmark disponible es una evaluacion interna de 21 casos, con muestra pequena y sin metodologia publicada.
- Sin datos sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/NedoLM-0.8B-GRPO-Yargi-Mercan
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
