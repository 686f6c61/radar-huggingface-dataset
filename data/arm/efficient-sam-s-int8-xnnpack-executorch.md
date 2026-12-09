# Arm/efficient-sam-s-int8-xnnpack-executorch

## Resumen

EfficientSAM-S INT8 XNNPACK ExecuTorch es una version optimizada por Arm del modelo EfficientSAM-S de Meta AI Research, orientada a segmentacion de imagenes guiada por cajas (box-prompted) sobre CPUs Arm en la nube. El modelo original, desarrollado por Yunyang Xiong et al., emplea un enfoque de destilacion de SAM (Segment Anything Model) para obtener un segmentador mas ligero manteniendo una calidad cercana. Arm ha convertido los pesos a formato ExecuTorch `.pte` con cuantizacion INT8 dinamica y ha validado su comportamiento sobre AWS Graviton G4 con backend XNNPACK + KleidiAI.

La relevancia de esta ficha radica en que demuestra un flujo completo de despliegue en produccion sobre CPU: reduce el tamano del modelo de 106,77 MB a 31,96 MB (3,34x menor), baja el pico de memoria de 1655,73 MB a 913,91 MB (1,81x menos) y mejora la latencia p50 de 2030,93 ms a 1573,85 ms (1,29x mas rapido), manteniendo practicamente intacta la precision (mIoU 74,7769% frente a 74,7779% del original). El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache-2.0.

