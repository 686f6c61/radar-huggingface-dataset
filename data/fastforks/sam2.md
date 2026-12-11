# fastforks/sam2

## Resumen

SAM 2.1 (Segment Anything Model 2.1) es un modelo de segmentación de imágenes y vídeo con prompts desarrollado por Meta AI (Ravi et al., 2024). Este repositorio, `fastforks/sam2`, no contiene pesos propios: es una model card de integración que documenta cómo descargar los pesos originales de Meta, verificarlos por SHA-256 y ejecutarlos mediante la librería `fastforks`, con backends `portable` y `kernels` y soporte para Apple MLX.

El modelo resuelve la segmentación promptable: dado un punto, una caja o logits de máscara sobre una imagen, devuelve máscaras con puntuaciones de calidad (`pred_masks`, `iou_scores`). En modo vídeo, propaga el objeto promptado desde el primer fotograma mediante memoria de atención y codificador de memoria, con una variante opcional tipo SAMURAI que aplica un filtro de Kalman sobre la caja de la máscara para seleccionar entre las salidas multimáscara.

Su relevancia actual reside en que ofrece segmentación de alta calidad en cuatro tamaños (tiny, small, base-plus, large) bajo licencia Apache-2.0, con latencias medidas de 13,9 a 49,1 ms en una RTX 5060 Ti 16 GB según variante y backend, lo que lo hace viable tanto en investigación como en producción sobre GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera (encoder jerarquico de imagen) + cuello FPN + prompt encoder / mask decoder de SAM con skip features de alta resolucion; memoria de atencion y encoder de memoria para video |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 1, redimensionada internamente a 1024x1024) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT en fp16 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (codigo y checkpoints); datos SA-1B bajo licencia de investigacion y SA-V bajo CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch) descargados desde los enlaces del autor; no alojados en el repositorio |

Variantes disponibles: `sam2.1-hiera-tiny`, `sam2.1-hiera-small`, `sam2.1-hiera-base-plus` y `sam2.1-hiera-large`.

## Arquitectura y entrenamiento

SAM 2.1 emplea un encoder de imagen Hiera jerarquico, un cuello FPN y el esquema de prompt encoder / mask decoder heredado de SAM, enriquecido con features de salto de alta resolucion para producir mascaras precisas a partir de puntos, cajas o logits de mascara. En modo video, un codificador de memoria y una atencion de memoria propagan el objeto promptado en el primer fotograma a lo largo de la secuencia; las features de memoria se almacenan en bfloat16 como en la implementacion original. La variante `samurai` (Yang et al., 2024) anade un filtro de Kalman sobre la caja de la mascara para elegir entre las salidas multimascara y conservar solo fotogramas con confianza; a diferencia del SAMURAI original, que rastrea un unico objeto, esta implementacion mantiene un filtro y una memoria por objeto.

Segun el paper, el entrenamiento utiliza SA-1B y el dataset de video SA-V, ademas de datos internos. No se especifican en la informacion disponible el numero de tokens ni detalles de RLHF/DPO (no aplicables a un modelo de segmentacion). La innovacion destacable de esta integracion es el backend `kernels` con kernels fusionados para la parte de imagen (hasta 2,7x mas rapido que la implementacion original y 1,2-1,4x frente al backend `portable`), ademas de soporte de `torch.compile` y exportacion a ONNX/TensorRT. La parte de memoria de video aun no tiene kernels fusionados.

## Capacidades

- Segmentacion promptable de imagen con puntos, cajas o logits de mascara, devolviendo mascaras y puntuaciones IoU.
- Segmentacion y seguimiento de objetos en video mediante propagacion desde el primer fotograma (`SAM2VideoPredictor`).
- Seguimiento multiobjeto con filtro de Kalman por objeto en el modo `samurai`.
- Salidas multimascara con seleccion por confianza.
- Ejecucion en backend `portable` (PyTorch) y backend `kernels` (kernels fusionados).
- Soporte de `torch.compile` y exportacion a ONNX y TensorRT (fp16) para el encoder de imagen.
- Ejecucion en Apple MLX: encoder, prompt encoder / mask decoder y tracker de video en `mx`.
- El modulo `module()` exportable corresponde unicamente al encoder de imagen.
- No dispone de tool calling, agentes ni capacidades linguisticas: es un modelo puramente visual.

## Casos de uso

