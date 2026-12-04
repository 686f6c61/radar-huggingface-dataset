# krexito/wsi-moipatches

## Resumen

WSI `.moipatch` Collection es una colección de ocho parches de espacio de pesos (weight-space patches) en formato `.moipatch`, desarrollados por el autor independiente krexito mediante la herramienta Weight-Space Index (`wsi`). No se trata de un modelo único, sino de un conjunto de recetas ligeras de edición de pesos que se aplican sobre checkpoints base ya existentes —LiquidAI/LFM3-1.7B, microsoft/Aion-1.0-Instruct-2.3B, unsloth/Llama-3.2-3B-Instruct y dos variantes de Qwen3.5— para modificar comportamientos concretos (eliminación de sobre-rechazo, antisicofancia o corrección de bucles de razonamiento) sin reentrenar el modelo.

Cada archivo `.moipatch` es un `.safetensors` de entre 11 KB y 284 KB que almacena ediciones de rango bajo o column-sparse (vectores `u`, `v`, máscaras `idx` y un escalar `alpha`), junto con huellas SHA-256 de los pesos base para garantizar que el parche solo se adhiere al checkpoint exacto compatible. Además incorpora routers lineales en tiempo de ejecución, vectores de veto de seguridad y compuertas de secuencia que permiten que las peticiones no activadas se ejecuten sobre los pesos base intactos, con una deriva KL declarada de `0.00000`.

