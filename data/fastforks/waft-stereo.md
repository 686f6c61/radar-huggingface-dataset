# fastforks/waft-stereo

## Resumen

WAFT-Stereo es un modelo de estimación de disparidad estéreo (stereo matching) presentado por Wang y Deng en 2025. En lugar de construir un volumen de coste clásico, la arquitectura propone el desplazamiento entre las vistas izquierda y derecha y lo refina mediante iteraciones de tipo warp-and-refine. Su rasgo distintivo es que reutiliza características de Depth Anything V2 (con adaptadores LoRA) junto a una propuesta de disparidad basada en ViT, lo que permite obtener mapas de disparidad densos a partir de un par de imágenes rectificadas.

La ficha corresponde al repositorio `fastforks/waft-stereo`, gestionado por el usuario `fastforks`. Este repositorio es únicamente una tarjeta de modelo: no aloja pesos. El código de `fastforks` descarga los pesos originales de los autores desde `MemorySlices/WAFT-Stereo` y los verifica frente a un hash SHA-256 registrado en la tarjeta. Se ofrecen dos variantes: `waft-stereo-b@1` (con backbone ViT-B, marcada como no comercial por la licencia heredada de Depth Anything V2) y `waft-stereo-s@1` (con backbone ViT-S, bajo BSD-3-Clause y apta para uso comercial según la tarjeta).

