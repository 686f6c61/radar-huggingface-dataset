# chungryeung/korean-pii-dfine-n-vision-komask

## Resumen

KoMask Korean Visual PII D-FINE-N es un detector de objetos especializado en identificar y redactar información personal visual (PII) en documentos e imágenes de origen coreano. Lo desarrolla el autor independiente ChungRyeung bajo el paraguas del proyecto KoMask, y parte del modelo base `ustc-community/dfine-nano-coco`, un D-FINE-Nano preentrenado en COCO. El modelo resuelve un problema concreto: localizar cuatro tipos de regiones sensibles —sellos personales, firmas manuscritas, documentos de identidad y matrículas de vehículos— para poder enmascararlas automáticamente antes de compartir o procesar imágenes.

Técnicamente es un detector D-FINE (una variante de DETR con refinamiento fino de la regresión de cajas y sin NMS) de tan solo 3,75 millones de parámetros y unos 15 MB de peso, pensado para ejecutarse en CPU. Se distribuye en dos formatos: pesos `safetensors` para la librería `transformers` y una exportación ONNX FP32 bit-exacta que funciona sin PyTorch. Su relevancia radica en cubrir un nicho muy específico (documentos y matrículas coreanas) con un coste computacional mínimo y una licencia Apache-2.0 limpia para uso comercial.

No es un modelo de lenguaje: no genera texto ni razona. Es un componente de visión por computador que se integra en pipelines de anonimización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con fine-grained Distribution Refinement), backbone HGNetv2-N, sin NMS |
| Parametros totales | 3.750.049 (~3,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo visual; especializado en documentos coreanos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y ONNX FP32 (`onnx/model.onnx`, 15,35 MB) |

## Arquitectura y entrenamiento

El modelo es un D-FINE-Nano, una familia de detectores DETR que redefine la tarea de regresión de cajas como un refinamiento fino de distribución (fine-grained Distribution Refinement), lo que elimina la necesidad de supresión no máxima (NMS) en la fase de post-proceso. El backbone es HGNetv2-N, muy ligero, y el conjunto total ronda los 3,8 millones de parámetros. Se inicializa desde `ustc-community/dfine-nano-coco`, preentrenado en el dataset COCO.

El ajuste fino se realizó sobre datos **100 % sintéticos**, generados para garantizar la limpieza de licencias y evitar el uso de imágenes reales de personas. Las cuatro clases objetivo son `STAMP` (sellos personales redondos/ovalados y sellos corporativos rectangulares), `SIGNATURE` (firmas manuscritas en contratos y consentimientos), `ID_CARD` (documento de identidad coreano, permiso de conducir y pasaporte) y `LICENSE_PLATE` (siete formatos de matrícula coreana). No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplicable en detección de objetos).

## Capacidades

- Detección de objetos en cuatro clases de PII visual específicas de Corea: sellos, firmas, documentos de identidad y matrículas.
- Redacción automática: la utilidad ONNX incluye una función `redact()` que aplica enmascaramiento negro con padding configurable.
- Inferencia en CPU pura sin PyTorch (vía ONNX Runtime), con 56,2 ms/imagen en 4 hilos.
- Exportación bit-exacta: la salida ONNX coincide con PyTorch (error de coordenadas máximo de 4,9e-6).
- No incluye detección de rostros (`FACE`); requiere un detector facial externo (p. ej. OpenCV YuNet) para completar la anonimización.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- **Anonimización de contratos y documentos legales**: detectar sellos y firmas manuscritas antes de archivar o compartir PDFs escaneados, enmascarando las regiones con la utilidad ONNX incluida.
- **Cumplimiento de protección de datos en back-office**: procesar lotes de documentos de identidad coreanos (resident registration, permisos de conducir, pasaportes) para redactar automáticamente las zonas sensibles antes de enviarlos a terceros.
- **Redacción de matrículas en imágenes de tráfico o aparcamiento**: enmascarar matrículas coreanas en fotos de vehículos antes de publicarlas o usarlas en datasets, con los siete formatos de placa cubiertos.
- **Preprocesado en pipelines de OCR documental**: ejecutar el detector como paso previo para localizar y excluir regiones de PII antes de pasar la imagen a un motor OCR, reduciendo la exposición de datos sensibles.
- **Despliegue en dispositivos de borde o entornos sin GPU**: al ocupar 15 MB y correr en CPU en ~56 ms, es viable en servidores modestos, contenedores ligeros o portátiles de campo para redactar documentos sobre la marcha.
- **Integración en aplicaciones de gestión documental**: incorporar el detector como microservicio ONNX en flujos de digitalización de oficinas que manejen documentación coreana y necesiten una capa de privacidad previa al almacenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el benchmark sintético KoMask Clean-Room Visual OOD (400 imágenes, 509 cajas, 80 negativos difíciles):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 99,27 |
| Recall@0.5 global (%) | 98,82 |
| Precision@0.5 global (%) | 99,21 |
| Falsos positivos en negativos difíciles | 0/80 (0,0 %) |