El modelo esta pensado para escenarios donde no hay GPU disponible y se necesita segmentacion interactiva o por deteccion sobre infraestructura CPU Arm, como pipelines de vision en cloud, preprocesado de datasets o sistemas de anotacion asistida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientSAM-S (destilado de SAM, ViT ligero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 PTQ-dinamica, simetrica, per-channel (pesos); activaciones INT8 dinamicas |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` |
| Tamano del artefacto | 31,961 MB (`.pte`) |
| Resolucion de entrada | parches 64x64 (embedding posicional precomputado) |
| Backend / delegado | XNNPACK + KleidiAI (8 hilos) |
| Runtime | ExecuTorch 1.1.0 |
| Dispositivo de referencia | AWS Graviton G4 (Neoverse-V2, aarch64) |

## Arquitectura y entrenamiento

El modelo base EfficientSAM-S es un segmentador de imagenes derivado de SAM mediante destilacion, disenado para reducir el coste computacional del SAM original manteniendo su capacidad de segmentacion guiada por prompts (en este caso, cajas). La version publicada por Arm no reentrena el modelo: parte de los pesos originales de `efficient_sam_s` y aplica un flujo de conversion hardware-aware hacia ExecuTorch, con cuantizacion INT8 post-entrenamiento dinamica, simetrica y per-channel en los pesos, sin necesidad de conjunto de calibracion.

Entre las modificaciones tecnicas aplicadas destaca la precomputacion del embedding posicional para la rejilla de parches 64x64, lo que evita una descomposicion bicubica de upsampling en tiempo de ejecucion. El grafo se ejecuta sobre el delegado XNNPACK combinado con KleidiAI, aprovechando kernels optimizados para Arm. No se han publicado detalles sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF/DPO (no aplica en un modelo de vision).

## Capacidades

- Segmentacion de imagenes guiada por cajas (box-prompted): recibe una imagen y una caja delimitadora y devuelve la mascara del objeto contenido.
- Segmentacion de instancias en pipelines de deteccion: combinable con detectores como ViTDet-H para generar mascaras a partir de las cajas predichas.
- Inferencia en CPU Arm: ejecutable sobre aarch64 sin GPU, con soporte de ExecuTorch Runtime.
- Cuantizacion INT8 con precision practicamente identica al modelo FP32 original.
- No soporta generacion de texto, razonamiento, codigo ni tool calling (no es un LLM).
- No soporta agentes, multi-step reasoning ni capacidades multilingues.
- No incorpora modo thinking, vision generativa ni audio.

## Casos de uso

- Anotacion asistida de datasets de vision: dado un detector o una caja dibujada por un anotador, el modelo genera la mascara del objeto, acelerando el etiquetado sobre CPUs Arm en la nube sin necesidad de GPU.
- Preprocesado en pipelines de vision por computador: integrado como etapa de segmentacion antes de tareas de clasificacion, conteo o medicion, aprovechando la latencia p50 de ~1,57 s por imagen en Graviton G4.
- Segmentacion en entornos cloud CPU-only: despliegue en instancias Arm (Graviton, Ampere Altra, etc.) donde no se dispone de aceleradores y se busca reducir coste por inferencia.
- Sistemas de edicion de imagen o video con seleccion por caja: el usuario dibuja un rectangulo y el modelo devuelve la mascara del objeto, con un pico de memoria de ~914 MB que permite ejecutar varias instancias por nodo.
- Automatizacion de tareas de recorte (cropping) y extraccion de objetos: usar las mascaras generadas para recortar productos, personas o regiones de interes en catalogos y flujos de publicacion.
- Investigacion en destilacion y cuantizacion: el artefacto sirve como referencia reproducible para estudiar el impacto de INT8 dinamico y XNNPACK+KleidiAI sobre modelos de segmentacion.
- Prototipado de sistemas de segmentacion interactiva en CPU: con un ejemplo minimo (`example.py`) y entorno uv bloqueado, se puede levantar rapidamente un servicio de prueba.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre AWS Graviton G4 (Neoverse-V2, Ubuntu 24.04.4 LTS), ExecuTorch 1.1.0, XNNPACK + KleidiAI, batch 1, INT8, 10 warmups + 50 runs:

| Metrica | Baseline (original) | Arm-optimized | Mejora |
|---|---:|---:|---:|
| Latencia p50 | 2030,926 ms | 1573,846 ms | 1,29x |
| Latencia p90 | 2092,376 ms | 1617,133 ms | 1,29x |
| Latencia p99 | 2108,401 ms | 1646,355 ms | 1,28x |
| Throughput | 0,49 FPS | 0,64 FPS | 1,31x |
| Tamano del modelo | 106,772 MB | 31,961 MB | 3,34x menor |
| Pico de memoria | 1655,73 MB | 913,91 MB | 1,81x menos |

Precision sobre COCO 2017 val2017 (5000 muestras):

| Metrica | Baseline | Arm-optimized | Cambio |
|---|---:|---:|---:|
| mIoU (box prompts GT) | 74,7779% | 74,7769% | -0,0010 pp |
| Segm mAP@0.5:0.95 (ViTDet-H) | 41,9351% | 41,9217% | -0,0134 pp |
| Segm mAP@0.5 | 68,8625% | 68,8748% | +0,0123 pp |
| Segm mAP@0.75 | 44,0028% | 43,9678% | -0,0350 pp |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Pico de memoria medido: 913,91 MB en la configuracion de referencia.
- GPU: no requerida. El artefacto esta pensado para CPU Arm (aarch64).
- CPU recomendada: AWS Graviton G4 (Neoverse-V2) como referencia; cualquier CPU Arm con soporte para XNNPACK y KleidiAI (8 hilos configurados) es candidata.
- Cabe en equipos consumer Arm (Raspberry Pi 5, Apple Silicon via Rosetta/aarch64 nativo, etc.) siempre que se disponga de ExecuTorch Runtime y ~1 GB de RAM libre, aunque el rendimiento no esta garantizado.
- Despliegue: ExecuTorch Runtime 1.1.0 con delegado XNNPACK + KleidiAI. El repositorio incluye `pyproject.toml`, `uv.lock`, `.python-version` y `example.py` para reproducibilidad.
- Latencia y throughput de referencia: 1573,846 ms p50 (0,64 FPS) en Graviton G4 con batch 1.
- No se proporcionan datos para vLLM, llama.cpp, Ollama ni TGI (no aplican: no es un LLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientSAM-S INT8 (este) | no disponible | imagen + caja (parches 64x64) | ExecuTorch `.pte` INT8 | Apache-2.0 | Hugging Face |
| EfficientSAM-S original (FP32) | no disponible | imagen + caja | PyTorch | Apache-2.0 | GitHub yformer/EfficientSAM |
| SAM (original, Meta) | 632 M (ViT-H) | imagen + punto/caja/mascara | PyTorch | Apache-2.0 | Repo oficial Meta |
| MobileSAM | ~10 M (ViT-T) | imagen + punto/caja | PyTorch | Apache-2.0 | GitHub ChaoningZhang/MobileSAM |

La comparativa se limita a la familia SAM/EfficientSAM; no se dispone de resultados publicados de otros segmentadores en el mismo hardware de referencia, por lo que la comparacion de rendimiento entre filas no es directa.

## Limitaciones y advertencias

- Modelo de vision: no genera texto, no razona, no soporta tool calling ni agentes. No debe confundirse con un LLM.
- Solo acepta prompts de tipo caja; no soporta prompts por punto, texto ni mascara como SAM original.
- Precision medida sobre COCO 2017 con cajas ground-truth y con ViTDet-H; el rendimiento puede degradarse con dominios distintos (imagenes medicas, satelite, documentos).
- La cuantizacion INT8 introduce pequenas perdidas (hasta -0,035 pp en mAP@0.75); se recomienda re-evaluar sobre datos propios antes de produccion.
- La latencia de ~1,57 s por imagen limita su uso en escenarios de tiempo real estricto (video a alta FPS, robotica reactiva).
- El pico de memoria de ~914 MB condiciona el numero de instancias concurrentes por nodo.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- El rendimiento esta medido sobre Graviton G4 con 8 hilos; otros CPUs Arm pueden ofrecer resultados distintos.
- No se han publicado sesgos especificos ni evaluaciones de robustez fuera de COCO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/efficient-sam-s-int8-xnnpack-executorch
- Revision verificada: https://huggingface.co/Arm/efficient-sam-s-int8-xnnpack-executorch/tree/2a5a917a6e6d37e9e2bb69256a574d5d7ad17d79
- Model card en Arm AI Portal: https://developer.arm.com/ai/models/hugging-face/Arm/efficient-sam-s-int8-xnnpack-executorch/efficientsam-s-int8-pte
- Repositorio original EfficientSAM (Meta AI Research): https://github.com/yformer/EfficientSAM
- ExecuTorch: https://github.com/pytorch/executorch
- XNNPACK: https://github.com/google/XNNPACK
- KleidiAI: https://github.com/ARM-software/kleidiai