Es relevante ahora porque ofrece una alternativa rápida a los métodos basados en volumen de coste y en redes de flujo óptico, con aceleraciones de entre 4,5x y 5,1x respecto a la implementación original en fp32 cuando se usan los kernels específicos, y con un consumo de memoria reducido (833-1297 MiB en el caso de mayor resolución evaluada en Middlebury 2014). La entrada admite cualquier resolución H x W >= 17 redimensionada o con padding interno, y fue probada hasta 1024x1024 en la variante B y 1024x2048 en la variante S sobre una GPU consumer (RTX 5060 Ti de 16 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: ViT (Depth Anything V2 con LoRA) para extracción de características y propuesta de disparidad, seguida de 3 iteraciones warp-and-refine |
| Parametros totales | no disponible (dos variantes: ViT-B y ViT-S) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | fp16, fp32 (TensorRT fp16/fp32 en la variante S); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | Mixta: código BSD-3-Clause; `waft-stereo-b@1` CC-BY-NC-4.0 (no comercial), `waft-stereo-s@1` BSD-3-Clause (comercial permitido) |
| Formato de pesos | `.pth` (PyTorch); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

WAFT-Stereo sustituye el volumen de coste habitual en los métodos estéreo por un esquema de "warping" iterativo: se generan características de ambas vistas mediante un ViT basado en Depth Anything V2 con adaptadores LoRA, se produce una propuesta inicial de disparidad con un módulo ViT y a continuación se aplican tres iteraciones de warp-and-refine que corrigen el mapa. Esta construcción tiene menos sobrecoste de memoria que los volúmenes 4D y facilita su aceleración con kernels CUDA.

El entrenamiento se realizó sobre un conjunto de datos predominantemente sintético, compuesto por doce datasets: FlyingThings3D, Driving y Monkaa de Freiburg SceneFlow, TartanAir, el dataset sintético CREStereo de Megvii, NVIDIA Falling Things, MPI Sintel stereo, Virtual KITTI 2, UnrealStereo4K, WMGStereo-150k, HR-VS, Spring y TartanGround, además del Foundation Stereo Dataset de NVIDIA. La tarjeta indica explícitamente que ninguno de esos doce conjuntos contiene imágenes de ETH3D, Middlebury o KITTI, lo que implica una evaluación "out-of-distribution" sobre esos benchmarks. No se documentan detalles de número total de tokens, esquema de RLHF o DPO; para un modelo denso de visión no aplican en el sentido habitual.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes izquierda/derecha rectificadas.
- Salida en píxeles (vista izquierda).
- Admite entradas de cualquier resolución H x W >= 17 (redimensionado o padding interno).
- Alternativa rápida a los métodos basados en coste; aceleración de 4,5x-5,1x con los kernels específicos frente a la implementación original en fp32.
- No es un modelo de texto, por lo que no tiene tool calling, agentes, capacidades multilingües ni modo de razonamiento.
- Compatible con los backends `portable` y `kernels`, y en la variante S con TensorRT y `torch.compile`.
- No se documentan capacidades de visión más allá de la disparidad estéreo (sin segmentación, detección, etc.).

## Casos de uso

- **Estimación de profundidad para robótica y conducción autónoma**: dado un par de cámaras calibradas, WAFT-Stereo produce un mapa de disparidad de 1024x2048 en la variante S, lo que permite reconstrucción 3D en tiempo casi real sobre GPU consumer; la aceleración de ~4,5x-5,1x con los kernels lo hace viable en bucles de percepción.
- **Visión estéreo en dispositivos de baja potencia**: la variante S alcanza 1024x2048 con 5,3 GiB de asignación pico en fp16 sobre una RTX 5060 Ti de 16 GB; es adecuada para equipos con GPU de gama media.
- **Generación de pares sintéticos para entrenamiento de otros modelos**: los datasets sintéticos empleados (TartanAir, CREStereo, FSDS, etc.) muestran que el modelo se comporta bien en dominios sintéticos; puede usarse para etiquetar pares sintéticos en pipelines propios.
- **Reconstrucción 3D offline de escenas con Middlebury 2014**: en el split half de Middlebury 2014 (994x1482) el modelo procesa la imagen en 225 ms (variante B con kernels) o 152 ms (variante S con kernels), lo que permite procesar lotes de evaluación rápidamente.
- **Investigación en arquitecturas warp-and-refine**: al estar publicado en GitHub (`princeton-vl/WAFT-Stereo`) y tener una integración ligera en `fastforks`, es un punto de partida para sustituir el módulo de propuesta de disparidad o las LoRA de Depth Anything V2.
- **Auto-etiquetado de datasets propios de imagen estéreo**: en aplicaciones como inspección industrial o cartografía aérea con cámaras estéreo, el modelo puede etiquetar pares no anotados generando mapas de disparidad que luego se filtran por consistencia.
- **Comparación y benchmarking de kernels CUDA**: la tarjeta incluye comparativas detalladas (original, portable, kernels, TensorRT, `torch.compile`), por lo que es útil como referencia para desarrollar kernels de álgebra de aprendizaje profundo.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks de precisión (EPE, D1, RMSE) sobre Middlebury, KITTI ni ETH3D. Sólo se ofrecen métricas de tiempo, memoria y aceleración en el repositorio de `fastforks`.

| Modelo | Configuración | 994x1482 Middlebury 2014 half: tiempo (ms) | Memoria pico (MiB, alloc / reserved) |
|---|---|---|---|
| `waft-stereo-b` | original fp32 | 1898 | 5743 / 5876 |
| `waft-stereo-b` | original (optimizado) | 1140 | — |
| `waft-stereo-b` | portable | 1137 | 5775 / 5852 |
| `waft-stereo-b` | kernels | 225 | 1297 / 1492 |
| `waft-stereo-s` | original fp32 | 1252 | 3314 / 3398 |
| `waft-stereo-s` | portable | 649 | 1464 / 1642 |
| `waft-stereo-s` | kernels | 152 | 833 / 920 |

| Modelo | Configuración | 994x1482 sintético: tiempo (ms) | Memoria pico (MiB, alloc / reserved) |
|---|---|---|---|
| `waft-stereo-b` | portable | 1089 | 2712 / 2974 |
| `waft-stereo-b` | kernels | 388 | 1664 / 1932 |
| `waft-stereo-s` | kernels | 284 | 954 / 1102 |

Aceleraciones reportadas con kernels: 5,1x y 5,0x (B, frente a original y portable), 4,5x y 4,3x (S). En `torch.compile` sobre 994x1482, `waft-stereo-b` pasa de 1089 ms a 571 ms y `waft-stereo-s` de 649 ms a 357 ms. Con TensorRT en la variante S se reporta 170 ms sobre 994x1482.

## Requisitos de hardware

- **VRAM**: según cuantización y variante. En fp16 sobre RTX 5060 Ti de 16 GB: `waft-stereo-b` a 1024x1024 exige 3,2 GiB asignados (4,7 reservados); `waft-stereo-s` a 1024x2048 exige 5,3 GiB asignados (8,3 reservados). En 994x1482 sobre Middlebury 2014 half: entre 833 y 1297 MiB con kernels, hasta 5743 MiB en original fp32.
- **GPU recomendadas**: cualquier GPU NVIDIA con CUDA y al menos 8 GB es suficiente para las resoluciones probadas. Se probaron explícitamente en RTX 5060 Ti 16 GB. No se documentan pruebas en A100, H100, L4 ni RTX 4090.
- **Cabe en GPU consumer**: sí, en RTX 5060 Ti 16 GB (prueba documentada) y presumiblemente en GPUs con 8 GB o más para las resoluciones medias; no hay datos para GPU de menos de 8 GB.
- **Opciones de despliegue**: PyTorch con backend `portable` (nativo), backend `kernels` (kernels de `fastforks/kernel-libs`), `torch.compile` (soportado, con coste de compilación de 95-104 s) y TensorRT (sólo documentado para la variante S; la API pública no está disponible para la variante B).
- **Latencia y throughput**: en 994x1482, entre 152 ms (S con kernels) y 225 ms (B con kernels) sobre RTX 5060 Ti. No se proporciona throughput en imágenes/segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento (994x1482, kernels) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAFT-Stereo (B) | no disponible | 1024x1024 probado | 225 ms, 1297 MiB | CC-BY-NC-4.0 (no comercial) | HF `MemorySlices/WAFT-Stereo` + código GitHub `princeton-vl` |
| WAFT-Stereo (S) | no disponible | 1024x2048 probado | 152 ms, 833 MiB | BSD-3-Clause (comercial) | HF `MemorySlices/WAFT-Stereo` + código GitHub |
| Otras redes estéreo (RAFT-Stereo, FoundationStereo, IGEV-Stereo) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no contiene comparativas cuantitativas con modelos de la misma categoría; no se dispone de datos verifiables para completar la tabla.

## Limitaciones y advertencias

- **Uso comercial**: `waft-stereo-b@1` no es apta para uso comercial (CC-BY-NC-4.0 heredada de Depth Anything V2 ViT-B). `waft-stereo-s@1` es BSD-3-Clause y permite uso comercial, pero la tarjeta advierte de que ambos checkpoints se entrenaron con el NVIDIA Foundation Stereo Dataset (FSD), cuyos términos para modelos entrenados no están claros.
- **Repositorio de solo tarjeta**: `fastforks/waft-stereo` no aloja pesos; los pesos provienen de `MemorySlices/WAFT-Stereo` y se verifican con SHA-256. Si el enlace del autor cambia o desaparece, la ficha queda inservible.
- **Datos de entrenamiento sintéticos**: todos los datasets de entrenamiento son sintéticos; la evaluación en dominios reales (KITTI, Middlebury, ETH3D) es out-of-distribution y no se han reportado métricas de precisión en la información disponible.
- **Idiomas / texto**: el modelo no procesa texto; la etiqueta "Idiomas soportados" se marca como no disponible por esa razón.
- **Resolución**: sólo se probó up to 1024x1024 (B) y 1024x2048 (S); en la tabla de tamaños fijos el campo aparece como "SKIPPED" en 480x640, 720x1280, 1080x1920 y 3000x4000 para la variante B en modo portable, por lo que el comportamiento a esas resoluciones no está validado.
- **TensorRT**: la API pública para TensorRT no está disponible en la variante B; sólo se probó de forma "standalone" y con resultados inferiores al modo portable (1209 ms frente a 363 ms en 384x1248), lo que sugiere que la integración TensorRT no está madura para B.
- **Cuantizaciones**: no se documentan opciones de cuantización más allá de fp16/fp32; no hay GGUF, no hay 4-bit/8-bit, por lo que no es desplegable en `llama.cpp` ni en Ollama.
- **Consistencia de disparidad**: la salida es un mapa de disparidad en vista izquierda; no hay post-proceso documentado de filtrado por consistencia izquierda-derecha ni de relleno de oclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/waft-stereo
- Repositorio de pesos originales: https://huggingface.co/MemorySlices/WAFT-Stereo
- Código de la integración fastforks: https://github.com/kleinicke/fastforks
- Repositorio original WAFT-Stereo: https://github.com/princeton-vl/WAFT-Stereo (commit `c534320860f4bbb2c0df896e3ccb95de49284aec`)
- Licencia original: https://github.com/princeton-vl/WAFT-Stereo/blob/c534320860f4bbb2c0df896e3ccb95de49284aec/LICENSE
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Tarjeta TOML (hashes completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/waft_stereo/card.toml
- Pesos variante B: https://huggingface.co/MemorySlices/WAFT-Stereo/resolve/dfcf8ac0b65966aaaec86abb682030ae6ed66a8e/SynLarge/DAv2B-4.pth
- Pesos variante S: https://huggingface.co/MemorySlices/WAFT-Stereo/resolve/dfcf8ac0b65966aaaec86abb682030ae6ed66a8e/SynLarge/DAv2S-4.pth
