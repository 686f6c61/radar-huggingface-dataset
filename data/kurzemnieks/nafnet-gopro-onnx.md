# kurzemnieks/nafnet-gopro-onnx

## Resumen

NAFNet GoPro width 64 (ONNX) es una exportación a formato ONNX de los pesos oficiales del modelo NAFNet, una red neuronal convolucional para restauración de imágenes publicada por Liangyu Chen, Xiaojie Chu, Xiangyu Zhang y Jian Sun en el paper "Simple Baselines for Image Restoration" (ECCV 2022). El modelo original fue desarrollado por el grupo Megvii Research y entrenado sobre el dataset GoPro para eliminar el desenfoque de movimiento (motion blur) provocado por cámaras en movimiento, tanto en fotografías como en fotogramas de vídeo.

Esta exportación concreta la mantiene el desarrollador kurzemnieks y está pensada para integrarse en ReComp, un compositor de código abierto, donde se descarga por su hash SHA-256 y se usa como modelo de deblurring dentro del nodo Restore. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un modelo image-to-image de tipo CNN con unos 272 MB de pesos en float32, sin ventana de contexto ni capacidades de texto.

La relevancia de esta ficha es acotada: es una conversión de formato de un modelo académico ya publicado, con licencia MIT, útil para pipelines de restauración de imagen y vídeo en producción, pero sin benchmarks propios ni datos de entrenamiento nuevos. La información disponible sobre el modelo es la que figura en la model card y en el repositorio original de Megvii.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red convolucional con bloques NAFBlock, normalización LayerNorm2d y channel attention) |
| Parametros totales | no disponible (el repo ocupa 0.3 GB; el fichero ONNX pesa 272.006.531 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-image, no textual) |
| Tipos de cuantizacion | no disponible (el fichero publicado es float32; no se documentan otras precisiones) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX, opset 17, float32, tensor `[1, 3, H, W]` |
| Entrada | float32 `[1, 3, H, W]`, RGB, valores display-encoded de 0 a 1; lados múltiplos de 16 |
| Salida | float32 `[1, 3, H, W]`, imagen desenfocada en la misma codificación |
| SHA-256 del fichero | `86d9f6a652d1172c7930bd94c90e9dd43bb12aa8d65fbb38cd722443e69532fb` |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una arquitectura convolucional para restauración de imagen que elimina las funciones de activación no lineales tradicionales (ReLU, GELU) dentro de sus bloques, sustituyéndolas por una combinación de LayerNorm2d, convoluciones simples y SimpleGate, junto con un módulo de channel attention. El modelo exportado corresponde a la variante width 64 entrenada sobre el dataset GoPro, orientada específicamente a la eliminación de motion blur.

Los pesos no se han modificado respecto al original: el grafo es NAFNet "plano", cuya channel attention promedia sobre toda la imagen de entrada. Sin embargo, el test oficial de GoPro usa NAFNetLocal, que promedia sobre una ventana de 384 x 384 alrededor de cada píxel (TLSC). Para reproducir el resultado oficial hay que ejecutar el modelo por teselas de 384 x 384; en una entrada de ese tamaño ambos coinciden con un error máximo de 1.4e-6. LayerNorm2d se ha reescrito como operaciones float32 planas en lugar de una función autograd de PyTorch. La fidelidad se verificó contra PyTorch con ONNX Runtime 1.24.4 sobre DirectML: diferencia máxima de 1.4e-6 frente a NAFNetLocal en 384 x 384 y de 1.7e-6 frente a NAFNet en 512 x 256. No se documentan en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento más allá de la referencia al GoPro dataset.

## Capacidades

- Eliminación de motion blur en fotografías y fotogramas de vídeo (image-to-image deblurring).
- Procesamiento de imágenes RGB en float32 con valores normalizados de 0 a 1.
- Entrada de resolución arbitraria, con relleno interno si los lados no son múltiplos de 16.
- Ejecución por teselas de 384 x 384 para replicar el comportamiento de NAFNetLocal.
- Inferencia vía ONNX Runtime (verificada sobre DirectML; compatible con otros execution providers de ONNX Runtime).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión semántica, audio ni generación de texto.

## Casos de uso

