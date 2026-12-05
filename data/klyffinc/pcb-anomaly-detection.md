# KlyffInc/pcb-anomaly-detection

## Resumen

Klyff PCB Anomaly Detector es un detector de objetos basado en la familia YOLO11, exportado al formato OpenVINO IR, desarrollado por Klyff Inc. para la inspeccion visual automatizada de placas de circuito impreso (PCB). El modelo identifica cinco categorias concretas de defectos visibles: agujero faltante (Missing_hole), mordida de raton (Mouse_bite), circuito abierto (Open_circuit), cortocircuito (Short) y cobre espurio (Spurious_copper). Se distribuye como un artefacto de ingenieria privado, bloqueado en la version `pcb_vision_obj_v0.01`, sin aprobacion para redistribucion publica ni para decisiones autonomas en produccion.

El modelo opera sobre entradas de 1x3x640x640 en RGB, con preprocesamiento de letterbox que preserva la relacion de aspecto y relleno de valor 114, y produce una salida de 1x9x8400 que combina coordenadas `xywh` con cinco confidencias de clase; el postprocesado NMS es externo y consciente de clase. Esta pensado para evaluacion de ingenieria e integracion en pipelines OpenVINO, no como producto final validado.

La relevancia de esta ficha es acotada: se trata de un artefacto de acceso restringido, con licencia `private-evaluation-only`, sin conjunto de validacion con anotaciones de cajas delimitadoras y sin metricas de precision publicadas. Cualquier evaluacion rigurosa debe reproducirse sobre un conjunto etiquetado independiente antes de considerar su promocion a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (exportacion de la familia YOLO11 a OpenVINO IR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x640x640) |
| Tipos de cuantizacion | FP32 (pesos y tensores); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | `private-evaluation-only` (license: other) |
| Formato de pesos | OpenVINO IR (`model.xml` + `model.bin`), con `model-proc.json` y `model_metadata.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde a un detector de objetos de la familia YOLO11 exportado a OpenVINO IR. La entrada es un tensor de 1x3x640x640 en RGB escalado por 1/255, con redimensionado letterbox de valor de relleno 114. La salida es un tensor de 1x9x8400 que codifica `xywh` mas cinco confidencias de clase, lo que confirma un diseno de deteccion de una sola etapa con cinco clases. El grafo OpenVINO registra un origen PyTorch y fue generado con OpenVINO Runtime 2026.2.1.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplicable en vision) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card indica que el artefacto esta asociado a la aplicacion de ejemplo Open Edge Platform PCB Anomaly Detection, pero no detalla el proceso de entrenamiento. El modelo incluye un NMS externo consciente de clase con umbral IoU de ejemplo 0,70 y un umbral de confianza de ejemplo 0,60, heredado de la configuracion de despliegue y no calibrado.

## Capacidades

- Deteccion de objetos en imagenes de PCB para cinco categorias de defecto: Missing_hole, Mouse_bite, Open_circuit, Short y Spurious_copper.
- Inferencia sobre OpenVINO Runtime, con seleccion explicita de dispositivo (por ejemplo `AUTO`).
- Salida en JSON con detecciones y opcion de escribir una imagen anotada.
- Postprocesado NMS externo consciente de clase.
- Integracion en pipelines de inspeccion visual industrial y control de calidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No se documentan modos especiales como thinking, vision adicional, audio u otros.

## Casos de uso

- Evaluacion de ingenieria de inspeccion visual de PCB: el modelo se carga en OpenVINO y se ejecuta sobre imagenes representativas de la linea para comprobar la integracion del pipeline antes de cualquier validacion formal.
- Pruebas de integracion OpenVINO: sirve para verificar el flujo de preprocesado (letterbox, escala 1/255) y postprocesado (NMS externo) en un entorno de runtime concreto, como paso previo a desplegar otros modelos de la misma familia.
- Soporte a decision de inspectores entrenados: tras validacion especifica del sitio, las detecciones pueden presentarse como apoyo visual a un operario humano, nunca como criterio unico de aceptacion o rechazo.
- Monitorizacion de deriva en lineas de fabricacion: al ejecutarse periodicamente sobre imagenes de la linea, permite observar cambios en la distribucion de detecciones y activar revalidaciones cuando cambien el diseno de la placa, la camara, la iluminacion o el proceso.
- Prototipado de sistemas de control de calidad: el artefacto permite construir demos y pruebas de concepto de inspeccion automatica antes de disponer de un conjunto etiquetado propio.
- Analisis de falsos aceptados y falsos rechazados: con un conjunto etiquetado independiente, se puede caracterizar el comportamiento del modelo por clase y ajustar el umbral de confianza segun la linea de produccion.
- Integracion en pipelines de vision industrial basados en OpenVINO: el formato IR y los metadatos `model-proc.json` facilitan el encaje en aplicaciones existentes que ya usan este runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se encontro un conjunto de anotaciones de cajas delimitadoras fiable y reservado, y que el repositorio no reclama precision de deteccion. El evaluador de humo muestrea ventanas de eventos conocidos de un video de demostracion de 208 segundos; su salida en `evaluation/smoke-test.json` es una comprobacion de integracion, no mAP, precision ni recall. Se recomienda reproducir mAP, AP por clase, precision, recall y comportamiento de falsos aceptados/rechazados sobre un conjunto etiquetado independiente antes de la promocion a produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye en FP32 y el tamano del repositorio figura como 0.0 GB, sin detalle de pesos.
- GPU recomendadas: no disponible. Al ejecutarse sobre OpenVINO, es compatible con dispositivos Intel (CPU, iGPU, NPU) y con seleccion explicita de dispositivo; no se documentan GPU concretas.
- Cabe en GPU de consumo: no disponible, al no conocerse el numero de parametros ni el tamano real de los pesos.
- Opciones de despliegue: OpenVINO Runtime (version validada 2026.4.1), con scripts `inference.py` y `requirements.txt` incluidos en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion de defectos en PCB con YOLO11 y OpenVINO) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo puede emitir las cinco categorias listadas; la clase `Spur`, presente en un candidato de prueba local mas reciente, no forma parte de este grafo de produccion.
- Los resultados pueden variar con el diseno de la placa, la camara, la lente, la iluminacion, el enfoque, la escala, el registro, la mascara de soldadura, la contaminacion y los cambios de proceso.
- Una puntuacion alta no prueba la existencia de un defecto; una puntuacion baja no prueba la conformidad de la placa.
- No debe usarse como base unica para aceptacion o rechazo en aplicaciones criticas para la seguridad; se requieren revision humana y rutas a prueba de fallos.
- Es necesario monitorizar la deriva y los falsos aceptados/rechazados, y revalidar tras cambios en la linea, el sistema de imagen, el preprocesado, el modelo o el umbral operativo.
- Licencia `private-evaluation-only`: no esta aprobado para redistribucion publica ni para decisiones autonomas de produccion. La licencia Apache-2.0 del repositorio de la aplicacion upstream no establece por si misma derechos de redistribucion sobre los pesos.
- La titularidad del modelo, los terminos de los datos de entrenamiento y los derechos de redistribucion del artefacto siguen siendo puertas de release abiertas.
- El umbral de confianza de 0,60 incluido es un valor por defecto de integracion, no una garantia calibrada; debe calibrarse con imagenes etiquetadas representativas de la linea objetivo.
- No hay contactos publicos de soporte ni de seguridad disponibles (pendientes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el de falsos positivos y falsos negativos sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/KlyffInc/pcb-anomaly-detection
- Repositorio de la aplicacion de ejemplo Open Edge Platform PCB Anomaly Detection: no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio de codigo o demo adicionales: no disponible en la informacion proporcionada
