# furiosa-ai/Qwen3.6-35B-A3B-FP8

## Resumen

Qwen3.6-35B-A3B-FP8 es un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) desarrollado por Qwen y redistribuido por FuriosaAI en formato FP8 para su plataforma de inferencia. Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, combina un codificador visual con un decodificador que alterna atención lineal Gated DeltaNet y atención completa, siguiendo la arquitectura Qwen3.5-MoE.

El modelo resuelve tareas de comprensión visual, razonamiento y llamada a herramientas (function calling) mediante mensajes multimodales al estilo OpenAI. Su relevancia actual radica en que FuriosaAI publica un Furiosa Executable Bundle (FXB) listo para ejecutar sobre su acelerador RNGD, lo que permite desplegar un MoE de 35B en hardware específico de inferencia sin necesidad de recalibrar la cuantización FP8.

La cuantización emplea pesos FP8 estáticos (E4M3, bloques de 128 × 128) y cuantización dinámica de activaciones en tiempo de ejecución (por token y por bloque), sin calibración offline. El modelo base es Qwen/Qwen3.6-35B-A3B-FP8 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (Mixture-of-Experts), `Qwen3_5MoeForConditionalGeneration` |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 estático en pesos (E4M3, bloques 128 × 128) y FP8 dinámico en activaciones (por token / por bloque); KV cache en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 57,2 GB) más Furiosa Executable Bundle (FXB) para RNGD |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5-MoE, un transformer de tipo Mixture-of-Experts que empareja un codificador de visión con un decodificador que combina dos mecanismos de atención: Gated DeltaNet (atención lineal) y atención completa. Esta hibridación busca reducir el coste computacional en secuencias largas manteniendo la capacidad de recuperación de la atención completa. El pipeline declarado es image-text-to-text, con entrada de imagen y texto y salida de texto.

La cuantización FP8 aplica pesos estáticos en formato E4M3 organizados en bloques de 128 × 128 y cuantización dinámica de activaciones en tiempo de ejecución, sin calibración offline de activaciones. Los módulos excluidos por la configuración de cuantización upstream —codificador visual, LM head y routers del MoE— conservan mayor precisión. La caché KV permanece en 16 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto y desactivable por petición mediante `enable_thinking`.
- Comprensión visual: acepta mensajes multimodales al estilo OpenAI con partes de contenido `image_url` junto a texto.
- Llamada a herramientas (function calling) mediante el parser `qwen3_coder` (alias `qwen3_xml`), con formato XML de llamadas a herramienta.
- Separación del razonamiento respecto a la respuesta final mediante el parser `qwen3`, que devuelve el razonamiento en el campo `reasoning` (no estándar en la especificación OpenAI, pero convención extendida).
- Soporte de agentes y razonamiento multi-paso a través del modo de pensamiento y del tool calling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada multimodal: URL remota `http://`/`https://`, URL base64 `data:` o ruta local `file://` (esta última requiere el flag `--allowed-local-media-path`).
- En Furiosa-LLM se sirven actualmente entradas de texto e imagen.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, fotos de producto o documentos escaneados, combinando comprensión visual con generación de texto y tool calling para consultar sistemas internos.
- Automatización de soporte técnico con imágenes: análisis de capturas de error o diagramas enviados por el usuario y generación de respuestas con pasos de resolución, aprovechando el modo de pensamiento para razonamiento multi-paso.
- Generación de código asistida por herramientas: el soporte de function calling con el parser `qwen3_coder` permite integrar el modelo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas (ejecución de tests, consulta de repositorios).
- Agentes autónomos de extracción de información: procesamiento de documentos e imágenes para extraer datos estructurados y llamar a APIs de destino, con el razonamiento separado del resultado final para trazabilidad.
- Despliegue en infraestructura FuriosaAI RNGD: organizaciones con aceleradores RNGD pueden servir el modelo con el FXB incluido y el servidor `furiosa-llm`, con API compatible con OpenAI y tensor-parallel de 16 PEs en dos tarjetas.
- Evaluación comparativa de cuantización FP8: investigadores pueden medir la degradación de calidad del FP8 dinámico frente al modelo en mayor precisión usando el mismo pipeline de inferencia.
- Moderación y análisis de contenido visual: clasificación y descripción de imágenes en flujos de revisión, con la opción de desactivar el modo de pensamiento para reducir latencia en tareas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 57,2 GB en safetensors; el tamaño real de pesos en FP8 no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El soporte documentado es específico para FuriosaAI RNGD, con tensor-parallel de 16 PEs que se mapea a dos tarjetas RNGD (8 PEs por tarjeta).
- ¿Cabe en GPU de consumo? No disponible; no se documenta soporte en GPU consumer.
- Opciones de despliegue: Furiosa-LLM sobre RNGD (con `furiosa-llm serve` y API compatible con OpenAI). El modelo base también es ejecutable en vLLM, SGLang y Transformers según la model card upstream.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-FP8 (FuriosaAI) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face, FXB para RNGD |
| Qwen/Qwen3.6-35B-A3B-FP8 (upstream) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face, vLLM/SGLang/Transformers |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo upstream del que deriva: misma arquitectura, mismos parámetros y misma licencia, diferenciándose en que el repositorio de FuriosaAI añade el Furiosa Executable Bundle y la integración con Furiosa-LLM y RNGD.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; el modo de pensamiento puede mitigar parcialmente errores de razonamiento, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, por lo que no se puede garantizar cobertura multilingüe ni ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo upstream y de Furiosa-LLM.
- El campo `reasoning` no forma parte de la especificación OpenAI; acceder a él cuando la respuesta no contiene razonamiento lanza `AttributeError`, lo que exige manejo defensivo en producción.
- El despliegue documentado requiere hardware FuriosaAI RNGD (dos tarjetas, 16 PEs); para otros frameworks hay que remitirse a la model card upstream.
- En Furiosa-LLM solo se sirven entradas de texto e imagen; no se documentan otras modalidades.
- La cuantización FP8 excluye codificador visual, LM head y routers del MoE, que mantienen mayor precisión; el impacto de la cuantización en calidad no está medido en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Qwen3.6-35B-A3B-FP8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Licencia del modelo upstream: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8/blob/main/LICENSE
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Plataforma FuriosaAI RNGD: https://furiosa.ai