Estos resultados proceden de un conjunto sintético independiente con fuentes, fondos e iluminación separados del entrenamiento, pero **no de imágenes reales**. No se han publicado resultados sobre datos reales de dominio.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU. En GPU ocuparía menos de 1 GB.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede acelerar la inferencia, pero el diseño es para CPU.
- Cabe en cualquier equipo consumer: 15 MB de pesos y ~3,8 M de parámetros.
- Opciones de despliegue: `transformers` (`DFineForObjectDetection` + `AutoImageProcessor`) o ONNX Runtime (`onnx/model.onnx`) sin PyTorch.
- Latencia: 56,2 ms/imagen en CPU con 4 hilos (ONNX FP32). Throughput aproximado de ~17 imágenes/segundo por núcleo de 4 hilos, según el dato del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Notas |
|---|---|---|---|---|
| KoMask D-FINE-N (este) | ~3,8 M | Detección PII visual coreana (4 clases) | Apache-2.0 | CPU-friendly, ONNX incluido |
| `ustc-community/dfine-nano-coco` | ~3,8 M | Detección de objetos COCO (80 clases) | Apache-2.0 | Modelo base; no especializado en PII |
| Detectores YOLO-nano (p. ej. YOLOv8n) | ~3,2 M | Detección de objetos genérica | GPL/AGPL (Ultralytics) | Requiere NMS; licencia restrictiva para uso comercial |
| RT-DETR (variantes pequeñas) | Variable | Detección de objetos | Apache-2.0 | Más pesado; sin especialización en PII coreana |

La comparación directa con detectores genéricos no es del todo equivalente: este modelo está entrenado específicamente para cuatro clases de PII coreana, por lo que su ventaja es la especialización y el tamaño, no la cobertura general.

## Limitaciones y advertencias

- **Brecha de dominio**: entrenado al 100 % con datos sintéticos. En imágenes reales (reflejos de hologramas, fondos complejos, firmas manuscritas variadas, sellos borrosos) el rendimiento puede caer notablemente. Se recomienda validar con un conjunto real propio (100-200 imágenes por clase) antes de producción.
- **Alcance geográfico limitado**: solo cubre documentos de identidad, sellos y matrículas coreanas; no soporta documentos ni matrículas de otros países.
- **Confusión con códigos QR**: los QR cuadrados en blanco y negro pueden confundirse con sellos corporativos rectangulares (`STAMP`). Se recomienda combinar con un decodificador QR determinista (p. ej. `zxing-cpp`) y descartar detecciones solapadas.
- **Sin detección de rostros**: no detecta caras; hay que combinarlo con un detector facial externo para una anonimización completa.
- **Sin garantía legal**: el enmascaramiento automático no garantiza por sí solo el cumplimiento de PIPA/GDPR; requiere revisión humana y controles adicionales.
- **Licencia Apache-2.0**: permite uso comercial, pero obliga a mantener los archivos `LICENSE` y `NOTICE` y a atribuir al autor original (ChungRyeung / KoMask) y la fuente del repositorio.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la detección, especialmente en dominios no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/chungryeung/korean-pii-dfine-n-vision-komask
- Repositorio GitHub: https://github.com/ChungRyeung/korean-pii-redactor-komask
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Paper D-FINE (arXiv:2410.13842): https://arxiv.org/abs/2410.13842
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Paper RT-DETR (arXiv:2304.08069): https://arxiv.org/abs/2304.08069
