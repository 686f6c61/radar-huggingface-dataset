# JatheelMHD/circuitcoach-yolo26n

## Resumen

CircuitCoach AI YOLO26n es un modelo de deteccion de objetos especializado en componentes electronicos y de robotica, desarrollado por JatheelMHD como motor de vision del asistente educativo CircuitCoach AI. Detecta 61 clases distintas de componentes (placas Arduino, sensores, modulos, partes pasivas, interruptores, displays, etc.) en fotografias, devolviendo para cada instancia una caja delimitadora, el nombre de la clase y una puntuacion de confianza. El objetivo es ayudar a principiantes a identificar piezas electronicas y comprender su funcion.

Tecnicamente se trata de un fine-tuning de Ultralytics YOLO26n, un detector de la familia YOLO con solo 2,4 millones de parametros, partiendo de pesos preentrenados en COCO. El modelo se distribuye en varios formatos: PyTorch (`.pt`), ONNX (empleado en la demo web) y LiteRT/TFLite en float32 y en cuantizacion w8a32 para Android, lo que permite ejecucion en navegador y en dispositivos moviles.

Su relevancia actual radica en su tamano extremadamente reducido y su licencia AGPL-3.0, que lo hacen adecuado para prototipos educativos y despliegues en el borde. No obstante, las metricas publicadas proceden de un conjunto de test del mismo laboratorio que el de entrenamiento, por lo que la generalizacion a entornos reales esta aun por medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de la familia Ultralytics YOLO) |
| Parametros totales | 2,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float32 (LiteRT), w8a32 (LiteRT para Android), ONNX |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt`, ONNX, LiteRT `.tflite` (float32 y w8a32) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n de Ultralytics, una red de deteccion de objetos de una sola etapa (single-stage) con 2,4 millones de parametros. Se ha obtenido mediante fine-tuning desde pesos preentrenados en COCO, lo que aporta caracteristicas visuales genericas antes de especializar en componentes electronicos. No se detalla en la informacion disponible la composicion exacta de la arquitectura interna (backbone, neck, cabeza de deteccion) ni si incorpora innovaciones especificas de la version YOLO26.

El entrenamiento utiliza el dataset ElectroCom61 (licencia CC BY 4.0), que el autor ha limpiado y vuelto a dividir en train/validacion/test. No se especifica el numero de imagenes de entrenamiento, el numero de epocas, la resolucion de entrada ni si se aplicaron tecnicas de aumento de datos o destilacion. La evaluacion se realizo sobre un split de test de 230 imagenes y 1294 cajas que no se usaron ni para entrenamiento ni para seleccion de modelo.

## Capacidades

- Deteccion de objetos en imagenes con 61 clases de componentes electronicos y de robotica (placas Arduino Uno/Nano/Mega, ESP32, ESP32-CAM, sensores de temperatura, humedad, gas, movimiento, IR, LDR, sonar, RFID, displays LCD/OLED/7 segmentos, motores DC y servo, transistores BJT/MOSFET/IGBT, resistencias, condensadores, diodos, fusibles, reles, etc.).
- Salida por instancia: caja delimitadora, nombre de clase y confianza.
- Ejecucion en navegador mediante ONNX (demo web con procesamiento local, sin envio de fotos a servidores).
- Ejecucion en Android mediante LiteRT en cuantizacion w8a32.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales mas alla de la deteccion visual.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no aplicables (las etiquetas de clase estan en ingles).

## Casos de uso

- Asistente educativo para principiantes en electronica: el modelo identifica componentes en una foto y el sistema asociado explica que es cada pieza y para que sirve, adecuado por su bajo coste computacional y su vocabulario de 61 clases orientado a kits de aprendizaje.
- Inventario de kits educativos: fotografiar el contenido de un kit de robotica y obtener un listado automatico de piezas presentes, util para verificar que un kit esta completo antes de una practica.
- Aplicacion movil offline de reconocimiento de componentes: gracias a la version LiteRT w8a32, puede integrarse en una app Android que funcione sin conexion, con latencia baja y sin enviar imagenes a la nube.
- Demo web interactiva: la version ONNX permite ejecutar la deteccion en el navegador del usuario, lo que facilita talleres y demostraciones sin infraestructura de servidor.
- Etiquetado asistido de datasets de electronica: usar el modelo como preanotador para generar cajas candidatas que un humano revise, acelerando la creacion de nuevos conjuntos de datos de componentes.
- Control de calidad en montajes de prototipos de baja tension: verificar visualmente que los componentes esperados estan presentes en una placa de breadboard antes de energizar un circuito de 5 V o menos.
- Documentacion automatica de practicas de laboratorio: asociar a cada foto de un montaje las etiquetas de los componentes detectados para generar registros de la practica.

## Benchmarks y rendimiento

Resultados sobre el split de test retenido (1294 cajas en 230 imagenes nunca usadas para entrenamiento ni seleccion de modelo):

| Metrica | Valor |
|---|---|
| Precision | 0,926 |
| Recall | 0,940 |
| mAP50 | 0,958 |
| mAP50-95 | 0,649 |
| Inferencia (NVIDIA T4, PyTorch) | 5,2 ms / imagen |

A confianza 0,25 e IoU 0,5: 1208 de 1294 piezas detectadas con el nombre correcto, 14 con clase erronea, 72 no detectadas y 97 cajas extra.

Clases mas debiles del conjunto de test:

| Clase | Cajas de test | P | R | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| Zener-Diode | 23 | 0,74 | 0,78 | 0,730 | 0,371 |
| Tact-Switch | 21 | 0,79 | 0,89 | 0,816 | 0,349 |
| Motor-Driver | 18 | 0,88 | 0,78 | 0,825 | 0,658 |
| Push-Switch | 26 | 0,78 | 0,81 | 0,855 | 0,437 |
| Buzzer | 26 | 0,82 | 0,81 | 0,867 | 0,498 |
| BJT-Transistor | 23 | 0,93 | 0,59 | 0,878 | 0,441 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El autor advierte que estas cifras son de laboratorio (mismas condiciones que el entrenamiento) y que la precision esperada en un escritorio real sera menor. La prueba con fotos de movil en entornos reales aun no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,4 M de parametros el modelo ocupa pocos megabytes en float32 y aun menos en w8a32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA T4 (5,2 ms/imagen medido en PyTorch), asi como cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) sin problemas.
- Cabe en GPU consumer y tambien en CPU y en dispositivos moviles Android mediante LiteRT.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (navegador y servidor), LiteRT/TFLite (Android y edge), y exportaciones adicionales soportadas por Ultralytics.
- Latencia y throughput: 5,2 ms por imagen en NVIDIA T4 con PyTorch; no se han publicado cifras para ONNX, LiteRT ni CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como alternativas de la misma categoria (deteccion de objetos de proposito general) podrian considerarse los modelos YOLO preentrenados en COCO de Ultralytics, pero no se han publicado metricas que permitan una comparacion rigurosa con este fine-tuning en el dominio de componentes electronicos.

| Modelo | Parametros | Contexto | mAP50 (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CircuitCoach YOLO26n | 2,4 M | no aplica | 0,958 | AGPL-3.0 | Hugging Face |
| YOLO26n COCO (base) | 2,4 M | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores de componentes electronicos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas publicadas proceden de imagenes del mismo laboratorio que el entrenamiento; se espera una precision menor en entornos reales. La prueba con fotos de movil esta pendiente.
- Clases con rendimiento debil: Zener-Diode (mAP50-95 0,371), Tact-Switch (0,349), BJT-Transistor (recall 0,59) y Push-Switch (0,437), entre otras; conviene tratar sus detecciones con cautela.
- Riesgo de falsos positivos y clases erroneas: en el test se registraron 97 cajas extra y 14 clases incorrectas sobre 1294 piezas.
- El modelo solo nombra componentes; no verifica si un circuito es correcto ni seguro. El autor indica explicitamente que es para circuitos de baja tension (5 V o menos) y que nunca debe usarse en instalaciones de red electrica.
- Licencia AGPL-3.0: el uso comercial implica obligaciones de copyleft sobre el software que incorpore el modelo; conviene revisar las condiciones antes de un despliegue en produccion.
- Vocabulario cerrado de 61 clases: cualquier componente fuera de esa lista no sera reconocido correctamente.
- No se han documentado sesgos especificos ni limitaciones por idioma; las etiquetas de clase estan en ingles.
- El tamano del repositorio es de 0,0 GB, lo que sugiere pesos muy ligeros; no se detalla el numero de imagenes de entrenamiento ni la resolucion de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JatheelMHD/circuitcoach-yolo26n
- Demo web: https://huggingface.co/spaces/JatheelMHD/circuitcoach-demo
- Codigo fuente: https://github.com/Jatheel/circuitcoach-ai
- Dataset ElectroCom61: no disponible (referenciado como CC BY 4.0 en la model card, sin enlace)
- Ultralytics (framework): no disponible en la informacion proporcionada
