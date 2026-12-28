# addls/Vision-SmolMamba

## Resumen

Vision-SmolMamba es un modelo de visión artificial de tipo spiking state-space model (SSM con neuronas de disparo) desarrollado por el usuario addls, con repositorio de código en GitHub. Resuelve tareas de clasificación de imágenes estáticas, visión basada en eventos (event-based vision), detección de objetos y segmentación semántica, combinando modelos de espacio de estados con redes neuronales de disparo (SNN) y una técnica propia de poda de tokens guiada por spikes denominada SST-TP (Spike-Guided Token Pruning).

El modelo se publica en varias configuraciones: Vision-SmolMamba-8-512 (8 bloques, 26,4 M de parámetros) para ImageNet-1K y tareas densas sobre COCO 2017, y Vision-SmolMamba-2-512 para imágenes pequeñas (CIFAR-10, CIFAR-100) y clasificación de eventos (CIFAR10-DVS, DVS128 Gesture). La innovación principal es SST-TP, que reduce el coste energético un 39,5 % en ImageNet-1K manteniendo una precisión Top-1 del 75,0 %, y mejora el throughput en A100 entre un 15,6 % y un 19,4 % con lotes de 16 a 64.

Es relevante ahora porque propone una alternativa eficiente en energía a los transformers de visión convencionales para escenarios de visión de bajo consumo y visión por eventos, con checkpoints, logs y auditorías de energía publicados de forma reproducible. El repositorio ocupa 2,5 GB e incluye pesos en formato PyTorch state_dict (no safetensors ni GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking state-space model (SSM con neuronas de disparo) con poda de tokens guiada por spikes (SST-TP); backbone de 8 bloques (variante 8-512) o 2 bloques (variante 2-512) |
| Parametros totales | 26,4 M (Vision-SmolMamba-8-512 en ImageNet-1K); no disponible para la variante 2-512 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No aplica (modelo de visión); entrada estática 224×224 RGB o eventos [B, 16, 2, 128, 128]; 512×512 en tareas densas |
| Tipos de cuantizacion | No disponible (los checkpoints publicados son FP32/FP16 PyTorch) |
| Idiomas soportados | No aplica (modelo de visión); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (.pth, cargables con weights_only=True) |

## Arquitectura y entrenamiento

Vision-SmolMamba combina modelos de espacio de estados (SSM) con redes neuronales de disparo (SNN), procesando la entrada a lo largo de T pasos temporales (T = 4 para imágenes estáticas, T = 16 para datos de eventos). La técnica SST-TP (Spike-Guided Token Pruning) poda tokens intermedios guiándose por la actividad de los spikes, reduciendo el cómputo y la energía en inferencia. El modelo se evaluó con un modelo energético de 45 nm (4,6 pJ/MAC, 0,9 pJ/AC).

El entrenamiento se realizó sobre ImageNet-1K (50.000 imágenes de validación, recorte central 224×224 a 0,875), CIFAR-10 y CIFAR-100 (300 épocas), CIFAR10-DVS y DVS128 Gesture (200 épocas, 3 semillas), y COCO 2017 para detección FCOS y segmentación Semantic FPN (12 épocas a 512×512). No se especifican en la información disponible el volumen total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. El repositorio incluye además checkpoints de líneas base SSM 1D (P-SpikeSSM y SpikingSSM) para comparación.

## Capacidades

- Clasificación de imágenes estáticas (ImageNet-1K, CIFAR-10, CIFAR-100).
- Clasificación de visión basada en eventos (CIFAR10-DVS, DVS128 Gesture) con entradas de 16 pasos temporales.
- Detección de objetos con cabeza FCOS sobre COCO 2017.
- Segmentación semántica con cabeza Semantic FPN sobre COCO 2017.
- Inferencia con poda adaptativa de tokens mediante SST-TP, con control de la relación precisión/energía.
- Procesamiento temporal mediante pasos de tiempo T configurables (T = 4 en imágenes, T = 16 en eventos).
- Ejecución con CUDA Graphs en FP16 para maximizar throughput en A100.
- No dispone de tool calling, capacidades de agente, generación de texto ni capacidades multilingües (es un modelo exclusivamente visual).

## Casos de uso

- Clasificación de imágenes en dispositivos de bajo consumo: la variante 8-512 con SST-TP reduce el consumo a 5,3 mJ por imagen en el modelo energético de 45 nm, adecuada para cámaras inteligentes y sensores con presupuesto energético restringido.
- Visión por eventos en robótica: los checkpoints de DVS128 Gesture (98,38 % Top-1 medio) permiten reconocimiento de gestos con sensores de eventos de alta velocidad y bajo consumo.
- Detección de objetos en pipelines de producción: la cabeza FCOS alcanza 30,14 AP con una latencia de 12,89 ms por imagen a 512×512 en FP16 sobre una A100, apta para inspección visual en línea.
- Segmentación semántica para análisis de escenas: Semantic FPN obtiene 62,25 mIoU con 7,52 ms de latencia, utilizable en segmentación de imágenes médicas o industriales.
- Inferencia por lotes en servidores: con lotes de 16 a 64, SST-TP mejora el throughput entre un 15,6 % y un 19,4 % (hasta 958,9 img/s en A100), adecuado para servicios de clasificación a gran escala.
- Investigación en eficiencia energética de SNN: los logs, auditorías de energía y visualizaciones de tokens retenidos permiten reproducir y comparar variantes con y sin SST-TP.
- Prototipado de visión neuromórfica: los checkpoints de CIFAR-10/CIFAR-100 (95,99 % y 79,58 % Top-1 medio) sirven como línea base reproducible para experimentos con SSM spiking.

## Benchmarks y rendimiento

ImageNet-1K (50.000 imágenes, recorte 224×224 a 0,875, T = 4, 26,4 M de parámetros, energía estimada en modelo de 45 nm):

| Modelo | Top-1 (%) | Top-5 (%) | Energía (mJ/img) |
|---|---:|---:|---:|
| Vision-SmolMamba-8-512 (sin SST-TP) | 75,3 | 92,5 | 8,8 |
| Vision-SmolMamba-8-512 (con SST-TP) | 75,0 | 92,1 | 5,3 (−39,5 %) |

Valores exactos: 74,96 % / 92,05 % / 5,30 mJ con SST-TP y 75,30 % / 92,47 % / 8,76 mJ sin SST-TP.

Clasificación de imágenes pequeñas y eventos (Vision-SmolMamba-2-512, 64 tokens iniciales, media de 3 semillas):

| Dataset | T | Épocas | Top-1 (media ± std) | Mejor |
|---|---:|---:|---:|---:|
| CIFAR-10 | 4 | 300 | 95,99 ± 0,04 | 96,03 |
| CIFAR-100 | 4 | 300 | 79,58 ± 0,12 | 79,71 |
| CIFAR10-DVS | 16 | 200 | 81,63 ± 0,83 | 82,30 |
| DVS128 Gesture | 16 | 200 | 98,38 ± 0,20 | 98,61 |

COCO 2017 (backbone de 8 bloques a 512×512, 12 épocas, latencia batch-1 en FP16 sobre una A100):

| Tarea | Selección de tokens | Métrica | Latencia (ms) |
|---|---|---:|---:|
| Detección FCOS | sin SST-TP | 32,22 AP | 12,20 |
| Detección FCOS | con SST-TP | 30,14 AP | 12,89 |
| Semantic FPN | sin SST-TP | 63,41 mIoU | 7,10 |
| Semantic FPN | con SST-TP | 62,25 mIoU | 7,52 |

Throughput en A100 (ImageNet-1K, FP16 con CUDA Graphs, batch-1 en la tabla):

| Lote | Sin SST-TP (img/s) | Con SST-TP (img/s) | Aceleración |
|---:|---:|---:|---:|
| 1 | 376,6 | 216,8 | 0,58× |
| 16 | 791,7 | 915,4 | 1,16× |
| 32 | 805,4 | 951,8 | 1,18× |
| 64 | 803,1 | 958,9 | 1,19× |

Líneas base SSM 1D (Top-1 tras 200 épocas, %):

| Modelo | CIFAR-100 | CIFAR10-DVS | DVS128 Gesture |
|---|---:|---:|---:|
| P-SpikeSSM | 51,69 | 53,90 | 85,07 |
| SpikingSSM | 60,61 | 54,80 | 91,32 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 26,4 M de parámetros en FP32 los pesos ocupan aproximadamente 106 MB, por lo que la huella es reducida frente a modelos de cientos de millones de parámetros.
- GPU recomendadas: A100 para las mediciones publicadas de latencia y throughput (FP16 con CUDA Graphs); no se han publicado mediciones en H100 ni en GPUs de consumo.
- GPU de consumo: por el tamaño de 26,4 M de parámetros, cabe previsiblemente en cualquier GPU de consumo moderna (RTX 3060, RTX 4090), aunque no se aportan cifras medidas.
- Despliegue: los checkpoints son state_dict de PyTorch y requieren el código de `models.create_model` del repositorio de GitHub; no se distribuyen versiones GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: 12,20–12,89 ms (FCOS, batch-1) y 7,10–7,52 ms (Semantic FPN) a 512×512 en FP16 sobre una A100.
- Throughput medido: 216,8–958,9 img/s en A100 según lote y uso de SST-TP.
- Nota importante: con lote 1, SST-TP reduce el throughput a 216,8 img/s frente a 376,6 img/s sin poda (0,58×); la mejora aparece a partir de lote 16.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vision-SmolMamba-8-512 | SSM spiking | 26,4 M | 224×224 (ImageNet), 512×512 (COCO) | 75,0 % Top-1 (SST-TP), 5,3 mJ/img | Apache 2.0 | Hugging Face y GitHub |
| SpikingSSM (línea base) | SSM spiking 1D | No disponible | CIFAR/eventos | 60,61 % CIFAR-100, 91,32 % DVS128 | No disponible | Checkpoints incluidos en el repo |
| P-SpikeSSM (línea base) | SSM spiking 1D | No disponible | CIFAR/eventos | 51,69 % CIFAR-100, 85,07 % DVS128 | No disponible | Checkpoints incluidos en el repo |

No se dispone en la información proporcionada de comparaciones con transformers de visión convencionales (ViT, DeiT) u otros modelos spiking de tercera parte; no disponible.

## Limitaciones y advertencias

- El modelo está orientado a visión; no genera texto ni soporta instrucciones en lenguaje natural.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por la comunidad.
- La precisión de ImageNet-1K con SST-TP (75,0 %) es inferior a la sin poda (75,3 %), y en COCO la poda reduce 2,08 AP en FCOS y 1,16 mIoU en Semantic FPN: hay que evaluar el compromiso precisión/energía.
- Con lote 1, SST-TP penaliza el throughput (0,58×), por lo que no es adecuado para despliegues de una sola imagen sin lotes.
- La latencia de detección y segmentación aumenta ligeramente con SST-TP (12,89 frente a 12,20 ms y 7,52 frente a 7,10 ms).
- Los pesos están en formato state_dict de PyTorch y dependen del código de `create_model` del repositorio, lo que complica la portabilidad a frameworks de inferencia estándar.
- No se han publicado datos sobre sesgos del modelo ni sobre el volumen y composición exactos del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de robustez en producción.
- Las estimaciones de energía (5,3 mJ/img) proceden de un modelo de 45 nm y no de mediciones en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/addls/Vision-SmolMamba
- Repositorio GitHub: https://github.com/dwbai95/Vision-SmolMamba
- Manifiesto de archivos: https://huggingface.co/addls/Vision-SmolMamba/blob/main/manifest.json
- Checksums SHA-256: https://huggingface.co/addls/Vision-SmolMamba/blob/main/SHA256SUMS.txt
