# Intel/heatmap-generation

## Resumen

Heatmap Generation es un caso de uso de analitica metropolitana publicado por Intel en Hugging Face que combina deteccion de objetos en video con agregacion de mapas de calor de velocidad. No es un modelo de lenguaje ni un transformer generativo: es un pipeline de vision por computador que detecta objetos en cada fotograma, estima su velocidad a partir del desplazamiento entre fotogramas consecutivos y deposita esa estimacion sobre la huella del objeto, promediando por localizacion con suavizado gaussiano para producir una capa coloreada (rojo = trafico rapido, amarillo/verde = velocidad media, azul = trafico lento o detenido).

El componente de deteccion se basa en YOLO26 de Ultralytics (variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`), con DETR ResNet-50 de Facebook como alternativa transformer sin NMS. Los pesos se exportan a OpenVINO IR y se pueden cuantizar a INT8 con NNCF, de modo que la inferencia se ejecuta sobre CPU, GPU o NPU de Intel. El repositorio ocupa 0,1 GB y esta pensado para despliegues de borde con requisitos de alta tasa de fotogramas.

La relevancia actual del artefacto es practica: empaqueta en un unico repositorio el script de exportacion y cuantizacion, un ejemplo de inferencia con OpenVINO y otro con DLStreamer, ademas de la logica de agregacion del heatmap. Esto reduce el trabajo de integracion para equipos que construyen analitica de trafico, flujos peatonales o deteccion de incidentes sobre hardware Intel, sin necesidad de reentrenar un detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, por defecto) o DETR ResNet-50 (transformer, alternativa); agregacion de heatmap por desplazamiento entre fotogramas con suavizado gaussiano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada 640 x 640 en YOLO26 y 800 x 800 en DETR |
| Tipos de cuantizacion | FP32, FP16, INT8 (post-training quantization con NNCF) |
| Idiomas soportados | en (etiquetas de clase en ingles; el modelo no procesa texto) |
| Licencia | MIT (repo); pesos YOLO26 bajo AGPL-3.0; DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); pesos origen PyTorch via Ultralytics o Hugging Face Transformers |
| Salida del detector | `[1, 300, 6]` para YOLO26; `[1, 100, 6]` para DETR |
| Clases detectadas | 80 clases COCO |
| Hardware soportado | CPU, GPU y NPU de Intel (FP32 no soportado en NPU) |
| Libreria | openvino |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: reutiliza detectores preentrenados en COCO. YOLO26 es un detector en tiempo real de Ultralytics con salida densa de cajas y clases; DETR es un detector transformer con decodificacion de conjuntos y sin supresion no maxima, entrenado tambien en COCO. El script de exportacion embebe en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de forma que ambos modelos producen el mismo esquema de salida y los mismos identificadores de clase, lo que permite intercambiarlos con una constante `MODEL` en los ejemplos.

La innovacion del artefacto esta en la capa de agregacion, no en el detector. Para cada objeto detectado se calcula su desplazamiento por fotograma como estimacion de velocidad, se deposita ese valor sobre la huella del objeto y se acumula por localizacion; un suavizado gaussiano convierte el acumulado en una capa de color continua. El flujo de cuantizacion usa NNCF en modo post-training para INT8, con soporte de precision mixta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, algo esperable al tratarse de un detector preentrenado y no de un modelo generativo.

## Capacidades

- Deteccion de objetos sobre las 80 clases COCO en flujo de video, con variantes de distinto tamano para equilibrar recall y velocidad.
- Estimacion de velocidad por objeto a partir del desplazamiento entre fotogramas consecutivos.
- Generacion de mapas de calor de velocidad coloreados por region (rojo, amarillo/verde, azul).
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Integracion con DLStreamer para pipelines de video en produccion, ademas del ejemplo nativo con la API de OpenVINO.
- Intercambio de detector (YOLO26 o DETR) manteniendo el mismo formato de salida y el mismo codigo de ejemplo.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni generacion de texto; no es un modelo linguistico.
- No dispone de modo thinking, vision generativa, audio ni capacidades multimodales mas alla del video de entrada.

## Casos de uso

- Mapeo de velocidad de trafico: el pipeline detecta vehiculos en cada fotograma y colorea las vias segun la velocidad media, lo que permite identificar corredores rapidos y carriles congestionados en una sola pasada de video.
- Deteccion de congestion: las zonas persistentemente azules (velocidad baja o nula) se extraen del heatmap acumulado para priorizar revisiones de seguridad vial y planes de regulacion.
- Analisis de flujo peatonal: comparar pasillos de transito rapido frente a zonas de permanencia permite dimensionar aceras, accesos y areas de espera en estaciones o recintos.
- Deteccion de incidentes: picos anomalos de velocidad o movimientos detenidos en zonas donde no se esperan permiten generar alertas automaticas para operadores de trafico.
- Analitica en el borde con NPU: al soportar INT8 en NPU y GPU integrada, el pipeline puede ejecutarse en dispositivos de bajo consumo en camaras o gabinetes de campo, sin enviar video a la nube.
- Procesamiento por lotes de grabaciones: el ejemplo de OpenVINO recibe un video y escribe `output_openvino.mp4` y `heatmap.jpg`, lo que facilita analisis offline de archivos historicos para estudios de movilidad.
- Integracion en pipelines DLStreamer: el ejemplo con DLStreamer permite encadenar deteccion y agregacion dentro de infraestructuras de video existentes basadas en GStreamer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y las variantes `yolo26n` y `yolo26s` estan pensadas para despliegue de borde, por lo que el consumo de memoria es reducido en FP16 e INT8.
- GPU recomendadas: no se listan modelos concretos; el soporte declarado es CPU, GPU y NPU de Intel a traves de OpenVINO.
- Compatibilidad con GPU de consumo: no se especifica en la informacion disponible; el enfasis esta en hardware Intel (CPU, iGPU y NPU).
- Opciones de despliegue: OpenVINO Runtime, DLStreamer, exportacion desde Ultralytics o Hugging Face Transformers y cuantizacion con NNCF. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica que las variantes pequenas (`yolo26n`, `yolo26s`) son las recomendadas para alta tasa de fotogramas en el borde y que DETR es mas pesado y corre a menor tasa de fotogramas.
- Matriz de precision y dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (variantes n/s/m/l) | Detector CNN en tiempo real | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en el borde; mayor recall en variantes grandes |
| DETR ResNet-50 | Detector transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Licencia permisiva, mas pesado y menor tasa de fotogramas |
| Heatmap Generation (este repo) | Pipeline de deteccion + agregacion de velocidad | Variable (video) | Video anotado y `heatmap.jpg` | MIT (repo) | Envuelve a los dos anteriores con exportacion OpenVINO y cuantizacion INT8 |

## Limitaciones y advertencias

- La licencia MIT del repositorio no cubre los pesos de YOLO26, publicados bajo AGPL-3.0; su uso comercial en productos derivados exige revisar las obligaciones de esa licencia o decantarse por DETR (Apache-2.0).
- La estimacion de velocidad se basa en el desplazamiento por fotograma, sin calibracion de perspectiva ni escala metrica; las velocidades son relativas a la imagen, no absolutas.
- El heatmap depende de la calidad de la deteccion: oclusiones, objetos pequenos o lejanos y cambios de iluminacion degradan la huella y la velocidad estimada.
- Solo se soportan las 80 clases COCO; clases fuera de ese conjunto no se detectan.
- FP32 no esta soportado en NPU, lo que obliga a FP16 o INT8 en ese dispositivo.
- El modelo solo declara el idioma `en` en metadatos y no procesa texto; no hay soporte multilingue que evaluar.
- No se documentan sesgos especificos ni tasas de alucinacion, pero al ser un detector entrenado en COCO hereda los sesgos de ese dataset en cuanto a clases, contextos y condiciones de captura.
- No se publican benchmarks de precision ni de latencia en la informacion disponible, por lo que cualquier estimacion de rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/heatmap-generation
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/heatmap-generation/resolve/main/export_and_quantize.sh
- Ejemplo OpenVINO: https://huggingface.co/Intel/heatmap-generation/blob/main/openvino_sample.py
- Intel Driver & Support Assistant: https://www.intel.com/content/www/us/en/support/detect.html
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
