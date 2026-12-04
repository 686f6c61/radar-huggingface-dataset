# KlyffInc/plastic-injection-molding-inspection

## Resumen

Klyff Plastic Injection-Molding Inspection es un modelo de deteccion de objetos orientado a la inspeccion de defectos en piezas de plastico moldeadas por inyeccion. Lo desarrolla Klyff Inc. y detecta cuatro clases de defecto: `embeddedflash`, `scorch`, `shortmold` y `torn`. Se distribuye como un artefacto OpenVINO IR en FP32, lo que lo hace directamente desplegable sobre hardware Intel sin necesidad de conversion adicional.

El modelo se basa en la arquitectura Ultralytics YOLO26s (tarea `detect`, cabeza `Detect`), entrenada con Ultralytics 8.4.215 a traves de Roboflow, y exportada a OpenVINO IR v11 para inferencia con `openvino>=2026.0,<2027`. La entrada es una imagen RGB de 1x3x640x640 en formato NCHW con normalizacion a escala [0.0, 1.0] y letterbox resize.

Su relevancia es practica: cubre un caso de uso industrial concreto (control de calidad en linea de moldeo por inyeccion) con un artefacto ligero, reproducible y con metricas publicadas sobre un split de test retenido. No es un modelo generativo ni un LLM, sino un detector especializado de un dominio muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26s (`task: detect`, `head: Detect`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (unico formato publicado); no se distribuyen variantes INT8/FP16 |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | OpenVINO IR v11 (`model.xml` + `model.bin`); no se publican pesos `.pt` ni GGUF |
| Entrada | `1 x 3 x 640 x 640` FP32, NCHW, RGB |
| Salida | `[1, 8, 8400]` (cx, cy, w, h + 4 scores de clase) |
| Clases | `0: embeddedflash`, `1: scorch`, `2: shortmold`, `3: torn` |
| Postprocesado | Decodificacion estilo `yolo_v8` + NMS por clase (conf 0.50, IoU 0.45) |
| Runtime | OpenVINO `>=2026.0,<2027` (probado con 2026.4.1) |
| Version del modelo | `plastic_injection_molding_obj_v0.01` (dataset `v1`, 2026-11-12) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26s de Ultralytics, una CNN de deteccion de una sola etapa con cabeza `Detect` que emite predicciones ancla-libres en formato `cx, cy, w, h` mas puntuaciones por clase. Se entreno con Ultralytics 8.4.215 a traves de la plataforma Roboflow y se exporto a OpenVINO IR v11 en FP32. El pipeline de preprocesado aplica auto-orient, letterbox resize a 640x640 con relleno negro (0,0,0) y escalado a [0.0, 1.0].

El dataset `v1` (2026-11-12) consta de 590 imagenes: 409 de entrenamiento (69%), 119 de validacion (20%) y 62 de test (11%). El entrenamiento duro 100 epocas con aumentos online: flip horizontal 50%, brillo +-20%, desenfoque hasta 8 px al 3%, mosaic 100%, saturacion 50%, hue +-5 grados, escala de grises 1% y afin con traslacion 0.1 y escala 0.5. Las imagenes de entrenamiento y test son propiedad de Klyff y no se incluyen en el repositorio. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector supervisado.

## Capacidades

- Deteccion de objetos en imagenes de piezas de plastico moldeadas por inyeccion.
- Clasificacion de cuatro defectos especificos: `embeddedflash`, `scorch`, `shortmold` y `torn`.
- Salida con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia sobre CPU Intel mediante OpenVINO (probado en Core i5-1135G7).
- Ejecucion en la nube via Roboflow Cloud API (latencia reportada de 13.9 ms).
- CLI de inferencia incluida (`inference.py`) con umbrales de confianza e IoU configurables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Control de calidad en linea de produccion: integrado en la camara de inspeccion al final de la linea de moldeo, el modelo clasifica cada pieza en busca de los cuatro defectos y descarta automaticamente las defectuosas antes del empaquetado.
- Triaje previo a inspeccion humana: el detector pre-filtra lotes y dirige solo las piezas con detecciones dudosas a un operario, reduciendo el volumen de revision manual.
- Monitorizacion de deriva de proceso: agregando las detecciones por clase a lo largo del turno se detectan aumentos de `shortmold` o `scorch` que sugieren cambios en temperatura, presion o material.
- Despliegue en hardware de borde Intel: al ser OpenVINO IR FP32, se ejecuta en mini-PC o IPC con CPU Intel sin GPU dedicada, lo que encaja en plantas con infraestructura limitada.
- Prototipado rapido con Roboflow: el pipeline de entrenamiento y la API en la nube permiten iterar sobre nuevas versiones del dataset y desplegar el modelo sin gestionar infraestructura propia.
- Auditoria y trazabilidad de lotes: almacenando las detecciones con sus puntuaciones se genera un registro por pieza que respalda reclamaciones o analisis de causa raiz.
- Validacion de proveedores: comparar la tasa de defectos detectada en piezas entrantes frente a la declarada por el proveedor usando el mismo modelo como referencia objetiva.

## Benchmarks y rendimiento

Evaluacion sobre el split de test retenido de Roboflow (62 imagenes, 11% del dataset de 590 imagenes, actualizado 2026-11-13):

| Metrica | Resultado | Split / protocolo |
|---|---|---|
| mAP@50 | 95.5% | Test (62 imagenes) |
| Precision | 95.4% | Test (62 imagenes) |
| Recall | 95.4% | Test (62 imagenes) |
| F1 | 95.4% | Test (62 imagenes) |

mAP@50 por clase en validacion (119 imagenes):

| Clase | mAP@50 |
|---|---|
| all | 98.0% |
| embeddedflash | 96.0% |
| scorch | 96.0% |
| shortmold | 100.0% |
| torn | 99.0% |

Rendimiento de inferencia: 164.88 ms/imagen de media en 10 ejecuciones sobre Intel Core i5-1135G7 con OpenVINO 2026.4.1; 13.9 ms de latencia reportada en Roboflow Cloud API.

No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el despliegue de referencia (CPU Intel); el modelo es FP32 y ligero, sin cifras de VRAM publicadas.
- GPU recomendadas: no se documentan; el artefacto esta pensado para CPU Intel via OpenVINO. Podria ejecutarse en GPU Intel integrada o Arc mediante OpenVINO GPU plugin, pero no esta validado en la model card.
- Cabe en GPU de consumo: si, en principio cualquier GPU con soporte OpenVINO, aunque el caso de uso declarado es CPU.
- CPU de referencia: Intel Core i5-1135G7, 164.88 ms/imagen (aproximadamente 6 imagenes por segundo).
- Opciones de despliegue: OpenVINO Runtime (`openvino>=2026.0,<2027`) con el CLI incluido `inference.py`; Roboflow Cloud API como alternativa gestionada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia: 164.88 ms/imagen en CPU i5-1135G7; 13.9 ms en Roboflow Cloud.
- Throughput: no publicado; estimable en torno a 6 FPS en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros detectores en la informacion proporcionada. Como referencia cualitativa de la familia:

| Modelo | Arquitectura | Clases | Licencia | Formato | Contexto de uso |
|---|---|---|---|---|---|
| Klyff plastic-injection-molding-inspection | YOLO26s | 4 defectos de moldeo | AGPL-3.0 | OpenVINO IR FP32 | Inspeccion de moldeo por inyeccion |
| YOLO26s generico (Ultralytics) | YOLO26s | 80 clases COCO | AGPL-3.0 | PyTorch/ONNX/OpenVINO | Deteccion general, requiere fine-tuning |
| Detectores industriales especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento puede variar con la camara, optica, iluminacion, variacion de material o pieza, calidad de imagen y condiciones de produccion; es obligatorio validar sobre datos representativos de la linea objetivo antes de usarlo en operacion.
- En la evaluacion de test de Roboflow (a 46% de confianza), `embeddedflash` presento la mayor tasa de falsos negativos (2 objetos no detectados).
- Es necesario definir una ruta de escalado para entradas inciertas, de baja confianza o fuera de distribucion.
- No debe usarse la salida del modelo como unica base para decisiones de seguridad o aceptacion regulatoria sin cualificacion independiente.
- El dataset de entrenamiento y test es propietario y no se incluye en el repositorio, lo que impide reproducir el entrenamiento o auditar los datos.
- Licencia AGPL-3.0 heredada del stack de Ultralytics: los despliegues comerciales que requieran terminos no AGPL deben obtener una licencia comercial de Ultralytics y la aprobacion de Klyff.
- Solo se publica FP32; no hay variantes cuantizadas INT8/FP16, lo que limita la optimizacion en hardware de bajos recursos.
- Modelo de vision sin capacidades linguisticas, de razonamiento ni de agente; no es adecuado para tareas fuera de la deteccion de los cuatro defectos definidos.
- El repositorio no contiene pesos en formato PyTorch (`.pt`), por lo que no es directamente reentrenable con Ultralytics sin obtener los artefactos originales.

## Enlaces

- Hugging Face: https://huggingface.co/KlyffInc/plastic-injection-molding-inspection
- Ultralytics (framework de entrenamiento y exportacion): https://github.com/ultralytics/ultralytics
- OpenVINO (runtime de inferencia): https://github.com/openvinotoolkit/openvino
- Roboflow (plataforma de entrenamiento y API en la nube): https://roboflow.com
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
