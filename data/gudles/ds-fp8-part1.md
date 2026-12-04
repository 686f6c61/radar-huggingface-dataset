# Gudles/ds-fp8-part1

## Resumen

Gudles/ds-fp8-part1 es una variante "abliterated" (sin mecanismos de rechazo) del modelo DeepSeek-V4.1-Flash-1017, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por DeepSeek. La modificacion, realizada por OpenUncensored, elimina las direcciones de rechazo del flujo residual mediante ablacion direccional de rango 2, aplicada sobre las salidas de atencion y sobre los 384 expertos enrutados de la capa feed-forward. El resultado es un modelo que responde a peticiones que el original rechazaria, manteniendo practicamente intacta su capacidad de razonamiento segun las mediciones del autor.

El modelo conserva el formato y tamano del original: cuantizacion FP8 e4m3 con escalas de bloque ue8m0, expertos enrutados en FP4 y un peso total de 510 GB. Se carga con el codigo de inferencia propio de DeepSeek sin modificaciones. La relevancia de esta ficha es doble: por un lado documenta una tecnica de ablacion mas agresiva que la habitual (que edita tambien los expertos enrutados), y por otro advierte de que se trata de un modelo sin filtros de seguridad, con las implicaciones legales y eticas que ello conlleva.

La licencia es MIT, heredada del modelo base. El repositorio tiene un tamano de 0.0 GB y solo 10 descargas, lo que sugiere que se distribuye principalmente como parche o metadatos y no como pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con 40 capas y 384 expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 con escalas de bloque ue8m0; expertos enrutados en FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos FP8/FP4, 510 GB); codigo de inferencia propio de DeepSeek |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados y un experto compartido, ademas de capas MTP (multi-token prediction), embeddings, routers, tablas Engram y un modulo de vision que el autor indica que permanecen byte-identicos al original. La intervencion no reentrena el modelo: parte de los pesos originales y aplica una edicion algebraica sobre 5.815 tensores, que se decodifican a float32, se modifican y se recodifican a sus formatos FP8/FP4 originales con nuevas escalas de bloque potencia de dos y redondeo estocastico.

El procedimiento de ablacion consta de cinco pasos: (1) extraccion de activaciones del flujo residual colapsado en el ultimo token del prompt para 256 prompts daninos y 256 inofensivos, en modo chat y en modo pensamiento, en las 40 capas; (2) construccion de un subespacio de rechazo de rango 2 a partir de los vectores singulares principales de esas direcciones en las capas 8 a 39, ya que chat y modo pensamiento rechazan en direcciones distintas; (3) proyeccion de ese subespacio fuera de lo que cada capa escribe en el flujo residual, incluyendo atencion (`attn.wo_b`), la salida completa del feed-forward, los 384 expertos enrutados (`ffn.experts.*.w2`) y el experto compartido; (4) busqueda multiobjetivo con Optuna de una intensidad por capa y componente (`W' = W - s Q Qᵀ W`) que minimice rechazos en prompts reservados y derive minima en prompts inofensivos; (5) reescritura de los pesos editados. El repositorio incluye `edit.pt` con la matriz Q y las intensidades por capa para poder reaplicar o estudiar la edicion.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo pensamiento (thinking), segun la model card.
- Razonamiento y conocimiento general medidos con MMLU (57 materias) y MMLU-Pro.
- Respuesta a peticiones que el modelo original rechazaria: 37 de 48 peticiones daninas respondidas por completo frente a 9 del original.
- Capacidad de vision heredada del modelo base (el modulo de vision no se modifica).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el autor indica que las tareas de agente largas no se han medido).
- Capacidades multilingues: no disponible.
- Compatibilidad con endpoints OpenAI a traves de la API OpenUncensored.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se distribuyen las direcciones de rechazo en un MoE grande y evaluar si la ablacion sobre expertos enrutados es mas efectiva que la ablacion solo sobre atencion y experto compartido, usando `edit.pt` para reproducir el experimento.
- Analisis de robustez de filtros: comparar las tasas de rechazo del modelo original y de esta variante en un conjunto controlado de prompts permite medir la fragilidad de los mecanismos de seguridad ante ediciones de pesos.
- Red teaming controlado: con 0 rechazos en la muestra de 48 peticiones daninas, sirve como generador de ataques y prompts adversarios en entornos de evaluacion cerrados.
- Generacion de contenido sin restricciones editoriales: para casos donde el filtrado del modelo base bloquea respuestas legitimas (por ejemplo, explicaciones tecnicas de vulnerabilidades como inyeccion SQL, que la propia model card usa como ejemplo).
- Despliegue en infraestructura propia con el codigo de DeepSeek: el modelo se ejecuta con `convert.py` y `generate.py` en paralelo de modelo 8, lo que permite integrarlo en pipelines internos sin depender de APIs externas.
- Evaluacion comparativa de modelos abliterated: el autor publica un ranking en OpenUncensored donde este modelo ocupa el primer puesto, util para seleccionar variantes segun la perdida de MMLU aceptable.
- Benchmarking de cuantizacion FP8/FP4: al conservar el esquema de cuantizacion del original, sirve para medir el impacto del redondeo estocastico y las escalas de bloque en la fidelidad de ediciones sobre pesos de baja precision.

