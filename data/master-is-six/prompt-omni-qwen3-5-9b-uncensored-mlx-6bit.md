# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una conversion afin de 6 bits con `group_size=64`, pensada para ejecutarse de forma local en equipos con chip de Apple mediante el backend MLX, y verificada con una prueba de carga y decodificacion antes de su publicacion. El modelo es multimodal de tipo imagen-texto-a-texto, segun declara la etiqueta de pipeline, y deriva de la familia Qwen3.5, con 9.409.813.744 parametros totales segun los pesos safetensors.

El modelo base pertenece a la estirpe Qwen3.5 y ha sido sometido a un proceso de "uncensoring" por parte del autor, lo que implica la eliminacion o relajacion de los filtros de rechazo alineados. Esta version MLX 6bit reduce el peso del repositorio a 8,2 GB (7,64 GiB segun la model card), lo que la hace viable en equipos Apple con memoria unificada moderada. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es acotada: se trata de una cuantizacion derivada, no de un modelo original, con cero descargas y cero likes en el momento de la consulta, sin datos de benchmarks publicados y sin informacion sobre idiomas soportados. Buena parte de las especificaciones tecnicas solo pueden inferirse del modelo base o quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5); detalles no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, MLX affine, `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 8,2 GB (7,64 GiB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La etiqueta `qwen3_5` y el pipeline `image-text-to-text` indican que se trata de un transformer multimodal de la familia Qwen3.5, capaz de procesar entradas de imagen y texto. El modelo es una cuantizacion, no un entrenamiento nuevo: la model card describe una conversion a MLX de 6 bits con cuantizacion afin y `group_size=64`, verificada mediante una prueba de carga y decodificacion con `mlx` antes de la subida.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. El sufijo "Uncensored" sugiere que el autor del modelo base elimino o relajo los mecanismos de rechazo, pero no se documenta el procedimiento. Tampoco se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Procesamiento de imagenes junto con texto (pipeline `image-text-to-text`), lo que permite tareas de descripcion, respuesta a preguntas sobre imagenes y dialogos multimodales.
- Ejecucion local en Apple Silicon mediante MLX, con backend compatible con LM Studio, `mlx-vlm`, `mlx-lm` y servidores locales compatibles con la API de OpenAI.
- Integracion con herramientas de terceros: Open WebUI, Claude Code, OpenCode y SillyTavern a traves de un servidor MLX local compatible con OpenAI.
- Comportamiento "uncensored": el modelo base ha relajado los filtros de rechazo, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento (thinking). No disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con `mlx_lm.server` y consumirse desde Open WebUI o SillyTavern, aprovechando la memoria unificada del chip Apple para mantener conversaciones multi-turno sin depender de la nube.
- Analisis de imagenes en local: gracias al pipeline `image-text-to-text`, permite describir capturas, extraer texto de imagenes o responder preguntas sobre fotografias sin enviar datos a servicios externos.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran integrar entrada de imagen y texto en una app macOS pueden usar el modelo como backend via API compatible con OpenAI y sustituirlo despues por un modelo mayor en produccion.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados, comparando respuestas frente al modelo original.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde los filtros de seguridad del modelo base limitarian la salida; adecuado para entornos privados y de un solo usuario.
- Evaluacion de cuantizaciones en Apple Silicon: util para medir el impacto de la cuantizacion 6-bit MLX en calidad y velocidad frente al modelo en precision completa, dentro de un pipeline de pruebas de `mlx-vlm`.
- Despliegue en estaciones de trabajo sin GPU dedicada: equipos Mac con memoria unificada suficiente pueden ejecutar el modelo en local para tareas de asistencia y analisis de documentos con imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 8,2 GB (7,64 GiB en pesos), por lo que se necesita al menos esa cantidad de memoria unificada libre, mas overhead para el contexto y el procesador de vision. Se recomienda un minimo de 16 GB de memoria unificada y, preferiblemente, 24 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (MacBook Pro, Mac Studio, Mac mini con 16 GB o mas).
- Opciones de despliegue: `mlx-vlm`, `mlx-lm`, LM Studio con backend MLX, servidor local compatible con OpenAI (`python -m mlx_lm.server`), Open WebUI, SillyTavern.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9,4 B | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face |
| Prompt-Omni-Qwen3.5-9B-Uncensored (base) | 9,4 B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de la familia Qwen3.5 | no disponible | no disponible | MLX | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparacion se limita al modelo base del que deriva y a la existencia de otras cuantizaciones de la misma familia, sin cifras verificables.

## Limitaciones y advertencias

- Modelo derivado y sin traccion: cero descargas y cero likes en el momento de la consulta, sin benchmarks ni validacion independiente; su calidad y estabilidad no estan contrastadas.
- Naturaleza "uncensored": los filtros de rechazo del modelo base han sido relajados, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o peligroso. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion; como todo modelo generativo, puede producir informacion falsa con aparente seguridad.
- Idiomas: no se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide planificar su uso en tareas de documento largo.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de plataformas y con normativa sobre contenido; conviene revisar el cumplimiento antes de desplegarlo en produccion.
- Dependencia de hardware: solo funciona en Apple Silicon; no es portable a entornos con GPU NVIDIA o servidores x86 convencionales.
- Ausencia de documentacion tecnica: no hay informacion sobre entrenamiento, alineacion, tool calling ni modo de razonamiento, lo que dificulta evaluar su idoneidad para tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
