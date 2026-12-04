# KRxEspork-JiWu/JiWu-SysAgent-135b-1.1-DUS

## Resumen

JiWu-SysAgent-135b-1.1-DUS es un modelo de lenguaje de tipo transformer publicado en Hugging Face por la organizacion KRxEspork-JiWu, presentado como un fine-tune de JiWu-SysAgent-1.0-Ultra-70b. El identificador y las etiquetas lo situan en la familia "JiWu" y en el ecosistema "KRxEspork", con un enfoque declarado hacia el chino tradicional y Taiwan (etiquetas Traditional-Chinese y Taiwan). El nombre comercial indica un tamano nominal de 135B, aunque la informacion publica disponible no confirma el numero exacto de parametros del checkpoint final.

El modelo se distribuye bajo licencia Apache 2.0 y con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. La model card y los metadatos accesibles no incluyen detalles sobre arquitectura interna, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones tecnicas debe marcarse como no disponible.

Su relevancia actual es limitada y fundamentalmente experimental: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin documentacion tecnica publica. Resulta util unicamente como referencia para quien quiera evaluar fine-tunes de la familia JiWu orientados a chino tradicional, asumiendo que la informacion verificable es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 135B nominales segun el nombre del modelo (no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato transformers; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | zh (chino; etiquetas Traditional-Chinese y Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de la libreria transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de la libreria transformers, derivado mediante fine-tune de KRxEspork-JiWu/JiWu-SysAgent-1.0-Ultra-70b. No se detalla si la arquitectura subyacente es un transformer denso o un mixture of experts, ni el numero de capas, dimensiones ocultas, cabezas de atencion o mecanismo de atencion empleado. El salto de 70B en el modelo base a 135B en el nombre del checkpoint sugiere o bien un modelo distinto como base no declarado, o bien un proceso de expansion o merging, pero no hay documentacion que lo aclare.

Tampoco se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o instruction tuning, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta "endpoints_compatible" indica compatibilidad con endpoints de inferencia, pero no aporta informacion sobre el entrenamiento. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto en chino, con enfasis declarado en chino tradicional y variantes de Taiwan.
- Orientacion a tareas de agente de sistema ("SysAgent"), segun el nombre del modelo, aunque no se documentan formalmente las capacidades de tool calling ni de function calling.
- No se confirma soporte de razonamiento multi-paso, modo thinking, vision, audio ni otras modalidades.
- No se documentan capacidades multilingues mas alla del chino.
- No se especifican capacidades de generacion de codigo ni de matematicas.

## Casos de uso

- Asistentes conversacionales en chino tradicional: el modelo puede emplearse para prototipos de atencion al cliente orientados a Taiwan, siempre que se valide previamente la calidad de sus respuestas, dado que no hay benchmarks publicos.
- Experimentacion academica con fine-tunes de la familia JiWu: util para investigadores que quieran comparar el comportamiento de la variante 135b-1.1-DUS frente al modelo base de 70B.
- Evaluacion interna de modelos gated: sirve como caso de estudio para equipos que analicen el flujo de solicitud de acceso y despliegue de modelos restringidos en Hugging Face.
- Generacion de texto en entornos controlados: puede integrarse en pipelines de transformers para tareas de redaccion o resumen en chino tradicional, con revision humana obligatoria.
- Pruebas de compatibilidad con endpoints: la etiqueta endpoints_compatible permite usarlo en pruebas de integracion de infraestructura de inferencia, sin garantias de rendimiento.
- Benchmarking propio: como punto de comparacion en evaluaciones internas de modelos en chino, dado que no existen resultados publicados que lo situen frente a alternativas consolidadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 135B en precision FP16 requeriria del orden de 270 GB de VRAM solo para los pesos, lo que exige multiples aceleradores; esta cifra es una estimacion generica y no un dato del modelo.
- GPU recomendadas: no disponibles. Para un tamano de esa magnitud serian necesarios nodos multi-GPU (por ejemplo, A100 80GB u H100) o cuantizacion agresiva.
- GPU de consumo: improbable que quepa en GPUs consumer (RTX 4090 con 24 GB) sin cuantizacion extrema, y no se publican variantes GGUF ni GPTQ que lo permitan.
- Opciones de despliegue: al ser un modelo de transformers, podria servirse con vLLM o TGI si la arquitectura es compatible, pero no hay confirmacion ni configuracion publicada. No se listan integraciones con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria, ya que no hay benchmarks publicados ni confirmacion de arquitectura y parametros activos. Como referencia estructural, se puede contrastar con el propio modelo base declarado:

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| JiWu-SysAgent-135b-1.1-DUS | 135B nominales (no confirmado) | no disponible | Apache 2.0 | Gated |
| JiWu-SysAgent-1.0-Ultra-70b (base) | 70B nominales | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros modelos comparables de la misma familia o tamano con datos verificables.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas consolidadas.
- Model card practicamente vacia: sin detalles de arquitectura, entrenamiento ni datos, lo que dificulta la reproducibilidad.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue.
- Cero descargas y cero likes en el momento de la consulta: senal de baja adopcion y escasa validacion por parte de la comunidad.
- Idiomas limitados al chino: no se documenta soporte de castellano ni de otras lenguas, por lo que no es adecuado para productos multilingues.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones publicas, no puede estimarse su tasa de error en tareas factuales.
- Sesgos desconocidos: no se documentan sesgos demograficos, culturales ni linguisticos, un vacio relevante dado el enfoque regional declarado (Taiwan).
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de documentacion obligan a realizar una validacion tecnica y legal propia antes de llevarlo a produccion.
- Inconsistencia entre el nombre (135B) y el modelo base (70B): conviene verificar el numero real de parametros del checkpoint antes de planificar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-135b-1.1-DUS
- Modelo base declarado: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.0-Ultra-70b
- Organizacion en Hugging Face: https://huggingface.co/KRxEspork-JiWu
