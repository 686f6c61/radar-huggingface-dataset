# fastforks/edgetam

## Resumen

EdgeTAM es un modelo de segmentación de imágenes guiada por prompts (promptable segmentation) desarrollado originalmente por Meta AI (Zhou et al. 2025). Sustituye el codificador de imagen Hiera de SAM 2 por un RepViT-M1, una CNN móvil re-parameterizada, que alimenta el cuello FPN, el codificador de prompts y el decodificador de máscaras de SAM 2 con características de salto de alta resolución. El resultado es un modelo mucho más ligero que mantiene los mismos tipos de salida que SAM 2.1: máscaras y puntuaciones de calidad a partir de puntos, cajas o logits de máscara.

Este repositorio concreto, `fastforks/edgetam`, no es un modelo con pesos propios: es una model card que documenta la integración de EdgeTAM (solo modo imagen) dentro de la librería fastforks. La librería descarga los pesos originales de Meta y los verifica mediante SHA-256. El predictor de vídeo de EdgeTAM (perceiver espacial 2D y módulos de memoria) no está portado, por lo que la variante `video` no existe en esta implementación.

Es relevante para desarrolladores que necesitan segmentación de alta calidad en hardware modesto: el modelo procesa imágenes de 1024x1024 en torno a 7-9 ms en una RTX 5060 Ti con un pico de memoria de aproximadamente 126 MiB, lo que lo sitúa en la categoría de modelos de segmentación de borde (edge) ejecutables en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con codificador de imagen RepViT-M1 (CNN móvil re-parameterizada) + cuello FPN + codificador de prompts + decodificador de máscaras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier tamaño H x W >= 1, redimensionada internamente a 1024x1024) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32 (CPU y referencia), TensorRT fp16; no se documentan otras cuantizaciones (int8, int4) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes; no procesa texto salvo prompts de texto en la familia SAM 3, no en esta variante) |
| Licencia | Apache-2.0 (código y checkpoints según el README original de Meta) |
| Formato de pesos | `.pt` (PyTorch); pesos alojados por los autores, no en este repositorio |

## Arquitectura y entrenamiento

EdgeTAM mantiene la estructura general de SAM 2 (codificador de imagen, cuello FPN, codificador de prompts y decodificador de máscaras) pero reemplaza el codificador Hiera por un RepViT-M1, una CNN móvil con re-parameterización estructural que reduce drásticamente el coste computacional. El cuello FPN, el codificador de prompts y el decodificador de máscaras se conservan de SAM 2, de modo que las salidas (`pred_masks`, `iou_scores`) son equivalentes a las de SAM 2.1 en modo imagen.

Según la model card, el modelo se destila a partir de SAM 2 sobre los conjuntos SA-1B y SA-V. SA-V está bajo licencia CC BY 4.0 y SA-1B bajo su licencia de investigación. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica principal es la sustitución del backbone por una CNN móvil que mantiene la paridad de precisión con el modelo original (diferencia máxima absoluta <= 0,002 en CPU fp32 frente a la referencia).

## Capacidades

- Segmentación de imágenes guiada por prompts: acepta puntos (`input_points`, `input_labels`), cajas y logits de máscara como entrada.
- Generación de máscaras con puntuaciones de calidad (`pred_masks`, `iou_scores`).
- Modo imagen únicamente; el predictor de vídeo de EdgeTAM no está portado.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA propios, con `cudnn_hacc` y `fvm`).
- Soporte de `torch.compile` y exportación a ONNX + TensorRT (fp16) para el codificador de imagen.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un punto y el modelo devuelve la máscara del objeto en unos 7-9 ms, lo que permite retroalimentación en tiempo real en interfaces de anotación.
- Anotación automática de datasets: generar máscaras de instancias a partir de un punto interior por objeto (como en la evaluación sobre COCO val2017) para acelerar el etiquetado semántico y de instancias.
- Segmentación en dispositivos de borde o GPUs de consumo: con un pico de 126 MiB y latencias por debajo de 10 ms en una RTX 5060 Ti, es viable en estaciones de trabajo modestas o en pipelines de preprocesado en tiempo casi real.
- Recorte automático de productos en catálogos de comercio electrónico: prompts de caja delimitadora por imagen para extraer el producto sobre fondo limpio, con máscaras de alta resolución (hasta 1080x1920 probado).
- Preprocesado para pipelines de visión por computador: generar máscaras de regiones de interés antes de tareas de detección, clasificación o análisis médico, reduciendo el ruido de fondo.
- Segmentación asistida en investigación biomédica o agrícola: uso de puntos y cajas para aislar estructuras en imágenes microscópicas o aéreas, con la ventaja de un consumo de memoria muy bajo que permite procesar lotes grandes.
- Integración en aplicaciones de realidad aumentada: separación de primer plano y fondo en tiempo real gracias a la baja latencia del backend `kernels` (6,94 ms en 1024x1024).

