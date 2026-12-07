# ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ik-llama-GGUF es una cuantizacion en formato GGUF, generada con la herramienta ik_llama e imatrix, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de una variante "abliterated" (sin censura) del modelo Qwen4 de Alibaba, con arquitectura Mixture of Experts (MoE) de 35B parametros nominales y aproximadamente 3B parametros activos por token, tal y como indica el sufijo A3B. El autor de la publicacion es ji-farthing, que actua como empaquetador y cuantizador, no como entrenador del modelo base.

El interes de esta ficha reside en dos aspectos: por un lado, ofrece pesos en GGUF optimizados para ik_llama.cpp, lo que permite ejecutar un MoE de gran tamano en hardware de consumo gracias a su baja activacion de parametros; por otro lado, la variante "uncensored" elimina los rechazos alineados del modelo original, lo que la hace util para investigacion sobre alineamiento, red teaming y generacion sin filtros, pero tambien conlleva riesgos importantes de uso.

El repositorio es de acceso restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base original de Qwen, ya que la cadena de derivacion puede imponer restricciones adicionales. El tamano del repositorio (207,7 GB) sugiere que incluye multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Multiples niveles GGUF generados con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (optimizado para ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts, con 56.376.690.560 parametros totales y aproximadamente 3B activos por token. Esta configuracion permite un throughput elevado en inferencia, ya que solo se computa una fraccion de los expertos en cada paso. El modelo base Qwen4-35B-A3B-Uncensored procede de OpenUncensored, que a su vez deriva del Qwen4 original de Alibaba; la variante "uncensored" se ha obtenido mediante tecnicas de abliteration, que eliminan direcciones de activacion asociadas al rechazo de peticiones.

La cuantizacion de esta publicacion se ha realizado con ik_llama e imatrix. ik_llama.cpp es un fork de llama.cpp optimizado para CPU y para arquitecturas MoE, con mejoras de rendimiento en decodificacion. imatrix (importance matrix) es una tecnica de cuantizacion consciente de la importancia de los pesos, que calibra la cuantizacion usando estadisticas de activacion sobre un corpus, lo que reduce la perdida de calidad frente a cuantizaciones ingenuas. El tag "mtp" sugiere soporte de Multi-Token Prediction, una tecnica de decodificacion especulativa que acelera la generacion prediciendo varios tokens por paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con el tag "conversational" en la model card.
- Razonamiento y generacion de codigo heredados del modelo Qwen4 base (capacidades concretas no documentadas en la informacion disponible).
- Generacion sin censura: la variante abliterated elimina los rechazos alineados, permitiendo respuestas sobre temas que el modelo original declinaria.
- Soporte de decodificacion acelerada mediante Multi-Token Prediction (tag mtp).
- Inferencia optimizada para CPU y entornos con poca VRAM gracias al formato GGUF y a ik_llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en servicios tipo API.
- Modelo solo texto (tag text-only): no procesa imagenes ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: comparar las respuestas del modelo sin censura frente al Qwen4 original para estudiar que comportamientos se eliminan con la abliteration y como afecta a la coherencia general. Es adecuado porque permite reproducir el efecto de la intervencion sobre las activaciones.
- Red teaming y evaluacion de seguridad: generar respuestas que un modelo alineado rechazaria para construir conjuntos de datos de prueba de filtros y clasificadores de contenido. La ausencia de rechazos facilita obtener muestras negativas.
- Despliegue en CPU o hardware modesto: al ser un MoE con 3B parametros activos en GGUF, puede ejecutarse en servidores sin GPU o con GPU de gama media, usando ik_llama.cpp para aprovechar las optimizaciones especificas del fork.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue a continuar, con contexto conversacional multi-turno.
- Prototipado de asistentes conversacionales autoalojados: el tag endpoints_compatible permite montar un endpoint compatible con la API de OpenAI sobre ik_llama.cpp y usarlo como backend de pruebas en local.
- Experimentacion con decodificacion especulativa: el soporte de Multi-Token Prediction permite medir ganancias de throughput en escenarios de generacion larga sobre CPU.
- Fine-tuning posterior sobre la variante sin censura: partir de estos pesos como base para ajustes especificos de dominio donde se requiera evitar rechazos, aunque el formato GGUF no es el ideal para entrenamiento y habria que recurrir al modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se detallan los niveles de cuantizacion. Como referencia, un MoE de 56B parametros totales en cuantizaciones de 4 bits suele ocupar del orden de 30-40 GB, y en 2-3 bits puede bajar a 15-25 GB; estas cifras son estimaciones orientativas, no datos de la model card.
- GPU recomendadas: no disponibles. Para cuantizaciones altas se requeririan GPUs con 24 GB o mas (RTX 3090/4090, A100, H100); para cuantizaciones bajas podria caber en GPUs de 12-16 GB.
- Consumer GPU: probablemente viable en RTX 4090 (24 GB) con cuantizaciones medias o bajas, y en GPUs de 16 GB con cuantizaciones agresivas; no confirmado por el autor.
- Opciones de despliegue: ik_llama.cpp (objetivo principal), llama.cpp, y potencialmente Ollama si soporta el formato; vLLM y TGI no estan indicados para GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles. El tag mtp sugiere mejoras por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ik-llama-GGUF (este) | 56,4B | ~3B | no disponible | apache-2.0 | GGUF | Gated en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 56,4B | ~3B | no disponible | no disponible | safetensors | HF |
| Qwen4 original (Alibaba) | no disponible | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos alineados, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas y datos; la abliteration puede ademas reducir la calibracion en temas sensibles.
- Licencia: aunque se declara apache-2.0, la cadena de derivacion desde Qwen4 puede imponer condiciones adicionales; verificar los terminos del modelo base original antes de uso comercial.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones, lo que limita la distribucion automatica en pipelines.
- Solo texto: no soporta vision ni audio.
- Idiomas: no documentados; el rendimiento multilingue no esta garantizado mas alla del modelo base.
- Formato GGUF: no adecuado para fine-tuning directo; para entrenamiento habria que usar el modelo base en safetensors.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la perdida de calidad introducida por la cuantizacion imatrix en este repositorio concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- ik_llama.cpp (repositorio del fork): no disponible en la informacion proporcionada
- Paper o blog de Qwen4: no disponible en la informacion proporcionada
