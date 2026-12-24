# ddark-il/Hy4.1-flash-INT4-oMLX-g64

## Resumen

Hy4.1-flash-INT4-oMLX-g64 es una conversión no oficial de pesos de `tencent/Hy4.1-flash-INT4` realizada por el usuario ddark-il para el runtime oMLX. El modelo original es un modelo de lenguaje multimodal (imagen-texto-a-texto) de arquitectura MoE desarrollado por el equipo Tencent Hy, con 220.000 millones de parámetros totales, 12.000 millones activos por token y una ventana de contexto de 1 millón de tokens.

El propósito de esta conversión es puramente de formato: repaqueta los expertos enrutados del checkpoint INT4 original desde el formato `compressed-tensors` (cuantización simétrica de 4 bits, grupo 128) al layout affine de MLX (4 bits, grupo 64) que espera el runtime Hy4 de oMLX, sin recuantizar los valores. Las tablas Engram en BF16 y los pesos de atención en FP8 se mantienen tal cual; el borrador especulativo DFly2.1 se ha eliminado.

Es relevante porque oMLX 0.8.9 no podía cargar directamente el lanzamiento INT4 de Tencent, y esta conversión proporciona bit-exactitud (diferencia máxima absoluta de 0.0 en los pesos desquantizados de la capa 1) en formato compatible con oMLX 0.8.9 o superior. No está pensada para transformers, MLX-LM, vLLM, SGLang ni mlx-vlm sin soporte Hy4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (41 capas MoE, 512 expertos enrutados); modelo multimodal imagen-texto-a-texto |
| Parametros totales | 220 000 millones (incluye 63 500 millones en parametros BF16 Engram) |
| Parametros activos | 12 000 millones por token |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | Expertos enrutados en MLX affine 4-bit (grupo 64); atencion FP8 E4M3 con escala de bloque 128x128 (desquantizada a BF16 al cargar); Engram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License), "other" en metadatos de HF |
| Formato de pesos | safetensors, en 131 shards; biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 41 capas MoE y 512 expertos enrutados. La arquitectura incluye tablas Engram (memoria asociativa de n-gramas, según el autor) de 63 500 millones de parámetros en BF16, que representan aproximadamente 127 GB en disco y se pueden descargar a SSD con la opción `hy4_engram_ssd_offload` de oMLX. La atencion usa pesos cuantizados en FP8 (E4M3) con escalas de bloque 128x128 en las proyecciones `q_b_proj`, `o_proj` y `linear_gate`, que oMLX desquantiza a BF16 al cargar. El modelo acepta entrada de texto e imagen, y expone opciones de plantilla de chat como `reasoning_effort` (etiquetas think y esfuerzo de razonamiento).

La conversión no reentrena ni recuantiza: explica que es un reempaquetado en el layout affine que espera el runtime Hy4 de oMLX. Los valores q se copian sin cambios; los sesgos originariamente implícitos (zero point 8) se hacen explícitos como `bias = -8 * scale`, de modo que `q * scale + bias` reproduce exactamente `(q - 8) * scale`. Las escalas de grupo 128 se duplican en dos escalas idénticas de grupo 64 sin modificar los valores cuantizados, porque el grupo 64 encaja con la ruta rápida affine MoE de oMLX Hy4. El borrador especulativo DFly2.1 del checkpoint original no se incluye, por lo que la decodificación especulativa y Lightning MTP no están disponibles. No hay datos sobre composicion del dataset de entrenamiento, RLHF/DPO ni número de tokens entrenados en la informacion proporcionada.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto), pipeline `image-text-to-text`.
- Razonamiento con opciones de plantilla de chat `reasoning_effort` (etiquetas think) preservadas del modelo fuente.
- Ventana de contexto de hasta 1M de tokens.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible explícitamente, aunque las opciones de razonamiento y el contexto de 1M son compatibles con tales flujos.
- Decodificación especulativa (DFly2.1 / Lightning MTP): no disponible en esta conversión.

## Casos de uso