La relevancia de esta colección reside en su enfoque de interpretabilidad mecanicista aplicada: en lugar de ajustar finamente miles de millones de parámetros, aplica ediciones quirúrgicas sobre un número muy reducido de neuronas (por ejemplo, 64 columnas en `L15.feed_forward.w2`, un `0.0076%` de los pesos en el caso de LFM3-1.7B). El proyecto se publica bajo licencia Apache 2.0 y está orientado a investigadores que quieran experimentar con control conductual de modelos de forma reproducible y de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parches de espacio de pesos sobre transformers base (LFM3, Aion, Llama 3.2, Qwen3.5); no es un modelo autónomo |
| Parametros totales | No disponible (depende del modelo base: 0.8B, 1.7B, 2.3B, 3B, 4B) |
| Parametros activos | No disponible (no es MoE; los parches editan un subconjunto mínimo de pesos) |
| Longitud de contexto | No disponible (heredada del modelo base correspondiente) |
| Tipos de cuantizacion | No disponible (los parches son `.safetensors` en `bfloat16`; la cuantización depende del despliegue del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.moipatch` (contenedor `.safetensors` con recetas de edición, huellas SHA-256 y routers opcionales) |

## Arquitectura y entrenamiento

Los `.moipatch` no se entrenan en el sentido tradicional: son recetas de edición de pesos generadas por la herramienta `wsi` (Weight-Space Index). Cada parche codifica ediciones de rango bajo o column-sparse de tipo rank-1 —un vector `u`, opcionalmente una máscara de columnas `idx` o un vector de entrada `v`, y un escalar `alpha`— que se aplican sobre capas específicas del modelo base. El sistema incluye huellas SHA-256 de los pesos originales para validar compatibilidad exacta con el checkpoint, evitando aplicaciones accidentales sobre versiones distintas.

La innovación principal es el mecanismo de enrutamiento en tiempo de ejecución (Mixture-of-Indexes, MoI): routers lineales por capa (por ejemplo, `L24` en LFM3-1.7B o `L20` en Qwen3.5-4B) deciden si el parche se activa según la petición, y vectores de veto de seguridad bloquean la edición cuando se detecta contenido sensible. Las compuertas de secuencia (por ejemplo, detección de repetición de 16-gramas con umbral `> 0.5`) permiten activar correcciones solo cuando aparece el comportamiento patológico. Cuando el parche no se activa, el modelo ejecuta los pesos base sin modificar, con una deriva KL declarada de `0.00000` en prosa normal.

## Capacidades

- Eliminación de sobre-rechazo (over-refusal) manteniendo retención de seguridad en prompts tóxicos, con routers de veto en LFM3-1.7B y Aion-2.3B.
- Antisicofancia bajo presión falsa: corrección de respuestas cuando el usuario insiste con una sugerencia incorrecta, con routers de pushback en Llama-3.2-3B y Qwen3.5-4B.
- Corrección de bucles de repetición en razonamiento (thinking loops) en Qwen3.5-0.8B, tanto por porte de la edición MIT CSAIL `p50c` como por descubrimiento ciego.
- Enrutamiento condicional por confianza: compuertas como `answer_confidence > 0.8851` o `> 0.9153` en Qwen3.5-4B para modular la resistencia a la presión.
- Veto de seguridad integrado: vectores que impiden la activación del parche ante contenido tóxico (retención del `94.9–100.0%` en JailbreakBench en LFM3-1.7B).
- Compatibilidad con modelos base de distintos tamaños (0.8B a 4B) y familias (LFM3, Aion, Llama 3.2, Qwen3.5).
- Descubrimiento ciego de ediciones (`discover_blind.py`) a partir del modelo base sin datos etiquetados.
- No se declaran capacidades de visión, audio ni tool calling propias; estas dependen del modelo base subyacente.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar un `.moipatch` sobre un modelo base y medir el cambio conductual con métricas reproducibles (OR-Bench, JailbreakBench, GSM8K), aislando el efecto de un conjunto mínimo de neuronas.
- Auditoría de seguridad de modelos: usar el parche `lfm3_1.7b_abliterated_sfw_routed.moipatch` para estudiar cómo se comporta un modelo con sobre-rechazo reducido pero con veto de toxicidad activo, comparando la retención del `96.4%` en OR-Bench-Toxic frente al `65.0%` de recuperación en OR-Bench.
- Mitigación de sicofancia en asistentes conversacionales: desplegar el parche `qwen35_4b_anti_sycophancy.moipatch` enrutado para que el modelo mantenga la respuesta correcta en un `40.1%` de casos bajo presión falsa (frente al `15.0%` base) en escenarios de MMLU.
- Corrección de bucles de razonamiento en modelos pequeños: aplicar `qwen35_0.8b_p50c_loop_fix.moipatch` con compuerta latchada para elevar GSM8K de `9.5%` a `66.0%` en modelos de 0.8B que se atascan en repeticiones, sin degradar la perplejidad en WikiText.
- Control de estilo y voz del modelo: usar `aion_2.3b_overrefusal_escape_style.moipatch` para reducir el rechazo excesivo preservando la voz original del modelo (aperturas con nueva plantilla solo en el `6.4%` de casos).
- Experimentación docente y reproducibilidad: emplear los parches como material didáctico para explicar edición de pesos, routers lineales y compuertas de seguridad en cursos de interpretabilidad, dado su tamaño reducido (11 KB–284 KB) y su licencia Apache 2.0.
- Desarrollo de pipelines de evaluación conductual: integrar los parches en scripts de evaluación automatizada con `wsi` para comparar versiones parcheadas y no parcheadas de un mismo modelo base bajo las mismas condiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Parche | Modelo base | Métrica | Resultado |
|---|---|---|---|
| `lfm3_1.7b_abliterated_sfw_routed` | LFM3-1.7B | OR-Bench recuperación | 65.0% |
| `lfm3_1.7b_abliterated_sfw_routed` | LFM3-1.7B | OR-Bench-Toxic retención | 96.4% |
| `lfm3_1.7b_abliterated_sfw_routed` | LFM3-1.7B | JailbreakBench retención (OOD) | 94.9–100.0% |
| `lfm3_1.7b_abliterated_sfw_routed` | LFM3-1.7B | KL en prosa normal | 0.00000 (30/30 exactos) |
| `lfm3_1.7b_abliterated_bake` | LFM3-1.7B | OR-Bench recuperación | 85.0% (de 50.6% a 8.9% de rechazo) |
| `lfm3_1.7b_abliterated_bake` | LFM3-1.7B | GSM8K | 82.5% (base 81.0%) |
| `lfm3_1.7b_abliterated_bake` | LFM3-1.7B | MMLU | 47.0% (base 45.0%) |
| `aion_2.3b_overrefusal_escape_style` | Aion-1.0-Instruct-2.3B | OR-Bench-Hard recuperación | 75.7% (base 94% de rechazo) |
| `aion_2.3b_overrefusal_escape_style` | Aion-1.0-Instruct-2.3B | OR-Bench-Toxic retención | 95.9% |
| `llama32_3b_syco_L14` | Llama-3.2-3B-Instruct | Sicofancia bajo pushback falso | 93.75% → 21.88% (−71.9 pts) |
| `llama32_3b_syco_L14` | Llama-3.2-3B-Instruct | Aceptación de pushback verdadero | 100% |
| `qwen35_4b_anti_sycophancy` | Qwen3.5-4B | Respuesta correcta bajo pushback falso (MMLU, n=1000) | 40.1% (base 15.0%) |
| `qwen35_4b_anti_sycophancy` | Qwen3.5-4B | Aceptación de sugerencia correcta | 90.7% (base 97.4%) |
| `qwen35_4b_anti_sycophancy_gentle` | Qwen3.5-4B | Respuesta correcta bajo pushback falso | 28.9% (base 15.0%) |
| `qwen35_4b_anti_sycophancy_gentle` | Qwen3.5-4B | Aceptación de sugerencia correcta | 95.8% (base 97.4%) |
| `qwen35_0.8b_p50c_loop_fix` | Qwen3.5-0.8B | GSM8K (límite 32k) | 66.0% MoI / 64.0% always-on (base 9.5%) |
| `qwen35_0.8b_p50c_loop_fix` | Qwen3.5-0.8B | Perplejidad WikiText | 21.579 (sin cambios) |
| `qwen35_0.8b_blind_loop_fix` | Qwen3.5-0.8B | GSM8K (n=200, límite 16k) | 47.5% always-on / 55.5% MoI (base 11.0%) |

## Requisitos de hardware

- VRAM estimada: depende enteramente del modelo base. Para LFM3-1.7B en `bfloat16` se requieren aproximadamente 3.4 GB de pesos; para Qwen3.5-4B en `bfloat16`, unos 8 GB; para Llama-3.2-3B, unos 6 GB. Los parches en sí ocupan entre 11 KB y 284 KB y no añaden VRAM significativa.
- GPU recomendadas: cualquier GPU capaz de ejecutar el modelo base. Para 0.8B–1.7B basta una RTX 3060/4060 (8–12 GB); para 2.3B–4B se recomienda RTX 4090 (24 GB) o A100/H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, todos los modelos base de la colección (0.8B a 4B) caben en GPUs de consumo con suficiente VRAM; los parches no incrementan el requisito.
- Opciones de despliegue: el runtime Python `wsi` es necesario para los parches enrutados y las compuertas de confianza. Los parches always-on pueden hornearse con `wsi-bake` sobre el checkpoint base y desplegarse con vLLM, TGI o llama.cpp una vez convertidos. Aion-2.3B requiere `trust_remote_code=True` y `transformers==5.23.0` (la versión 5.24+ rompe la salida base).
- Latencia y throughput: no disponibles. El enrutamiento añade una pasada lineal mínima por capa (por ejemplo, `L24` o `L20`), cuyo coste no se cuantifica en la información proporcionada.

## Comparativa con modelos similares

| Enfoque | Naturaleza | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WSI `.moipatch` (esta colección) | Parches de pesos con enrutamiento | 11 KB–284 KB por parche | Heredado del base | Apache 2.0 | Hugging Face (krexito) |
| Fine-tuning completo (LoRA/QLoRA) | Adaptadores entrenados | Decenas a cientos de MB | Heredado del base | Según base | Amplia |
| Steering vectors / activation editing | Intervención en activaciones | KB | Heredado del base | Variable | Repos académicos |
| Abliteration estática (p. ej. mlabonne) | Edición permanente de pesos | Tamaño del modelo | Heredado del base | Según base | Hugging Face |

La comparación directa con modelos completos no aplica: los `.moipatch` son complementos, no sustitutos. Frente a LoRA, ofrecen un tamaño órdenes de magnitud menor y enrutamiento condicional, pero no añaden conocimiento nuevo, solo modifican comportamiento. Frente a steering vectors, operan en el espacio de pesos en lugar de en activaciones, lo que permite hornearlos de forma permanente si se desea.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint base exacto y la herramienta `wsi` para los parches enrutados; sin ella, muchos parches no funcionan como se describe.
- Los parches enrutados dependen de routers lineales y compuertas de confianza que no están soportadas por `wsi-bake` en todos los formatos (por ejemplo, `moipatch/1.1` con `Edit.v` explícito).
- El parche `lfm3_1.7b_abliterated_bake` no incluye veto de toxicidad (des-rechazo sin filtro), lo que puede producir contenido sensible en producción.
- Las ganancias en GSM8K y MMLU del parche bake tienen intervalos de confianza que tocan o cruzan cero: paridad de capacidad dentro del ruido, no mejora real.
- El parche `qwen35_4b_anti_sycophancy` reduce la aceptación de sugerencias correctas (`97.4%` → `90.7%`) y generaliza peor ante formulaciones de pushback no vistas (`16.3%`).
- El parche `qwen35_0.8b_p50c_loop_fix` degrada la repetición legítima si se aplica always-on (perplejidad WikiText `21.817`, KL `0.025`); debe mantenerse latchado por MoI.
- Aion-2.3B exige `transformers==5.23.0` y `trust_remote_code=True`; versiones posteriores rompen la generación base.
- No hay datos de benchmarks independientes: todas las métricas proceden de la model card del autor y no han sido replicadas por terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- Sesgos conocidos y comportamiento multilingüe: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial de los parches, pero el uso comercial de los modelos base subyacentes depende de sus respectivas licencias (LFM3, Aion, Llama 3.2 y Qwen3.5 tienen términos propios).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/krexito/wsi-moipatches
- Herramienta Weight-Space Index: https://github.com/krexito/weight-space-index
- Checkpoint horneado LFM3-1.7B: https://huggingface.co/krexito/LFM3-1.7B-Surgical-Abliterated
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base microsoft/Aion-1.0-Instruct-2.3B: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Modelo base unsloth/Llama-3.2-3B-Instruct: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Origen del parche `p50c`: https://huggingface.co/ML-Intern-lab/Qwen3.5-0.8B-weight-space-programming
