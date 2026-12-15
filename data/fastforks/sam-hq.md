# fastforks/sam-hq

## Resumen

HQ-SAM (Segment Anything in High Quality, Ke et al. 2023) es una variante de SAM (Segment Anything Model) que mejora la calidad de los bordes de las mascaras generadas. La innovacion principal consiste en anadir un token de salida adicional y una cabeza ligera que fusiona la representacion final del modelo con una caracteristica temprana del ViT, lo que produce bordes mas nitidos y mejor segmentacion de estructuras finas. Los pesos de SAM permanecen congelados, por lo que los prompts funcionan exactamente igual que en el modelo original.

Este repositorio concreto, `fastforks/sam-hq`, no aloja pesos: es una model card de integracion para la libreria `fastforks`, que descarga los pesos de los autores originales desde `lkeab/hq-sam` y los verifica mediante SHA-256. Ofrece tres variantes (ViT-B, ViT-L y ViT-H) con backend `portable` (PyTorch) y backend `kernels` (kernels CUDA optimizados), con soporte para `torch.compile` y TensorRT.

La relevancia actual radica en que permite segmentacion promptable de alta calidad (un punto, una caja o un prompt de texto como entrada) con un rendimiento optimizado: hasta 2,9x mas rapido que el codigo original y con un uso de memoria significativamente menor, lo que facilita su despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza HQ adicional que fusiona la embedding final con una caracteristica temprana del ViT; basada en SAM con pesos congelados |
| Parametros totales | no disponible (tres variantes: ViT-B, ViT-L, ViT-H; el numero exacto de parametros no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 1, redimensionada internamente a 1024x1024) |
| Tipos de cuantizacion | fp16, fp32; soporte de TensorRT en fp16; no se mencionan cuantizaciones de enteros |
| Idiomas soportados | no disponible (modelo de vision; el prompt de texto se menciona pero no se detallan idiomas) |
| Licencia | Apache-2.0 (codigo y pesos de las variantes ViT-B, ViT-L, ViT-H); los datos de entrenamiento SA-1B estan bajo licencia de investigacion SA-1B |
| Formato de pesos | `.pth` (PyTorch); los pesos se descargan desde `lkeab/hq-sam` |

## Arquitectura y entrenamiento

HQ-SAM se construye sobre SAM (Segment Anything Model) manteniendo sus pesos congelados. La modificacion arquitectonica consiste en anadir un token de salida extra y una cabeza ligera que fusiona la embedding final del modelo con una caracteristica temprana del ViT. Esta fusion permite recuperar detalle de alta frecuencia que se pierde en las capas profundas, mejorando la nitidez de los bordes y la segmentacion de estructuras finas. Cada prompt produce una mascara (la mascara de SAM combinada con la mascara HQ, segun el valor por defecto del repositorio original); `multimask_output` selecciona la mejor puntuada de las tres candidatas de SAM como parte SAM.

La cabeza HQ se entrena sobre HQSeg-44K (seis conjuntos de datos de mascaras finas existentes, segun el paper; sus terminos no fueron verificados) sobre los pesos congelados de SAM (entrenado con SA-1B, bajo licencia de investigacion SA-1B). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, dado que es un modelo de vision. El modulo `module()` portable cubre solo el lado de imagen (embedding y caracteristica HQ).

## Capacidades

