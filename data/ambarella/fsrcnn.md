# Ambarella/FSRCNN

## Resumen

FSRCNN es una red neuronal convolucional ligera para superresolución de imagen única (*single-image super-resolution*), desarrollada originalmente en el paper "Accelerating the Super-Resolution Convolutional Neural Network" (arXiv:1608.00367) y distribuida en Hugging Face por Ambarella, fabricante de SoCs para visión embebida. A diferencia de enfoques como SRCNN, FSRCNN realiza la extracción de características y la reconstrucción directamente en el espacio de baja resolución, reduciendo de forma notable el coste computacional.

El repositorio contiene la variante FSRCNNx4, entrenada para reconstruir imágenes a cuatro veces la resolución de entrada, junto con pesos compilados para varias plataformas de hardware de Ambarella (N1-655, X7, CV7, CV72 y CV75) con activaciones en fp16. Está orientada a aplicaciones de mejora de imagen, reescalado de vídeo, videovigilancia y dispositivos de borde, donde se requiere inferencia rápida y con presupuesto energético limitado.

Su relevancia actual radica en que demuestra la integración de un modelo clásico de superresolución dentro de un SDK propietario de hardware embebido (Cooper SDK / Cooper Foundry), lo que permite desplegar superresolución en cámaras y sistemas de visión en el borde sin depender de GPU de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (FSRCNN, extracción y reconstrucción en espacio de baja resolución) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | activaciones en fp16 en los binarios para dispositivos Ambarella; pesos originales en H5 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (library_name: pytorch), H5 (peso original) y binarios `.bin` por dispositivo Ambarella |

## Arquitectura y entrenamiento

FSRCNN es una red convolucional de tipo encoder-decoder simplificado que sustituye las capas de interpolación y las capas convolucionales costosas en alta resolución por una secuencia de capas de extracción, contracción, mapeo no lineal (con capas 1x1) y expansión de características en baja resolución, seguidas de una única capa de deconvolución final que realiza el upscaling ×4. Esta disposición reduce el número de operaciones frente a arquitecturas que operan en alta resolución.

Según la model card, la variante FSRCNNx4 utiliza como referencia la implementación de `yjn870/FSRCNN-pytorch` y como peso original el archivo `FSRCNNx4_Weights.91-image` (91-image_x4.h5). El conjunto de datos indicado es DIV2K, con una resolución de entrada de referencia de 1x1x128x128. Se han generado versiones optimizadas para los dispositivos N1-655, X7, CV7, CV72 y CV75 con activaciones en fp16, compatibles con Cooper SDK 3.0.0 y Cooper Foundry 3.0. No se detalla en la información disponible el número exacto de tokens, épocas, ni si hubo procesos de refinamiento adicional.

## Capacidades

- Superresolución de imagen única con factor de escala ×4.
- Reconstrucción de detalle fino y mejora de nitidez en imágenes de baja resolución.
- Inferencia optimizada para hardware de borde Ambarella (N1-655, X7, CV7, CV72, CV75).
- Ejecución con activaciones en fp16 para reducir uso de memoria y latencia.
- Compatibilidad con el SDK propietario Cooper para despliegue en dispositivos.
- No dispone de capacidades de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Mejora de imagen en cámaras de videovigilancia: el modelo puede ampliar recortes de baja resolución de matrículas o rostros en grabaciones de cámaras embebidas con SoC Ambarella, manteniendo latencia baja gracias a la reconstrucción en baja resolución.
- Reescalado de vídeo en tiempo real: al operar con activaciones fp16 y una arquitectura ligera, resulta adecuado para pipelines de vídeo en dispositivos de borde que necesitan upscaling ×4 sin GPU dedicada.
- Postprocesado en drones y cámaras de acción: permite mejorar fotogramas capturados a resolución reducida antes de su transmisión o almacenamiento, reduciendo el ancho de banda necesario.
- Sistemas de visión industrial: se puede integrar en inspección de defectos donde las imágenes se capturan a baja resolución por limitaciones de sensores u óptica y se necesita mayor detalle para el análisis.
- Aplicaciones de imagen médica de bajo coste: útil como paso de preprocesado en equipos con restricciones de cómputo para realzar estructuras antes de un análisis posterior.
- Despliegue en dispositivos IoT con NPU/VPU: los binarios específicos por dispositivo permiten ejecutar el modelo directamente sobre la aceleración hardware de Ambarella dentro de Cooper SDK 3.0.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamaño reducido típico de FSRCNN y las activaciones fp16, el consumo de memoria debería ser bajo, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles. El modelo está pensado para los dispositivos Ambarella N1-655, X7, CV7, CV72 y CV75; también puede ejecutarse en PyTorch sobre GPU convencional, aunque no se indican modelos concretos.
- Cabe en consumer GPU: previsiblemente sí por el tamaño reducido de la red, pero no se confirma en la información disponible.
- Opciones de despliegue: PyTorch (referencia), Cooper SDK 3.0.0 y Cooper Foundry 3.0 con binarios `.bin` por dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| FSRCNNx4 (Ambarella) | CNN superresolución | ×4 | no disponible | Hugging Face + binarios Ambarella |
| SRCNN | CNN superresolución | ×2/×3/×4 | según implementación | Implementaciones públicas |
| ESPCN | CNN eficiente | ×2/×3/×4 | según implementación | Implementaciones públicas |
| EDSR | CNN de alta capacidad | ×2/×3/×4 | según implementación | Implementaciones públicas |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a características arquitectónicas generales.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del repositorio, por lo que el uso comercial debe verificarse con el autor antes de su explotación.
- Modelo especializado en imagen: no es un modelo de lenguaje y no ofrece capacidades de texto, razonamiento ni agentes.
- Riesgo de artefactos: como toda red de superresolución, puede introducir artefactos, alucinaciones de textura o pérdida de fidelidad en imágenes con ruido o compresión intensa.
- Dependencia de hardware: los binarios `.bin` están optimizados para dispositivos Ambarella concretos; su uso fuera de esas plataformas requiere recompilación o conversión.
- Documentación limitada: faltan detalles sobre número de parámetros, métricas PSNR/SSIM, licencia y condiciones de entrenamiento, lo que dificulta la evaluación rigurosa en producción.
- Contexto y entrenamiento: la información disponible no detalla la composición completa del dataset ni posibles sesgos derivados de DIV2K.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/FSRCNN
- Paper original: https://arxiv.org/abs/1608.00367
- Implementación de referencia: https://github.com/yjn870/FSRCNN-pytorch
- Pesos originales: https://www.dropbox.com/s/vobvi2nlymtvezb/91-image_x4.h5?dl=0
- Dataset DIV2K: https://data.vision.ee.ethz.ch/cvl/DIV2K/
- Binario N1-655: https://huggingface.co/Ambarella/FSRCNN/blob/main/n1-655_fsrcnnx4_act16.bin
- Binario X7: https://huggingface.co/Ambarella/FSRCNN/blob/main/x7_fsrcnnx4_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/FSRCNN/blob/main/cv7_fsrcnnx4_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/FSRCNN/blob/main/cv72_fsrcnnx4_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/FSRCNN/blob/main/cv75_fsrcnnx4_act16.bin