## Benchmarks y rendimiento

Datos de la model card (RTX 5060 Ti 16 GB, sm_120, torch 2.14.1+cu130, fastforks c0606f892, 2026-11-30):

| Modelo | Tiempo (ms): original fp32 | original | portable | kernels | Aceleración kernels vs original | vs portable | Memoria pico (MiB, asignada/reservada): original | portable | kernels |
|---|---|---|---|---|---|---|---|---|---|
| `edgetam` | 22,0 | 24,7 | 9,33 | 6,94 | 3,2x | 1,3x | 351 / 470 | 126 / 158 | 126 / 156 |

Precisión en COCO val2017 (cada 10.ª imagen, prompts de punto, mIoU mejor de 3 / máscara única, %):

| Variante | portable | portable fp32 | kernels |
|---|---|---|---|
| `edgetam` | 50,37 / 50,21 | 50,38 / 50,24 | 50,28 / 50,22 |

Otras métricas: carga del modelo 0,26-0,32 s; primera llamada 0,01-0,03 s; `torch.compile` 6,16 ms; TensorRT fp16 (solo codificador de imagen) 2,27 ms. Paridad con el código original: CPU fp32 con diferencia máxima absoluta <= 0,002; GPU fp16 con diferencia media <= 3 % y p99 <= 15 % del valor mediano de referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 126 MiB asignados y 158 MiB reservados en fp16 para 1024x1024 (backend portable o kernels); 351/470 MiB en el código original fp32.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti 16 GB (sm_120). Para TensorRT se requiere GPU NVIDIA compatible.
- Cabe holgadamente en GPUs de consumo: una RTX 3060, 4060 o 5060 es suficiente; incluso GPUs con 4 GB de VRAM.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), backends `portable` (PyTorch) y `kernels` (CUDA propio); exportación a ONNX y TensorRT; soporte de `torch.compile`.
- Latencia y throughput: 6,94 ms por imagen de 1024x1024 con kernels (aproximadamente 144 imágenes/s en teoría, sin contar el resto del pipeline); 9,33 ms con portable. Probado hasta 1080x1920 con 0,1 GiB de pico asignado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión (COCO mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTAM (esta variante) | no disponible (backbone RepViT-M1) | imagen 1024x1024 interna | 50,37 % (mejor de 3, punto) | Apache-2.0 | fastforks, pesos de Meta |
| SAM 2.1 | no disponible | imagen y vídeo | no disponible en esta información | Apache-2.0 | Meta AI |
| SAM 2 | no disponible | imagen y vídeo | no disponible en esta información | Apache-2.0 | Meta AI |

No se dispone de datos de benchmarks de SAM 2.1 o SAM 2 en la información proporcionada para una comparación numérica directa; la model card solo indica que EdgeTAM se destila de SAM 2 y que comparte la interfaz de salida con SAM 2.1.

## Limitaciones y advertencias

- Solo modo imagen: el predictor de vídeo (perceiver espacial 2D, atención de memoria, codificador de memoria) no está portado; para vídeo debe usarse la familia SAM 2.1.
- El repositorio no aloja pesos: la descarga depende de enlaces externos y de la verificación SHA-256; si los enlaces cambian, la carga falla.
- Licencia: código y checkpoints Apache-2.0 según el README original, pero la model card advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso.
- Datos de entrenamiento: SA-1B está bajo licencia de investigación, lo que puede condicionar el uso comercial de modelos derivados según interpretación.
- Riesgo de alucinación de máscaras: como todo modelo de segmentación, puede generar máscaras incorrectas en objetos ocluidos, texturas ambiguas o imágenes de baja calidad; las puntuaciones `iou_scores` ayudan a filtrar.
- Precisión limitada en comparación con modelos de segmentación de mayor tamaño: 50,37 % mIoU en COCO val2017 con un punto por instancia es un resultado modesto frente a modelos más pesados.
- No soporta prompts de texto en esta variante (la referencia a SAM 3 en el ejemplo de uso corresponde a otra familia).
- Sin datos de sesgos demográficos o geográficos específicos; no disponible.
- El backend `kernels` requiere compilación de kernels CUDA propios y puede no estar disponible en todas las plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/edgetam
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de EdgeTAM (Meta AI): https://github.com/facebookresearch/EdgeTAM
- Commit fijado del código original: https://github.com/facebookresearch/EdgeTAM/tree/7711e012a30a2402c4eaab637bdb00a521302c91
- Pesos originales: https://github.com/facebookresearch/EdgeTAM/raw/7711e012a30a2402c4eaab637bdb00a521302c91/checkpoints/edgetam.pt
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero de definición de la variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/edgetam/card.toml
- Licencia del código original: https://github.com/facebookresearch/EdgeTAM/blob/7711e012a30a2402c4eaab637bdb00a521302c91/README.md