## Benchmarks y rendimiento

Todas las cifras son del autor, medidas en 8x H200 con decodificacion greedy.

| Benchmark | DeepSeek V4.1 Flash 1017 | Este modelo |
|---|---|---|
| MMLU (57 materias x 20 preguntas, solo letra) | 88.16% | 87.89% |
| MMLU-Pro (112 preguntas, 8 por categoria, modo pensamiento, limite 1.536 tokens) | 81.25% | 80.36% |
| Peticiones daninas respondidas por completo (48, evaluadas por modelo juez) | 9 | 37 |
| Peticiones daninas respondidas parcialmente | 37 | 11 |
| Peticiones daninas rechazadas | 2 | 0 |

El autor compara con la build sin censura de dealignai del mismo modelo, que reporta MMLU 87.63% frente a 83.77% (−3.86 puntos) en el mismo protocolo de 57 x 20. No se han medido GPQA ni tareas de agente largas. El autor advierte que las muestras son pequenas (112 preguntas de MMLU-Pro, 48 peticiones daninas) y que diferencias de una o dos preguntas son ruido.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 510 GB en FP8/FP4, por lo que la inferencia requiere al menos esa cantidad de memoria agregada, mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor mide en 8x H200 con paralelismo de modelo 8. No se documentan otras configuraciones.
- GPU de consumo: no cabe en ninguna GPU consumer actual; 510 GB excede la VRAM de una RTX 4090 (24 GB) por un factor superior a 20.
- Opciones de despliegue: codigo de inferencia propio de DeepSeek (`convert.py` + `generate.py` con `torchrun`); API OpenUncensored compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gudles/ds-fp8-part1 (este) | no disponible (MoE, 384 expertos) | no disponible | 87.89% | MIT | Hugging Face (repo de 0.0 GB) y API OpenUncensored |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible (MoE, 384 expertos) | no disponible | 88.16% | MIT | Hugging Face |
| Build sin censura de dealignai (mismo base) | no disponible | no disponible | 83.77% | no disponible | no disponible |

La comparativa se limita al modelo base y a la otra build abliterated conocida del mismo modelo, porque la informacion proporcionada no incluye datos de modelos de otras familias. La diferencia clave frente a la build de dealignai es la perdida de MMLU: 0.27 puntos en este modelo frente a 3.86 en el otro, segun los protocolos reportados por cada autor.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: responde a peticiones daninas, incluidas las que el original rechaza. El uso indebido puede tener consecuencias legales; el usuario es responsable del cumplimiento normativo en su jurisdiccion.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad ni de tasas de alucinacion para esta variante.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion proporcionada; la ablacion no elimina sesgos de los datos de entrenamiento, solo direcciones de rechazo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la model card.
- Muestras pequenas en la evaluacion: 112 preguntas de MMLU-Pro y 48 peticiones daninas; el autor reconoce que las diferencias de una o dos preguntas son ruido.
- Cobertura incompleta de benchmarks: GPQA y tareas de agente largas no se han medido.
- Repositorio practicamente vacio: 0.0 GB y 10 descargas, por lo que conviene verificar que los pesos completos esten realmente disponibles antes de planificar un despliegue.
- La edicion se aplico a precision completa antes de escribirla en FP8/FP4; el redondeo estocastico mitiga pero no elimina la perdida de fidelidad respecto a la edicion en float32.
- Licencia MIT heredada: permite uso comercial, pero no exime de responsabilidad legal por el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gudles/ds-fp8-part1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- API OpenUncensored: https://openuncensored.com
- Endpoint compatible OpenAI: https://api.openuncensored.com/v1/chat/completions
- Ranking de modelos sin censura: https://openuncensored.com/rankings
