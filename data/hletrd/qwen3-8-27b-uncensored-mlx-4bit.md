# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo del modelo base atenuadas, orientada a inferencia local en hardware Apple Silicon mediante el framework MLX. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva capacidades de vision y entrada multimodal.

El modelo base pertenece a la familia Qwen3.8, con 27.000 millones de parametros nominales segun el identificador, y la cuantizacion a 4 bits reduce el repositorio a 17,7 GB, lo que facilita su ejecucion en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con M-series Max/Ultra). La relevancia actual radica en que permite desplegar un modelo multimodal de gran tamano en local sin dependencia de APIs en la nube, con la contrapartida de que las modificaciones de tipo abliteration alteran el comportamiento de seguridad del modelo original.

La ficha se basa exclusivamente en los metadatos publicados en Hugging Face. No se dispone de model card detallada ni de informacion sobre datos de entrenamiento, benchmarks o configuracion de inferencia, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) segun pipeline declarado; detalles de arquitectura interna no disponibles |
| Parametros totales | 27B nominales segun el identificador del modelo; el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos a partir de el |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); otras cuantizaciones no disponibles en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 17,7 GB |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo deriva de Qwen/Qwen3.8-27B mediante cuantizacion a 4 bits para MLX y modificaciones de tipo abliterated/uncensored. El pipeline image-text-to-text confirma que acepta imagen y texto como entrada, pero no se publican detalles sobre la arquitectura interna (atencion, atencion lineal, regimen MoE), el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras).

Respecto al proceso de modificacion, el tag "abliterated" sugiere la eliminacion o atenuacion de la direccion de rechazo en los pesos, tecnica habitual para producir variantes sin censura. No hay documentacion que especifique el metodo exacto aplicado, el regimen de cuantizacion (por ejemplo, grupo de cuantizacion) ni si se realizo algun ajuste posterior a la cuantizacion. Tampoco se detalla como afecta la cuantizacion a la rama de vision del modelo multimodal.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational".
- Procesamiento multimodal de imagen y texto (image-text-to-text), lo que permite describir imagenes, responder preguntas sobre contenido visual y tareas de VQA.
- Comportamiento "uncensored": las barreras de rechazo del modelo base estan atenuadas, lo que amplia el rango de respuestas aceptadas.
- Ejecucion optimizada en Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo de razonamiento (etiquetas think), audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse en equipos con memoria unificada mediante MLX, lo que permite mantener conversaciones privadas sin enviar datos a servicios externos; es adecuado por su tamano de 27B nominales y su cuantizacion a 4 bits, aunque la longitud de contexto no esta documentada.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text, permite extraer informacion de capturas, diagramas o fotos en flujos locales de automatizacion documental.
- Experimentacion en investigacion sobre seguridad y alineacion: una variante abliterated es util para estudiar como se comportan los modelos al eliminar direcciones de rechazo, comparando respuestas con el modelo base Qwen/Qwen3.8-27B.
- Prototipado de aplicaciones multimodales sin conectividad: desarrolladores que necesitan un VLM offline en portatiles Mac pueden integrar el modelo en aplicaciones de escritorio o scripts locales.
- Generacion de descripciones y etiquetado de imagenes en lotes: el modelo puede procesar colecciones de imagenes localmente para tareas de anotacion automatica, sujeto a la capacidad de contexto no documentada.
- Escenarios creativos y de escritura sin restricciones de contenido: la variante uncensored es adecuada para tareas de ficcion o generacion creativa donde el modelo base aplicaria rechazos; requiere revision humana por la ausencia de salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada; el repo ocupa 17,7 GB en pesos de 4 bits, por lo que se necesita memoria suficiente para los pesos mas la cache KV, cuyo tamano depende de un contexto no documentado.
- GPU recomendadas: no disponibles; el formato MLX esta orientado a Apple Silicon (chips M-series), no a GPUs NVIDIA.
- Cabe en consumer GPU: no aplica directamente al formato MLX; en Apple Silicon se requiere un equipo con memoria unificada de al menos el tamano del repo mas margen para cache y sistema (orden de 24-32 GB o superior como referencia practica, no confirmada por el autor).
- Opciones de despliegue: framework MLX (libreria declarada); el uso con vLLM, llama.cpp, Ollama o TGI no esta disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | 27B nominales, 4 bits | no disponible | MLX safetensors | Apache 2.0 | Gated, 765 descargas |
| Qwen/Qwen3.8-27B (modelo base) | 27B nominales | no disponible | safetensors | no disponible en esta ficha | Referenciado como base_model |
| Otras variantes abliterated de la familia Qwen3.8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas. La unica comparacion fiable es con el modelo base: misma arquitectura declarada, cuantizacion a 4 bits y comportamiento sin censura.

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, el modelo elimina o reduce las salvaguardas del modelo base; puede generar contenido que el original rechazaria. No es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; la cuantizacion a 4 bits puede degradar la precision respecto al modelo base en tareas sensibles.
- Sesgos conocidos: no disponibles; al proceder de un modelo base no documentado en esta ficha, se heredan los sesgos del mismo.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion uncensored no esta avalada por el autor original del modelo base; el usuario asume la responsabilidad del uso.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del identificador.
- Formato exclusivo MLX: no es directamente utilizable en ecosistemas CUDA sin conversion de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
