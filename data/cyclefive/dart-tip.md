# cyclefive/dart-tip

## Resumen

Dart tip detector es un modelo de deteccion de objetos de una sola clase desarrollado por el usuario cyclefive, orientado especificamente a localizar la punta de acero de cada dardo clavada en una diana. El modelo no detecta el dardo completo ni la diana: su unica clase es el punto exacto donde la punta penetra en la superficie, que un modulo de puntuacion posterior convierte en una puntuacion concreta mediante una calibracion previa del tablero.

El modelo esta construido sobre la libreria Ultralytics (familia YOLO) y se distribuye a traves de Hugging Face con la etiqueta de pipeline object-detection. Forma parte de un proyecto mayor, dart-scorer, disponible en GitHub, que cubre el flujo completo de captura, deteccion y puntuacion automatica de tiradas de dardos.

Se trata de un modelo muy especializado y de nicho, no un modelo de proposito general: su relevancia radica en resolver una tarea concreta de vision por computador con una precision declarada del 94 por ciento en frames retenidos (version tip-v2). El repositorio es de tamano practicamente nulo (0.0 GB reportados), lo que sugiere pesos ligeros propios de un detector YOLO de pequeno tamano, aunque el numero exacto de parametros no se especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics), deteccion de objetos de una clase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (pesos gestionados via `uv run weights pull`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un detector YOLO de Ultralytics configurado para una unica clase: el punto de entrada de la punta del dardo en la diana. No se dispone de informacion sobre la variante concreta de YOLO (por ejemplo, v8, v11 u otra), el numero de parametros ni la resolucion de entrada.

En cuanto al entrenamiento, la model card documenta el volumen de datos por version. La version tip-v2 se entreno con 215 frames de la particion de entrenamiento (contados como click/play) y 144 en la de reproduccion. La evaluacion se realizo sobre 77 frames de test distribuidos en 5 calibraciones distintas, cada uno puntuado con la calibracion vigente en ese momento, alcanzando un 94 por ciento de acierto de extremo a extremo. La version anterior, tip-v1, reportaba un 98 por ciento, pero sobre un conjunto de test mas reducido (45 frames de un solo dia) y con la calibracion de entonces, por lo que la comparacion entre versiones no es directamente equivalente. No se menciona el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un detector de vision.

## Capacidades

- Deteccion de la punta de acero de cada dardo sobre una imagen de diana, con una unica clase de salida.
- Localizacion de multiples dardos en una misma imagen (deteccion multi-instancia).
- Integracion con un pipeline de puntuacion que transforma coordenadas detectadas en puntuaciones mediante calibracion del tablero.
- Flujo de despliegue automatizado mediante comandos `uv` (`weights pull`, `scorer`).
- Versionado de pesos con etiquetas (tip-v1, tip-v2) y snapshots identificables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo de vision especializado.

## Casos de uso

- Puntuacion automatica de tiradas de dardos: el modelo detecta el punto de impacto de cada dardo y el modulo de calibracion lo traduce a la puntuacion de la diana; es su proposito principal y el escenario para el que fue entrenado.
- Aplicaciones de entrenamiento deportivo: analisis de la dispersion de impactos de un jugador a lo largo de una sesion, agregando las coordenadas detectadas para medir precision y tendencia.
- Sistemas de juego interactivos o recreativos: integracion en una camara montada sobre la diana que actualice el marcador en tiempo real sin intervencion manual.
- Investigacion en vision deportiva: uso como componente de deteccion de referencia en estudios sobre seguimiento de proyectiles y calibracion de tableros.
- Verificacion de resultados en competiciones amateur: captura de imagen tras cada turno y registro automatico de la puntuacion como apoyo al arbitraje.
- Desarrollo de herramientas de analisis estadistico: exportacion de las posiciones detectadas para construir mapas de calor y estadisticas por zona de la diana.
- Prototipado rapido de demos: al ser un modelo ligero y con un flujo de despliegue sencillo, sirve para montar una demo funcional de puntuacion de dardos en pocas horas.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son los de acierto de extremo a extremo sobre frames retenidos:

| Version | Fecha | Frames de entrenamiento (click / play) | Acierto extremo a extremo | Conjunto de test | Verificado |
|---|---|---|---|---|---|
| tip-v2 | 2026-12-08 | 215 / 144 | 94% | 77 frames, 5 calibraciones | si |
| tip-v1 | 2026-12-07 | no disponible | 98% | 45 frames, un solo dia | no (ver nota) |

No se han publicado resultados de benchmarks estandar (mAP, precision/recall por clase, etc.) en la informacion disponible. La metrica reportada es de acierto de extremo a extremo del sistema completo, no del detector aislado, y la comparacion entre versiones no es homogenea por diferencias en el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tipo de modelo (detector YOLO ligero) es previsible que quepa en GPU de gama baja, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles. Por la naturaleza del modelo, una GPU consumer moderna seria suficiente en la mayoria de casos, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: probable, sin confirmacion en la model card.
- Opciones de despliegue: el flujo documentado usa la libreria Ultralytics y los comandos `uv run weights pull` y `uv run scorer`; no se detallan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clase | Licencia | Contexto / entrada | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| cyclefive/dart-tip | YOLO Ultralytics, 1 clase | Punta de dardo | AGPL-3.0 | Imagenes de diana | 94% extremo a extremo (tip-v2) | Hugging Face |
| YOLOv8 / YOLO11 genericos (Ultralytics) | Detector multi-clase | Generico (80 clases COCO) | AGPL-3.0 | Imagenes generales | Benchmarks COCO publicos | Amplia |
| Detectores de dardos de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible alternativas especificas para deteccion de puntas de dardo. La comparacion mas cercana es con los modelos YOLO genericos de Ultralytics, que requeririan reentrenamiento para esta tarea concreta.

## Limitaciones y advertencias

- Modelo de nicho: solo detecta la punta del dardo; no reconoce el dardo completo, la diana ni las zonas de puntuacion, que dependen de un modulo de calibracion externo.
- Dependencia de la calibracion: el acierto de extremo a extremo (94 por ciento) incluye el error del calibrador; un cambio de camara, iluminacion o angulo puede degradar el resultado.
- Conjunto de test limitado: 77 frames y 5 calibraciones en tip-v2; 45 frames de un solo dia en tip-v1. La robustez frente a condiciones no vistas no esta demostrada.
- La comparacion entre tip-v1 (98 por ciento) y tip-v2 (94 por ciento) no es valida por diferencias en el conjunto de evaluacion; no debe interpretarse como una regresion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que distribuya el modelo o derive de el; conviene revisar implicaciones antes de un uso comercial cerrado.
- Sin datos publicados sobre sesgos, alucinacion (no aplica), rendimiento por tipo de diana o condiciones de iluminacion.
- Repositorio con muy poca actividad (95 descargas, 0 likes) y actualizacion reciente; la madurez del proyecto es baja.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyclefive/dart-tip
- Proyecto dart-scorer en GitHub: https://github.com/cycle-five/dart-scorer
