# ahmedbassuni61/DinoDental

## Resumen

DinoDental es un detector de objetos basado en la arquitectura YOLO26, especializado en la identificacion de las 32 piezas dentales segun la notacion FDI (Federation Dentaire Internationale) a partir de fotografias clinicas intraorales. Lo desarrolla el usuario ahmedbassuni61 y se publica en Hugging Face bajo licencia AGPL-3.0. El modelo aborda un problema concreto de la odontologia digital: la localizacion y clasificacion automatica de cada diente en imagenes de la cavidad oral, tarea previa a cualquier analisis diagnostico asistido por ordenador.

El modelo se entrena sobre el dataset clinico IOP-Compass, compuesto por 700 pacientes y 3.500 fotografias intraorales, y predice directamente las 32 clases FDI en una sola pasada de deteccion end-to-end. Segun la model card, el mejor checkpoint (epoca 14) alcanza un mAP@50 de 0,9349 y un mAP@50-95 de 0,8839, con precision de 0,8998 y recall de 0,8920.

Es relevante porque traslada el paradigma de deteccion en tiempo real de YOLO a un dominio medico especializado y con etiquetado estandarizado (FDI), lo que facilita su integracion en flujos de trabajo clinicos y de investigacion. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica, al ser un modelo de vision) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a la tarea) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt, cargable con Ultralytics) |

## Arquitectura y entrenamiento

DinoDental emplea la arquitectura YOLO26, la generacion mas reciente de la familia YOLO de deteccion de objetos en tiempo real, en configuracion end-to-end (sin necesidad de postprocesado NMS segun el paradigma de esta generacion). La salida es un conjunto de cajas delimitadoras con sus 32 clases FDI correspondientes a cada pieza dental.

El entrenamiento se realiza sobre el dataset IOP-Compass, formado por 700 pacientes y 3.500 fotografias clinicas intraorales. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, RLHF o DPO (no aplicables a un detector de vision). El mejor checkpoint reportado corresponde a la epoca 14, lo que sugiere un entrenamiento relativamente corto o con early stopping. No se especifica el desglose train/val/test ni el hardware de entrenamiento.

## Capacidades

- Deteccion de objetos: localiza y clasifica las 32 piezas dentales en fotografias intraorales con notacion FDI.
- Clasificacion multi-clase: distingue entre las 32 clases FDI (cuadrantes y numeracion dental estandar).
- Inferencia en tiempo real: al estar basado en YOLO26, esta disenado para baja latencia en GPU.
- Procesamiento de imagenes clinicas: orientado a fotografias intraorales (IOP), no a radiografias ni CBCT.
- Integracion via Ultralytics: carga directa con la API `YOLO('best.pt')` y ejecucion con umbral de confianza configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Triaje odontologico asistido: el modelo detecta y numera cada pieza dental en una fotografia intraoral, permitiendo al clinico localizar rapidamente la region de interes antes de la exploracion manual.
- Documentacion clinica automatizada: integrado en un pipeline de captura, etiqueta automaticamente cada diente en las fotografias de seguimiento del paciente, reduciendo el trabajo manual de anotacion.
- Educacion y formacion: sirve como herramienta de apoyo para estudiantes de odontologia que practican la identificacion de piezas FDI sobre imagenes reales.
- Control de calidad de imagen: al detectar las 32 clases, permite verificar que una fotografia intraoral cubre correctamente la arcada y detectar vistas incompletas o mal encuadradas.
- Investigacion en vision medica: proporciona una linea base reproducible (mAP@50 de 0,9349) para comparar nuevos metodos de deteccion dental sobre IOP-Compass.
- Preprocesado para diagnostico asistido: la salida de cajas por pieza dental puede alimentar modelos posteriores de deteccion de caries, sarro o lesiones, segmentando la imagen por diente.
- Teleodontologia: en aplicaciones de revision remota, el modelo preetiqueta las piezas visibles en la foto enviada por el paciente para agilizar la revision del profesional.

## Benchmarks y rendimiento

Resultados reportados en la model card para el mejor checkpoint (epoca 14) sobre el conjunto de validacion de IOP-Compass:

| Metrica | Valor |
|---|---|
| mAP@50 | 0,9349 |
| mAP@50-95 | 0,8839 |
| Precision | 0,8998 |
| Recall | 0,8920 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un YOLO26 de deteccion, el consumo tipico es bajo (del orden de pocos GB en FP16), pero no se confirma el tamano del modelo.
- GPU recomendadas: no especificadas en la model card. Por la naturaleza de YOLO, cabe esperar buen rendimiento en GPUs consumer (RTX 3060/4090) y en GPUs de datacenter (A100, H100), pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, dado el paradigma YOLO, aunque no se confirma.
- Opciones de despliegue: Ultralytics (API Python `YOLO`), exportacion a ONNX/TensorRT/OpenVINO segun el soporte estandar de Ultralytics (no confirmado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con otras soluciones de deteccion dental ni con variantes de YOLO de referencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DinoDental (YOLO26) | no disponible | no aplica | mAP@50 0,9349 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con fotografias intraorales (IOP) de IOP-Compass; no se garantiza su rendimiento en radiografias, CBCT, fotografias extraorales ni imagenes de otras fuentes o camaras.
- Posible sesgo de dominio: al provenir de un unico dataset clinico (700 pacientes), puede generalizar mal a poblaciones, iluminaciones o equipos distintos.
- Riesgo de falsos positivos y negativos: pese al recall de 0,8920, existe margen de error en la deteccion de piezas; no debe usarse como unico criterio diagnostico.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el codigo modificado, lo que puede ser incompatible con productos propietarios.
- Sin datos de parametros ni cuantizacion: dificulta planificar el despliegue en entornos con recursos limitados.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier aplicacion debe combinarlo con otros componentes.
- Fecha de creacion futura en los metadatos (2026) y actualizacion posterior; conviene verificar la vigencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedbassuni61/DinoDental
- Dataset IOP-Compass: no disponible enlace directo en la informacion proporcionada
- Repositorio Ultralytics (YOLO): https://github.com/ultralytics/ultralytics
- Paper de YOLO26: no disponible enlace en la informacion proporcionada
