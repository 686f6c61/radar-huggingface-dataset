# dronefreak/mixdehazenet-s-reside-ots

## Resumen

MixDehazeNet-S es una red neuronal convolucional para la eliminación de niebla en imágenes individuales (single image dehazing). Lo desarrollan los autores del artículo "MixDehazeNet: Mix Structure Block for Image Dehazing Network" (IJCNN 2024) y esta ficha concreta es un espejo no oficial en Hugging Face creado por el usuario dronefreak, que publica los pesos originales sin modificar junto con una copia en safetensors, un config.json y una evaluación independiente.

El modelo resuelve el problema de restaurar imágenes degradadas por niebla o bruma atmosférica, devolviendo una versión limpia de la escena. Es relevante porque ofrece un rendimiento competitivo (35,09 dB de PSNR en SOTS outdoor) con un coste computacional muy bajo: solo 3,16 millones de parámetros, lo que permite ejecutarlo en CPU o en GPUs de consumo sin dificultad.

La arquitectura es una U-Net convolucional de cinco etapas construida sobre el marco de DehazeFormer, donde cada bloque Transformer se sustituye por un bloque de estructura mixta (Mix Structure Block) que combina convoluciones dilatadas de gran núcleo con atención en paralelo. No es un modelo de lenguaje: es un modelo image-to-image especializado exclusivamente en dehazing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixDehazeNet-S (CNN U-Net de 5 etapas basada en DehazeFormer, con Mix Structure Blocks) |
| Parametros totales | 3.167.632 (3,16 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en FP32; al ser un modelo pequeño, la cuantización a FP16 o INT8 es viable pero no se documenta) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y PyTorch original (MixDehazeNet-s.pth) |

## Arquitectura y entrenamiento

MixDehazeNet-S es una U-Net convolucional de cinco etapas que hereda de DehazeFormer el patch embedding, la fusión de skip connections con kernel selectivo y la cabeza de salida con la formulación `K * I - B + I`. La innovación principal es la sustitución de cada bloque Transformer por un Mix Structure Block dividido en dos mitades. La primera es un módulo paralelo multi-escala de gran núcleo: tres convoluciones depthwise dilatadas con campos receptivos de 7, 13 y 19 píxeles que se ejecutan en paralelo y se mezclan mediante un MLP. La segunda es un módulo de atención paralela mejorado que ejecuta en paralelo atención de píxel simple, atención de canal y atención de píxel, en lugar de encadenarlas en serie; los autores argumentan que esta disposición se adapta mejor a la niebla distribuida de forma desigual.

El checkpoint está entrenado sobre OTS (RESIDE-beta outdoor training set), que aplica niebla sintética sobre fotografías de exterior. Las variantes S, B y L se diferencian únicamente en profundidad: 2-2-4-2-2 bloques para la S, 4-4-8-4-4 para la B y 8-8-16-8-8 para la L. El checkpoint original corresponde a la época 38 de entrenamiento y conserva el prefijo `module.` de DataParallel; la copia en safetensors elimina ese prefijo para que cargue directamente. No se documentan en la información disponible detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO (no aplica en un modelo de restauración de imagen).

## Capacidades

- Eliminación de niebla en imágenes individuales de exterior (single image dehazing) sobre fotografías con bruma sintética o moderada.
- Restauración de imagen image-to-image: entrada RGB en rango [-1, 1], salida RGB en el mismo rango.
- Procesamiento de imágenes de cualquier resolución: la red aplica padding interno, por lo que no exige tamaños fijos.
- Inferencia en CPU y GPU sin requisitos de memoria elevados, gracias a sus 3,16 M de parámetros.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües, de visión general, audio ni modo thinking.
- Específico para dehazing: no está diseñado para otras tareas de restauración (superresolución, denoising, deslluvia) salvo que se reentrene.

## Casos de uso

- Preprocesado en pipelines de visión por computador: eliminar la niebla antes de alimentar un detector de objetos o un sistema de segmentación en escenarios de tráfico, vigilancia o conducción autónoma, donde la bruma degrada la precisión de los modelos posteriores.
- Restauración de fotografías de exterior: limpiar imágenes tomadas en condiciones de bruma para uso editorial, archivo o publicación, con un coste de inferencia mínimo incluso en CPU.
- Procesamiento en dispositivos de borde: al tener solo 3,16 M de parámetros, cabe en sistemas embebidos o cámaras IP con recursos limitados para limpiar el flujo de vídeo en tiempo casi real.
- Mejora de imágenes satelitales o de dron: reducir la bruma atmosférica en capturas aéreas antes de tareas de fotogrametría, mapeo o análisis de terreno.
- Herramienta de anotación y aumento de datos: generar pares imagen con niebla / imagen limpia para entrenar otros modelos de restauración o de detección robusta a la bruma.
- Integración en aplicaciones de edición fotográfica: módulo de "quitar niebla" en un editor, ejecutable localmente sin GPU dedicada, con latencia baja por su reducido tamaño.
- Evaluación y reproducción académica: servir como referencia reproducible para comparar variantes S, B y L de MixDehazeNet con las métricas PSNR y SSIM oficiales.

