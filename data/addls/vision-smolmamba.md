# addls/Vision-SmolMamba

## Resumen

Vision-SmolMamba es un modelo de visión por computador de tipo spiking state-space model (SSM con neuronas de disparo) desarrollado por el autor addls, publicado en Hugging Face bajo el identificador `addls/Vision-SmolMamba`. Resuelve tareas de clasificación de imagen estática (ImageNet-1K, CIFAR-10, CIFAR-100), clasificación de visión basada en eventos (CIFAR10-DVS, DVS128 Gesture) y predicción densa (detección de objetos con FCOS y segmentación semántica con Semantic FPN sobre COCO 2017).

Su innovación principal es el mecanismo Spike-Guided Token Pruning (SST-TP), que reduce el número de tokens procesados en cada bloque en función de la actividad de los spikes, manteniendo la precisión casi intacta mientras reduce el consumo energético estimado y aumenta el throughput en GPU. El modelo con backbone de 8 bloques y 26,4 M de parámetros alcanza un 75,0 % de Top-1 en ImageNet-1K con 4 pasos temporales, y la variante pequeña 2-512 obtiene un 96,0 % en CIFAR-10 y un 98,4 % en DVS128 Gesture.

Es relevante ahora porque propone una alternativa eficiente en energía a los transformers de visión con neuronas de disparo (Spikformer, SparseSpikformer), con mejoras de throughput del 26,6 % al 60 % en A100 FP16 y una reducción de memoria pico de hasta un 19 % en tareas densas, todo con licencia Apache 2.0 y checkpoints abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking state-space model (SSM con neuronas de disparo) con backbone de bloques y SST-TP (Spike-Guided Token Pruning) |
| Parametros totales | 26,4 M (variante Vision-SmolMamba-8-512, ImageNet-1K); variante 2-512 no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imágenes o eventos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, checkpoints `best_ema.pth`, `best_eval.pth`, `final.pth`, `final_raw.pth`) |

## Arquitectura y entrenamiento

Vision-SmolMamba combina un modelo de espacio de estados (SSM) con neuronas de disparo (spiking neural network) para procesar imágenes estáticas y flujos de eventos. El backbone procesa secuencias de tokens con un escaneo bidireccional (la inferencia recorre cada secuencia en las dos direcciones) y aplica el mecanismo SST-TP, que poda dinámicamente los tokens poco activos guiándose por la actividad de los spikes. El modelo opera en varios pasos temporales `T` (4 en ImageNet-1K y CIFAR, 16 en datasets de eventos), lo que es característico de las redes spike.

Los checkpoints publicados incluyen variantes con y sin SST-TP para comparar el efecto de la poda. En ImageNet-1K se entrenó con backbone de 8 bloques y 512 canales (26,4 M de parámetros); en CIFAR y eventos se usa un backbone de 2 bloques y 512 canales (64 tokens iniciales). En COCO 2017 se empleó un backbone de 8 bloques con FPN de scatter-back a 512×512 durante 12 épocas. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si se usaron técnicas de alineación como RLHF o DPO (no aplicables a un modelo de visión). La inferencia dispone de un motor optimizado que empaqueta tokens válidos, fusiona depthwise convolution, BN y activación spiking en Triton, y usa CUDA Graphs con BN folding desactivado.

## Capacidades

- Clasificación de imágenes estáticas en ImageNet-1K (1000 clases, entrada 224×224).
- Clasificación de imágenes pequeñas en CIFAR-10 y CIFAR-100.
- Clasificación de visión basada en eventos en CIFAR10-DVS y DVS128 Gesture (entradas `[B, 16, 2, 128, 128]` con conteos brutos de frames).
- Detección de objetos con cabeza FCOS (80 clases COCO) sobre backbone de 8 bloques.
- Segmentación semántica con cabeza Semantic FPN (21 clases COCO).
- Poda adaptativa de tokens guiada por spikes (SST-TP) para reducir cómputo y memoria.
- Inferencia con pasos temporales configurables (`T = 4` o `T = 16`) según el tipo de dato.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni procesamiento de texto, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes a gran escala en producción: con 26,4 M de parámetros y 1.487 img/s en A100 a batch 16, el modelo sirve para pipelines de etiquetado automático o moderación de contenido con entrada 224×224 y normalización ImageNet estándar.
- Visión basada en eventos para robótica y drones: la variante 2-512 con entradas `[B, 16, 2, 128, 128]` y un 98,4 % en DVS128 Gesture permite reconocer gestos o movimientos con sensores DVS de bajo consumo, donde la latencia y el consumo energético son críticos.
- Detección de objetos en entornos con memoria limitada: la variante SST-TP reduce la VRAM pico de 12.717 MiB a 10.287 MiB en FCOS sobre COCO, lo que permite desplegar detección en GPUs con menos memoria a cambio de una caída de 2,1 puntos de AP.
- Segmentación semántica en imágenes aéreas o médicas: con 62,3 % de mIoU y 91,8 % de pAcc en Semantic FPN, es adecuado para pipelines de segmentación por píxel donde el coste energético importa (el modelo estima 5,3 mJ en ImageNet frente a 8,8 mJ sin poda).
- Investigación en redes neuronales de disparo: los checkpoints con y sin SST-TP, junto con los logs y auditorías energéticas, permiten reproducir experimentos de eficiencia y comparar con Spikformer o SpikingSSM en una sola A100.
- Clasificación de bajo consumo en dispositivos edge: la variante 2-512 con 0,57 mJ estimados en CIFAR-10 y 96,0 % de precisión es candidata para inferencia en hardware neuromórfico o embebido donde el presupuesto energético es de milijulios.
- Clasificación de gestos en interfaces de usuario: el 98,38 % medio en DVS128 Gesture con 2,56 mJ estimados permite construir interfaces gestuales en tiempo real sobre sensores de eventos.

