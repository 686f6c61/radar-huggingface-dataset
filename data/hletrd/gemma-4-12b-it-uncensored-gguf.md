# hletrd/gemma-4-12B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-GGUF` es una cuantizacion en formato GGUF de una variante "abliterated" (sin las capas de rechazo alineadas) del modelo Google `gemma-4-12B-it`. Lo publica el usuario `hletrd` el 18 de diciembre de 2026 y esta pensado para ejecutarse en llama.cpp y en cualquier runtime compatible con GGUF, incluyendo despliegues en local y en entornos autoalojados con restricciones de contenido relajadas.

El modelo base es un transformer de 11.907.350.576 parametros (unos 11,9B) con pipeline declarado `any-to-any` y tags que indican capacidades conversacionales. La cuantizacion se ha generado con tecnicas de imatrix, y el repo ocupa 77,6 GB, lo que sugiere la presencia de varios niveles de cuantizacion simultaneos (desde altos hasta bajos) para distintos perfiles de memoria.

Es relevante ahora porque combina dos factores poco habituales: por un lado, el modelo base `gemma-4-12B-it` está gated en Hugging Face, de modo que esta es una de las pocas vias de acceso publico al modelo; por otro, la variante abliterated elimina parte de los mecanismos de rechazo del modelo original, algo buscado por desarrolladores que necesitan alineacion laxa en aplicaciones de rol, generacion creativa o investigacion adversarial. Con 21.714 descargas en apenas 11 dias desde su publicacion, es una de las cuantizaciones comunitarias mas descargadas de esta familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), variante "abliterated" |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles (repo de 77,6 GB sugiere Q2 a Q8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4, con 11.907.350.576 parametros en pesos completos y aproximadamente 12B nominales. La variante `-Uncensored-` es una abliterated: se han modificado los pesos en las direcciones de activacion responsables del rechazo, tipicamente mediante ortogonalizacion de la direccion de rechazo en las capas de atencion y MLP. Esta tecnica se aplica sobre el checkpoint instruct (`gemma-4-12B-it`), no sobre el modelo preentrenado.

La cuantizacion usa imatrix (importance matrix), lo que permite asignar menos bits a capas con menor impacto en la perplexidad y reducir la degradacion frente a una cuantizacion uniforme. En la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base; esos datos deberian consultarse en la model card original de `google/gemma-4-12B-it`.

No se documentan innovaciones tecnicas adicionales propias de esta publicacion (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades "any-to-any" declaradas en el pipeline; en la informacion disponible no se detalla que modalidades concretas soporta.
- Razonamiento y generacion de codigo: esperables por tratarse de Gemma 4 instruct, aunque no hay benchmarks publicados que lo confirmen para esta variante.
- Soporte de tool calling / function calling: no disponible como dato verificado; el modelo base Gemma 4 lo incluye pero la cuantizacion GGUF puede perder fiabilidad en el formato de llamada a funciones.
- Conocimiento multilingue: no disponible; Gemma 4 es multilingue pero la lista de idiomas no esta publicada en esta ficha.
- Alineacion relajada: la variante uncensored reduce la probabilidad de respuestas de rechazo ante peticiones sensibles, lo que la hace util para generacion creativa sin filtros y para investigacion sobre seguridad de modelos.
- Modo thinking / etiquetas think: no disponible en la informacion proporcionada. En caso de existir, conviene verificar si el template GGUF las conserva.

## Casos de uso

- Escritura creativa y ficcion sin filtros: el modelo abliterated responde a peticiones de contenido sensible (violencia en narrativa, temas adultos, personajes moralmente ambiguos) sin los rechazos habituales del modelo instruct original. Util para autores que necesitan dialogos crudos y escenas violentas o moralmente grises.
- Investigacion en seguridad de LLMs (red teaming): permite evaluar hasta que punto un modelo abliterated mantiene coherencia y capacidad de razonamiento tras eliminar la direccion de rechazo, como linea base en estudios de alineacion.
- Despliegue local en estacion de trabajo: al ser GGUF cuantizado en multiples niveles, puede cargarse en llama.cpp con cuantizaciones bajas (Q4) sobre GPU consumer y con cuantizaciones altas (Q8) sobre GPUs de 24 GB o mas.
- Generacion de codigo en pipelines internos: 12B parametros es un tamano adecuado para autocompletado y generacion explicada de codigo en proyectos donde no se quiere depender de APIs externas. La licencia Apache 2.0 permite uso comercial sin friccion.
- Asistente conversacional sin censura para entornos de atencion al cliente muy verticales (por ejemplo, salud mental o asesoramiento legal informativo), donde el rechazo automatico del modelo instruct resulta contraproducente.
- Experimentacion con agentes y tool calling: si el modelo base soporta function calling y la cuantizacion lo preserva, puede usarse como cerebro de agentes locales en entornos aislados; conviene validar el formato de llamada antes de produccion.
- Traduccion y generacion multilingue en local: Gemma 4 tiene cobertura multilingue amplia; a falta de listado verificado, el modelo sirve para traduccion entre idiomas europeos en entornos autoalojados con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay MMLU, HumanEval, GSM8K ni evaluaciones especificas de esta variante abliterated. El repo no incluye comparacion cuantitativa frente a `google/gemma-4-12B-it` ni frente a otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar overhead del runtime):
  - Q4_K_M: aproximadamente 7-8 GB.
  - Q5_K_M: aproximadamente 8-9 GB.
  - Q6_K: aproximadamente 10 GB.
  - Q8_0: aproximadamente 12-13 GB.
  - FP16: aproximadamente 24 GB.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4070 Ti 12 GB o similares para Q4/Q5; RTX 4090 24 GB para Q8 y contexto largo.
  - Profesional: A100 40/80 GB, H100, L40S si se necesita FP16 o lotes grandes.
- Cabe en GPU consumer si y en cuales: si, en RTX 3060 12 GB (Q4/Q5), RTX 4060 Ti 16 GB, RTX 4070/4080/4090, y en equipos Apple Silicon con 16 GB unificados o mas.
- Opciones de despliegue: llama.cpp (referencia del formato), Ollama, LM Studio, text-generation-webui y servidores GGUF compatibles; el tag `endpoints_compatible` sugiere que tambien puede servirse via infraestructura tipo Hugging Face Inference Endpoints con runtime GGUF.
- Latencia y throughput estimados: no disponibles. Las cifras dependen del motor, la GPU y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-GGUF` | 11,9B | no disponible | Apache 2.0 | GGUF, gated |
| `google/gemma-4-12B-it` | 12B | no disponible | Gemma Terms / Apache 2.0 (segun family) | Gated |
| Cuantizaciones GGUF no abliterated de `gemma-4-12B-it` | 12B | no disponible | Apache 2.0 | Publicas |
| Otras variantes abliterated de modelos 12-14B (por ejemplo, familias Qwen o Llama) | 12-14B | no disponible | Apache 2.0 o community | Publicas |

Los datos concretos de rendimiento no estan disponibles para esta variante, por lo que la comparativa se limita a licencia, disponibilidad y tamano.

## Limitaciones y advertencias

- Al tratarse de una variante abliterated, las salvaguardas de seguridad estan reducidas; no es adecuado para despliegues publicos sin moderacion adicional, especialmente en aplicaciones con usuarios vulnerables o generacion de contenido potencialmente danino.
- El proceso de abliteration puede degradar ligeramente el rendimiento en tareas de razonamiento, codigo y matematicas; no hay benchmarks para confirmarlo.
- La cuantizacion GGUF (especialmente en niveles bajos) degrada la calidad frente a FP16; los niveles Q2/Q3 pueden perder fiabilidad en tool calling y structured output.
- No hay narracion de sesgos ni datos de evaluacion de sesgo para esta variante.
- Riesgo de alucinacion: como cualquier LLM de 12B, genera afirmaciones plausibles pero falsas sin aviso; la abliteration puede aumentar la confianza en respuestas incorrectas al reducir los mecanismos de rechazo.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero el modelo base `google/gemma-4-12B-it` puede tener sus propios terminos de uso que conviene verificar antes de un despliegue productivo.
- El acceso esta restringido (gated) en Hugging Face: hay que aceptar condiciones en el Hub para descargar el modelo.
- No se ha publicado la longitud de contexto ni la lista de idiomas soportados, por lo que su uso multilingue o en conversaciones largas debe validarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper relacionado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
- Runtime GGUF/llama.cpp: https://github.com/ggerganov/llama.cpp
