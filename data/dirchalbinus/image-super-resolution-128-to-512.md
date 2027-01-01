# DirchAlbinus/image-super-resolution-128-to-512

## Resumen

Repositorio de código y checkpoints en PyTorch que implementa tres arquitecturas de superresolución de imagen 4× (128×128 → 512×512) construidas desde cero: una red residual con atención de canal al estilo RCAN, un transformer de ventanas desplazadas tipo SwinIR y un modelo de difusión residual condicional con muestreo DDIM. Lo publica el usuario DirchAlbinus bajo licencia MIT y el repositorio ocupa 0,1 GB.

El interés del proyecto es comparativo: reporta ablaciones sistemáticas (v1.0 a v3.1) entrenadas con 3.450 imágenes de DF2K y evalúa PSNR-Y y LPIPS en Set5, Set14, BSD100 y Urban100, además de un experimento aguas abajo de detección de objetos con YOLOv8n sobre COCO128. El modelo RCAN alcanza 31,48 dB de PSNR-Y y 0,1282 de LPIPS en Set5.

Es relevante como referencia reproducible para desarrolladores que quieren entender el compromiso entre arquitecturas deterministas (CNN, transformer) y generativas (difusión) en superresolución, y como evidencia de que retirar la pérdida GAN mejora tanto las métricas de fidelidad como el rendimiento de tareas posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: ResidualCNN tipo RCAN, SwinIR y difusión condicional (U-Net residual con DDIM) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada de imagen 128×128, salida 512×512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pth) |

## Arquitectura y entrenamiento

ResidualCNN dispone de 24 bloques residuales con atención de canal Squeeze-and-Excitation (reduction=16) y un sobremuestreo 4× mediante dos capas PixelShuffle(2) más una conexión residual bicúbica global. SwinIR consta de 12 capas de Vision Transformer con atención de ventana regular y desplazada (window_size=8, 6 cabezas, embed_dim=96), con relleno por reflexión para admitir resoluciones arbitrarias. ConditionalDiffusionSR es una U-Net de denoising condicionada a la entrada bicúbica sobremuestreada, con bloque ResUNetBlock (GroupNorm, SiLU y embeddings temporales sinusoidales), entrenada con pérdida L1 de predicción de ruido sobre 200 pasos temporales y evaluada con muestreo DDIM determinista de 25 pasos; predice el residuo de alta frecuencia (HR − Bicubic) × 2,0.

El entrenamiento se realizó sobre DF2K (3.450 imágenes). Las iteraciones documentadas indican que retirar PatchGAN (v1.5 → v2.0) y pasar a pérdida SmoothL1 con skip bicúbico global mejoró el PSNR RGB en +1,58 dB (Residual CNN) y +1,77 dB (SwinIR), reduciendo artefactos alucinados. Ampliar el dataset a DF2K y añadir atención de canal redujo LPIPS en Set5 un 40,0 % en la CNN y un 48,5 % en SwinIR respecto a la línea base v1.0. La aumentación con rotaciones de 90°/180°/270° (v3.1) benefició a SwinIR en todos los conjuntos de prueba, mientras que Residual CNN y la difusión obtuvieron mejores resultados sin rotación. En v1.0 se trabajó con RLHF/DPO no se reporta; el ajuste fino incluyó 26 imágenes del split de validación en la evaluación de YOLOv8n.

## Capacidades

- Superresolución de imagen 4×: 128×128 → 512×512 en color RGB con salidas de forma [1, 3, 512, 512].
- Reconstrucción fiel de detalle de alta frecuencia: hasta un 94,75 % de recuperación de la información de píxel perdida según la model card (PSNR-Y).
- Tres enfoques alternativos con el mismo contrato de entrada/salida: deterministas (CNN, SwinIR) y generativo (difusión DDIM).
- Compatibilidad con resoluciones de entrada arbitrarias en SwinIR mediante relleno por reflexión.
- Sin soporte de tool calling, agentes, multimodalidad ni capacidades multilingües: es un modelo de visión por computador puro.

## Casos de uso

- Ampliación de miniaturas y capturas para catálogos de producto: el modelo amplía 128×128 a 512×512 con PSNR-Y de 31,48 dB en Set5, suficiente para miniaturas web y fichas de catálogo sin recurrir a interpolación bicúbica.
- Preprocesado de imágenes para detección de objetos aguas abajo: el experimento con YOLOv8n sobre COCO128 muestra un mAP50-95 de 0,3928 frente a 0,3043–0,3547 de la línea base, lo que justifica usar la superresolución como paso previo cuando el detector trabaja con entradas de baja resolución.
- Restauración de imágenes satelitales o aéreas de baja resolución: la combinación de un modelo CNN determinista (RCAN) permite procesar lotes sin la variabilidad estocástica de la difusión y con menor coste computacional.
- Investigación y benchmarking de arquitecturas: el repositorio incluye dataset.py y evaluate.py para reproducir PSNR, PSNR-Y y LPIPS en Set5, Set14, BSD100 y Urban100, útil como base experimental para comparar CNN, transformer y difusión.
- Generación de datos sintéticos de entrenamiento: la variante de difusión condicional (ConditionalDiffusionSR) añade alta frecuencia plausible mediante DDIM de 25 pasos, útil para aumentar conjuntos de datos de baja resolución.
- Reconstrucción de imagen médica de baja dosis o sensores económicos: el uso de pérdida SmoothL1 sin GAN (v2.0) reduce el ruido alucinado, un requisito importante en aplicaciones donde los detalles inventados son inaceptables.
- Prototipado en entorno local: los checkpoints (.pth) son ligeros (repositorio total de 0,1 GB), lo que permite cargarlos en CPU o GPU de consumo para pruebas rápidas.