## Benchmarks y rendimiento

### ImageNet-1K (val, 50.000 imágenes, 224×224, T=4, 26,4 M parámetros)

| Modelo | Top-1 (%) | Top-5 (%) | Energía est. (mJ) |
|---|---:|---:|---:|
| Vision-SmolMamba-8-512 (sin SST-TP) | 75,3 | 92,5 | 8,8 |
| Vision-SmolMamba-8-512 (con SST-TP) | 75,0 | 92,1 | 5,3 (−39,5 %) |

### Clasificación de imágenes pequeñas y eventos (Vision-SmolMamba-2-512, 3 semillas)

| Dataset | T | Top-1 medio ± std (%) | Pico (%) | Retención media (%) | Energía est. (mJ) |
|---|---:|---:|---:|---:|---:|
| CIFAR-10 | 4 | 95,99 ± 0,04 | 96,0 | 60,2 ± 0,5 | 0,57 ± 0,01 |
| CIFAR-100 | 4 | 79,58 ± 0,12 | 79,7 | 61,4 ± 2,9 | 0,66 ± 0,02 |
| CIFAR10-DVS | 16 | 81,63 ± 0,83 | 82,3 | 63,2 ± 2,3 | 2,70 ± 0,05 |
| DVS128 Gesture | 16 | 98,38 ± 0,20 | 98,6 | 47,7 ± 1,3 | 2,56 ± 0,02 |

### COCO 2017 (backbone 8 bloques, FPN scatter-back, 512×512, 12 épocas)

| Tarea (cabeza) | Variante | Precisión (%) | Retención B1→B8 | VRAM pico (MiB) |
|---|---|---:|---:|---:|
| Detección (FCOS, 80 clases) | sin SST-TP | 32,2 / 50,5 / 34,1 (AP/AP50/AP75) | 100,0 % | 12.717 |
| Detección (FCOS, 80 clases) | SST-TP | 30,1 / 48,3 / 31,6 (AP/AP50/AP75) | 43,9 % (85,7→17,4) | 10.287 |
| Segmentación (Sem. FPN, 21 clases) | sin SST-TP | 63,4 / 62,1 / 91,7 (mIoU/fg-mIoU/pAcc) | 100,0 % | 13.017 |
| Segmentación (Sem. FPN, 21 clases) | SST-TP | 62,3 / 60,8 / 91,8 (mIoU/fg-mIoU/pAcc) | 44,3 % (85,7→18,1) | 10.655 |

### Profiling en una A100 FP16

| Modelo | Precisión (%) | Retención media (%) | Batch | Memoria pico incr. (MiB) | Throughput (img/s) |
|---|---:|---:|---:|---:|---:|
| Spikformer (SSA) | 95,8 | 100,0 | 16 / 64 | 173,5 / 641,5 | 5.182,4 / 6.280,7 |
| SparseSpikformer | 95,7 | 85,9 | 16 / 64 | 153,4 / 560,7 | 4.496,0 / 5.620,4 |
| Vision-SmolMamba sin SST-TP | 96,1 | 100,0 | 16 / 64 | 169,5 / 665,5 | 5.785,8 / 7.309,6 |
| Vision-SmolMamba con SST-TP | 96,0 | 60,7 | 16 / 64 | 140,7 / 561,2 | 7.877,2 / 10.048,3 |

En ImageNet-1K, SST-TP mejora el throughput de 1.175,1 a 1.487,3 img/s a batch 16 (+26,6 %) y de 1.095,5 a 1.524,1 img/s a batch 64 (+39,1 %), con latencia p50 de 10,73 ms frente a 13,61 ms (batch 16) y 41,98 ms frente a 58,34 ms (batch 64).

