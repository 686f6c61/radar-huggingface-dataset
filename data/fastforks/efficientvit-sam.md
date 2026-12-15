# fastforks/efficientvit-sam

## Resumen

EfficientViT-SAM es un modelo de segmentación de imágenes promptable que sustituye el codificador de imagen ViT-H del Segment Anything Model (SAM) original por una EfficientViT, una arquitectura híbrida de etapas convolucionales y atención lineal con ReLU, destilada del ViT-H. Conserva el codificador de prompts y el decodificador de máscaras de SAM, por lo que acepta puntos, cajas y prompts de texto y devuelve máscaras con puntuaciones de calidad (IoU). Lo desarrolla el MIT Han Lab (Zhang, Cai et al., 2024).

El repositorio `fastforks/efficientvit-sam` es una model card de integración: no aloja pesos, sino que describe cómo la librería `fastforks` descarga los pesos originales de `mit-han-lab/efficientvit-sam` y los verifica mediante SHA-256. Ofrece cinco variantes (l0, l1, l2, xl0, xl1) con licencia Apache-2.0 y uso comercial permitido.

Su relevancia radica en el rendimiento: frente a la implementación original en fp32, la variante l0 pasa de 26,9 ms a 4,55 ms por llamada (5,8x de aceleración) con el backend `kernels`, manteniendo un consumo de memoria muy bajo (158-236 MiB en l0). Esto lo hace viable para segmentación interactiva en tiempo real en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (etapas convolucionales + atención lineal ReLU) como codificador de imagen; codificador de prompts y decodificador de máscaras de SAM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen redimensionada internamente a 1024x1024 |
| Tipos de cuantizacion | fp32, fp16 (TensorRT en fp16 salvo indicación); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión; los prompts de texto dependen del codificador de texto de SAM) |
| Licencia | Apache-2.0 (código y pesos); dataset SA-1B bajo licencia de investigación |
| Formato de pesos | `.pt` (PyTorch); exportación a ONNX y TensorRT documentada |
| Variantes | efficientvit-sam-l0, l1, l2, xl0, xl1 |
| Tarea | promptable_segmentation (pipeline: mask-generation) |
| Salidas | `pred_masks`, `iou_scores` |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

El modelo reemplaza el codificador de imagen ViT-H de SAM por una EfficientViT que combina etapas convolucionales con atención lineal basada en ReLU, lo que reduce drásticamente el coste computacional del codificador. El codificador de prompts y el decodificador de máscaras se mantienen idénticos a SAM, de modo que la interfaz de puntos, cajas y logits de máscara funciona igual que en el modelo original. El módulo portable `module()` corresponde únicamente al codificador de imagen.

El entrenamiento se realizó en dos fases: primero destilación desde SAM ViT-H y después entrenamiento sobre SA-1B (11 millones de imágenes con licencia y 1100 millones de máscaras generadas automáticamente), según el artículo original. El dataset SA-1B está sujeto a su propia licencia de investigación, independiente de la licencia Apache-2.0 de código y pesos.

## Capacidades

- Segmentación de imágenes promptable: acepta un punto, una caja o un prompt de texto y devuelve máscaras con puntuaciones de calidad (IoU).
- Generación de máscaras (`mask-generation`) para múltiples objetos.
- Entrada de imagen de cualquier tamaño H x W >= 1, redimensionada internamente a 1024x1024.
- Inferencia en CUDA con PyTorch; exportación a ONNX y TensorRT.
- Backend `kernels` con aceleración de 2,4x a 2,7x frente al backend `portable` y de 2,7x a 5,8x frente a la implementación original fp32.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni modos de pensamiento (es un modelo de visión, no de lenguaje).

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic sobre un objeto y el modelo devuelve la máscara en menos de 5 ms en l0 con backend `kernels`, lo que permite respuesta prácticamente instantánea en interfaces de anotación.
- Anotación automática de datasets: con 11 ms por imagen en l0 (portable) o 4,55 ms (kernels) a 1024x1024, se pueden procesar grandes lotes de imágenes para generar máscaras iniciales que luego se revisan manualmente.
- Segmentación en tiempo real en vídeo o cámaras: el bajo consumo de memoria (158-236 MiB en l0) y la latencia de milisegundos permiten integrar el modelo en pipelines de visión por computador sobre GPUs de consumo.
- Recorte y sustitución de fondos en aplicaciones web: el modelo acepta cajas y puntos como prompt, lo que simplifica la selección de sujetos sin necesidad de modelos generativos pesados.
- Análisis de imágenes médicas o industriales con prompts por caja: la interfaz de cajas de SAM permite delimitar regiones de interés y obtener máscaras precisas con un modelo ligero desplegable en hardware modesto.
- Automatización de flujos de inspección visual: combinado con un detector previo que genere cajas candidatas, EfficientViT-SAM refina las máscaras por objeto en milisegundos, apto para líneas de producción con requisitos de latencia estrictos.
- Despliegue en dispositivos con TensorRT: la exportación a ONNX y la construcción de motores TensorRT documentadas (19,9-22,0 s de preparación) permiten servir el modelo con latencias de 5,56-7,30 ms en fp32 para el codificador de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, AP, etc.) en la información disponible. Sí se documentan métricas de velocidad y memoria en entrada sintética de 1024x1024:

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|---|
| efficientvit-sam-l0 | 26,9 | 11,1 | 4,55 | 5,8x | 158 / 190 | 164 / 236 |
| efficientvit-sam-l1 | 30,1 | 14,4 | 5,47 | 5,5x | 183 / 234 | 191 / 264 |
| efficientvit-sam-l2 | 34,4 | 17,8 | 6,54 | 5,3x | 209 / 240 | 219 / 292 |
| efficientvit-sam-xl0 | 46,9 | 19,0 | 9,75 | 2,9x | 433 / 506 | 401 / 492 |
| efficientvit-sam-xl1 | 72,6 | 28,9 | 15,3 | 2,7x | 586 / 676 | 569 / 686 |

