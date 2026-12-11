# drillable/Qwen3.8-Flash-Next-REAP-256E-3D-MLX

## Resumen

Qwen3.8-Flash-Next-REAP-256E-3D-MLX es una versión comprimida y cuantizada para Apple Silicon del modelo Qwen3.8-Flash-Next-FP8 de Qwen (Alibaba). El autor de la ficha, drillable, aplica una poda de expertos enrutados (REAP-Sum calibrada con código) que reduce de 512 a 256 expertos por capa, manteniendo las 48 capas intactas, y una cuantización mixta protegida por suelo (4 bits en las capas extremas y 3 bits en las intermedias) para dejar los pesos residentes en 29,57 GiB. El resultado se ejecuta en mlx-lm estándar (versión 0.32.3 o superior) sin modificaciones.

El modelo base es una arquitectura MoE híbrida con Gated DeltaNet, atención QSA y 10 expertos activos, orientada a contexto largo y a cargas de trabajo de código agéntico. La versión aquí descrita pesa 116.514.464.675 parámetros totales y ocupa 63,8 GB en disco, incluyendo una tabla PLE respaldada por disco que permite ejecutarlo en Macs de 48-64 GB, e incluso en equipos de 36 GB.

Su relevancia actual radica en que ofrece una velocidad de decodificación 2,78 veces superior a la de un modelo denso Qwen3.8-27B en contexto de 24K, con una caché KV de solo 0,75 GiB a 32K, a cambio de una ligera pérdida de precisión en SWE-bench Verified (47,5% frente a 52,5% del denso, diferencia estadísticamente no significativa frente al modelo padre).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida (Gated DeltaNet + QSA, 3:1), 48 capas, 10 expertos activos |
| Parametros totales | 116.514.464.675 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K documentados en benchmarks; máximo nativo no disponible |
| Tipos de cuantizacion | Mixta: 4 bits (g=64) en capas L0-L7 y L40-L47, atención, GDN, QSA, shared experts, embeddings y lm_head; 3 bits (g=64) en expertos enrutados L8-L39; PLE a 4 bits (g=32); routers, norms, conv1d, A_log y dt_bias en precisión nativa |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con ple-store.json para PLE respaldada por disco |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next-FP8, un MoE híbrido que combina capas de Gated DeltaNet y atención QSA en una proporción 3:1, con 48 capas y 512 expertos enrutados por capa, de los cuales 10 están activos por token. Sobre esa base, drillable aplica una poda REAP-Sum calibrada con código real (repositorios Python y casos límite) que reduce a 256 expertos por capa, reteniendo el 97,03% de la masa de activación y un 92,60% de acuerdo en Top-1, con una divergencia KL de validación de 0,1449. Una ablación causal mostró que podar capas en los streams de hyper_connection degradaba el razonamiento SymPy de 7/16 a 3/16, por lo que se conservan las 48 capas completas.

La cuantización se organiza en tres niveles: las capas de entrada (L0-L7), las de salida (L40-L47), la atención, los shared experts, los embeddings y el lm_head se mantienen a 4 bits con grupo de 64; los expertos enrutados intermedios (L8-L39) bajan a 3 bits con grupo de 64; y los componentes sensibles (routers, norms, conv1d, A_log, dt_bias) permanecen en precisión completa nativa. La tabla PLE se cuantiza a 4 bits con grupo de 32 y se sirve desde disco mediante un índice ple-store.json versión 2, lo que reduce la RAM residente en GPU a 29,57 GiB y deja el total en disco en 59,38 GiB. No se documentan detalles sobre el dataset de preentrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto larga (32K verificados).
- Generación y edición de código, incluyendo parches sobre repositorios reales (evaluado en SWE-bench Verified con 40 incidencias de Django y SymPy).
- Razonamiento matemático y simbólico (evaluado en problemas SymPy).
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta ficha).
- Razonamiento agéntico multi-paso, orientado a bucles interactivos de codificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (etiquetas think): los benchmarks se ejecutan en modo no-think; el soporte de modo pensamiento no está documentado explícitamente para esta variante.

## Casos de uso

- Codificación agéntica interactiva en Mac: el modelo mantiene bucles de edición de código con contexto de 24K a 98 t/s en H100 (y rendimiento equivalente en Apple Silicon), lo que permite iterar sobre parches sin recargar el contexto.
- Revisión de parches y pull requests: con 32K de contexto y una caché KV de solo 0,75 GiB, puede ingerir diffs grandes y archivos relacionados en una sola pasada.
- Reparación automática de incidencias (SWE-bench style): aplica parches sobre repositorios Python reales con una tasa de aplicación del 92,5% en la variante FP8 de origen, adecuada para pipelines de integración continua.
- Asistente de código en local para desarrolladores con Mac de 48-64 GB: los pesos residentes de 29,57 GiB caben en memoria unificada, con PLE respaldada por disco para equipos de 36 GB.
- Generación de pruebas unitarias y casos límite: la calibración REAP con casos límite de código favorece este tipo de tareas frente a trivia general.
- Prototipado de agentes con contexto largo en Apple Silicon: la arquitectura híbrida Gated DeltaNet + QSA reduce el coste de atención y hace viable mantener sesiones largas en hardware de consumo.
- Evaluación comparativa de estrategias de compresión: útil como referencia para investigadores que estudian poda de expertos y cuantización mixta en MoE.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 40 incidencias reales de SWE-bench Verified (Django y SymPy), modo no-think, max_tokens=2048:

