# Intel/delivery-package-verification

## Resumen

Delivery/Package Verification es un caso de uso de detección de objetos publicado por Intel dentro de su catálogo de modelos optimizados para OpenVINO. No se trata de un modelo de lenguaje, sino de un detector de objetos orientado a la verificación de paquetes y equipaje en flujos de cámara, pensado para despliegues de analítica de vídeo en el borde (Metro Analytics). El modelo detecta y cuenta paquetes, bolsas y maletas en tiempo real y está empaquetado como artefacto listo para inferencia con OpenVINO en CPU, GPU y NPU.

Técnicamente se construye sobre YOLO26 de Ultralytics (variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`), un detector en tiempo real entrenado sobre COCO, y ofrece DETR (`detr-resnet-50`) como alternativa basada en transformer y sin NMS. La innovación principal no está en el entrenamiento, sino en el pipeline de exportación y cuantización: los pesos se convierten a OpenVINO IR en FP32, FP16 o INT8 (cuantización post-entrenamiento con NNCF) y se filtran en tiempo de ejecución las clases COCO `backpack`, `handbag` y `suitcase`, que se remapean a una única clase `package`.

Es relevante porque evita entrenar un modelo personalizado para casos de logística y seguridad: reutiliza un detector COCO genérico, lo cuantiza a INT8 y lo integra con DLStreamer (`gvadetect`) para pipelines de vídeo. La licencia del repositorio es MIT, aunque conviene revisar la licencia del modelo base (YOLO26 es AGPL-3.0; DETR es Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (CNN en tiempo real, por defecto) o DETR (transformer, sin NMS, alternativa) |
| Parametros totales | no disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision, vía NNCF post-training quantization) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | MIT (repositorio); modelo base YOLO26: AGPL-3.0; DETR: Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); exportación desde PyTorch (Ultralytics / Transformers) |
| Entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26); `[1, 100, 6]` (DETR) |
| Clases detectadas | `package` (remapeo de COCO `backpack`, `handbag`, `suitcase`) |
| Hardware soportado | CPU, GPU, NPU (FP32 no soportado en NPU) |
| Runtime | OpenVINO; integración con DLStreamer (`gvadetect`) |
| Librería | openvino |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: se apoya en detectores preentrenados sobre COCO. La variante por defecto, YOLO26, es un detector convolucional en tiempo real de Ultralytics disponible en cuatro escalas (`n`, `s`, `m`, `l`); las variantes pequeñas se recomiendan para despliegues de alto FPS en el borde, mientras que las mayores mejoran el recall en paquetes lejanos o parcialmente ocluidos. La alternativa DETR (`detr-resnet-50`, Facebook) es un detector basado en transformer y sin supresión no máxima, más pesado y con menor tasa de fotogramas, pero con licencia Apache-2.0.

El pipeline de exportación descarga los pesos PyTorch y los convierte a OpenVINO IR; para INT8 aplica cuantización post-entrenamiento con NNCF. En el caso de DETR, el script embebe la normalización, la decodificación de cajas y el remapeo de clases dentro del IR, de modo que ambos modelos producen el mismo layout de salida y los mismos ids de clase. En tiempo de ejecución se filtran las detecciones a las clases COCO `backpack`, `handbag` y `suitcase`, que se presentan como una sola clase `package`. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes y vídeo en tiempo real, orientada a paquetes, bolsas y equipaje.
- Conteo de paquetes por fotograma (el sample imprime el recuento por frame).
- Remapeo de clases COCO (`backpack`, `handbag`, `suitcase`) a una única clase `package`.
- Inferencia en CPU, GPU y NPU mediante OpenVINO, con precisión FP32, FP16 e INT8.
- Integración con DLStreamer (`gvadetect`) para pipelines de vídeo con preprocesado letterbox coherente.
- Variantes de distinto tamaño para equilibrar throughput y recall (`yolo26n`/`s` para alto FPS, `m`/`l` para mayor recall).
- Alternativa transformer sin NMS (DETR) con la misma interfaz de salida.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente; es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas están en inglés.

## Casos de uso

- Monitorización de muelle de carga: verificar paquetes colocados o retirados en una zona de carga usando la detección por fotograma y el conteo, adecuado por su inferencia en tiempo real en CPU/GPU/NPU.
- Detección de equipaje abandonado: marcar bolsas sin vigilancia en andenes o estaciones, aprovechando la clase `package` derivada de `suitcase` y `handbag`.
- Conteo de paquetes en cinta transportadora o zona de entrega: el sample ya imprime el recuento por fotograma, lo que facilita agregar métricas de volumen.
- Prevención de robos: alertar cuando un paquete desaparece de un área monitorizada comparando detecciones entre fotogramas.
- Verificación en puntos de entrega: comprobar que un repartidor porta un paquete (por ejemplo, una caja de cartón) sin necesidad de un modelo entrenado a medida.
- Analítica de vídeo en el borde: desplegar en dispositivos con NPU o GPU integrada usando INT8/FP16 para alto FPS con bajo consumo.
- Complemento con OCR: combinarlo con el caso de uso `ocr-text-recognition` para leer etiquetas o textos de los paquetes.
- Sustitución por DETR en entornos que requieran licencia permisiva (Apache-2.0) y acepten menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un detector pequeño (variantes `n`/`s`) y con cuantización INT8/FP16, la huella es reducida y apta para dispositivos de borde.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta GPU a través de OpenVINO (FP32, FP16 e INT8).
- Cabe en GPU de consumo: previsiblemente sí para las variantes pequeñas en FP16/INT8, aunque la información no detalla modelos concretos de GPU de consumo.
- Soporte de dispositivos: CPU (FP32, FP16, INT8), GPU (FP32, FP16, INT8) y NPU (FP16 e INT8; FP32 no soportado en NPU).
- Opciones de despliegue: OpenVINO Runtime, DLStreamer (`gvadetect`), exportación desde Ultralytics (YOLO26) o Transformers (DETR), cuantización con NNCF.
- Latencia y throughput estimados: no disponibles; la model card indica que las variantes pequeñas se recomiendan para alto FPS en el borde y que DETR es más pesado y corre a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | CNN en tiempo real | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Máximo throughput en el borde; variantes `n`/`s`/`m`/`l` |
| DETR (`detr-resnet-50`) | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Más pesado, menor FPS; licencia permisiva |
| Detector COCO genérico | CNN/Transformer | variable | variable | variable | Requeriría remapeo manual de clases a `package` |

La comparación con detectores de propósito general fuera del repositorio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no detecta específicamente cajas de cartón: reutiliza clases COCO (`backpack`, `handbag`, `suitcase`) como aproximación, lo que puede provocar falsos positivos y falsos negativos en paquetes reales.
- Riesgo de confundir otros objetos similares a bolsas o maletas con `package`.
- Menor recall en paquetes lejanos o parcialmente ocluidos, especialmente con variantes pequeñas (`yolo26n`, `yolo26s`).
- La licencia del repositorio es MIT, pero el modelo base YOLO26 es AGPL-3.0, lo que puede condicionar el uso comercial; DETR (Apache-2.0) es la alternativa permisiva.
- FP32 no está soportado en NPU; es necesario usar FP16 o INT8 en ese dispositivo.
- Requiere Python 3.11+ y un entorno virtual con `--system-site-packages` para acceder a OpenVINO y DLStreamer del sistema.
- Solo etiquetas en inglés; no hay soporte multilingüe.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La validación previa se realizó con el stack de desarrollo RC1, por lo que conviene verificar la matriz de soporte de dispositivos antes de desplegar.

## Enlaces

- [Hugging Face: Intel/delivery-package-verification](https://huggingface.co/Intel/delivery-package-verification)
- [Documentación de YOLO26 (Ultralytics)](https://docs.ultralytics.com/models/yolo26/)
- [DETR ResNet-50 en Hugging Face](https://huggingface.co/facebook/detr-resnet-50)
- [Paper DETR (arXiv:2005.12872)](https://arxiv.org/abs/2005.12872)
- [OpenVINO](https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html)
- [DLStreamer](https://github.com/openvinotoolkit/dlstreamer_gst_plugin)
- [Sitio de Intel](https://www.intel.com/content/www/us/en/homepage.html)
