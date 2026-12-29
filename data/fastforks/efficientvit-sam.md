# fastforks/efficientvit-sam

## Resumen

EfficientViT-SAM (fastforks) es un paquete de definicion para el modelo de segmentacion promptable EfficientViT-SAM, desarrollado originalmente por el MIT Han lab (Zhang, Cai et al., 2024). Sustituye el codificador de imagen ViT-H de Segment Anything (SAM) por una arquitectura EfficientViT (etapas convolucionales mas atencion lineal con ReLU) destilada del propio ViT-H, manteniendo el codificador de prompts y el decodificador de mascaras de SAM, de modo que los prompts de punto, caja y los logits de mascara funcionan igual que en SAM.

El repositorio `fastforks/efficientvit-sam` no aloja pesos: es unicamente una model card con metadatos, hashes SHA-256 de verificacion y referencias a los pesos originales de `mit-han-lab/efficientvit-sam`. Su relevancia radica en la eficiencia: frente a SAM, el modelo reduce el coste computacional del codificador de imagen y, con los backends `portable` y `kernels`, acelera la inferencia hasta 9,5x respecto al original en configuraciones pequenas.

Existen cinco variantes (l0, l1, l2, xl0 y xl1) con licencia Apache-2.0 y uso comercial permitido segun la model card. La tarea es `promptable_segmentation` con salida de `pred_masks` y `iou_scores`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (etapas convolucionales + atencion lineal ReLU) como codificador de imagen, con codificador de prompts y decodificador de mascaras de SAM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada redimensionada a 1024x1024) |
| Tipos de cuantizacion | no disponible (la tarjeta menciona fp16 y fp32, pero no cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision; la tarjeta no detalla idiomas) |
| Licencia | Apache-2.0 (codigo y pesos; dataset SA-1B bajo licencia de investigacion) |
| Formato de pesos | `.pt` (PyTorch); ONNX y TensorRT mencionados como opciones de despliegue |

## Arquitectura y entrenamiento

EfficientViT-SAM reemplaza el codificador ViT-H de SAM por una red EfficientViT basada en etapas convolucionales y atencion lineal con ReLU, mas ligera y rapida. El codificador se destila del ViT-H original, mientras que el codificador de prompts y el decodificador de mascaras de SAM se conservan, por lo que la interfaz de segmentacion promptable (puntos, cajas y logits de mascara) es equivalente a la de SAM.

Segun la model card, el modelo se entrena sobre SA-1B (11 millones de imagenes con licencia y 1.100 millones de mascaras generadas automaticamente) tras la destilacion desde SAM ViT-H. El dataset SA-1B esta bajo la licencia de investigacion de SA-1B. No se detalla informacion sobre RLHF, DPO ni otras tecnicas de alineacion, al ser un modelo de vision sin componente generativo de texto.

## Capacidades

- Segmentacion promptable de imagenes: entrada de una imagen mas un prompt de punto, caja o texto, con salida de mascaras (`pred_masks`) y puntuaciones de calidad (`iou_scores`).
- Compatibilidad de interfaz con SAM: los prompts y los logits de mascara funcionan igual que en Segment Anything.
- Variantes de distintos tamanos (l0, l1, l2, xl0, xl1) para ajustar el equilibrio velocidad/precision.
- Entrada de cualquier resolucion H x W >= 1, redimensionada internamente a 1024x1024.
- Backends `portable` y `kernels` (kernels CUDA en `fastforks/kernel-libs`), ademas de opciones con `torch.compile`, ONNX y TensorRT.
- Verificacion de integridad de pesos mediante SHA-256.
- No se describen capacidades de generacion de texto, codigo, matematicas ni tool calling.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el usuario hace clic o dibuja una caja y el modelo devuelve la mascara del objeto con una puntuacion de calidad; la latencia de 2,76 ms (l0, backend `kernels`) permite respuesta casi instantanea.
- Anotacion automatica de datasets de vision: generar pre-mascaras sobre lotes de imagenes para reducirlas a revision humana, aprovechando el bajo consumo de memoria (156 MiB de pico en l0 `portable`).
- Segmentacion en dispositivos con GPU de consumo: las variantes l0, l1 y l2 caben en GPUs de 16 GB con menos de 0,3 GiB reservado a 1080x1920, lo que facilita despliegue en estaciones de trabajo.
- Pipelines de segmentacion en produccion con TensorRT u ONNX: exportar el codificador de imagen y ejecutar en entornos de inferencia optimizados (por ejemplo, 5,56 ms en l0 con motor TensorRT fp32).
- Procesamiento de video o lotes grandes: las variantes pequenas con `kernels` reducen el tiempo por imagen hasta 4,3x frente al backend `portable`, adecuado para flujos de alto rendimiento.
- Investigacion para comparar codificadores eficientes en tareas de segmentacion: el paquete permite evaluar las cinco variantes con hashes verificados y codigo reproducible.
- Integracion en herramientas de vision por computador que requieran prompts mixtos (punto, caja, texto) con la misma semantica que SAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (como mIoU, MMLU o similares) en la informacion disponible. La model card proporciona mediciones de tiempo, memoria y arranque en hardware RTX 5060 Ti 16 GB:

