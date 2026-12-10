# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert es una cuantizacion comunitaria no oficial del modelo trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una version "abliterated" (decensurada) de Qwen/Qwen3.8-Flash-Next. La publica el usuario darrellbest y el trabajo de abliteracion original corresponde a trohrbaugh mediante un fork personalizado de Heretic (v1.3.0+custom). El modelo conserva la licencia Qwen Community License 1.0 del modelo base.

El checkpoint esta empaquetado en formato MLX con un layout `qwen4_exp` y cuantizacion por experto (tiers de 2 a 8 bits bajo un presupuesto de bytes uniforme Q4). Con 133.527.076.755 parametros totales y un repositorio de 177,9 GB, el modelo incluye la tabla n-gram (PLE) completa en BF16 de 102 GB, que se mapea en memoria y no consume memoria unificada. El resultado es un modelo de gran tamano pensado para ejecucion en Apple Silicon.

Su relevancia es doble: por un lado, demuestra tecnicas de cuantizacion por experto en arquitecturas MoE bajo MLX; por otro, es un ejemplo de modelo decensurado con implicaciones de seguridad y licencia que conviene evaluar antes de cualquier uso en produccion. La evaluacion de calidad (KL y tasas de rechazo) en Apple Silicon esta pendiente segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (layout `qwen4_exp`), con atencion lineal en capas 32-47 y expertos enrutados |
| Parametros totales | 133.527.076.755 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Por experto, tiers de 2 a 8 bits bajo presupuesto Q4-uniforme; tabla n-gram en BF16 (16 bits) o variantes 8/6/4 bits |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (MLX), tabla n-gram en `ngram_table.bin` (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con expertos enrutados y expertos compartidos, atencion estandar y atencion lineal en un subconjunto de capas (32-47 segun la comparacion tensor a tensor de la model card). Incluye una tabla n-gram (PLE) de 102 GB y una cabeza MTP (multi-token prediction). La abliteracion de Heretic modifico solo 26 tensores: las `down_proj` de expertos y expertos compartidos de las capas 31-35 y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) de las capas 32-47. El resto de tensores, incluida la tabla n-gram completa y la cabeza MTP, son byte a byte identicos al original.

La cuantizacion de esta ficha usa los tensores densos y expertos enrutados del checkpoint bf16 heretico, cuantizados con la imatrix heretica recalculada (el repositorio GGUF del autor documenta el metodo). No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo y uso en agentes, segun la calibracion declarada por el autor ("calibrated for coding and agent use").
- Modo "uncensored": la abliteracion elimina los mecanismos de rechazo, por lo que responde a solicitudes que el modelo original rechazaria.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita en la model card.
- Vision, audio u otras modalidades: no disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion sobre abliteration y seguridad: comparar el comportamiento del modelo heretico frente al original Qwen3.8-Flash-Next para estudiar como la modificacion de 26 tensores altera las tasas de rechazo, usando la tabla n-gram intacta como control.
- Experimentacion con cuantizacion por experto en MLX: validar el layout `qwen4_exp` y los tiers de 2-8 bits en Apple Silicon, midiendo perplejidad y KL frente al checkpoint bf16.
- Desarrollo de agentes de codigo en local sobre Mac: el autor declara calibracion para coding y agentes, y el modelo corre standalone con la tabla n-gram mapeada desde NVMe.
- Evaluacion de despliegue en hardware Apple: probar latencia y throughput de un MoE de 133.000 millones de parametros con tabla n-gram de 102 GB en un Mac con memoria unificada amplia y almacenamiento NVMe rapido.
- Pruebas de robustez y red teaming: al ser un modelo decensurado, sirve para generar casos adversarios y medir la eficacia de filtros externos en pipelines de moderacion.
- Estudio de licencias y cumplimiento: analizar las restricciones de la Qwen Community License 1.0 en escenarios de Model-as-a-Service o productos con mas de 100 millones de usuarios activos mensuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (KL y refusal scores en Apple silicon) esta pendiente y remite al repositorio GGUF del autor para las cifras medidas con los mismos pesos en llama.cpp.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma exacta; el repositorio ocupa 177,9 GB y la tabla n-gram de 102 GB se mapea en memoria (coste de disco, no de memoria unificada), por lo que se necesita almacenamiento NVMe rapido.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips de la familia M); no se documenta soporte CUDA para este checkpoint.
- Consumer GPU: no aplicable en el sentido habitual; requiere un Mac con memoria unificada suficiente para los tensores cuantizados y acceso a NVMe para la tabla.
- Opciones de despliegue: Magma (magma-mlx) obligatorio por el layout de tiers por experto; mlx-serve puede leer la tabla n-gram BF16 sin cuantizar pero no el layout por experto; mlx-lm estandar no puede cargarlo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (darrellbest, MLX PerExpert) | 133.527 M | no disponible | Qwen Community 1.0 | safetensors MLX + tabla n-gram | Cuantizacion por experto, requiere Magma |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | Qwen Community 1.0 | bf16 | Modelo base heretico sin cuantizar |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | Qwen Community 1.0 | safetensors | Modelo original con alineamiento de seguridad |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no disponible | no disponible | Qwen Community 1.0 | MLX (tablas 8/6/4 bits) | Tablas n-gram cuantizadas para ahorrar disco |

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes daninas con mucha mas frecuencia que el original; el autor lo advierte explicitamente y la responsabilidad de uso recae en el usuario.
- Cuantizacion no oficial y sin evaluar en Apple Silicon: las metricas de KL y rechazo estan pendientes, por lo que la perdida de calidad frente al bf16 no esta cuantificada.
- Dependencia de Magma: no carga en mlx-lm ni en mlx-serve estandar; el ecosistema de herramientas es limitado.
- La tabla n-gram de 102 GB exige NVMe rapido; sustituirla por variantes cuantizadas reduce calidad.
- Licencia Qwen Community 1.0: obliga a mantener el aviso, exige mostrar el nombre del modelo a productos con mas de 100 millones de usuarios activos mensuales o 20 millones de dolares de ingresos mensuales, y requiere licencia separada de Qwen para Model-as-a-Service o asistentes de trabajo con IA.
- Idiomas soportados y contexto maximo no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; los modelos decensurados pueden ademas inventar contenido sin las salvaguardas del original.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria de la calidad del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert
- Modelo base heretico: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Heretic: https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
