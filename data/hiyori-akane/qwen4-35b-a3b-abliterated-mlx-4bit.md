# hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-4bit es una cuantizacion comunitaria en formato MLX de 4 bits del modelo base Qwen/Qwen4-35B-A3B, desarrollada por el usuario hiyori-akane. Se trata de una variante "abliterated" (sin censura o uncensored) del modelo, es decir, se ha modificado el comportamiento de rechazo del modelo base para reducir las negativas ante determinadas peticiones. El modelo esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen y, por su nomenclatura, presenta una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, lo que ofrece un equilibrio entre capacidad y eficiencia computacional. El pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal (imagen y texto) ademas de generacion conversacional. Los idiomas declarados son japones (ja) e ingles (en).

La relevancia de esta ficha reside en que combina varias caracteristicas poco comunes en un solo artefacto: cuantizacion 4-bit para MLX (pensada para portatiles y sobremesas Mac), naturaleza "abliterated" para usos que requieren ausencia de filtrado editorial, y un modelo base MoE moderno. El acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo declarado qwen4_moe |
| Parametros totales | 35B (por denominacion del modelo) |
| Parametros activos | 3B (por denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Notas adicionales de la metadata: tamano del repositorio 32.1 GB; libreria MLX; pipeline image-text-to-text; acceso restringido (gated); id de autor hiyori-akane; creado el 2026-12-06 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen4_moe y la nomenclatura 35B-A3B, que indica un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. No se proporcionan datos sobre el numero de expertos, la longitud de contexto nativa, ni la composicion del dataset de entrenamiento del modelo base.

Tampoco se documenta el proceso de "abliteration": la metadata solo incluye la etiqueta abliterated y uncensored, sin especificar la tecnica concreta aplicada (por ejemplo, ortogonalizacion de direcciones de rechazo) ni el impacto cuantificado en el rendimiento del modelo base. Esta ficha no puede confirmar si la ablacion se realizo antes o despues de la cuantizacion, ni si se preservaron todas las capacidades del modelo original. La cuantizacion 4-bit en formato MLX implica perdida de precision respecto a los pesos originales, cuantia que no se documenta en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text declarado).
- Generacion en japones e ingles segun la metadata de idiomas.
- Comportamiento "abliterated" orientado a reducir rechazos por politicas de contenido.
- Despliegue optimizado para Apple Silicon mediante MLX.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso; dichas capacidades dependen del modelo base y no estan afirmadas en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: el modelo puede cargarse con MLX en equipos Apple Silicon para experimentar con la familia Qwen4 MoE sin depender de GPU dedicada, dada la cuantizacion 4-bit.
- Investigacion de seguridad y evaluacion de modelos sin filtrado: util para estudiar el efecto de la abliteracion en el comportamiento de rechazo frente a la version original del modelo base.
- Generacion verbal sobre imagenes en local: por su pipeline image-text-to-text, sirve para describir, etiquetar o responder preguntas sobre imagenes dentro de una aplicacion de escritorio en macOS.
- Traduccion y asistencia bilingue japones-ingles: la metadata de idiomas sugiere su uso en tareas de redaccion, traduccion y conversacion en ja y en.
- Comparacion de cuantizaciones: como referencia para medir el deterioro de calidad de 4-bit MLX frente a pesos completos del modelo Qwen4-35B-A3B en tareas concretas.
- Uso personal y docente en entornos restringidos sin conexion: al ejecutarse en local y con licencia Apache 2.0, puede integrarse en prototipos academicos de investigacion sobre modelos MoE en idioma japones.
- Base para experimentos de destilacion o destilacion de salida en entornos Mac: el tamano activo de 3B por token reduce el coste por inferencia respecto a un modelo denso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se documentan metricas como MMLU, HumanEval, GSM8K, ni comparativas con el modelo base sin cuantizar. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- Tamano del repositorio: 32.1 GB, lo que da una referencia del espacio en disco necesario para los pesos MLX 4-bit.
- La inferencia con MLX esta orientada a Apple Silicon (series M1, M2, M3, M4). No se confirma compatibilidad con GPU NVIDIA o AMD en esta distribucion concreta.
- Requisito razonable de memoria unificada: se suele necesitar un margen por encima del tamano de los pesos, pero no se dispone de cifras verifique el autor; no disponible como dato oficial.
- GPU recomendadas: no disponible (el formato MLX no esta pensado para A100, H100 ni RTX 4090).
- Encaje en hardware consumer: si, en equipos Apple Silicon con memoria unificada suficiente, si bien el tamano de pesos de 32.1 GB exige configuraciones de 36 GB de memoria unificada o superiores como referencia habitual.
- Opciones de despliegue: MLX (mlx-lm u otras librerias compatibles), no se documenta soporte directo para vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (segun licencia del repo) | publico |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | dependiente del publicador | no disponible |

No se dispone de datos de rendimiento para realizar una comparativa cuantitativa. Cualquier comparativa mas alla de la metadata (mismos parametros y contexto) no estaria respaldada por la informacion disponible.

## Limitaciones y advertencias

- Acceso gated: es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Abliteration: no se documenta la tecnica ni el impacto en calidad; puede reducir la capacidad del modelo de seguir instrucciones de seguridad y aumentar la generacion de contenido problematico.
- Cuantizacion 4-bit: implica perdida de precision frente a los pesos completos; la magnitud del deterioro no se ha publicado.
- Idiomas: la metadata solo declara japones e ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Multimodalidad: el pipeline image-text-to-text esta declarado, pero no se detallan las capacidades de vision, resolucion de imagen soportada ni el comportamiento tras la cuantizacion.
- Sin benchmarks publicados: no se puede validar el rendimiento en codigo, matematicas o razonamiento frente al modelo base.
- Uso comercial: la licencia declarada es Apache 2.0, pero la naturaleza "abliterated" y la ausencia de evaluacion de seguridad hacen recomendable una revision propia antes de su uso en produccion.
- Compatibilidad: al ser una cuantizacion MLX, no es portable directamente a ecosistemas como vLLM o llama.cpp sin conversion.
- Sesgos: no disponibles; heredados previsiblemente del modelo base y de los datos de entrenamiento, sin informacion especifica.

## Enlaces

- Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
