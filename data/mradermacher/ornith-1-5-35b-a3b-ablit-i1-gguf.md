# mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF

## Resumen

Ornith-1.5-35B-A3B-ablit-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir de `peelsa/Ornith-1.5-35B-A3B-ablit`, un modelo conversacional de tipo mixture-of-experts (MoE) con 35.505.251.456 parametros totales y 3.000 millones de parametros activos, segun la nomenclatura A3B. La variante "ablit" indica que el modelo base ha sido sometido a un proceso de abliteration, una tecnica que elimina direcciones doctrinales de los pesos para reducir los rechazos del modelo (capacidad de negarse a ejecutar peticiones), lo que lo hace interesante para aplicaciones que requieren baja tasa de negativas.

El modelo base y las cuantizaciones comparten licencia MIT y estan orientados principalmente al idioma ingles. Este repositorio no contiene los pesos originales en alta precision, sino un conjunto de ficheros GGUF optimizados para inferencia en llama.cpp y clientes compatibles, generados con matrices de importancia (imatrix/i1) para preservar la calidad a tasas de compresion altas.

La relevancia de esta ficha radica en que estas cuantizaciones permiten ejecutar un MoE de 35.000 millones de parametros en hardware de consumo o en GPUs con VRAM limitada, manteniendo un coste de activacion equivalente al de un modelo de 3.000 millones de parametros. Todo ello con licencia permisiva y sin necesidad de infraestructura a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformador; tipo exacto de capas no disponible |
| Parametros totales | 35.505.251.456 (35,5 mil millones) |
| Parametros activos | 3.000 millones (orientativo, segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K (13,4 GB), i1-IQ3_M (15,9 GB), entre otras cuantizaciones imatrix listadas; estaticas en el repositorio de cuantizaciones estaticas |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizacion para llama.cpp); repositorio base en formato Hugging Face (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamanio. La model card no proporciona detalles sobre el numero de expertos, el numero de capas, el mecanismo de enrutamiento ni la dimension del estado oculto.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, la presencia de etapas de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La unica informacion tecnica adicional es que el modelo ha sido objeto de abliteration, un procedimiento de edicion de pesos que proyecta fuera del espacio de representaciones la direccion asociada al rechazo conversacional. Las cuantizaciones de este repositorio aplican matrices de importancia (imatrix) de tipo i1, generadas para preservar mejor el rendimiento en comparacion con cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con fine-tuning orientado a dialogos (etiqueta conversational).
- Razonamiento de un solo paso y multi-turno, con contexto conversacional.
- Soporte de cuantizacion GGUF para ejecucion local en llama.cpp, Ollama y clientes compatibles.
- Capacidad de ajuste de rechazos mediante abliteration, util para dominios donde el modelo debe responder a peticiones que un modelo alineado podria denegar.
- Posible capacidad multimodal: la model card indica "This is a vision model - mmproj files (if any) will be in the static repository", lo que sugiere soporte de vision en el modelo base, aunque no se confirma ni se detalla.
- No se documenta soporte explicito de tool calling, function calling, agentes, razonamiento de multiples pasos con planificacion, ni capacidades de audio.
- No se documenta un modo de razonamiento o etiquetas think.

## Casos de uso

- Asistente conversacional en ingles desplegado en local: al ser un MoE con 3.000 millones de parametros activos y cuantizaciones desde 13,4 GB, permite ejecutar dialogos multi-turno en una GPU de consumo, evitando el coste de API externa.
- Investigacion sobre alineacion y edicion de pesos: la variante abliterated sirve para estudiar el efecto de la eliminacion de direcciones de rechazo sobre el comportamiento y la calidad del modelo en tareas sensibles.
- Generacion de texto en entornos con restricciones de privacidad: los ficheros GGUF permiten inferencia completamente local, sin enviar datos a servicios externos.
- Prototipado de agentes conversacionales con licencia MIT: al ser permisiva, se puede integrar en productos comerciales sin royalties, aunque sin soporte documentado de tool calling.
- Experimentacion con cuantizacion i1 y matrices de importancia: el repositorio incluye el fichero imatrix (0,5 GB) para generar cuantizaciones propias con tamanios y calidades adaptados al hardware.
- Evaluacion comparativa de MoE con cuantizaciones bajas (Q2_K, IQ3_M): util para medir la degradacion de calidad en modelos con activacion reducida frente a modelos densos de tamanio similar.
- Base para fine-tuning en ingles sobre dominios concretos, partiendo del modelo base en transformers y cuantizando posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,4 GB (i1-Q2_K) y 15,9 GB (i1-IQ3_M) solo para los pesos; hay que aniadir la memoria para el contexto KV, que depende de la longitud de contexto (no disponible) y de la arquitectura.
- GPU recomendadas: una GPU con 16-24 GB de VRAM (RTX 4080, RTX 4090, RTX 3090) puede ejecutar las cuantizaciones i1-IQ3_M e i1-Q2_K con contexto moderado. GPUs de 24 GB o superiores (A6000, A100 de 40/80 GB) ofrecen mayor margen para contexto largo y lotes.
- GPU de consumo: si, cabe en GPUs de consumo de 24 GB y, con cuantizaciones i1-Q2_K, en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier cliente compatible con GGUF; el repositorio base usa la libreria transformers.
- Latencia y throughput: no disponibles; al ser un MoE con 3.000 millones de parametros activos, el coste por token es reducido respecto a un denso de 35.000 millones, pero no hay mediciones publicadas.
- Tamano total del repositorio: 49,9 GB, lo que incluye todas las variantes de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ablit-i1-GGUF | 35,5B (MoE) | ~3B | no disponible | MIT | GGUF en Hugging Face |
| peelsa/Ornith-1.5-35B-A3B-ablit (base) | 35,5B (MoE) | ~3B | no disponible | MIT | Repositorio original |
| mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF (estaticas) | 35,5B (MoE) | ~3B | no disponible | MIT | GGUF estaticos |
| Modelos MoE de ~35B en el ecosistema (Mixtral 8x7B, Qwen MoE) | 35-47B | 12-14B | variable | variable | no disponible para comparacion directa por escasez de datos |

La comparativa se limita a las variantes directamente relacionadas. No se dispone de benchmarks publicados que permitan comparar el rendimiento de Ornith-1.5-35B-A3B-ablit con alternativas tipo Mixtral o Qwen MoE. La diferencia principal con la variante estatica es el uso de matrices de importancia (i1), que suele ofrecer mejor calidad por byte en cuantizaciones bajas.

## Limitaciones y advertencias

- Solo soporta ingles oficialmente; el rendimiento en castellano u otros idiomas no esta documentado y puede ser degradado.
- La abliteration elimina parcialmente los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o sensible y requiere filtrado adicional en produccion.
- No hay datos sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia MIT permite uso comercial, pero el autor del modelo base no ofrece garantias ni soporte.
- No se documenta la longitud de contexto; planificar despliegues con contexto largo sin validar antes el comportamiento.
- Las cuantizaciones i1-Q2_K e i1-IQ3_M son de baja precision: la calidad puede degradarse en tareas de razonamiento o codigo frente al modelo en alta precision.
- La posible capacidad multimodal (vision) no esta detallada; los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas, no en este.
- No se documenta soporte de tool calling, agentes ni razonamiento estructurado; no asumir estas capacidades en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Modelo base: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
