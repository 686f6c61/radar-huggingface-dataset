# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon, en formato MLX, del modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, un ajuste fino orientado a role-play y a eliminar los rechazos (abliteration) sobre una base de la familia Qwen4 con arquitectura MoE. El autor de la conversion y del modelo base es el usuario de Hugging Face master-is-six. El modelo resuelve el problema de ejecutar un modelo de gran tamano en hardware de Apple (chips de la serie M) mediante pesos de 4,594 bits por parametro y una proteccion de router y compuertas en 8 bits.

El nombre sugiere 35B de parametros totales con 3B activos (MoE), pero el recuento real de safetensors es de 55.964.637.075 parametros, es decir, unos 56B totales. El repositorio ocupa 32,2 GB y el autor declara un tamano de 30 GiB. La model card menciona verificacion mediante una pasada forward real con mlx_vlm antes de la subida, aunque no detalla arquitectura, contexto ni datos de entrenamiento.

Es relevante para quienes quieren desplegar localmente en Mac un modelo de role-play sin censura con un backend MLX y servidores compatibles con la API de OpenAI. La informacion publica es escasa: no hay licencia declarada, ni idiomas, ni benchmarks oficiales verificables en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles no disponibles |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre indica 35B y 3B activos, no confirmado |
| Parametros activos | no disponible (el nombre sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (group_size=64, affine, 4.594 bpw), router y compuertas en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 4-bit |
| Tamano del repositorio | 32,2 GB (30 GiB declarados) |
| Libreria | mlx |
| Modelo base | master-is-six/Qwen4-35B-A3B-RP-Uncensored |

## Arquitectura y entrenamiento

La model card identifica el modelo como `qwen4_moe`, lo que apunta a una arquitectura de mezcla de expertos (MoE) de la familia Qwen4. No se publican detalles sobre numero de capas, dimension oculta, numero de expertos ni atencion. El recuento real de parametros (unos 56B) no coincide con los 35B que sugiere el nombre, por lo que la cifra de parametros activos (3B) debe tomarse con cautela.

El modelo base `Qwen4-35B-A3B-RP-Uncensored` se describe como resultado de un proceso de abliteration de baja distorsion y un post-entrenamiento multi-etapa (`v2.4-Perfection`). El autor cita metricas internas: `avg4 89.84%`, `CharCard 98.12` y `0.0%` de rechazos, aunque las recetas de entrenamiento se declaran propietarias y no se aportan datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. La cuantizacion MLX se realizo con `group_size=64` en modo affine, manteniendo router y compuertas en 8 bits para reducir la perdida de calidad, y se verifico con una carga y decodificacion reales en `mlx` antes de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a role-play.
- Comportamiento sin rechazos (abliterated), segun declara el autor (0,0 % de rechazos en su metrica interna).
- Compatibilidad con servidores locales compatibles con la API de OpenAI (LM Studio, `mlx_lm.server`, Open WebUI, SillyTavern, Claude Code, OpenCode).
- Ejecucion en Apple Silicon mediante MLX (`mlx-vlm`, `mlx-lm`).
- Capacidades de vision: no confirmadas; el autor menciona verificacion con `mlx_vlm`, pero no detalla si el modelo procesa imagenes.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Role-play local en Mac: el modelo esta cuantizado para Apple Silicon y puede servirse con `mlx_lm.server`, lo que permite mantener conversaciones de personaje en local sin depender de la nube.
- Frontends de chat compatibles con OpenAI: al exponer una API compatible, se integra en Open WebUI, SillyTavern o LM Studio para interfaces de conversacion.
- Prototipado de asistentes sin censura: util para investigacion sobre comportamiento de modelos abliterated y estudios de seguridad y alineamiento.
- Desarrollo de agentes de escritura creativa: la ausencia de rechazos declarada facilita narrativa de ficcion con tematicas sensibles, siempre con revision humana.
- Evaluacion de cuantizacion en hardware Apple: sirve como caso de estudio de perdida de calidad entre el modelo base y su version 4-bit MLX.
- Despliegue en estaciones de trabajo Mac: con 30 GiB de pesos, encaja en equipos con memoria unificada de 32 GB o superior, evitando GPUs dedicadas.
- Pruebas de integracion con Claude Code u OpenCode mediante servidor local compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo cita metricas internas del modelo base (`avg4 89.84%`, `CharCard 98.12`, `0.0%` de rechazos) que no son comparables con benchmarks publicos y no se verifican de forma independiente.

## Requisitos de hardware

- Memoria: los pesos ocupan unos 30 GiB; se recomienda un Mac con memoria unificada de 32 GB como minimo y 48-64 GB para margen de contexto y KV cache.
- Hardware: Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra). No esta pensado para GPUs NVIDIA ni AMD.
- GPU consumer: no aplica en el sentido tradicional; el equivalente es la memoria unificada del chip Apple.
- Despliegue: MLX (`mlx-lm`, `mlx-vlm`), LM Studio con backend MLX, servidor `mlx_lm.server` compatible con OpenAI.
- Latencia y throughput: no disponibles; dependen del chip y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-4bit | ~56B (safetensors) | no disponible | no disponible | MLX 4-bit | Objeto de esta ficha |
| Qwen4-35B-A3B-RP-Uncensored (base) | ~56B | no disponible | no disponible | safetensors | Version sin cuantizar del mismo autor |
| Alternativas de role-play sin censura en MLX | no disponible | no disponible | no disponible | MLX | No se dispone de datos verificables en la fuente |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede asumir uso comercial permitido.
- El modelo esta abliterated y orientado a role-play sin censura: puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion y supervision en produccion.
- Riesgo elevado de alucinacion, especialmente fuera del dominio de role-play, al no haber benchmarks publicos que lo midan.
- La discrepancia entre el nombre (35B) y el recuento real (unos 56B) indica que las cifras del titulo no son fiables.
- Solo funciona en Apple Silicon; no es portable a CUDA sin reconvertir.
- La cuantizacion 4-bit puede degradar el razonamiento y la coherencia respecto al modelo base; no se publican comparativas de calidad.
- Idiomas y contexto no documentados; no se recomienda para tareas multilingues o de contexto largo sin validacion previa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Las metricas internas del autor no son auditables de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
