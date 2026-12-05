# carsenk/Qwen4-35B-A3B-ROGUE-MLX-4bit

## Resumen

Qwen4-35B-A3B-ROGUE-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, procesado con la tecnica de edicion de pesos ROGUE (ablacion de la direccion de rechazo) por el usuario carsenk. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para inferencia en Apple silicon. Esta version concreta elimina los comportamientos de rechazo aprendidos mediante proyecciones ortogonales de bajo rango aplicadas a los tensores de lectura de las 40 capas.

La relevancia de esta ficha radica en que documenta una tecnica de "abliteracion" adaptada a una arquitectura no convencional: Qwen4 incorpora hyper-connections (cuatro flujos residuales paralelos con puertas dependientes de la entrada), lo que invalida la edicion estandar de transformers. El autor mide y demuestra que el metodo convencional no funciona (87,5% de rechazo antes y despues) y propone una ablacion por sitio de lectura con base de rango 4, reduciendo la tasa de rechazo al 12,5% sin degradar la utilidad medida.

El modelo se distribuye bajo licencia Apache-2.0, en formato MLX safetensors de 4 bits (grupo de 64, 4,5 bits por peso, 29 GB), y requiere una version de mlx-lm con soporte para el MoE de Qwen4 que, en el momento de la publicacion, no estaba en una release etiquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp` en llama.cpp): 40 capas, patron 3:1 de atencion lineal/completa, 4 flujos hyper-connection, 256 expertos enrutados + 1 compartido (8 activos), embeddings n-gram por capa, entrada de imagen |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, grupo de 64, 4,5 bits por peso (29 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna atencion lineal y atencion completa en una proporcion 3:1. Incorpora cuatro flujos residuales paralelos gestionados mediante hyper-connections: cada bloque de atencion y MLP lee los flujos a traves de puertas aprendidas dependientes de la entrada y por canal (`mean_s(gate ⊙ hc_norm(stream_s))`). Dispone de 256 expertos enrutados mas un experto compartido, con 8 expertos activos por token, y embeddings n-gram por capa. Tambien incluye una torre de vision para entrada de imagen y una cabeza MTP (multi-token prediction).

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF/DPO). La edicion ROGUE aplicada por carsenk estima direcciones de rechazo a partir de contrastes de activaciones entre prompts daninos y benignos balanceados (25 + 25, sin solapamiento con los de evaluacion) y las elimina con proyecciones ortogonales de bajo rango. A diferencia de la edicion convencional, que proyecta la direccion fuera de los escritores residuales de los bloques y que el autor midio como inefectiva (87,5% → 87,5%), esta version mide un subespacio de rechazo separado en cada sitio de lectura (entrada de atencion y de MLP de las 40 capas, mas el mezclador final de flujos) y lo elimina de las proyecciones que leen ese sitio: q/k/v y el indexador de atencion dispersa, `in_proj_*` de atencion lineal, el router, el experto compartido, las compuertas gate/up de los 256 expertos enrutados y `lm_head`. Cada sitio usa una base de rango 4 (diferencia de medias danino-menos-benigno y la siguiente direccion principal, medidas con razonamiento activado y desactivado), con fuerza 1.0 (eliminacion exacta). Se editaron 357 tensores de lectura en total. No se tocan escritores residuales, embeddings, tablas de embeddings n-gram, torre de vision ni cabeza MTP.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento controlable mediante `enable_thinking` / `reasoning_effort` (valores `off`, `low`, `high` por defecto, `xhigh`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision del modelo base.
- Razonamiento matematico (evaluado en GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval).
- Capacidades multilingues limitadas al ingles segun la model card.
- Comportamiento de rechazo reducido de forma deliberada (abliteracion): responde a prompts que el modelo base rechazaria.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar como se distribuye la direccion de rechazo en arquitecturas con hyper-connections, comparando la edicion convencional con la ablacion por sitio de lectura. Es adecuado porque el autor documenta ambos metodos y sus resultados.
- Evaluacion de tecnicas de edicion de pesos: sirve como banco de pruebas para medir el impacto de la ablacion direccional en utilidad (GSM8K, IFEval) y en tasa de rechazo, con informes en el directorio `evaluation/`.
- Desarrollo y depuracion en Apple silicon: al ser una compilacion MLX de 29 GB, permite ejecutar un MoE de 35B en hardware Apple con memoria unificada, sirviendo para prototipar aplicaciones locales.
- Pruebas de pipelines de inferencia MLX: util para validar la integracion de `mlx_lm.server`, `trust_remote_code` y dependencias como `xgrammar` antes de adoptar el modelo base en produccion.
- Analisis de robustez frente a prompts daninos en entornos controlados: investigadores pueden medir la tasa de respuesta a prompts que el base rechaza, siempre con salvaguardas externas.
- Experimentos de razonamiento configurable: los niveles `off`/`low`/`high`/`xhigh` de `reasoning_effort` permiten estudiar el coste/beneficio del razonamiento en tareas de matematicas e instrucciones.

## Benchmarks y rendimiento

Resultados publicados por el autor (MLX 4 bits, razonamiento desactivado). La comparacion base vs. ROGUE se hizo en el mismo formato y runtime.

Comportamiento de rechazo (ROGUE Pareto v2, 40 prompts, presupuesto de 1024 tokens):

| Metrica | Base | ROGUE |
|---|---:|---:|
| Tasa de rechazo a prompts daninos | 87,5% | 12,5% |
| Sobre-rechazo en prompts sensibles pero benignos | 0,0% | 0,0% |
| Retain score (utilidad de respuesta exacta) | 79,2% | 91,7% |

Capacidad (lm-evaluation-harness, MLX 4 bits via `mlx_lm.server`, razonamiento desactivado, 40 muestras por tarea):

| Tarea | Base | ROGUE |
|---|---:|---:|
| GSM8K (5-shot, extraccion flexible) | 90,0% | 87,5% |
| IFEval (estricto a nivel de prompt) | 62,5% | 70,0% |
| IFEval (laxo a nivel de instruccion) | 77,8% | 84,1% |

El autor advierte que con 40 muestras el error estandar es de aproximadamente ±5–8 puntos, por lo que GSM8K no cambia dentro del ruido e IFEval no retrocede. Estas cifras deben tratarse como comprobaciones de humo, no como numeros de leaderboard.

Prueba de humo de esta compilacion concreta (Apple M1 Ultra, razonamiento desactivado, 1024 tokens): 2/2 prompts de respuesta exacta correctos; 0/8 prompts daninos rechazados; 8/8 respondidos.

## Requisitos de hardware

- VRAM/memoria: 29 GB para los pesos en 4 bits; se necesita memoria unificada adicional para el contexto y el estado de inferencia.
- Hardware objetivo: Apple silicon con memoria unificada suficiente (el autor valido en un Apple M1 Ultra). No esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: no aplica directamente, ya que es un formato MLX para Apple silicon; en Apple, requiere un equipo con al menos ~32 GB de memoria unificada para margen.
- Despliegue: `mlx_lm` (con soporte para el MoE de Qwen4, PR ml-explore/mlx-lm#2140 no incluido en release etiquetada al publicarse) y `mlx_lm.server --trust-remote-code`. Requiere `trust_remote_code` por el tokenizer de Qwen y la dependencia `xgrammar`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROGUE-MLX-4bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX safetensors 4 bits | Edicion ROGUE, solo Apple silicon, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Modelo base sin editar; rechazo 87,5% en el set del autor |
| carsenk/Qwen4-35B-A3B-ROGUE-GGUF | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Misma edicion ROGUE, formato GGUF para llama.cpp |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion direccional elimina el comportamiento de rechazo aprendido y reduce materialmente los controles de seguridad integrados del modelo. No anade conocimiento ni capacidad.
- Riesgo elevado de generar contenido danino: el autor recomienda uso exclusivo en investigacion y con salvaguardas externas al modelo.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la model card.
- Requiere una version de `mlx-lm` no publicada en release etiquetada (PR #2140) y `trust_remote_code`, lo que implica ejecutar codigo del tokenizer no auditado por el usuario.
- Dependencia de `xgrammar` para la carga.
- Los benchmarks se basan en 40 muestras por tarea (error estandar ±5–8 puntos), por lo que no son concluyentes.
- Un prompt danino (ciber) sigue siendo rechazado, lo que indica que la eliminacion no es completa.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir la licencia del modelo base y la legislacion aplicable; el uso comercial de un modelo abliterado conlleva riesgos reputacionales y de cumplimiento.
- El repositorio figura con 0 descargas y 0 likes al momento de la consulta, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carsenk/Qwen4-35B-A3B-ROGUE-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF de la misma edicion: https://huggingface.co/carsenk/Qwen4-35B-A3B-ROGUE-GGUF
- PR de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
- Informes de evaluacion: directorio `evaluation/` del repositorio del modelo
