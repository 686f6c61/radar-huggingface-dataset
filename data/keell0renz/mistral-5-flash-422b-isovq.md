# keell0renz/Mistral-5-Flash-422B-IsoVQ

## Resumen

Mistral-5-Flash-422B-IsoVQ es una derivación comprimida del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario keell0renz el 30 de diciembre de 2026. El modelo original es un transformer de mezcla de expertos (MoE) disperso de tipo Latent MoE con 422.000 millones de parámetros totales y 24.000 millones activos, distribuidos en 36 capas MoE con 512 expertos enrutados cada una. Esta versión aplica IsoVQ (Isotropic Dual-Rotated 4D Vector Quantization), una técnica de cuantización vectorial en 4D con rotaciones ortogonales duales, para reducir el peso en memoria de los aproximadamente 786 GiB en BF16 (240,5 GiB en MXFP4 de stock) hasta 129,4 GiB de VRAM, sin podar neuronas ni reentrenar.

La relevancia del trabajo radica en que permite servir un modelo de 422.000 millones de parámetros en una sola GPU NVIDIA H200 (141 GB) con unos 11,0 GiB de margen para la caché KV, o en dos GPU de 96 GB (por ejemplo, dos RTX PRO 6000) con unos 65 GiB por GPU. La cuantización preserva las 7168 neuronas por experto y mantiene el rendimiento en tareas como GSM8K y MBPP respecto al checkpoint MXFP4 original según las métricas publicadas por el autor. La ficha se centra en la información disponible de la model card y de la página de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Latent MoE), 36 capas MoE con 512 expertos enrutados por capa (18.432 expertos en total); tronco de texto W8A16 |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IsoVQ-256 en las 18 capas MoE iniciales (2,0625 bpp) e IsoVQ-1024 en las 18 capas finales (2,5625 bpp); tronco en W8A16; el modelo base de stock usa MXFP4 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | no disponible (repo con 150,1 GB; el README indica 139,7 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos disperso (Latent MoE) con 422B de parámetros totales y 24B activos, 36 capas MoE y 512 expertos enrutados por capa, para un total de 18.432 expertos. La capa latente de entrada de $W_1$ tiene dimensión 1536 ($3 \times 512$) y la dimensión intermedia de $\mathrm{ReLU}^2$ de $W_2$ es 7168 ($7 \times 1024$). No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO.

IsoVQ aplica dos rotaciones ortogonales exactas del tipo SignedBlockHadamard ($R = Q_m \otimes H_{2^p} D_s$) sobre la entrada latente de $W_1$ y sobre la dimensión intermedia de $W_2$, sin coste almacenado, para isotropizar las coordenadas antes de cuantizar. A continuación se aplica una cuantización vectorial en 4D adaptada en profundidad sin poda: IsoVQ-256 en las primeras 18 capas (2,0625 bits por parámetro, 2,707 GiB/capa, codebook de 4 KB residente en L1) e IsoVQ-1024 en las 18 capas factuales finales (2,5625 bits por parámetro, 3,363 GiB/capa, codebook de 16 KB residente en L1). El proceso es completamente sin ajuste fino, con las 7168 neuronas por experto preservadas. El repo incluye un kernel Triton fusionado autocontenido y una capa de integración para SGLang sin fork (`runtime/`), con opción de ruta de referencia en PyTorch puro (`--disable-triton`).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Mistral 5 Flash.
- Resolución de problemas matemáticos (validada en GSM8K según el autor).
- Generación de código (validada en MBPP según el autor).
- Razonamiento factual y respuesta a preguntas de conocimiento general (validada en ARC-Challenge).
- Capacidad multilingüe: no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la model card no las menciona.
- El repo incluye instrucciones para agentes de codificación (`AGENT_SKILL.md`) sobre el layout binario de tensores, el empaquetado de bits y las semillas de SignedBlockHadamard.

## Casos de uso

- Investigación sobre cuantización vectorial en modelos MoE: el checkpoint sirve como referencia reproducible para evaluar la degradación de IsoVQ frente a MXFP4, comparando perplejidad en canary y KL en código y prosa.
- Despliegue en una sola H200: con 129,4 GiB de VRAM y unos 11,0 GiB de margen para KV, permite servir un MoE de 422B en una única GPU de 141 GB, útil en entornos donde no hay acceso a nodos multi-GPU.
- Despliegue en dos GPU de 96 GB de consumo profesional (RTX PRO 6000): la configuración TP=2 ocupa unos 65 GiB por GPU, integrable en estaciones de trabajo de dos GPU.
- Evaluación de kernels Triton fusionados: el repo incluye el kernel IsoVQ y permite probar el rendimiento de cuantización/descuantización al vuelo sobre SGLang sin fork.
- Generación de código en producción: el modelo mantiene el 100 % en MBPP (16/16) en la prueba del autor y puede usarse como backend de código en pipelines de CI/CD, aunque la ausencia de datos sobre tool calling limita su integración como agente.
- Resolución de problemas matemáticos automatizados: mantiene el 95 % en GSM8K (19/20) frente al 95 % del stock MXFP4, lo que lo hace adecuado para evaluar pipelines de razonamiento matemático con bajo presupuesto de VRAM.
- Evaluación de calidad tras cuantización: el caso de uso de comparar KL en código (0,125 frente a 0,002 del stock) y en prosa (0,539 frente a 0,004) permite medir el coste real de la compresión en un LLM de gran escala.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación en frío, sin healing, greedy T = 0,0):