Con `torch.compile` y TensorRT (fp32, solo codificador de imagen) a 1024x1024:

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp32 (ms) | Kernels (ms) | Preparación compile (s) | Preparación ONNX + engine (s) |
|---|---|---|---|---|---|---|
| efficientvit-sam-l0 | 11,1 | 6,44 | 5,56 | 4,55 | 25,2 | 19,9 |
| efficientvit-sam-l1 | 14,4 | 11,3 | 7,30 | 5,47 | 24,8 | 22,0 |

## Requisitos de hardware

- VRAM estimada: entre 158 MiB (l0, portable) y 676 MiB (xl1, portable) de memoria pico reservada a 1024x1024; con TensorRT el motor más el runtime de PyTorch ocupan 404-517 MiB en l0/l1.
- Probado en RTX 5060 Ti de 16 GB en fp16 con imágenes de hasta 1080x1920: l0 y l1 con 0,2 GiB pico asignado; l2 con 0,2-0,3 GiB; xl0 con 0,4-0,5 GiB; xl1 con 0,6-0,7 GiB.
- Cabe holgadamente en cualquier GPU de consumo con CUDA (RTX 3060, 4060, 4090, etc.); no se documentan requisitos para A100 o H100, aunque son compatibles por ser CUDA.
- Opciones de despliegue: PyTorch con backend `portable`, backend `kernels` (kernels precompilados en `fastforks/kernels`), `torch.compile`, exportación a ONNX y TensorRT.
- Latencia: 4,55-15,3 ms por llamada con backend `kernels` a 1024x1024 según variante; primera llamada de 0,23-0,26 s con `kernels` y 0,52-0,74 s con `portable`.
- Carga del modelo: 0,35-1,06 s en la implementación original; 0,81-3,21 s con `kernels`; 0,86-3,24 s con `portable`.

## Comparativa con modelos similares

| Modelo | Codificador | Licencia | Uso comercial | Latencia documentada | Memoria pico |
|---|---|---|---|---|---|
| EfficientViT-SAM l0 (este) | EfficientViT | Apache-2.0 | Sí | 4,55 ms (kernels) | 158-236 MiB |
| EfficientViT-SAM xl1 (este) | EfficientViT | Apache-2.0 | Sí | 15,3 ms (kernels) | 569-686 MiB |
| SAM ViT-H original | ViT-H | Apache-2.0 (código); pesos con licencia propia | Según licencia de pesos | No disponible en la información | No disponible en la información |
| SAM ViT-B / ViT-L | ViT-B / ViT-L | Apache-2.0 (código); pesos con licencia propia | Según licencia de pesos | No disponible en la información | No disponible en la información |

La comparación directa con SAM ViT-H solo está documentada en términos de aceleración relativa (2,7x-5,8x con backend `kernels`), no de precisión de segmentación. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una model card que apunta a los pesos originales de `mit-han-lab/efficientvit-sam` y verifica su SHA-256; sin acceso a esos pesos el modelo no es utilizable.
- No se han publicado métricas de precisión (mIoU, AP) en la información disponible, por lo que no se puede evaluar la pérdida de calidad frente a SAM ViT-H.
- El dataset de entrenamiento SA-1B está bajo licencia de investigación; aunque los pesos y el código son Apache-2.0, conviene revisar las cadenas de licencia originales (`LICENSE`, `LICENSE-segment-anything`) antes de usos distintos de la investigación.
- La licencia original se describe como "research-use package" en las cadenas de licencia del código original; verificar antes de uso comercial pese a la etiqueta Apache-2.0.
- El modelo es de visión: no procesa lenguaje natural de forma autónoma; los prompts de texto dependen del codificador de texto de SAM.
- La entrada se redimensiona internamente a 1024x1024, lo que puede degradar la segmentación de objetos muy pequeños en imágenes de alta resolución.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de segmentación, el riesgo principal es la máscara imprecisa en objetos ambiguos o de bajo contraste.
- El backend `kernels` requiere kernels precompilados específicos (`fastforks/kernels`); el backend `portable` es más lento pero sin dependencias adicionales.
- La preparación con `torch.compile` (25 s) y TensorRT (20-22 s) añade coste de arranque considerable para despliegues efímeros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam
- Pesos originales: https://huggingface.co/mit-han-lab/efficientvit-sam
- Código de la librería fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de EfficientViT: https://github.com/mit-han-lab/efficientvit (commit `de7d7733cc03`)
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/efficientvit_sam/card.toml
- Evidencia de licencia: https://huggingface.co/mit-han-lab/efficientvit-sam/blob/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68/README.md
