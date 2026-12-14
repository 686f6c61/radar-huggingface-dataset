# exalandru/Mistral-Small-4-119B-2603-Mixed-3bit-MLX

## Resumen

Mistral-Small-4-119B-2603-Mixed-3bit-MLX es una cuantizacion de precision mixta a ~3 bits por peso (bpw) del modelo base mistralai/Mistral-Small-4-119B-2603, publicada por el usuario exalandru. El objetivo es hacer desplegable en hardware Apple Silicon un modelo de gran tamano (el identificador sugiere 119B parametros, dato no verificado) que de otro modo requeriria memoria unificada muy superior. La cuantizacion se realizo con mlx-vlm 0.6.13 y se distribuye en formato MLX/safetensors para su uso con el runtime mlx-vlm o con oMLX.

El modelo base pertenece a la familia Mistral Small de Mistral AI y, segun la model card, incorpora capacidad multimodal de lectura de imagenes (no genera imagenes ni procesa audio o video) y soporte de tool calling. El repositorio ocupa 48,3 GB, lo que es coherente con una cuantizacion de ~3 bpw de un modelo de ese orden de magnitud.

Es relevante ahora porque permite ejecutar localmente un modelo de clase 100B+ en equipos Apple Silicon con memoria unificada alta, manteniendo la licencia Apache 2.0 del modelo base y cobertura de 24 idiomas. No obstante, se trata de una cuantizacion de terceros, no oficial de Mistral AI, y no se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (mistral3), segun tag del repo; detalles no disponibles |
| Parametros totales | 119B segun el identificador del modelo (no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | precision mixta ~3 bpw (MLX); tag del repo indica 4-bit |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla del tag `mistral3` y la referencia a `mlx_vlm`, lo que indica un transformer multimodal con torre de vision capaz de leer imagenes. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El system prompt de la model card menciona que la base de conocimiento del modelo se actualizo el 1 de noviembre de 2024.

La innovacion tecnica de este repositorio es la cuantizacion de precision mixta a ~3 bpw realizada con mlx-vlm 0.6.13, orientada a Apple Silicon. La precision mixta implica que distintas capas o modulos usan distintos niveles de bits, lo que reduce el tamano total (48,3 GB en el repo) a costa de una posible perdida de calidad frente al modelo original en precision completa. No se documentan en la informacion disponible tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral Small 4.
- Lectura de imagenes (multimodal de entrada); no genera imagenes ni procesa audio o video, segun el system prompt.
- Tool calling / function calling, con instrucciones explicitas en el system prompt para priorizar el uso de herramientas cuando se requiere informacion actualizada o especifica.
- Razonamiento multi-paso y uso de agentes, apoyado por las instrucciones de tool calling del system prompt.
- Capacidades multilingues en 24 idiomas, incluyendo espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- Resolucion de fechas relativas y atencion a informacion temporal, segun el system prompt.
- No dispone de navegacion web propia; debe delegar en herramientas externas.

## Casos de uso

- Asistente local en Apple Silicon: desplegar el modelo con mlx-vlm u oMLX en un Mac con memoria unificada suficiente para ofrecer un asistente privado sin enviar datos a la nube, aprovechando el formato MLX optimizado para el chip.
- Atencion al cliente multilingue: gestionar conversaciones multi-turno en los 24 idiomas soportados, con instrucciones de clarificacion cuando la peticion es ambigua, tal como describe el system prompt.
- Analisis de documentos con imagenes: extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados gracias a la capacidad de lectura de imagenes del modelo base.
- Agentes con tool calling: construir flujos donde el modelo decide cuando invocar herramientas para obtener datos actualizados o ejecutar acciones, siguiendo las reglas del system prompt.
- Prototipado e investigacion en local: evaluar el comportamiento de un modelo de clase 100B+ cuantizado sin infraestructura de GPU, comparando la calidad de la cuantizacion mixta frente al modelo original.
- Generacion de codigo asistida: usar el modelo como asistente de programacion en un entorno local, con soporte de tool calling para integrarse en editores o pipelines.
- Procesamiento de texto en lote con privacidad: tareas de resumen, clasificacion o extraccion sobre corpus sensibles que no pueden salir del equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 48,3 GB, por lo que se necesita memoria unificada holgada por encima de esa cifra para cargar los pesos y el contexto (estimacion no confirmada por el autor).
- Hardware objetivo: Apple Silicon (tag `apple-silicon`), tipicamente Mac Studio o MacBook Pro con memoria unificada alta.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable de forma directa, ya que el formato es MLX para Apple Silicon.
- Despliegue: mlx-vlm (`uv tool install mlx-vlm`) u oMLX (https://omlx.ai).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603-Mixed-3bit-MLX (este) | 119B (no verificado) | no disponible | MLX safetensors, ~3 bpw | apache-2.0 | Cuantizacion de terceros para Apple Silicon |
| mistralai/Mistral-Small-4-119B-2603 (base) | 119B (no verificado) | no disponible | safetensors | apache-2.0 | Modelo original en precision completa, no orientado a MLX |
| Otras cuantizaciones del mismo base | 119B (no verificado) | no disponible | GGUF u otros | apache-2.0 | No identificadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de terceros no oficial: la calidad puede degradarse respecto al modelo base en precision completa, especialmente en tareas sensibles a la precision numerica o al razonamiento complejo.
- Inconsistencia de metadatos: el tag del repositorio indica 4-bit mientras que el nombre y la model card indican ~3 bpw; conviene verificar la configuracion real antes de desplegar.
- Parametros no verificados: el dato de 119B proviene del identificador y no ha sido confirmado por el autor.
- Riesgo de alucinacion: el propio system prompt advierte de no inventar informacion y de usar herramientas cuando falte contexto; sin herramientas, el modelo puede responder con datos desactualizados (corte de conocimiento el 1 de noviembre de 2024).
- Sin navegacion web propia: requiere herramientas externas para informacion actualizada.
- Limitacion multimodal: solo entrada de imagenes; no procesa audio ni video.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion de terceros conviene revisar los terminos del modelo base y atribuir correctamente.
- Dependencia de hardware Apple Silicon: no es portable a GPU NVIDIA/AMD sin reconvertir los pesos.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantizacion en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Mistral-Small-4-119B-2603-Mixed-3bit-MLX
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- oMLX: https://omlx.ai