### Baselines SSM spiking 1D (200 épocas, Top-1 %)

| Modelo | CIFAR-10 | CIFAR-100 | CIFAR10-DVS | DVS128 Gesture |
|---|---:|---:|---:|---:|
| P-SpikeSSM | 78,3 | 51,7 | 53,9 | 85,1 |
| SpikingSSM | 84,5 | 60,6 | 54,8 | 91,3 |

## Requisitos de hardware

- VRAM estimada: los perfiles del autor miden memoria incremental pico de 140,7 MiB (batch 16) y 561,2 MiB (batch 64) en CIFAR-10 sin contar los pesos persistentes; en ImageNet-1K, 1.470 MiB (batch 16) y 5.880 MiB (batch 64). El repo ocupa 2,5 GB, lo que da una cota superior del tamaño de los checkpoints.
- GPU recomendadas para tareas densas: en COCO 2017 con FPN a 512×512 se necesitan 10.287 MiB (SST-TP) o 12.717 MiB (sin poda) para detección, y 10.655 / 13.017 MiB para segmentación, lo que requiere GPUs de 16 GB o más (A100, H100, RTX 4090 de 24 GB).
- Cabe en GPU consumer: la clasificación de CIFAR con variante 2-512 cabe en tarjetas de 8 GB (memoria incremental menor de 600 MiB más los pesos persistentes). La variante 8-512 de ImageNet a batch 64 con 5.880 MiB también cabe en RTX 4090 o RTX 3090.
- Opciones de despliegue: PyTorch nativo con el motor de inferencia del repositorio (Triton, CUDA Graphs, BN folding), y `huggingface_hub` para descarga de checkpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: en una A100 FP16 con CUDA Graphs, 7.877 a 10.048 img/s en CIFAR-10 y 1.487 a 1.524 img/s en ImageNet-1K. La latencia p50 en ImageNet es de 10,73 ms (batch 16) y 41,98 ms (batch 64) con SST-TP.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Precisión CIFAR-10 (%) | Throughput A100 batch 64 (img/s) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Vision-SmolMamba (SST-TP) | Spiking SSM | 26,4 M (8-512) | 96,0 | 10.048,3 | Apache 2.0 | Hugging Face |
| Spikformer (SSA) | Spiking Transformer | no disponible | 95,8 | 6.280,7 | no disponible | no disponible |
| SparseSpikformer | Spiking Transformer con poda | no disponible | 95,7 | 5.620,4 | no disponible | no disponible |
| SpikingSSM | Spiking SSM 1D | no disponible | 84,5 | no disponible | no disponible | no disponible |
| P-SpikeSSM | Spiking SSM 1D | no disponible | 78,3 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de clasificaciones erróneas en clases no vistas o dominios fuera de la distribución de entrenamiento (ImageNet, CIFAR, COCO, DVS).
- Sesgos conocidos: no se documentan análisis de sesgo demográfico ni de dominio en la información disponible; los datasets empleados (ImageNet, COCO) tienen sesgos conocidos de representación.
- Limitación de contexto e idioma: no procesa texto ni secuencias largas; la entrada está restringida a imágenes estáticas de 224×224 (con resize bicúbico y crop central) o flujos de eventos de 128×128.
- La poda SST-TP introduce una pérdida de precisión mesurable: −0,3 puntos Top-1 en ImageNet, −2,1 puntos AP en detección COCO y −1,1 puntos mIoU en segmentación. La retención de tokens baja al 43,9 %–47,7 % en las capas profundas, lo que puede degradar casos límite.
- Las estimaciones energéticas (mJ) proceden de un modelo de 45 nm (4,6 pJ/MAC, 0,9 pJ/AC) y no de mediciones reales en hardware neuromórfico; deben interpretarse como comparativas relativas, no absolutas.
- Requisitos de despliegue específicos: la inferencia rápida depende del motor Triton del repositorio y de CUDA Graphs con BN folding desactivado; no hay soporte documentado para CPU ni para formatos cuantizados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las licencias de los datasets de entrenamiento (ImageNet, COCO, CIFAR, DVS) para el uso comercial de los pesos resultantes.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reciente (creado el 28 de diciembre de 2026), sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/addls/Vision-SmolMamba
- Repositorio GitHub: https://github.com/dwbai95/Vision-SmolMamba
- Motor de inferencia: https://github.com/dwbai95/Vision-SmolMamba/tree/main/evaluation
- Manifiesto de ficheros: manifest.json (en el repositorio de Hugging Face)
- Checksums SHA-256: SHA256SUMS.txt (en el repositorio de Hugging Face)
- Paper, blog o demo: no disponible en la información proporcionada