- Inferencia local en Apple Silicon con memoria unificada de 128 GB: el modelo cabe en un M5 Max con 128 GB si se activa SSD N-gram Offload (`hy4_engram_ssd_offload`) para descargar los 127 GB de tablas Engram. Es el caso de uso principal que motivó la conversión.
- Analisis de documentos de gran extensión: con 1M de tokens de contexto se pueden procesar libros completos, expedientes legales o código fuente extenso en una sola pasada sin troceado.
- Aplicaciones de visión-lenguaje en el dispositivo: al aceptar imagen y texto en el pipeline `image-text-to-text`, sirve para descripción y preguntas sobre imágenes en local con oMLX.
- Prototipado de investigación con MoE multimodal: el modelo permite experimentar con un MoE de 220B/12B activos en macOS sin infraestructura de GPU dedicada.
- Razonamiento asistido con esfuerzo configurable: las opciones `reasoning_effort` de la plantilla de chat permiten ajustar el coste de cómputo frente a la profundidad de razonamiento en tareas de análisis.
- Evaluación y benchmarking de oMLX Hy4: por su conversión de referencia y validación bit-exacta en la capa 1, sirve para verificar builds de oMLX Hy4 con soporte DFly2.1 o para probar el rendimiento de la ruta affine MoE grupo 64.
- No es adecuado para despliegues en servidor productivo con vLLM, SGLang o TGI, dado que el checkpoint no es estándar y no carga en esos runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La validacion técnica reportada es de formato y carga, no de calidad: 131 shards parsean correctamente, el índice contiene 2287 tensores, los tensores de expertos gate/up/down de la capa 1 son repaquetados bit-exactos con diferencia absoluta máxima de 0.0 en pesos desquantizados, las 41 capas MoE verifican formas y dtypes, `config.json` parsea con `ModelConfig` de oMLX Hy4 y `Model.sanitize` de oMLX ejecutó correctamente prefixing, desquantización FP8, división de `kv_b_proj`, renombrado de visión y passthrough de `switch_mlp` en macOS.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 221,1 GB (206 GiB) en disco; en ejecución, con las tablas Engram de 127 GB descargadas a SSD mediante `hy4_engram_ssd_offload`, el modelo cabe en una Apple Silicon con 128 GB de memoria unificada (probado según el autor en un M5 Max). Sin offload necesita considerablemente más memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada alta (128 GB o más, por ejemplo M5 Max) es el objetivo. No se indica soporte en A100, H100 ni RTX 4090: el checkpoint es específico de oMLX y MLX, no de CUDA.
- Consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 24 GB, etc.) por el tamaño del checkpoint INT4 y las tablas Engram; la única ruta práctica documentada es Apple Silicon con 128 GB.
- Opciones de despliegue: exclusivamente oMLX 0.8.9 o superior con soporte Hy4; no carga en transformers, MLX-LM, vLLM, SGLang, TGI, llama.cpp, Ollama ni mlx-vlm estándar.
- Latencia y throughput: no disponibles en la información proporcionada. Sin decodificación especulativa, el rendimiento corresponde a ejecución vanilla de oMLX Hy4.

## Comparativa con modelos similares

No hay datos publicados de benchmarks ni de parámetros detallados de alternativas en la información proporcionada para comparar con rigor. La referencia más directa es el propio modelo origen:

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-oMLX-g64 (esta conversión) | 220B / 12B | 1M tokens | MLX affine 4-bit grupo 64, atencion FP8, Engram BF16; sin drafter DFly2.1 | Tencent Hy License | HF, no oficial |
| Hy4.1-flash-INT4 (`tencent/Hy4.1-flash-INT4`) | 220B / 12B | 1M tokens | `compressed-tensors` 4-bit simétrico grupo 128, atencion FP8, Engram BF16, con drafter DFly2.1 | Tencent Hy License | HF, oficial de Tencent |

Otras alternativas comparables de la misma categoría (MoE multimodal de tamaño frontera): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial de la comunidad: no está respaldada ni es un artefacto de Tencent.
- Compatible solo con oMLX 0.8.9 o superior con soporte Hy4; no carga en transformers, MLX-LM, vLLM, SGLang ni mlx-vlm estándar.
- Decodificación especulativa y Lightning MTP no disponibles: el drafter DFly2.1 se ha eliminado y soportarlo requeriría añadirlo al runtime Hy4 de oMLX.
- Es una conversión de layout de un checkpoint ya cuantizado, no una cuantización nueva; los errores de cuantización del origen se heredan.
- Vocabulario y cobertura de idiomas: no disponibles en la información proporcionada; no se puede confirmar el rendimiento en castellano.
- Sin resultados de benchmarks publicados: no hay evidencia numérica de calidad en esta fuente.
- Licencia Tencent Hy License: es necesario revisar los términos de `LICENSE` en el repositorio y el upstream antes de cualquier uso comercial; la licencia no es de código abierto estándar en los metadatos ("other").
- Riesgo de alucinación y sesgos: no documentados específicamente para esta conversión; solo constan las limitaciones propias del modelo fuente INT4, que no se detallan.
- En producción, requiere validar la precisión del checkpoint desquantizado en la tarea concreta y considerar el overhead de acceso a las tablas Engram en SSD, que puede afectar a la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Licencia upstream: https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Documentación de la conversión: `OMLX_CONVERSION.md` (en el repositorio del modelo)
- Script de conversión: `convert_hy41_int4.py` (en el repositorio del modelo)