## Benchmarks y rendimiento

Datos de la model card (PSNR-Y ↑ / LPIPS ↓):

| Modelo y aumentación | Set5 | Set14 | BSD100 | Urban100 |
|---|---|---|---|---|
| Residual CNN + RCAN (v3.0: H-Flip) | 31,48 dB / 0,1282 | 28,12 dB / 0,2210 | 27,18 dB / 0,2979 | 25,46 dB / 0,2111 |
| Residual CNN + RCAN (v3.1: + Rot) | 31,47 dB / 0,1301 | 28,12 dB / 0,2221 | 27,17 dB / 0,3008 | 25,47 dB / 0,2144 |
| SwinIR (v3.0: H-Flip) | 30,91 dB / 0,1413 | 27,80 dB / 0,2400 | 26,98 dB / 0,3153 | 24,98 dB / 0,2476 |
| SwinIR (v3.1: + 90°/180°/270° Rot) | 30,95 dB / 0,1388 | 27,83 dB / 0,2387 | 26,99 dB / 0,3123 | 24,94 dB / 0,2446 |
| Conditional Diffusion (v3.0: H-Flip) | 27,49 dB / 0,1506 | 25,12 dB / 0,2319 | 24,40 dB / 0,2985 | 22,89 dB / 0,2723 |
| Conditional Diffusion (v3.1: + Rot) | 27,00 dB / 0,1658 | 24,98 dB / 0,2362 | 24,08 dB / 0,2995 | 22,65 dB / 0,2635 |

Evaluación aguas abajo: YOLOv8n sobre COCO128 tras superresolución con Residual CNN alcanza mAP50-95 de 0,3928 (0,408 antes de ajuste fino sobre 26 imágenes de validación), frente a 0,3043–0,3547 de la línea base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un repositorio de 0,1 GB para tres checkpoints, la inferencia de una imagen 128×128 a 512×512 es viable en GPU de consumo e incluso en CPU para lotes pequeños.
- GPUs recomendadas: no disponible. Por el tamaño de los checkpoints (0,1 GB en total) no se requiere A100 ni H100; una RTX 4090 o una RTX 3060 son suficientes para inferencia. La variante de difusión, con 25 pasos DDIM, es la más costosa por imagen.
- Cabe en GPU de consumo: sí, según el tamaño declarado del repositorio (0,1 GB); no se especifica un mínimo de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch cargando los .pth (model.load_state_dict(torch.load(..., map_location="cpu"))). No se documenta integración con vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Se incluye una comparativa interna entre las tres arquitecturas del repositorio:

| Modelo | Tipo | Set5 PSNR-Y | Set5 LPIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Residual CNN + RCAN | CNN con atención de canal | 31,48 dB | 0,1282 | MIT | Checkpoints .pth en el repo |
| SwinIR | Transformer de ventanas | 30,95 dB | 0,1388 | MIT | Checkpoints .pth en el repo |
| Conditional Diffusion (DDIM) | Difusión condicional | 27,49 dB | 0,1506 | MIT | Checkpoints .pth en el repo |

## Limitaciones y advertencias

- Se trata de un repositorio de investigación con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en producción.
- La tarjeta no documenta parámetros totales, requisitos de VRAM, latencia ni tipos de cuantización, lo que dificulta estimar el coste real de despliegue.
- En la versión v1.5 se usó PatchGAN y se reportaron artefactos de alta frecuencia alucinados que perjudicaron el mAP de YOLO; los checkpoints GAN fueron descartados en versiones posteriores, pero conviene verificar qué checkpoint se carga.
- La difusión condicional obtiene entre 4 y 5 dB menos de PSNR-Y que el modelo RCAN en Set5, por lo que no es adecuada si prima la fidelidad píxel a píxel.
- El entrenamiento se realizó con 3.450 imágenes de DF2K; no hay evaluación de generalización fuera de los cuatro conjuntos estándar (Set5, Set14, BSD100, Urban100).
- La evaluación aguas abajo de YOLOv8n se realizó sobre COCO128 y con ajuste fino en 26 imágenes de validación, lo que implica una varianza alta y resultados no comparables con benchmarks a escala completa.
- El modelo está entrenado específicamente para degradaciones de baja resolución 128×128 → 512×512; no se documenta su comportamiento con otras escalas, ruido real, compresión JPEG o dominios fuera de los conjuntos de prueba.
- Licencia MIT: permite uso comercial con atribución de copyright, pero el código no incluye advertencias sobre sesgos, privacidad ni uso responsable de imágenes.
- La demo interactiva enlazada apunta a la página general de Hugging Face Spaces, no a una URL concreta del proyecto; no se puede verificar su funcionamiento.
- Idioma y licencia del contenido de la model card en inglés; no se dispone de documentación adicional en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/DirchAlbinus/image-super-resolution-128-to-512
- Demo interactiva (enlace genérico de Spaces en la model card): https://huggingface.co
- Ficheros del repositorio mencionados: models.py, dataset.py, train.py, evaluate.py, yolo_finetune.py, residual_cnn_best.pth, residual_cnn_rot_best.pth, swinir_best.pth, swinir_rot_best.pth, diffusion_best.pth, diffusion_rot_best.pth