- Segmentacion promptable de imagenes: acepta un punto, una caja o un prompt de texto como entrada y devuelve mascaras con puntuaciones de calidad (`pred_masks`, `iou_scores`).
- Segmentacion de alta calidad: bordes mas nitidos y mejor delimitacion de estructuras finas gracias a la cabeza HQ.
- Multi-mascara: `multimask_output` permite seleccionar la mejor puntuada de las tres candidatas de SAM.
- Backends multiples: `portable` (PyTorch) y `kernels` (kernels CUDA optimizados).
- Optimizacion de inferencia: soporte de `torch.compile` y TensorRT (fp16) para reducir latencia.
- Entrada de imagen flexible: cualquier resolucion H x W >= 1, redimensionada internamente a 1024x1024.
- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen: el usuario hace clic en un punto o dibuja una caja y el modelo devuelve una mascara de alta calidad; la cabeza HQ mejora bordes en objetos con contornos complejos, lo que es adecuado para aplicaciones de recorte y retoque.
- Anotacion automatica de datasets de vision: generar mascaras de instancias a partir de un punto interior por instancia (el protocolo de evaluacion usa el punto interior mas lejano al borde) para acelerar la creacion de datasets de segmentacion.
- Segmentacion de estructuras finas en imagenes medicas o industriales: la mejora en bordes y estructuras finas permite delimitar vasos, grietas o componentes de pequeno tamano donde SAM original pierde detalle.
- Procesamiento por lotes con TensorRT: en pipelines de produccion donde se segmentan miles de imagenes, el backend TensorRT en fp16 reduce la latencia del codificador de imagen a 28,0 ms (ViT-B), 68,3 ms (ViT-L) y 125 ms (ViT-H) en una RTX 5060 Ti 16 GB.
- Integracion en aplicaciones de escritorio o web con GPU de consumo: el backend `portable` en fp16 requiere 375 MiB de memoria pico asignada para ViT-B, lo que permite ejecutar segmentacion de alta calidad en GPUs de gama media.
- Segmentacion guiada por texto: el modelo acepta prompts de texto ademas de puntos y cajas, lo que permite construir interfaces donde el usuario describe el objeto a segmentar.
- Analisis de imagenes satelitales o de teledeteccion: segmentacion de edificios, carreteras o parcelas con bordes precisos gracias a la cabeza HQ.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card de `fastforks/sam-hq` y se midieron en una RTX 5060 Ti 16 GB (sm_120). La precision se evalua en COCO val2017 (cada 10a imagen, prompts de punto, mIoU mejor de 3 / mascara unica en %):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | COCO val2017 | 52,19 / 51,05 | 52,28 / 51,11 | 52,19 / 51,04 | 52,18 / 51,04 | 52,19 / 51,04 |

La tabla de precision se corta en la informacion proporcionada tras la fila de ViT-B; no se dispone de los valores de ViT-L y ViT-H.

Rendimiento de segmentacion promptable (sintetico, 1024x1024) y memoria pico:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB, asignada / reservada) |
|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 172 | 103 | 48,3 | 35,3 | 2,9x | 375 / 422 |
| `sam-hq-vit-h` | 738 | 311 | 213 | 140 | 2,2x | 1488 / 1526 |
| `sam-hq-vit-l` | 412 | 202 | 114 | 79,0 | 2,6x | 834 / 862 |

`torch.compile` y TensorRT (1024x1024, fp16):

| Modelo | Portable (ms) | Compile (ms) | TensorRT (ms, solo codificador de imagen) | Kernels (ms) | Preparacion compile (s) | Preparacion ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 48,3 | 39,4 | 28,0 | 35,3 | 32,8 | 39,0 |
| `sam-hq-vit-h` | 213 | 187 | 125 | 140 | 42,3 | 69,1 |
| `sam-hq-vit-l` | 114 | 97,0 | 68,3 | 79,0 | 32,9 | 53,3 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `sam-hq-vit-b` | 0,77 | 0,69 | 0,97 | 0,19 | 0,39 | 0,38 |
| `sam-hq-vit-h` | 3,92 | 2,27 | 2,01 | 0,32 | 0,52 | 0,48 |
| `sam-hq-vit-l` | 1,98 | 1,35 | 1,25 | 0,20 | 0,43 | 0,42 |

## Requisitos de hardware

