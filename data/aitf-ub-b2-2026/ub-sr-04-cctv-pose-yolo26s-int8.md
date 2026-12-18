# aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8

## Resumen

UB-SR-04 CCTV Pose YOLO26s (OpenVINO INT8) es un modelo de estimacion de pose humana orientado a analitica de video CCTV, desarrollado por el equipo `ub-sr-04` del programa AITF Komdigi x Universitas Brawijaya Batch 2 (2026). Detecta a cada persona presente en el fotograma y localiza 17 puntos clave corporales (formato COCO-17: cabeza, hombros, codos, munecas, etc.) mediante la arquitectura Ultralytics YOLO26s-pose, exportada a OpenVINO IR y cuantizada a INT8 con NNCF 3.5.

Su funcion principal no es clasificar eventos por si mismo, sino actuar como filtro de activacion: la salida de pose determina cuando deben ejecutarse otros modelos del sistema (MoViNet-A0 para violencia y actos obscenos, MobileNetV4 para deteccion de tabaquismo) y alimenta un RuleEngine. Esta disenado para procesar video CCTV de escuelas (Sekolah Rakyat) en CPU, con un rendimiento de 3 FPS por camara y un coste estimado de unos 335 ms de CPU por camara en el sistema completo.

El modelo cuenta con 10,36 millones de parametros, un coste computacional de 30,8 GFLOPs a resolucion 544x960 y un peso de aproximadamente 11,8 MB en formato INT8. Su contrato de entrada y salida es identico al de la variante `yolo26n-int8`, lo que permite seleccionar entre ambas por configuracion segun la camara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-pose (Ultralytics), exportada a OpenVINO IR |
| Parametros totales | 10,36 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (calibracion con NNCF 3.5 sobre 300 imagenes sinteticas del fold 0) |
| Idiomas soportados | No aplica; metadatos del repo indican `id` (indonesio) |
| Licencia | other (arquitectura base AGPL-3.0 de Ultralytics) |
| Formato de pesos | OpenVINO IR INT8 (`.xml` + `.bin` + `metadata.yaml`) |
| Entrada | Fotograma BGR redimensionado a 544x960, `conf=0.20` |
| Salida | Cajas de persona `(x0, y0, x1, y1, conf)` y 17 puntos clave COCO `(x, y, conf)` |
| Coste computacional | 30,8 GFLOPs a 544x960 |
| Tamano del repo | 0,0 GB (pesos ~11,8 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s-pose de Ultralytics para estimacion de pose de una sola etapa: detecta cajas de persona y regresiona simultaneamente los 17 puntos clave corporales en formato COCO. Los pesos base son los preentrenados en COCO-17 de Ultralytics y **no se han reentrenado**; el trabajo del equipo consistio exclusivamente en la exportacion a OpenVINO 2026.5 y la cuantizacion INT8 con NNCF 3.5, usando 300 imagenes sinteticas del fold 0 como conjunto de calibracion.

La cuantizacion INT8 reduce el peso a unos 11,8 MB y acelera la inferencia en CPU: en un i7-13650HX (8 hilos, batch 1, 544x960), el tiempo por llamada pasa de 256,7 ms en PyTorch FP32 a 146,1 ms en OpenVINO INT8, una mejora de 1,76x. Como efecto secundario, la cuantizacion genera mas cajas de persona duplicadas que FP32, por lo que el autor exige aplicar NMS sobre las cajas de persona (`IoU >= 0.5`, conservando la confianza mas alta) antes de emparejar personas para MoViNet o de pasar datos al RuleEngine.

## Capacidades

- Deteccion de personas en fotogramas de CCTV con cajas delimitadoras y confianza.
- Estimacion de 17 puntos clave corporales COCO (cabeza, hombros, codos, munecas, caderas, rodillas, tobillos) con confianza por punto.
- Activacion condicional de modelos secundarios: MoViNet-A0 (violencia y actos obscenos) cuando dos personas tienen centros de caja a distancia `< 0,6 x altura`; MobileNetV4 (tabaquismo) cuando una muneca (punto 9 o 10, conf > 0,5) esta a distancia `< 0,18 x altura` de la nariz (punto 0, conf > 0,5).
- Alimentacion de un RuleEngine con las detecciones y puntos clave.
- Ejecucion en CPU via OpenVINO a 3 FPS por camara.
- Interoperabilidad: mismo contrato de entrada/salida que la variante `yolo26n-int8`, seleccionable por configuracion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- **Vigilancia escolar con activacion selectiva de modelos pesados**: el modelo corre de forma continua a 3 FPS por camara y solo dispara MoViNet-A0 o MobileNetV4 cuando detecta la geometria corporal asociada a violencia, actos obscenos o tabaquismo, reduciendo drasticamente el coste computacional frente a ejecutar los clasificadores en cada fotograma.
- **Deteccion de agresiones entre alumnos**: cuando dos personas aparecen con centros de caja a menos de 0,6 veces la altura del individuo, se invoca MoViNet-A0 (hasta 0,5 ventanas por segundo) para confirmar el evento de violencia.
- **Deteccion de tabaquismo en zonas escolares**: la proximidad entre muneca y nariz por debajo de 0,18 veces la altura dispara MobileNetV4 para verificar si el alumno esta fumando.
- **Alimentacion de reglas de negocio en tiempo real**: los puntos clave y las cajas se envian al RuleEngine, que aplica logica configurable (zonas prohibidas, permanencia, aglomeraciones) sin necesidad de reentrenar el modelo.
- **Despliegue en infraestructura CPU sin GPU**: con ~335 ms de CPU por camara (detector a 1 FPS, pose a 3 FPS), el sistema completo escala a unas 96 camaras con aproximadamente 2 servidores de 64 nucleos / 128 hilos, sin necesidad de aceleradores graficos.
- **Seleccion de variante por camara**: al compartir contrato de entrada/salida con `yolo26n-int8`, el backend puede elegir la variante `s` (mayor precision) o `n` (menor coste) por camara mediante configuracion, optimizando el equilibrio precision/coste en instalaciones heterogeneas.
- **Analitica forense offline de clips**: el modelo puede procesarse sobre grabaciones archivadas para extraer poses y alimentar revisiones posteriores de incidentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de pose en CPU (PyTorch FP32 -> OpenVINO INT8) | 256,7 ms -> 146,1 ms (1,76x) |
| F1 promedio en 4 tareas (con NMS 0,5) | 0,81 |
| - Violencia en CCTV real (22+18) | 0,88 |
| - Violencia sintetica (17+155) | 0,79 |
| - Actos obscenos sinteticos (31+138) | 0,78 |
| - Tabaquismo sintetico (24+145) | 0,79 |
| Coste total de CPU del sistema por camara (detector 1 FPS, pose 3 FPS) | ~335 ms (~2,7 hilos/camara) |
| Estimacion de limite superior para 96 camaras | ~2 servidores (64c/128t), sin incluir decodificacion H.264 ni RAM |

Las mediciones se realizaron en un Intel i7-13650HX (8 hilos, batch 1, 544x960). Los F1 provienen del sistema WS4 completo (detector a 1 FPS, pose a 3 FPS, NMS 0,5, 1 semilla, etiquetas en borrador).

## Requisitos de hardware

- **VRAM**: no aplica; el modelo esta disenado para inferencia en CPU con OpenVINO.
- **CPU recomendada**: Intel i7-13650HX (8 hilos) como referencia medida; para 96 camaras, ~2 servidores de 64 nucleos / 128 hilos.
- **GPU**: no requerida; no se han publicado datos de rendimiento en GPU para esta exportacion.
- **Cabe en hardware consumer**: si, en cualquier CPU moderna con soporte OpenVINO; el peso INT8 es de ~11,8 MB.
- **Opciones de despliegue**: runtime OpenVINO 2026.5; carga mediante Ultralytics (`YOLO(..., task="pose")` con `device="intel:cpu"`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision).
- **Latencia y throughput**: 146,1 ms por llamada de pose en i7-13650HX; 3 FPS por camara en el sistema completo; ~335 ms de CPU por camara incluyendo detector a 1 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| UB-SR-04 CCTV Pose YOLO26s INT8 (este) | 10,36 M | 544x960 | OpenVINO IR INT8 | other (base AGPL-3.0) | Variante de mayor precision; 146,1 ms/llamada en CPU |
| UB-SR-04 CCTV Pose YOLO26n INT8 | No disponible | 544x960 | OpenVINO IR INT8 | other (base AGPL-3.0) | Variante de menor coste; mismo contrato de E/S, seleccionable por configuracion |
| YOLO26s-pose (Ultralytics, FP32) | 10,36 M | 544x960 | PyTorch | AGPL-3.0 | Referencia upstream; 256,7 ms/llamada en el mismo CPU |

No se dispone de datos comparativos con otros modelos de estimacion de pose (por ejemplo, variantes de MediaPipe o RTMPose) en la informacion proporcionada.

## Limitaciones y advertencias

- **Sin reentrenamiento**: los pesos son COCO-17 preentrenados de Ultralytics; no se ha ajustado a dominios especificos de CCTV escolar, lo que puede degradar la precision en condiciones de iluminacion, angulos o resolucion distintos a los de calibracion.
- **Cajas duplicadas por la cuantizacion INT8**: obligatorio aplicar NMS (`IoU >= 0.5`, conservando la mayor confianza) sobre las cajas de persona antes de emparejar para MoViNet o de alimentar el RuleEngine; de lo contrario, las cajas duplicadas pueden corromper la seleccion de pares.
- **No sirve para contar personas**: para contar ocupantes de una sala debe usarse el detector `ub-sr-04-cctv-detector-yolo26n-int8`, no este modelo de pose.
- **Evaluacion limitada**: los resultados F1 provienen de evaluacion offline por clip, con 1 semilla y etiquetas en borrador; el flujo en vivo con tracker no se ha probado de extremo a extremo.
- **Licencia**: el campo de licencia del repo es `other`, pero la arquitectura base YOLO26s-pose de Ultralytics esta bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso comercial y redistribucion; debe revisarse antes de un despliegue productivo.
- **Ambito linguistico/regional**: el modelo esta orientado al programa Sekolah Rakyat en Indonesia; su calibracion se realizo con imagenes sinteticas del fold 0, lo que puede introducir sesgos respecto a escenas reales.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos en la deteccion de puntos clave con confianza baja, que deben filtrarse por umbral antes de disparar modelos secundarios.
- **Dependencia de versiones**: requiere OpenVINO 2026.5 y NNCF 3.5 para reproducir la exportacion; versiones distintas pueden alterar el rendimiento o los pesos cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26s-int8
- Variante hermanada (yolo26n): https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-pose-yolo26n-int8
- Repositorio de Ultralytics (arquitectura base YOLO26s-pose): no disponible en la informacion proporcionada
- Paper o blog del programa AITF Komdigi x Universitas Brawijaya: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
