# fastforks/cas-gwcnet

## Resumen

Cas-GwcNet es un modelo de estimación de disparidad estéreo (stereo matching) propuesto por Gu et al. en 2020 y empaquetado para el ecosistema de inferencia `fastforks` bajo el identificador `fastforks/cas-gwcnet`. Su tarea es recibir un par de imágenes estéreo rectificadas (izquierda y derecha) y producir un mapa de disparidad en píxeles correspondiente a la vista izquierda. Se trata de una red convolucional de tipo cascade stereo: dos etapas con volúmenes de coste de 48 y 24 hipótesis de disparidad, donde la segunda etapa se restringe alrededor del resultado de la primera.

La arquitectura emplea hourglasses 3D al estilo de GwcNet, con dos variantes según la forma de construir el volumen de coste: `(c)` por concatenación y `(gc)` por combinación de concatenación y correlación por grupos (group-wise correlation). El modelo es relevante para pipelines de visión por computador que requieren profundidad densa a partir de cámaras estéreo, con soporte de tres backends de ejecución (`portable`, `kernels` y code paths con `torch.compile`), soporte fp16 y comparativas publicadas de latencia y memoria en una GPU consumer (RTX 5060 Ti 16 GB).

El repo de Hugging Face es únicamente una model card: no aloja los pesos. `fastforks` descarga los checkpoints de los autores originales y verifica su integridad mediante SHA-256. Los checkpoints disponibles son `cas-gwcnet-c-sceneflow@1` y `cas-gwcnet-gc-sceneflow@1`, entrenados sobre SceneFlow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de estimación estéreo cascade, hourglasses 3D al estilo GwcNet con dos etapas (48 y 24 hipótesis de disparidad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; tamaño mínimo de entrada 225x225 para `c` y 32x32 para `gc`, padding a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (backends `portable` y `kernels`); fp32 en ejecución de referencia del código original |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | other (`see-model-card`); código MIT, licencia de pesos no explicitada por los autores |
| Formato de pesos | checkpoints `.ckpt` de PyTorch de los autores originales (no alojados en Hugging Face) |
| Pipeline / tarea | `depth-estimation` / `stereo` |
| Entrada | par de imágenes estéreo rectificadas (izquierda y derecha) |
| Salida | mapa de disparidad en píxeles (vista izquierda) |
| Backends soportados | `portable`, `kernels` |
| Variantes | `cas-gwcnet-c-sceneflow@1`, `cas-gwcnet-gc-sceneflow@1` |
| Idioma de documentación | inglés |

## Arquitectura y entrenamiento

Cas-GwcNet (cascade stereo, Gu et al. 2020) utiliza un esquema en cascada de dos etapas. En la primera etapa se construye un volumen de coste con 48 hipótesis de disparidad; en la segunda, el volumen se estrecha a 24 hipótesis centradas alrededor de la solución estimada en la primera etapa. El backbone está formado por hourglasses 3D al estilo GwcNet. Existen dos variantes de construcción del volumen de coste: `(c)`, que concatena las representaciones de ambas entradas, y `(gc)`, que combina correlación por grupos con concatenación. La salida final es un mapa de disparidad denso para la vista izquierda.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se indica en la información disponible la composición exacta del dataset, el número de tokens (no aplica) ni la existencia de etapas de ajuste adicionales como RLHF o DPO. El backend `kernels` reimplementa las operaciones nativas de la arquitectura y reduce latencia y memoria frente al código original (hasta 3,9x de aceleración en `c` y 1,6x en `gc` sobre 994x1482 en Middlebury 2014 half), y frente al backend `portable` (3,3x y 1,3x respectivamente).

## Capacidades

- Estimación de disparidad estéreo densa a partir de pares de imágenes rectificadas.
- Generación de mapas de profundidad implícitos mediante la relación entre disparidad y distancia focal/baseline (el modelo solo produce disparidad).
- Ejecución en fp16 y fp32 según backend.
- Soporte de `torch.compile` (reduce la latencia de 326 ms a 295 ms en `c` y de 438 ms a 383 ms en `gc`, con un coste de compilación de en torno a 62-64 s).
- Soporte del backend `kernels` con aceleración y reducción de pico de memoria.
- Resolución de entrada flexible: cualquier H x W >= 225 para `c` y cualquier H x W >= 32 para `gc`, con padding a múltiplo de 32.
- Resoluciones probadas hasta 1988x2880 en RTX 5060 Ti 16 GB (fp16), con pico de memoria asignada de 8,2 GiB (`c`, portable) y 9,4 GiB (`gc`, portable).
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso, agentes, visión general ni audio.

## Casos de uso

- **Estéreo en robótica móvil**: a partir de una pareja de cámaras calibradas y rectificadas, el modelo genera un mapa de disparidad por fotograma que se convierte a profundidad métrica para planificación de trayectorias; la variante `c` ofrece latencia de 44,8 ms a 480x640 en modo `kernels` en una GPU consumer, adecuada para ciclos de control a decenas de hercios.
- **Vehículos autónomos de bajo coste / ADAS**: la variante `gc` procesa pares estéreo de 720x1280 en 213,7 ms con backend `kernels` y 1,45 GiB de pico asignado, lo que permite montar percepción de profundidad en GPUs de borde sin recurrir a LiDAR.
- **Reconstrucción 3D y fotogrametría**: pipelines offline que procesan pares estéreo a resolución 994x1482 en 99 ms (`c`, kernels) o 119 ms (`gc`, kernels), con memorias de 1,18 y 1,26 GiB respectivamente, para generar nubes de puntos o mallas densas.
- **Inspección industrial y medición óptica**: uso de mapas de disparidad para medir distancias y relieves en líneas de producción, aprovechando la flexibilidad de tamaño de entrada (múltiplo de 32) y la cuantización fp16.
- **Procesamiento de vídeo estéreo a gran escala**: la combinación `torch.compile` más backend `kernels` reduce el coste por fotograma; a 1080x1920 el backend `kernels` tarda 316,1 ms en `c` y 493,8 ms en `gc`, lo que permite throughput de varios fotogramas por segundo en una sola RTX 5060 Ti.
- **Investigación en visión por computador**: reproducción de resultados de Cas-GwcNet sobre Middlebury 2014 y SceneFlow, comparando la fidelidad numérica de los backends `portable` y `kernels` frente al código original, y sirviendo de baseline para nuevos métodos de matching estéreo.
- **Integración en frameworks de percepción**: el modelo se puede invocar desde el runtime `fastforks`, que descarga los pesos de los autores y verifica su hash SHA-256, simplificando la reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

Los datos disponibles en la model card son de latencia, memoria y aceleración; no se han publicado resultados de métricas de precisión (EPE, D1, etc.) completos en la información disponible, ya que la tabla de "Accuracy" aparece truncada en el contenido proporcionado.

**Estéreo, Middlebury 2014 half, 994x1482** (tiempo en ms y memoria en MiB, asignada / reservada):

| Variante | Original fp32 | Original | Portable | Kernels | Acel. kernels vs original | Acel. kernels vs portable | Mem. original | Mem. portable | Mem. kernels |
|---|---|---|---|---|---|---|---|---|---|
| `cas-gwcnet-c-sceneflow` | 656 | 389 | 326 | 99,0 | 3,9x | 3,3x | 2791 / 2970 | 1704 / 2188 | 1180 / 1430 |
| `cas-gwcnet-gc-sceneflow` | 862 | 567 | 472 | 358 | 1,6x | 1,3x | 8317 / 8730 | 2338 / 2794 | 2272 / 2514 |

**Estéreo sintético, 994x1482**:

| Variante | Original fp32 | Original | Portable | Kernels | Acel. vs portable | Mem. portable | Mem. kernels |
|---|---|---|---|---|---|---|---|
| `cas-gwcnet-gc-sceneflow` | – | – | 438 | 119 | 3,7x | 2111 / 2248 | 1260 / 1432 |

**`torch.compile` y TensorRT, 994x1482**:

| Variante | Portable | Compile | TensorRT (fp16) | Kernels | Compilación (primera llamada en frío) |
|---|---|---|---|---|---|
| `cas-gwcnet-c-sceneflow` | 326 ms | 295 ms | API pública no disponible | 99,0 ms | 61,7 s |
| `cas-gwcnet-gc-sceneflow` | 438 ms | 383 ms | API pública no disponible | 119 ms | 63,7 s |

**Tamaños fijos (tiempo / pico asignado / pico reservado, MiB)**:

| Variante | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|---|
| `c` | portable | 61,3 ms / 465 / 738 | 195,5 ms / 1386 / 2160 | 452,8 ms / 3046 / 4720 | OOM |
| `c` | kernels | 44,8 ms / 442 / 568 | 135,5 ms / 1242 / 1586 | 316,1 ms / 2692 / 3408 | OOM |
| `gc` | portable | 86,7 ms / 533 / 1166 | 281,6 ms / 1588 / 3308 | 647,4 ms / 3494 / 7262 | OOM |
| `gc` | kernels | 66,9 ms / 510 / 956 | 213,7 ms / 1449 / 2606 | 493,8 ms / 3147 / 5634 | OOM |

**Arranque y primera llamada**:

| Variante | Carga (original) | Carga (portable) | Carga (kernels) | Primera llamada (original) | Primera llamada (portable) | Primera llamada (kernels) |
|---|---|---|---|---|---|---|
| `c` | 0,48 s (375x1242) | 0,37 s (375x1242) | 0,65 s (375x1242) | 0,41 s (375x1242) | 0,23 s (375x1242) | 0,07 s (375x1242) |
| `gc` | 0,39 s | 0,37 s (375x1242) | 0,64 s (375x1242) | 0,64 s | 0,28 s (375x1242) | 0,07 s (375x1242) |

Los datos de referencia se midieron en una RTX 5060 Ti 16 GB (sm_120); protocolo y caveats completos enlazados en la sección de enlaces.

## Requisitos de hardware

- VRAM estimada (pico asignado, fp16, backend `kernels`): 442 MiB a 480x640, 1,24 GiB a 720x1280 y 2,69 GiB a 1080x1920 para la variante `c`; 510 MiB, 1,45 GiB y 3,15 GiB respectivamente para `gc`.
- VRAM estimada en modo `portable`: 465 MiB (480x640), 1,39 GiB (720x1280) y 3,05 GiB (1080x1920) en `c`; 533 MiB, 1,59 GiB y 3,49 GiB en `gc`.
- A resolución 1988x2880: 8,2 GiB asignados (9,2 reservados) para `c`; 9,4 GiB asignados (14,1 reservados) para `gc`, en RTX 5060 Ti 16 GB.
- A 12 MP (3000x4000) ambas variantes provocan OOM en 16 GB.
- GPU recomendadas: cualquier GPU CUDA con 16 GB o más para resoluciones altas; RTX 5060 Ti 16 GB ha sido el hardware validado. GPUs consumer con 4-8 GB son suficientes para resoluciones 480x640 y 720x1280.
- Cabe en GPU consumer: sí, incluidas RTX 5060 Ti 16 GB y tarjetas de gama media con al menos 4 GB para resoluciones bajas. No se dispone de datos para A100, H100 o RTX 4090 en la información proporcionada.
- Opciones de despliegue: runtime `fastforks` con backends `portable` y `kernels`; `torch.compile`; el backend TensorRT no está disponible mediante API pública. No se menciona soporte de ONNX Runtime, vLLM, llama.cpp ni TGI (no aplica a un modelo de visión).
- Latencia y throughput: 99 ms (c, kernels) y 358 ms (gc, kernels) a 994x1482; 44,8 ms (c) y 66,9 ms (gc) a 480x640; 316,1 ms (c) y 493,8 ms (gc) a 1080x1920, todo con el backend `kernels` en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cas-GwcNet `c` (este modelo) | Cascade stereo CNN | no disponible | H x W >= 225, múltiplo de 32 | 99 ms a 994x1482 (kernels, RTX 5060 Ti) | Código MIT; licencia de pesos no explicitada | Pesos en enlace del autor, card en Hugging Face |
| Cas-GwcNet `gc` (este modelo) | Cascade stereo CNN | no disponible | H x W >= 32, múltiplo de 32 | 358 ms a 994x1482 (kernels) | Código MIT; licencia de pesos no explicitada | Pesos en enlace del autor, card en Hugging Face |
| GwcNet (base) | Stereo CNN single-stage | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos estéreo (LEAStereo, RAFT-Stereo, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros ni de benchmarks de otras variantes GwcNet o métodos estéreo en la información proporcionada, más allá de las comparativas internas de latencia y memoria del propio Cas-GwcNet.

## Limitaciones y advertencias

- El repo `fastforks/cas-gwcnet` no aloja pesos: la reproducibilidad depende de descargar los checkpoints desde los enlaces de los autores y verificar los hashes SHA-256, por lo que la disponibilidad futura de esas URLs no está garantizada.
- El modelo solo produce disparidad para pares rectificados; cualquier calibración incorrecta o falta de rectificación degrada la salida. No genera texto, no soporta idiomas ni tool calling.
- Licencia: el código original es MIT, pero los autores no declaran una licencia específica de pesos. La model card indica "MIT (asumida a partir del código)" y recomienda revisarla antes de cualquier uso; el repositorio original se describe como "research-use package".
- Resolución 3000x4000 provoca OOM en 16 GB; para imágenes de alta resolución es necesario redimensionar o teselar.
- La variante `c` requiere una entrada mínima de 225x225, mientras que `gc` admite 32x32.
- El backend `kernels` ofrece menor latencia y memoria que `portable`, pero depende de kernels personalizados; la disponibilidad depende del hardware CUDA (validado en sm_120).
- `torch.compile` requiere compilación de 61,7-63,7 s en la primera llamada en frío, lo que penaliza despliegues de arranque frecuente.
- No se dispone de métricas de precisión (EPE/D1) en el contenido recibido, por lo que las decisiones de calidad sobre datasets propios deben basarse en validación local.
- No se han publicado datos sobre sesgos, alucinaciones aplicables al dominio (no genera texto) ni limitaciones de idioma; no aplica. Sí aplica la limitación de dominio: el modelo está entrenado sobre SceneFlow (sintético) y su generalización a escenas reales fuera de Middlebury no está documentada en la información disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/cas-gwcnet
- Repositorio `fastforks`: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original `cascade-stereo` (commit `2ae7da65515c`): https://github.com/alibaba/cascade-stereo
- Licencia del README original: https://github.com/alibaba/cascade-stereo/blob/2ae7da65515c82025383a0fbee8d6fe063dc7101/CasStereoNet/README.md#L17-L19
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/cas_gwcnet/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos de `cas-gwcnet-c-sceneflow`: https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/cascade-stereo/CasStereoNet/gwcnet-c/casgwcnet-c-2.ckpt
- Pesos de `cas-gwcnet-gc-sceneflow`: https://virutalbuy-public.oss-cn-hangzhou.aliyuncs.com/share/cascade-stereo/CasStereoNet/gwcnet/casgwcnet.ckpt
