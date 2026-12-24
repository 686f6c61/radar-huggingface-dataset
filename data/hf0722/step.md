# HF0722/STEP

## Resumen

STEP es un modelo de segmentación semántica desarrollado por HF0722 (repositorio asociado en GitHub de RowanZhao07) que combina características intermedias de DINOv3 con PSPNet y una rama RGB superficial. El modelo se entrena sobre PASCAL VOC 2012 y predice 21 clases (0-20, incluyendo fondo) sobre imágenes redimensionadas a 640 × 640. Su aportación principal es una probabilidad de frontera supervisada que escala tanto el desplazamiento de muestreo como el residuo de clase aplicado a las predicciones de PSPNet.

Se publican tres checkpoints: DINOv3 + PSPNet (línea base, mIoU 87,58 %), STEP-C (mIoU 88,16 %, mIoU en banda de frontera 70,35 %) y STEP-ZC (mIoU 88,21 %, mIoU en banda de frontera 70,29 %). Las variantes STEP reducen los errores en frontera aproximadamente un 25 % frente a la línea base y mejoran el IoU de frontera en las 21 clases.

El modelo es ligero (repositorio de 0,1 GB), está pensado para inferencia en GPU convencionales (se reportan 14,67-14,82 ms por imagen en una RTX 4060 Laptop en FP16) y su código de entrenamiento/evaluación se distribuye junto a los pesos. Su relevancia radica en que mejora la precisión en contornos —donde los segmentadores suelen fallar— con un coste de latencia bajo y sin postprocesado ni test-time augmentation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 (backbone congelado) + bloques transformer afinados + cabeza de segmentacion PSPNet con rama RGB superficial y modulo STEP de frontera |
| Parametros totales | no disponible (el repo pesa 0,1 GB; incluye 3 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640 × 640) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch; se midio FP16 autocast) |
| Idiomas soportados | no aplica (segmentacion de imagenes) |
| Licencia | other (sujeta a la licencia de DINOv3 para backbone y derivados) |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

STEP parte de un backbone DINOv3 ViT-S/16 congelado (pesos LVD-1689M) y afina los cuatro últimos bloques transformer y la LayerNorm final junto con la cabeza de segmentación. Sobre las características intermedias de DINOv3 se construye una rama RGB superficial guiada: una probabilidad de frontera supervisada escala tanto el desplazamiento de muestreo como el residuo de clase que se aplica a las predicciones de PSPNet. La variante STEP-C aporta coordenadas relativas a 4 × 4 consultas por patch; STEP-ZC pone esas coordenadas a cero antes de la codificación de Fourier y conserva los desplazamientos de muestreo aprendidos.

El entrenamiento usa 1.464 imágenes de PASCAL VOC, 60 épocas y semilla 42. Los checkpoints se seleccionan por mIoU sobre las mismas 1.449 imágenes de validación empleadas para reportar. Cada predicción utiliza una vista completa de la imagen redimensionada a 640 × 640, sin test-time augmentation ni postprocesado; las métricas a tamaño original se obtienen redimensionando los logits a la rejilla nativa antes de la selección de clase. La banda de frontera incluye ambos extremos válidos de cambios de etiqueta horizontales o verticales hasta 8 píxeles de la rejilla; la etiqueta 255 se ignora. No se menciona uso de RLHF/DPO (no aplica a segmentación).

## Capacidades

- Segmentación semántica de imágenes en 21 clases (PASCAL VOC, IDs 0-20).
- Predicción a resolución 640 × 640 con reescalado de logits a tamaño original.
- Mejora específica de precisión en fronteras entre clases (mIoU de banda 70,29-70,35 % frente a 62,80 % de la línea base).
- Generación de máscaras PNG indexadas del mismo tamaño que la imagen de entrada.
- Generación de overlay de visualización.
- No soporta tool calling, agentes, texto ni multilingüismo (modelo exclusivamente de visión).

## Casos de uso

- Segmentación de escenas para conducción asistida: el modelo clasifica 21 clases de VOC (persona, vehículo, señal, etc.) a 640 × 640 en ~15 ms por imagen, lo que permite procesar flujos de vídeo en tiempo real en GPUs de gama media como RTX 4060.
- Edición de imagen por regiones: la máscara indexada permite seleccionar objetos (persona, cielo, vegetación) para aplicar retoques localizados o reemplazo de fondo en pipelines de diseño.
- Análisis de imágenes aéreas o de inspección visual: la mejora en banda de frontera (reducción de errores del 25,7 %) es útil cuando los contornos precisos importan, por ejemplo en medición de superficies o delimitación de parcelas.
- Dataset de preetiquetado en anotaciones: el modelo sirve para generar máscaras iniciales que un anotador humano revisa, acelerando la creación de datasets de segmentación propios.
- Robótica móvil indoor: la segmentación rápida a 640 × 640 permite distinguir superficie transitable, obstáculos y mobiliario en el bucle de percepción de un robot.
- Evaluación comparativa de métodos de segmentación: los checkpoints y el script `tools.compare` permiten reproducir la comparativa sin descargar pesos completos, útil en investigación para verificar métricas de frontera.
- Visión por satélite y teledetección: la robustez en contornos mejora la delimitación de infraestructuras (carreteras, edificios) cuando se reentrena o adapta a esas clases.