## Benchmarks y rendimiento

Resultados sobre SOTS outdoor (500 pares), según la model card del espejo:

| Metrica | Valor reportado (README oficial, RESIDE-OUT) | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 35,09 | 35,09 |
| SSIM | 0,985 | 0,985 |

La evaluación se realizó con el código oficial (`test.py`), inferencia a resolución completa en rango [-1, 1], PSNR sobre la salida recortada y SSIM con pytorch-msssim sobre imágenes promediadas por `round(min(H, W) / 256)`. Los números medidos coinciden con los publicados.

Comparativa entre variantes del mismo autor (medido por el espejo con el código oficial):

| Repositorio | Variante | Entrenado en | Parametros | Test set | Medido (PSNR / SSIM) | Reportado |
|---|---|---|---|---|---|---|
| mixdehazenet-s-reside-its | S | RESIDE-ITS | 3,16 M | SOTS indoor | 39,47 / 0,995 | 39,47 / 0,995 |
| mixdehazenet-b-reside-its | B | RESIDE-ITS | 6,25 M | SOTS indoor | 40,90 / 0,996 | 40,90 / 0,996 |
| mixdehazenet-l-reside-its | L | RESIDE-ITS | 12,42 M | SOTS indoor | 42,63 / 0,997 | 42,62 / 0,997 |
| mixdehazenet-s-reside-ots | S | RESIDE-OTS | 3,16 M | SOTS outdoor | 35,09 / 0,985 | 35,09 / 0,985 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de restauración de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para imágenes de resolución moderada; el modelo pesa unos 12,7 MB en FP32 (3,16 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en GTX 1050, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU: la inferencia en CPU es viable para imágenes individuales.
- Opciones de despliegue: PyTorch nativo (código oficial de MixDehazeNet), exportación a ONNX o TorchScript para servir con ONNX Runtime o TensorRT; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna y de décimas de segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR SOTS outdoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MixDehazeNet-S (este) | 3,16 M | Imagen de cualquier tamaño | 35,09 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-B | 6,25 M | Imagen de cualquier tamaño | No disponible para OTS en la información | MIT | Hugging Face (espejo) y GitHub oficial |
| MixDehazeNet-L | 12,42 M | Imagen de cualquier tamaño | No disponible para OTS en la información | MIT | Hugging Face (espejo) y GitHub oficial |
| DehazeFormer (marco base) | No disponible | Imagen de cualquier tamaño | No disponible | No disponible | GitHub oficial |

La comparación con modelos de dehazing de otros autores (por ejemplo, FFA-Net, AECR-Net o D4) no está disponible en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Entrenado sobre niebla sintética (RESIDE-OTS): los propios autores advierten que los modelos entrenados con bruma sintética pueden no transferirse bien a fotografías con niebla real.
- Es un modelo exclusivamente de dehazing: no realiza otras tareas de restauración ni comprensión de imagen.
- Riesgo de artefactos o alucinación visual: como toda red generativa de restauración, puede inventar texturas o alterar colores en zonas con niebla densa o información irrecuperable.
- Sin datos sobre sesgos: no se documenta el sesgo del dataset RESIDE (predominantemente escenas de exterior de ciertas regiones), por lo que el rendimiento puede degradarse en escenas no representadas.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el artículo y el repositorio oficial.
- Es un espejo no oficial: aunque los pesos son bit-exactos y la evaluación reproduce los resultados, no está mantenido por los autores originales.
- Requiere clonar el repositorio oficial de GitHub para obtener el código del modelo; el archivo safetensors solo contiene los pesos.
- No hay garantías de soporte ni actualizaciones por parte del autor del espejo.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/dronefreak/mixdehazenet-s-reside-ots
- Repositorio oficial en GitHub: https://github.com/AmeryXiong/MixDehazeNet
- Artículo (arXiv): https://arxiv.org/abs/2305.17654
- Espejo MixDehazeNet-S RESIDE-ITS: https://huggingface.co/dronefreak/mixdehazenet-s-reside-its
- Espejo MixDehazeNet-B RESIDE-ITS: https://huggingface.co/dronefreak/mixdehazenet-b-reside-its
- Espejo MixDehazeNet-L RESIDE-ITS: https://huggingface.co/dronefreak/mixdehazenet-l-reside-its
- pytorch-msssim (usado en la evaluación): https://github.com/VainF/pytorch-msssim
