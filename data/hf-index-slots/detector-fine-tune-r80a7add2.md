# hf-index-slots/detector-fine-tune-r80a7add2

## Resumen

El modelo `hf-index-slots/detector-fine-tune-r80a7add2`, publicado por la organizacion `hf-index-slots`, es un detector de objetos basado en RT-DETRv2-R18 (backbone ResNet-18) afinado para la deteccion de objetos pequenos (`person`, `car`, `truck`, `bus` y `boat`) en fotogramas aereos de 1920x1080 captados por drones de reconocimiento. Parte del checkpoint COCO `PekingU/rtdetr_v2_r18vd`, con la cabeza de deteccion reinicializada para 5 clases y reentrenada sobre 2.000 fotogramas etiquetados en formato COCO.

Con 20.113.416 parametros y un peso de repositorio de 0,1 GB en safetensors, es un modelo ligero pensado para inferencia de alta resolucion en tiempo casi real: una pasada fp32 con batch 1 se ejecuta a ~29 fps en una GPU A10G, lo que lo hace adecuado para procesado o revision de flujos de video aereo. Su relevancia practica reside en esa combinacion de resolucion de entrada elevada (redimensionado a 1920x1088), coste reducido de computo y una licencia Apache-2.0 permisiva.

La ficha se redacta a partir de los metadatos del Hub y de la model card del autor; no hay informacion adicional publicada sobre datos de entrenamiento, benchmarks ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2-R18 (detector transformer end-to-end) con backbone ResNet-18 (`RTDetrV2ConvEncoder`) |
| Parametros totales | 20.113.416 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; el procesador redimensiona a 1920x1088) |
| Tipos de cuantizacion | no disponible (el autor reporta inferencia en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un afinamiento de `PekingU/rtdetr_v2_r18vd`, un detector RT-DETRv2 preentrenado en COCO. RT-DETRv2 es una familia de detectores transformer basados en un codificador de convoluciones (aqui ResNet-18, `RTDetrV2ConvEncoder`) y una arquitectura de query selection que permite deteccion end-to-end sin NMS. El backbone es el mismo del checkpoint base, mientras que la cabeza de deteccion se reinicializo para 5 clases.

El afinamiento se realizo sobre 2.000 fotogramas de 1920x1080 etiquetados en formato COCO, denominados por el autor como "survey frames" captados por drones. No se documenta el numero de tokens, composicion del dataset ni el uso de RLHF/DPO (no aplicable a deteccion de objetos), y tampoco se especifica la duracion del entrenamiento ni las hiperparametros. Como innovaciones tecnicas, las propiedades de decodificacion de RT-DETRv2 (sin NMS, predicciones directas por query, realentizacion ajustable de queries de bajo nivel) se heredan del checkpoint base, aunque el autor no reporta detalles adicionales sobre modificaciones en la cabeza.

## Capacidades

- Deteccion de objetos en imagenes aereas de alta resolucion (1920x1080, redimensionadas a 1920x1088 por el `AutoImageProcessor`).
- 5 clases: `person`, `car`, `truck`, `bus` y `boat` (indices segun `model.config.id2label`).
- Deteccion de objetos pequenos con solo ~20M de parametros, pensada para fotogramas de dron.
- Inferencia end-to-end con post-procesado integrado (`post_process_object_detection`), sin NMS adicional.
- Integracion directa con `transformers` (`AutoModelForObjectDetection`, `AutoImageProcessor`).
- Soporte de umbral de confianza ajustable en el post-procesado (`threshold`).
- No dispone de generacion de texto, razonamiento conversacional, codigo, vision generativa ni audio.

## Casos de uso

- **Analisis de trafico urbano en video aereo**: procesar fotogramas de drones de vigilancia y contar `person`, `car`, `bus` y `truck` a ~29 fps en A10G; el umbral de confianza se ajusta en post-procesado para reducir falsos positivos en objetos pequenos.
- **Vigilancia de costas y puertos**: detectar `boat` en fotogramas aereos de alta resolucion, aprovechando la entrada 1920x1088 para siluetas pequenas de embarcaciones.
- **Busqueda y rescate en zonas abiertas**: localizar `person` en imagenes de dron; util como primera pasada automatica antes de la revision humana.
- **Auditoria de aforos en aparcamientos o vias**: clasificar vehiculos pesados (`truck`, `bus`) frente a turismos (`car`) en fotogramas de reconocimiento aereo.
- **Procesado batch de archivo de imagenes de dron**: como el modelo pesa 0,1 GB y tiene el backbone congelado de un checkpoint base pequeno, puede desplegarse en pipelines batch en GPUs modestas o incluso en CPU para triaje.
- **Integracion en aplicaciones con `transformers`**: el uso de `AutoModelForObjectDetection` y `AutoImageProcessor` permite prototipar rapido en entornos Python existentes; la licencia Apache-2.0 reduce friccion para uso comercial interno.
- **Generacion de etiquetas previas para reetiquetado de datasets**: usar las detecciones como pre-anotaciones en tareas de anotacion humana y ahorrar tiempo en datasets aereos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se conoce un dato operativo del autor: una pasada fp32 con batch 1 sobre imagenes redimensionadas a 1920x1088 se ejecuta a ~29 fps en una NVIDIA A10G. No hay datos de mAP, AP small ni evaluaciones por clase.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene ~20,1M de parametros (≈80 MB en fp32, ≈40 MB en fp16/bf16). La memoria dominante es la de las activaciones y mapas de caracteristicas a 1920x1088; con batch 1 el autor reporta una pasada fp32 completa, por lo que una GPU con 8-16 GB es suficiente en la practica.
- **GPU recomendadas**: NVIDIA A10G (dato del autor: ~29 fps en fp32), A100, H100 o RTX 4090 para latencias menores. Tambien funciona en GPU consumer discrete (RTX 3060, RTX 4060) con margen para batch pequeno.
- **¿Cabe en consumer GPU?**: si. El cuello de botella no es el peso sino la resolucion de entrada; en RTX 3090/4090 se espera throughput superior a A10G, aunque no se reportan cifras.
- **Opciones de despliegue**: `transformers` (PyTorch, script de uso del autor), exportacion a ONNX/TensorRT via `optimum` (no reportada por el autor), y despliegue en Triton Inference Server o TorchServe. No hay verificacion de soporte en llama.cpp, Ollama ni vLLM (no aplicables o no reportados para este detector).
- **Latencia y throughput**: ~29 fps por pasada fp32 batch 1 en A10G (autor). No hay latencias p95 publicadas.
- **Uso en CPU**: viable para batch con baja tasa (el modelo es ligero); no hay cifras reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Contexto / notas |
|---|---|---|---|---|---|
| `hf-index-slots/detector-fine-tune-r80a7add2` (este) | 20,1M | 1920x1088 (resize) | 5 (aerial) | Apache-2.0 | ~29 fps en A10G, fine-tune de RT-DETRv2-R18 |
| `PekingU/rtdetr_v2_r18vd` (modelo base) | ~20M (misma arquitectura) | 640x640 estandar COCO | 80 COCO | Apache-2.0 | Checkpoint COCO generico; sin fine-tune aereo |
| RT-DETR-R18 (v1) | ~20M | 640x640 | 80 COCO | Apache-2.0 | Generacion anterior sin las mejoras de v2 |
| DETR-R50 | ~41M | 1333px lado largo | 80 COCO | Apache-2.0 | Mas pesado, inferencia mas lenta, sin NMS-free de RT-DETR |

Nota: no hay benchmarks publicados para este fine-tune, por lo que la comparativa se limita a especificaciones y resultados conocidos del modelo base. No se dispone de datos de mAP de este modelo frente a los alternativos.

## Limitaciones y advertencias

- **Dataset pequeno**: el afinamiento usa solo 2.000 fotogramas etiquetados; el riesgo de sobreajuste y de generalizacion limitada a dominios distintos (iluminacion, altitud, camaras) es alto.
- **Clases restringidas**: solo detecta `person`, `car`, `truck`, `bus` y `boat`; no reconoce otras categorias aereas habituales (bicicletas, motos, senales, edificios, etc.).
- **Dominio especifico**: concebido para imagenes 1920x1080 de drones de reconocimiento; su rendimiento fuera de ese dominio no esta garantizado.
- **Resize de entrada**: el procesador redimensiona a 1920x1088; las imagenes de entrada muy diferentes pueden degradar la precision.
- **Sin metricas**: no hay mAP, precision/recall por clase ni evaluacion en validacion publicada; no es posible defender su rendimiento frente a alternativas sin evaluar.
- **Sesgos**: el dataset de 2.000 fotogramas puede inducir sesgos geograficos, de horario, de tipo de vehiculo y de altitud; objetos pequenos con oclusion o en condiciones nocturnas pueden fallar.
- **Riesgo de alucinacion**: como todo detector, puede generar falsos positivos en texturas complejas; se recomienda umbral de confianza alto y revision humana en aplicaciones sensibles.
- **Licencia**: Apache-2.0 permite uso comercial sin restricciones adicionales; mantener atribucion y aviso de licencia.
- **Produccion**: no hay garantias de servicio, versionado semantico ni pruebas de robustez publicadas; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/detector-fine-tune-r80a7add2
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Repositorio RT-DETR (referencia de la familia RT-DETRv2): https://github.com/clxia12/RT-DETRv2
- Articulo RT-DETRv2 (referencia): https://arxiv.org/abs/2407.17140