- Anotacion asistida de datasets de vision: el modelo genera mascaras a partir de un clic o una caja sobre cada objeto, reduciendo el coste de etiquetado manual en pipelines de datos de entrenamiento.
- Edicion de imagen y eliminacion de fondo: con un prompt de punto o caja se obtiene la mascara del objeto a recortar o sustituir; la variante tiny a 13,9 ms permite edicion interactiva en tiempo real.
- Seguimiento de objetos en video de vigilancia o deporte: el modo video propaga el objeto promptado en el primer fotograma; el modo `samurai` con filtro de Kalman por objeto es adecuado para escenas con oclusiones.
- Analisis medico o biologico asistido: segmentacion de estructuras en imagenes (microscopia, radiologia) usando cajas o puntos como prompt, con la variante large para mayor calidad.
- Robotica y conduccion autonoma: generacion de mascaras de obstaculos o regiones de interes en tiempo real; la latencia de 8,56-38,1 ms con TensorRT en el encoder permite integrarlo en bucles de percepcion.
- Preprocesado en pipelines de vision por computador: generacion de mascaras para tareas posteriores (deteccion, clasificacion por region, inpainting) mediante el backend `kernels` o exportacion ONNX.
- Prototipado en equipos con hardware Apple: la implementacion MLX permite ejecutar encoder, decoder y tracker de video en silicio de Apple sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, J&F, etc.) en la informacion disponible. Si se incluyen mediciones de velocidad y memoria en una RTX 5060 Ti 16 GB (fp16, 1024x1024):

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| `sam2.1-hiera-base-plus` | 107 | 47,2 | 31,9 (25,4 con kernels) | 1,9x | 400 / 444 |
| `sam2.1-hiera-large` | 242 | 86,4 | 68,0 (49,1 con kernels) | 1,8x | 730 / 768 |
| `sam2.1-hiera-small` | 74,8 | 41,8 | 18,8 (15,6 con kernels) | 2,7x | 318 / 366 |
| `sam2.1-hiera-tiny` | 66,3 | 38,0 | 16,6 (13,9 con kernels) | 2,7x | 304 / 382 |

Con `torch.compile` y TensorRT (solo encoder de imagen, fp16): base-plus 16,7 ms, large 38,1 ms, small 9,93 ms, tiny 8,56 ms. Tiempos de carga entre 0,11 y 2,07 s segun variante y backend.

## Requisitos de hardware

- VRAM estimada: 0,3-0,4 GiB (tiny/small) y 0,4-0,7 GiB (base-plus/large) en fp16 a 1080x1920 con el backend portable; con TensorRT el pico sube a 414-1212 MiB incluyendo motor y PyTorch.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM; probado en una RTX 5060 Ti 16 GB.
- GPU recomendadas: RTX 3060/4060 o superiores para tiempo real; A100/H100 no son necesarias dado el bajo consumo, pero aceleran el procesamiento por lotes.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, ONNX Runtime y TensorRT; Apple MLX para silicio de Apple.
- Latencia medida: 13,9-49,1 ms por imagen 1024x1024 en RTX 5060 Ti 16 GB (kernels, fp16); el throughput no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 2.1 (esta ficha) | no disponible (4 variantes) | imagen de cualquier tamano, redimensionada a 1024x1024; video | 13,9-49,1 ms en RTX 5060 Ti (kernels) | Apache-2.0 | pesos en dl.fbaipublicfiles.com |
| SAM (v1) | no disponible | imagen | no disponible | Apache-2.0 | pesos publicos de Meta |
| SAMURAI | basado en SAM 2 | video, un objeto | no disponible | no disponible | repo de Yang et al. |
| SAM 2 original | no disponible | imagen y video | 66,3-242 ms fp32 (referencia de esta card) | Apache-2.0 | github.com/facebookresearch/sam2 |

No se dispone de datos de calidad comparativa (mIoU) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card; la descarga y verificacion SHA-256 corre a cargo del usuario.
- El backend de memoria de video carece de kernels fusionados, por lo que el seguimiento en video es mas lento que la segmentacion de imagen.
- El modo `samurai` se desvia del SAMURAI original al mantener un filtro y memoria por objeto en lugar de uno solo.
- La licencia del codigo y los checkpoints es Apache-2.0, pero los datos de entrenamiento (SA-1B y SA-V) tienen licencias propias (investigacion y CC BY 4.0 respectivamente), lo que conviene revisar antes de usos comerciales derivados.
- Riesgo de mascaras imprecisas en objetos muy pequenos, oclusiones severas o prompts ambiguos; las puntuaciones IoU deben usarse como filtro de calidad.
- No es un modelo linguistico: no procesa texto, no soporta tool calling ni agentes, y la etiqueta "text prompt" de la model card no implica comprension de lenguaje natural.
- Solo 13 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.
- No hay datos publicados de sesgos ni de rendimiento en dominios especificos (medico, satelite) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam2
- Codigo de la integracion: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de SAM 2: https://github.com/facebookresearch/sam2 (commit `2b90b9f`)
- Pesos base-plus: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_base_plus.pt
- Pesos large: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_large.pt
- Pesos small: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_small.pt
- Pesos tiny: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam2/card.toml