| Modelo | Tiempo (ms) original fp32 | original | portable | kernels | Aceleracion kernels vs original | Memoria pico (MiB) portable |
|---|---|---|---|---|---|---|
| efficientvit-sam-l0 | 26,9 | 26,3 | 11,3 | 2,76 | 9,5x | 156 / 190 |
| efficientvit-sam-l1 | 30,1 | 29,9 | 14,2 | 3,29 | 9,1x | 180 / 214 |
| efficientvit-sam-l2 | 34,4 | 34,4 | 17,0 | 3,98 | 8,6x | 206 / 240 |
| efficientvit-sam-xl0 | 46,9 | 28,2 | 16,8 | 7,98 | 3,5x | 421 / 506 |
| efficientvit-sam-xl1 | 72,6 | 40,9 | 26,7 | 12,3 | 3,3x | 586 / 656 |

Ademas, con `torch.compile` y TensorRT (l0, 1024x1024): `portable` 11,3 ms, `compile` 6,44 ms, TensorRT 5,56 ms (motor fp32, solo codificador de imagen) y `kernels` 2,76 ms. El tiempo de compilacion en frio es de 25,2 s y la construccion ONNX + motor es de 19,9 s.

## Requisitos de hardware

- VRAM estimada: segun la model card, entre 0,2 GiB (l0, 1080x1920, fp16) y 0,7 GiB (xl1) de pico reservado en el backend `portable`.
- GPUs recomendadas: las pruebas se realizaron en una RTX 5060 Ti de 16 GB; las variantes l0, l1 y l2 caben con holgura en GPU de consumo. No se indican recomendaciones para A100 o H100, pero el modelo cabe en cualquier GPU CUDA.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels CUDA de `fastforks/kernel-libs`), `torch.compile`, ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia: entre 2,76 ms (l0, `kernels`) y 12,3 ms (xl1, `kernels`) a 1024x1024 en RTX 5060 Ti 16 GB.
- Arranque: carga entre 0,31 s y 1,06 s (original) o hasta 4,50 s (xl0, `portable`); primera llamada entre 0,03 s y 0,82 s segun variante y backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientvit-sam (l0-xl1) | no disponible | 1024x1024 | 2,76-12,3 ms con `kernels` (RTX 5060 Ti) | Apache-2.0 | Pesos en `mit-han-lab/efficientvit-sam`; tarjeta en `fastforks/efficientvit-sam` |
| SAM ViT-H (Segment Anything) | no disponible (ViT-H) | 1024x1024 | Mas lento que EfficientViT-SAM segun la model card (9,1-9,5x en variantes pequenas) | Apache-2.0 (segando la model card, con LICENSE-segment-anything) | Disponible |
| EfficientViT-SAM original (MIT Han lab) | no disponible | 1024x1024 | Mismo modelo base que este paquete | Apache-2.0 | `mit-han-lab/efficientvit-sam` |

No se dispone de datos de benchmarks de precision para establecer una comparativa cuantitativa con SAM ViT-H u otros modelos de segmentacion.

## Limitaciones y advertencias

- El repositorio `fastforks/efficientvit-sam` no contiene pesos: es solo una model card que descarga los pesos de los autores y los verifica con SHA-256. Requiere acceso a los enlaces originales.
- La licencia Apache-2.0 permite uso comercial segun la model card, pero el dataset SA-1B esta bajo licencia de investigacion; deben revisarse las condiciones antes de usos distintos de la investigacion.
- No se proporcionan datos de precision (mIoU, calidad de mascaras) ni de sesgos; el rendimiento cualitativo debe validarse en el caso de uso concreto.
- No se detallan idiomas soportados ni capacidades de texto mas alla de la funcionalidad de prompt; la entrada se redimensiona internamente a 1024x1024, lo que puede perder detalle en imagenes de muy alta resolucion.
- El modelo es de segmentacion y no genera texto; no aplica tool calling, agentes ni razonamiento multi-paso.
- Las mediciones de velocidad y memoria corresponden a una RTX 5060 Ti 16 GB; los tiempos pueden variar en otro hardware.

## Enlaces

- Hugging Face (tarjeta): https://huggingface.co/fastforks/efficientvit-sam
- Pesos originales: https://huggingface.co/mit-han-lab/efficientvit-sam
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original del MIT Han lab: https://github.com/mit-han-lab/efficientvit (commit `de7d7733cc03`)
- Model card original y evidencia de licencia: https://huggingface.co/mit-han-lab/efficientvit-sam/blob/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68/README.md
- Licencia del codigo original: https://github.com/mit-han-lab/efficientvit/blob/de7d7733cc0329f391b33f1f459271562ec27bd5/LICENSE
- Hashes completos y configuracion de variantes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/efficientvit_sam/card.toml