| Checkpoint | VRAM | Canary PPL (15 pasajes) | Code KL | Prose KL | GSM8K (n=20) | MBPP (n=20) | ARC-Challenge (n=20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock MXFP4 | 240,5 GiB | 4,29 | 0,002 | 0,004 | 95 % (19/20) | 100 % (14/14) | 100 % (20/20) |
| 40%-Pruned VQ8 | 83,4 GiB | 10,39 | 0,424 | 1,045 | — | — | — |
| IsoVQ (este repo) | 129,4 GiB | 6,10 | 0,125 | 0,539 | 95 % (19/20) | 100 % (16/16) | 100 % (20/20) |

Notas del autor: la columna MBPP es con prompts completados y el conteo de muestras varía entre filas (14/14 frente a 16/16), y GSM8K usa formato fijo `{,}`. El autor indica que las mediciones de velocidad de inferencia en `2× RTX PRO 6000` (TP=2, SGLang más kernel Triton fusionado) se publicarán tras la verificación en vivo. La suma de capas cuantizadas (109,27 GiB de expertos enrutados) más tronco W8A16 (~20,1 GiB) da el total de 129,4 GiB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 129,4 GiB (109,27 GiB en expertos enrutados más ~20,1 GiB de tronco W8A16).
- GPU recomendadas: 1× NVIDIA H200 (141 GB) con ~11,0 GiB de margen para KV; o 2× GPU de 96 GB (por ejemplo, 2× RTX PRO 6000) con ~65 GiB/GPU y ~30 GiB/GPU de margen para KV.
- Cabe en consumer GPU: no; se necesita al menos una GPU de 141 GB o dos de 96 GB.
- Opciones de despliegue: SGLang con soporte de Mistral 5 (imagen `lmsysorg/sglang:mistral5` o PR #59465) mediante `python serve.py --model-path . --tp-size 2 --port 30000`; ruta de referencia en PyTorch puro con `--disable-triton`; opción de mantener el tronco completo en BF16 con `--disable-w8a16-trunk` (~70 GiB/GPU en TP=2).
- Latencia y throughput: no disponibles; el autor indica que se publicarán tras la verificación en vivo.
- Tamaño en disco: 139,7 GiB (el repositorio de Hugging Face ocupa 150,1 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Flash-422B-IsoVQ (este repo) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | público en HF (0 descargas, 0 likes en el momento de la consulta) |
| Stock MXFP4 (`NemoChonk-Flash-422B-A24B-Preview`) | 422B / 24B activos | no disponible | no disponible en la ficha | público en HF (autor mistralai) |
| 40%-Pruned VQ8 (citado en la model card) | no disponible | no disponible | no disponible | no disponible |

Alternativas comparables de otras familias (por ejemplo, otros MoE de más de 400B) no están cubiertas en la información proporcionada; no hay datos disponibles para comparar.

## Limitaciones y advertencias

- La cuantización IsoVQ introduce degradación medible: la perplejidad canary sube de 4,29 (MXFP4) a 6,10 y la KL de prosa de 0,004 a 0,539, por lo que se espera mayor riesgo de alucinación y menor fidelidad estilística en prosa que en el modelo de stock.
- Las pruebas de rendimiento publicadas usan muestras pequeñas (n=20 en GSM8K, MBPP y ARC-Challenge) y greedy T = 0,0, por lo que la varianza es alta y no sustituyen a una evaluación completa.
- El conteo de MBPP difiere entre filas (14/14 en stock frente a 16/16 en IsoVQ), lo que impide una comparación estricta directa.
- No hay datos sobre sesgos, idiomas soportados, ventana de contexto ni tool calling; no se debe asumir su disponibilidad sin verificar el modelo base.
- Licencia: Mistral 5 Ecosystem Open-Weight License (etiqueta `license: other`), con restricciones de uso que deben revisarse en `LICENSE.md` antes de empleo comercial.
- Repositorio con 0 descargas y 0 likes y creado el mismo día: no hay validación comunitaria independiente de los resultados.
- El requisito de SGLang con soporte de Mistral 5 (imagen específica o PR #59465) y de los kernels Triton incluidos puede suponer fricción de despliegue en entornos estándar.
- Las mediciones de velocidad de inferencia y latencia no están publicadas, así que no se puede asegurar throughput en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keell0renz/Mistral-5-Flash-422B-IsoVQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Documentación para agentes de codificación incluida en el repo: `./AGENT_SKILL.md`
- Licencia: `./LICENSE.md`
- SGLang (imagen y soporte de Mistral 5): `lmsysorg/sglang:mistral5`, PR #59465
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