- Restauración de vídeo grabado con cámara en movimiento: aplicar el modelo fotograma a fotograma, idealmente por teselas de 384 x 384, para reducir el motion blur antes de montaje o estabilización.
- Postproducción fotográfica: integración en el nodo Restore del compositor ReComp para recuperar nitidez en imágenes tomadas a pulso o desde vehículos en movimiento.
- Pipelines de vigilancia y tráfico: mejora de fotogramas de cámaras de seguridad donde el blur de movimiento dificulta la identificación de matrículas o rostros.
- Preprocesado para visión por computador: limpiar imágenes desenfocadas antes de pasarlas a modelos de detección o segmentación, mejorando la calidad de la entrada.
- Restauración de material de archivo: recuperación de grabaciones antiguas o de baja calidad afectadas por movimiento de cámara.
- Automatización en lote sobre servidores: al ser un ONNX de 272 MB, puede desplegarse en pipelines por lotes con ONNX Runtime en CPU o GPU sin dependencias de PyTorch.
- Integración en aplicaciones de escritorio: el tamaño contenido y el formato ONNX permiten embeberlo en herramientas de edición locales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (PSNR/SSIM sobre GoPro, REDS u otros). El único dato numérico de rendimiento es la prueba de recuperación de calidad descrita por el autor de la exportación: sobre recortes de 384 x 384 de una placa real desenfocada 9 píxeles lateralmente, el modo que usa solo el brillo (Rec. 709) recupera 31.4 dB frente a los 24.1 dB de la imagen desenfocada, mientras que el modelo a todo color alcanza 31.6 dB en los casos en que no se desborda.

| Metrica | Valor |
|---|---|
| PSNR en recortes 384 x 384 (placa real, blur 9 px, modo brillo) | 31.4 dB (partiendo de 24.1 dB) |
| PSNR en recortes 384 x 384 (modo color completo, sin desbordamiento) | 31.6 dB |
| Diferencia máxima frente a PyTorch (NAFNetLocal, 384 x 384) | 1.4e-6 |
| Diferencia máxima frente a PyTorch (NAFNet, 512 x 256) | 1.7e-6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero float32 ocupa unos 272 MB; con activaciones y teselas de 384 x 384 el consumo es moderado, del orden de 1 a 2 GB en GPU, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (DirectML, CUDA o TensorRT). Funciona en tarjetas consumer como RTX 3060, RTX 4090 o superiores; también en GPUs integradas mediante DirectML.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime (verificado con la versión 1.24.4 sobre DirectML), y por extensión otros execution providers compatibles con opset 17. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet GoPro width 64 (esta ficha) | CNN deblurring, ONNX | no disponible (272 MB float32) | no aplica | MIT | Hugging Face (kurzemnieks) |
| NAFNet original (megvii-research) | CNN deblurring, PyTorch | no disponible | no aplica | MIT | GitHub megvii-research/NAFNet |
| NAFNetLocal (variante oficial GoPro) | CNN deblurring, PyTorch | no disponible | no aplica | MIT | GitHub megvii-research/NAFNet |
| Pesos REDS de NAFNet | CNN deblurring, PyTorch | no disponible | no aplica | MIT | GitHub megvii-research/NAFNet |

La comparativa se limita a variantes del mismo trabajo, ya que la información disponible no incluye otros modelos de deblurring (como Restormer, MPRNet o DeblurGAN) con datos verificables. No se dispone de cifras comparativas de rendimiento entre ellos en la documentación consultada.

## Limitaciones y advertencias

- Problema conocido con color saturado: los pesos publicados producen valores desbordados (del orden de miles) en colores muy saturados, como un croma verde, un verde plano 0, 0.8, 0.1 o un rojo puro. Ocurre también en el modelo PyTorch original y en los pesos REDS; las imágenes en gris o normales no se ven afectadas. ReComp mitiga esto alimentando al modelo solo el brillo (pesos Rec. 709 como RGB gris) y reaplicando el cambio de brillo al color original.
- El grafo exportado es NAFNet plano, no NAFNetLocal: para reproducir el resultado oficial del test GoPro hay que ejecutar por teselas de 384 x 384; en imágenes grandes sin teselar el comportamiento difiere del oficial.
- Los lados de la imagen deben ser múltiplos de 16; en caso contrario la red aplica relleno interno, lo que puede introducir artefactos en los bordes.
- No es un modelo de propósito general: solo hace deblurring de motion blur; no corrige desenfoque de foco, ruido, baja resolución ni otros tipos de degradación.
- Riesgo de alucinación visual: como cualquier modelo de restauración, puede inventar detalle inexistente en zonas muy degradadas.
- Licencia MIT: permite uso comercial, pero el autor de la exportación no cuenta con el aval de los autores originales, que no respaldan esta conversión.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción fuera de ReComp.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo entrenado sobre GoPro, su dominio es limitado a escenas y condiciones similares a las del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/kurzemnieks/nafnet-gopro-onnx
- Repositorio original de NAFNet (código y pesos): https://github.com/megvii-research/NAFNet
- Repositorio de ReComp (compositor que integra el modelo): https://github.com/kurzemnieks/recomp
- Paper "Simple Baselines for Image Restoration" (ECCV 2022): no disponible enlace directo en la información proporcionada
- Script de exportación: `scripts/models/export_nafnet_deblur.py` dentro del repositorio de ReComp