## Benchmarks y rendimiento

| Checkpoint | Training ID | Época | mIoU | mIoU banda de frontera | mIoU tamaño original |
|---|---|---:|---:|---:|---:|
| DINOv3 + PSPNet | `psp4` | 55 | 87,58 % | 62,80 % | 87,43 % |
| STEP-C | `query4` | 40 | 88,16 % | 70,35 % | 88,03 % |
| STEP-ZC | `no_coord4` | 40 | 88,21 % | 70,29 % | 88,09 % |

Datos adicionales del model card: los píxeles de frontera representan el 1,27 % de los píxeles válidos en la rejilla 640 × 640. Frente a la línea base, STEP-C y STEP-ZC reducen los errores de frontera un 25,74 % y un 25,47 %, respectivamente, y mejoran el IoU de frontera en las 21 clases (incluido fondo). STEP-C comete menos errores de frontera en 1.269 de 1.435 imágenes evaluables, y STEP-ZC en 1.271. Son resultados de validación; no se reporta puntuación oficial de test.

Latencia medida en RTX 4060 Laptop con FP16 autocast (sin E/S, incluyendo upsampling y selección de clase): mediana de 13,42 ms (línea base), 14,67 ms (STEP-C) y 14,82 ms (STEP-ZC) por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle; los checkpoints son ligeros (repo de 0,1 GB) y la inferencia se ha medido en FP16, compatible con GPUs de 8 GB o menos en la práctica.
- GPU recomendadas: RTX 4060 Laptop (medición oficial), GPUs consumer con sufientes para FP16; trasladable a RTX 4090, A100 o H100 sin cambios de código.
- Cabe en GPU consumer: sí; la medición de referencia procede de una RTX 4060 Laptop.
- Despliegue: inferencia mediante el script `predict.py` del repositorio y los checkpoints de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El backbone DINOv3 debe descargarse por separado y el código de setup está en el repositorio de GitHub.
- Latencia/throughput: mediana de ~14,7-14,8 ms por imagen a 640 × 640 en RTX 4060 Laptop (FP16); throughput aproximado de 67-68 imágenes por segundo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STEP-ZC | no disponible (backbone ViT-S/16 + PSPNet) | 640 × 640 | 88,21 % (val VOC) | other (sujeta a licencia DINOv3) | Hugging Face HF0722/STEP |
| DINOv3 + PSPNet (línea base) | no disponible | 640 × 640 | 87,58 % (val VOC) | other (licencia DINOv3) | Hugging Face HF0722/STEP |
| Otros segmentadores VOC (DeepLabV3, PSPNet clásicos) | no disponible en la información proporcionada | entrada variable | no disponible | no disponible | no disponible |

No se ofrecen en la información proporcionada datos comparativos frente a otros modelos fuera del propio repo.

## Limitaciones y advertencias

- Diferencias entre STEP-C y STEP-ZC (0,05 puntos de mIoU) no establecen un ranking consistente entre semillas de entrenamiento.
- Resultados exclusivamente de validación sobre las mismas 1.449 imágenes usadas para seleccionar checkpoints; no hay puntuación oficial de test y podría haber sobreajuste a la validación.
- Entrenamiento con 1.464 imágenes de VOC y 60 épocas; puede generalizar peor a dominios distintos del de PASCAL VOC.
- Licencia "other" sujeta a la licencia de DINOv3 (consultar LICENSE.md del repo facebookresearch/dinov3 para el backbone y derivados); debe verificarse antes de uso comercial.
- Etiqueta 255 ignorada; clases fuera de las 21 de VOC no están cubiertas.
- Requiere descargar pesos originales de DINOv3 ViT-S/16 LVD-1689M y seguir el setup del repositorio; el checkpoint no es autocontenido (incluye cabeza, últimos cuatro bloques y LayerNorm, no el backbone).
- Sin test-time augmentation ni postprocesado en las predicciones reportadas; los resultados pueden variar si se aplican.
- No disponible información sobre sesgos por clase, robustez ante dominios adversos o rendimiento fuera de VOC.

## Enlaces

- Hugging Face: https://huggingface.co/HF0722/STEP
- Código y setup: https://github.com/RowanZhao07/STEP
- Protocolo de evaluación: https://github.com/RowanZhao07/STEP/blob/main/docs/protocol.md
- Checksums SHA-256: https://huggingface.co/HF0722/STEP/blob/main/SHA256SUMS.txt
- Pesos DINOv3: https://github.com/facebookresearch/dinov3#pretrained-models
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Medidas de latencia en GPU: https://github.com/RowanZhao07/STEP/blob/main/results/voc640/latency.json
- Checkpoint STEP-ZC: https://huggingface.co/HF0722/STEP/resolve/main/STEP-ZC.pt?download=true
- Checkpoint STEP-C: https://huggingface.co/HF0722/STEP/resolve/main/STEP-C.pt?download=true
- Checkpoint DINOv3 + PSPNet: https://huggingface.co/HF0722/STEP/resolve/main/DINOv3-PSPNet.pt?download=true