- VRAM estimada para inferencia (fp16, 1024x1024, memoria pico asignada): ViT-B 375 MiB (422 MiB reservada); ViT-L 834 MiB (862 MiB reservada); ViT-H 1488 MiB (1526 MiB reservada).
- Con backend kernels: ViT-B 420 MiB asignada / 544 MiB reservada; ViT-L 877 / 1006 MiB; ViT-H 1528 / 1648 MiB.
- Con TensorRT (motor + torch): ViT-B 609 / 642 MiB; ViT-L 1482 / 1538 MiB; ViT-H 2790 / 2818 MiB.
- Entradas grandes: probado hasta 1080x1920 en fp16 con backend portable; ViT-B 0,4 GiB pico asignada (0,5 reservada), ViT-H 1,5 GiB (1,9 reservada), ViT-L 0,8 GiB (1,1 reservada).
- GPU recomendadas: los datos de referencia se midieron en una RTX 5060 Ti 16 GB (sm_120). Cualquier GPU con al menos ~2 GiB de VRAM puede ejecutar ViT-B; ViT-H requiere ~2 GiB en portable y ~3 GiB con TensorRT. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs de consumo con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT (via ONNX). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput: 35,3 ms (ViT-B), 79,0 ms (ViT-L) y 140 ms (ViT-H) por prompt con backend kernels en 1024x1024; 28,0 / 68,3 / 125 ms respectivamente con TensorRT (solo codificador de imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HQ-SAM (este) | ViT-B, ViT-L, ViT-H (numero exacto no disponible) | Imagen H x W >= 1, redimensionada a 1024x1024 | mIoU 52,19 / 51,04 en COCO val2017 (ViT-B, mejor de 3 / mascara unica); 35,3 ms por prompt (ViT-B, kernels) | Apache-2.0 (pesos y codigo); datos SA-1B bajo licencia de investigacion | Pesos en `lkeab/hq-sam`; integracion en `fastforks` |
| SAM original (ViT-B/L/H) | ViT-B, ViT-L, ViT-H | Imagen, redimensionada a 1024x1024 | Linea base de HQ-SAM; bordes menos nitidos y peor segmentacion de estructuras finas | Apache-2.0 (pesos); SA-1B bajo licencia de investigacion | Pesos en `facebook/sam-vit-base`, `facebook/sam-vit-large`, `facebook/sam-vit-huge` |
| SAM 2 | no disponible | Imagen y video | no disponible en la informacion proporcionada | Apache-2.0 (segun el repositorio de Meta) | Pesos en `facebook/sam2-*` |

No se dispone de datos de benchmarks de SAM original ni de SAM 2 en la informacion proporcionada para una comparacion numerica directa. La ventaja documentada de HQ-SAM frente a SAM es cualitativa (bordes mas nitidos, mejores estructuras finas) y cuantitativa en el propio protocolo de evaluacion de HQ-SAM.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre HQSeg-44K (seis datasets de mascaras finas) y SA-1B, puede heredar los sesgos de dichos conjuntos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir mascaras incorrectas o de baja calidad ante prompts ambiguos o imagenes fuera de dominio; las puntuaciones IoU (`iou_scores`) deben usarse para filtrar resultados.
- Limitaciones de contexto o idioma: la entrada se redimensiona internamente a 1024x1024, lo que puede perder detalle en imagenes de muy alta resolucion o con objetos muy pequenos; el soporte de prompt de texto se menciona pero no se detallan idiomas ni calidad.
- Restricciones de licencia: el codigo y los pesos de las variantes ViT-B, ViT-L y ViT-H son Apache-2.0 y permiten uso comercial, pero los datos de entrenamiento SA-1B estan bajo licencia de investigacion SA-1B, y los terminos de los seis datasets de HQSeg-44K no fueron verificados. La model card advierte que se trata de un paquete de uso en investigacion y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- Caveat para produccion: este repositorio no aloja pesos; la descarga y verificacion SHA-256 se realizan mediante la libreria `fastforks`, lo que anade una dependencia externa. Los benchmarks se midieron en una unica GPU (RTX 5060 Ti 16 GB, sm_120) y pueden variar en otro hardware.
- El backend `portable` solo cubre el lado de imagen (embedding y caracteristica HQ), no el pipeline completo de segmentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/sam-hq
- Pesos de los autores: https://huggingface.co/lkeab/hq-sam
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de HQ-SAM: https://github.com/SysCV/sam-hq (commit `e696978d6035`)
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card de configuracion (SHA-256 completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam_hq/card.toml
- Evidencia de licencia: https://huggingface.co/lkeab/hq-sam/blob/09b02a333b37772133eff3997bdba997867374b7/README.md
- Licencia del codigo original: https://github.com/SysCV/sam-hq/blob/e696978d60352dc9a26b12631cd91781502c6546/LICENSE
