# elysey/Muse-Glimmer-1.5-Abliterated-BF16

## Resumen

Muse-Glimmer-1.5-Abliterated-BF16 es una variante del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario elysey en diciembre de 2026. Se trata de un fine-tune de tipo "abliterated": se han extraido las direcciones de rechazo (refusal) mediante SVD multidireccional sobre activaciones pareadas de prompts daninos e inofensivos, y se han ablatado del residual stream de las capas intermedias y tardias (22-24 y 37-49). El resultado es un modelo con la misma arquitectura y capacidades que el base, pero con la tendencia a rechazar peticiones reducida.

El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y conserva intactos el encoder de vision, los embeddings, el tokenizador, la plantilla de chat y la configuracion del procesador del modelo original. Los pesos se distribuyen en 30 shards de safetensors en BF16, con unos 29.800 millones de parametros y un tamano de repositorio de 59,6 GB. Su relevancia radica en que ofrece una alternativa sin filtros de rechazo sobre una arquitectura multimodal de ~30B, aunque con las advertencias de seguridad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (30 shards, ~59,6 GB) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base, mas alla de identificarlo como un modelo multimodal de tipo image-text-to-text con soporte nativo en `transformers >= 5.15` mediante la clase `AutoModelForImageTextToText`. Lo que si se documenta es el proceso de modificacion: la extraccion de direcciones de rechazo a partir de activaciones de pares de prompts daninos/inofensivos, aplicando SVD multidireccional por capa, y la posterior ablacion de esas direcciones en el residual stream de las capas 22-24 y 37-49. No se realizo reentrenamiento adicional ni cambios en el encoder de vision, embeddings, tokenizador, plantilla de chat o configuracion del procesador.

No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat propia.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Capacidad de razonamiento multiuso heredada del modelo base (no se detallan tareas concretas ni benchmarks).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking u otras capacidades especiales: no disponible.
- Comportamiento "uncensored": la ablacion de direcciones de rechazo reduce la probabilidad de negarse a responder peticiones, segun la descripcion del autor.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como afecta la ablacion de direcciones de rechazo a las respuestas del modelo base, comparando pares de prompts entre ambas versiones.
- Evaluacion de robustez de filtros: permite analizar que tipos de peticiones dejan de ser rechazadas tras la ablacion y disenar contramedidas o filtros externos.
- Descripcion de imagenes en entornos controlados: al heredar el pipeline image-text-to-text, puede generar descripciones de imagenes en entornos de investigacion donde no se requieran filtros de contenido.
- Generacion de codigo y asistencia tecnica: en escenarios de desarrollo donde se quiere evitar rechazos por politicas del modelo base, aunque requiere validacion humana del output.
- Analisis de contenido sensible en moderacion: uso interno para generar ejemplos de texto que alimenten clasificadores de contenido danino, siempre en entornos aislados.
- Fine-tuning posterior: al estar en BF16 y con licencia Apache 2.0, sirve como punto de partida para ajustes especificos en dominios donde el rechazo del modelo base sea un obstaculo.
- Experimentacion con modelos multimodales de ~30B: referencia para comparar el efecto de la ablacion en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B parametros x 2 bytes), mas overhead de activaciones y KV cache. No cabe en una GPU consumer de gama alta individual; requiere al menos 2 x 80 GB (A100/H100) o cuantizacion en formatos como 8-bit o 4-bit para reducir huella.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con `device_map="auto"`.
- Cabe en GPU consumer: en BF16 no en RTX 4090 (24 GB) ni similares; solo con cuantizacion agresiva (no documentada en el repo) y aun asi con limitaciones.
- Opciones de despliegue: `transformers` (>= 5.15, segun la model card) con `AutoProcessor` y `AutoModelForImageTextToText`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF en el repo, llama.cpp/Ollama no estarian soportados de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-Abliterated-BF16 | ~29,8B | no disponible | imagen-texto | Apache 2.0 | Variante abliterated del base |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | imagen-texto | Apache 2.0 (segun se indica) | Modelo base sin ablacion |
| Otros modelos de ~30B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La ablacion de direcciones de rechazo elimina parcialmente los mecanismos de seguridad del modelo base, lo que aumenta el riesgo de generar contenido danino, ilegal o no seguro sin advertencia.
- Riesgo de alucinacion no cuantificado; al ser un modelo multimodal, puede inventar detalles de imagenes o texto.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin informacion sobre su dataset, los sesgos del original persisten.
- No se especifican idiomas soportados; el rendimiento fuera del idioma principal del base es incierto.
- La licencia Apache 2.0 se hereda del base, pero el uso comercial de una variante abliterated puede conllevar riesgos legales y de reputacion; se recomienda revision legal antes de produccion.
- No hay benchmarks publicados que permitan verificar que la ablacion no degrade capacidades generales (razonamiento, vision, codigo).
- Requiere `transformers >= 5.15`; versiones anteriores no soportan la arquitectura de forma nativa.
- El repo pesa 59,6 GB en 30 shards, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados.
- No se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que el despliegue en hardware consumer no es directo.

## Enlaces

- Hugging Face: https://huggingface.co/elysey/Muse-Glimmer-1.5-Abliterated-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- Perfil de X del autor: https://x.com/elysey_
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