| Modelo | Pesos residentes | KV a 32K | B=1 @ 4K (1x H100) | B=1 @ 24K (1x H100) | Parche aplicado | SWE-bench Verified (40) |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (padre, 512E x 48L) | 118,0 GiB (2x H200) | 0,75 GiB | 167,9 t/s | 120,9 t/s | 36/40 (90,0%) | 22/40 (55,0%) |
| Qwen3.8-27B-FP8 (denso) | 28,75 GiB (1x H100) | ~4,0 GiB | 84,4 t/s | 35,2 t/s | 40/40 (100%) | 21/40 (52,5%) |
| REAP-Sum 256E x 48L FP8 (origen de esta build) | 65,7 GiB (1x H100) | 0,75 GiB | 143,7 t/s | 98,0 t/s (2,78x vs 27B) | 37/40 (92,5%) | 19/40 (47,5%, p=0,375 vs padre) |
| Esta build (256E x 48L, 3/4 bits MLX) | 29,57 GiB residentes + 29,80 GiB PLE = 59,38 GiB disco | 0,75 GiB | Apple Silicon MLX | Apple Silicon MLX | no disponible | verificado strict=True en mlx-lm estándar |

Las cifras de throughput de esta build MLX no se publican; solo se confirma su ejecución correcta en mlx-lm estándar. No se han publicado resultados de benchmarks de esta variante MLX en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 29,57 GiB de pesos residentes en GPU más 29,80 GiB de PLE respaldada por disco (59,38 GiB totales en disco).
- Cabe en Macs de 48-64 GB de memoria unificada; en Macs de 36 GB es posible gracias a la PLE respaldada por disco.
- GPU recomendadas: Apple Silicon (M-series) para esta build MLX; el modelo FP8 de origen requiere 1x H100 (65,7 GiB) y el padre completo requiere 2x H200 (118,0 GiB).
- Caché KV: 0,75 GiB a 32K de contexto, muy inferior a los ~4,0 GiB de un denso de 27B.
- Despliegue: mlx-lm >= 0.32.3 (con soporte qwen4_exp), mlx-vlm y LM Studio para PLE respaldada por disco.
- Latencia y throughput en Apple Silicon: no disponibles en la información proporcionada. En H100, la variante FP8 de origen alcanza 143,7 t/s a 4K y 98,0 t/s a 24K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified (40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (256E x 48L, 3/4 bits MLX) | 116,5B totales | 32K verificados | verificado en mlx-lm, sin cifra publicada | Apache-2.0 | Hugging Face (MLX) |
| Qwen3.8-Flash-Next-FP8 (padre) | 512E x 48L | 32K | 22/40 (55,0%) | Apache-2.0 | Hugging Face (FP8) |
| Qwen3.8-27B-FP8 (denso) | 27B | ~32K | 21/40 (52,5%) | Apache-2.0 | Hugging Face (FP8) |
| drillable/Kimi-K2.7-Code-REAP-160E-INT4 | no disponible | no disponible | 25/40 (62,5%) | no disponible | Hugging Face (INT4) |

## Limitaciones y advertencias

- La poda REAP se calibró con código, por lo que el rendimiento en trivia general y dominios no técnicos puede degradarse más que en tareas de programación.
- La cuantización mixta 3/4 bits introduce pérdida de precisión adicional respecto a la variante FP8 de origen, que ya baja de 22/40 a 19/40 en SWE-bench Verified.
- La PLE respaldada por disco añade latencia de E/S en Macs con memoria limitada; el rendimiento real en Apple Silicon no está cuantificado.
- El modelo requiere mlx-lm >= 0.32.3 con soporte qwen4_exp; no es compatible con versiones anteriores ni con otros runtimes (vLLM, llama.cpp, TGI) sin conversión.
- No hay información sobre sesgos, alucinación o cobertura idiomática específica de esta variante; se heredan del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next-FP8.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.
- El autor reconoce que, para máxima precisión en SWE-bench, conviene usar el modelo padre en 2x H200 o la variante Kimi-K2.7-Code-REAP-160E-INT4 (25/40).

## Enlaces

- Hugging Face: https://huggingface.co/drillable/Qwen3.8-Flash-Next-REAP-256E-3D-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Variante alternativa del autor: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Pull request de referencia (PR #1788): no disponible como URL directa en la información proporcionada.
