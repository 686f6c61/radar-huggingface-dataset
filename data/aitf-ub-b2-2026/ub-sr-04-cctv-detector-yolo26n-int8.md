# aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8

## Resumen

UB-SR-04 CCTV Detector es un modelo de deteccion de objetos basado en YOLO26n, desarrollado por el equipo `ub-sr-04` en el marco del programa AITF Komdigi x Universitas Brawijaya Batch 2 (2026). Su proposito es el analisis continuo de video CCTV en el contexto del proyecto Sekolah Rakyat, detectando nueve clases: cinco banderas consideradas prohibidas (`GAM`, `LGBT`, `OPM`, `Palu_Arit`, `RMS`), tres tipos de armas (`berbilah`, `batangan`, `batu`) y la clase `orang`.

El modelo se distribuye en formato OpenVINO IR cuantizado a INT8, con 2,38 millones de parametros y 6,8 GFLOPs a una resolucion de entrada de 544x960. Esta disenado para ejecutarse de forma continua en CPU a 1 FPS, lo que lo hace adecuado para despliegues de bajo coste sin GPU. Incorpora un mecanismo de "second look" que recorta cada persona detectada del fotograma original y la reexamina a mayor resolucion para mejorar la deteccion de armas pequenas.

La relevancia actual del modelo radica en su enfoque de despliegue en el borde (edge) con cuantizacion INT8 sobre runtime OpenVINO, que logra una aceleracion de 1,84x respecto a PyTorch FP32 con una perdida minima de precision. No obstante, la model card advierte explicitamente de que la version por defecto (`v2.0.0-rc3-sr`) esta ajustada a una unica ubicacion (SR Terpadu Kabupaten Malang) y carece de conjunto de pruebas retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics) |
| Parametros totales | 2,38 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 (post-training, NNCF 3.5, preset mixed); FP32 disponible en PyTorch y OpenVINO |
| Idiomas soportados | `id` (indonesio, segun metadatos) |
| Licencia | other (arquitectura upstream AGPL-3.0) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin` + `metadata.yaml`), ~3,2 MB |
| Resolucion de entrada | 544x960 (frame completo); 640x640 (recortes second look) |
| Coste computacional | 6,8 GFLOPs @ 544x960 |
| Clases detectadas | 9 (`GAM`, `LGBT`, `OPM`, `Palu_Arit`, `RMS`, `berbilah`, `batangan`, `batu`, `orang`) |
| Umbrales recomendados | Banderas y armas >= 0,45; personas >= 0,25; NMS por clase con IoU >= 0,50 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26n de Ultralytics, una red de deteccion de objetos de una sola etapa optimizada para entornos con recursos limitados. La variante "n" (nano) prioriza la eficiencia computacional, con 2,38 M de parametros y 6,8 GFLOPs a 544x960. Sobre esta base se anade un mecanismo de "second look": por cada persona detectada con confianza >= 0,25, se extrae un recorte cuadrado del fotograma a resolucion original (1,3x el lado mayor, entre 320 y 640 px, maximo 6 recortes), se reescala a 640x640 con interpolacion bicubica, se ejecuta el detector restringido a clases de arma y se fusiona con el resultado del fotograma completo mediante NMS.

La cuantizacion se realizo con NNCF 3.5 en modo post-training INT8 con preset mixed, usando 300 imagenes sinteticas procedentes del fold 0 de la ubicacion de entrenamiento. No se emplearon datos de prueba ni grabaciones reales de CCTV en la calibracion. La version `v2.0.0-rc3-sr` parte del detector rc2 y se ajusta durante 15 epocas con grabaciones de armas de la ubicacion SR Terpadu Kabupaten Malang. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo discriminativo de vision.

## Capacidades

- Deteccion de objetos en video CCTV en tiempo real a 1 FPS sobre CPU.
- Deteccion de cinco clases de banderas: `GAM`, `LGBT`, `OPM`, `Palu_Arit` y `RMS`.
- Deteccion de tres tipos de armas: `berbilah` (armas blancas), `batangan` (barras) y `batu` (piedras).
- Deteccion de personas (`orang`) como clase auxiliar y para activar el mecanismo second look.
- Mecanismo de refinamiento "second look" para armas pequenas mediante recorte y reescalado.
- Ejecucion en CPU mediante OpenVINO, sin requisito de GPU.
- NMS por clase configurable con umbrales diferenciados por tipo de objeto.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Vigilancia de espacios escolares: el modelo puede procesar de forma continua el flujo de una camara CCTV a 1 FPS en CPU, generando alertas cuando detecta banderas prohibidas o armas con confianza >= 0,45, lo que permite monitorizar multiples aulas o pasillos desde un servidor sin GPU.
- Deteccion temprana de armas en accesos: gracias al mecanismo second look, que reexamina cada persona detectada a mayor resolucion, el modelo puede identificar armas pequenas que pasarian desapercibidas en el analisis del fotograma completo, activando alarmas en puertas de entrada.
- Analisis retrospectivo de grabaciones: el bajo coste computacional (54,6 ms por fotograma en CPU de 8 hilos) permite procesar horas de video almacenado en un equipo convencional para localizar eventos con banderas o armas en auditorias de seguridad.
- Despliegue en dispositivos de borde: al ocupar aproximadamente 3,2 MB en formato OpenVINO IR INT8, el modelo cabe en mini-PC, NVR o dispositivos embebidos con CPU Intel, habilitando analitica local sin enviar video a la nube.
- Filtrado previo en pipelines de videovigilancia: el detector puede actuar como primera etapa que descarta fotogramas sin personas ni objetos de interes (umbral `orang` >= 0,25), reduciendo el volumen de video que se envia a un segundo sistema de analisis o a almacenamiento.
- Evaluacion de falsas alarmas en lobbies: el modelo ha sido validado especificamente contra 934 imagenes reales de lobbies sin banderas ni armas, con una tasa de alarma falsa del 3,1 %, lo que lo hace adecuado para entornos donde el coste de una alerta innecesaria es alto.
- Integracion en sistemas de alerta con umbrales diferenciados: la configuracion de umbrales por clase (0,45 para banderas y armas, 0,25 para personas) y el NMS por clase permiten ajustar la sensibilidad segun el tipo de evento y el contexto de la camara.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre un fold de una ubicacion de camara nueva no usada en entrenamiento (1.038 imagenes, 1 semilla, etiquetas en borrador) y 934 imagenes reales de lobbies sin banderas ni armas:

| Metrica | PyTorch FP32 | OpenVINO FP32 | OpenVINO INT8 |
|---|---:|---:|---:|
| Bendera mAP50 (5 clases) | 0,75 | 0,75 | 0,75 |
| Armas mAP50 (3 clases, +second look) | 0,52 | 0,52 | 0,51 |
| Persona AP50 | 0,92 | 0,92 | 0,91 |
| Alarma falsa en lobbies (conf 0,45 + second look) | 3,1 % | 3,1 % | 3,1 % |
| Velocidad CPU (544x960, 8 hilos, batch 1) | 100,6 ms (1,0x) | 78,9 ms (1,27x) | 54,6 ms (1,84x) |
| Velocidad CPU (recorte 640x640, 8 hilos) | 79,4 ms (1,0x) | 64,9 ms (1,22x) | 41,6 ms (1,91x) |

AP50 por clase en INT8: `OPM` 0,94; `Palu_Arit` 0,90; `LGBT` 0,82; `GAM` 0,77; `RMS` 0,30 (3 videos de prueba); `berbilah` 0,70; `batu` 0,44; `batangan` 0,39; `orang` 0,91.

La model card indica ademas que, en la version `v2.0.0-rc3-sr` ajustada a la ubicacion de Malang, el AP50 de la bandera `GAM` baja de 0,78 a 0,67 en la prueba de split, y la alarma falsa en 934 imagenes de lobby sube del 3,10 % (INT8, rc2) al 3,75 % (INT8, rc3-sr).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU mediante OpenVINO (tamano de pesos ~3,2 MB en INT8).
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU Intel con OpenVINO 2026.5.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el modelo se distribuye en formato OpenVINO IR pensado para CPU.
- Opciones de despliegue: runtime OpenVINO 2026.5 con el wrapper `Detector` del repositorio del equipo (`src/aitf_cv/detector.py`) o la API de Ultralytics (`YOLO(..., task="detect")` con `device="intel:cpu"`).
- Latencia y throughput: 54,6 ms por fotograma a 544x960 con 8 hilos y batch 1 en INT8 (aproximadamente 18 FPS teoricos, aunque el diseno apunta a 1 FPS continuo); 41,6 ms por recorte de 640x640 con 8 hilos. La opcion second look puede desactivarse (`second_look=False`) si la CPU esta saturada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos con otros modelos de deteccion. Como referencia estructural, el modelo se basa en YOLO26n de Ultralytics (licencia upstream AGPL-3.0), pero no se proporcionan resultados de benchmarks frente a otras variantes de YOLO, modelos de deteccion de armas especializados ni detectores genericos como Faster R-CNN o DETR.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| UB-SR-04 CCTV Detector (YOLO26n INT8) | 2,38 M | 544x960 (frame), 640x640 (recorte) | other (upstream AGPL-3.0) | Hugging Face, 0 descargas |
| YOLO26n (base Ultralytics) | No disponible en la informacion | No disponible en la informacion | AGPL-3.0 | Upstream Ultralytics |
| Otros detectores especializados | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La version por defecto (`v2.0.0-rc3-sr`) esta ajustada a una unica ubicacion (SR Terpadu Kabupaten Malang) y no cuenta con conjunto de pruebas retenido; las cifras de precision provienen del proceso de split y no esta demostrada la mejora en video no visto.
- El ajuste a la ubicacion de Malang degrada el AP50 de la bandera `GAM` de 0,78 a 0,67 y aumenta la alarma falsa en lobbies del 3,10 % al 3,75 % respecto a rc2.
- La cuantizacion INT8 se calibro con 300 imagenes sinteticas del fold 0 de entrenamiento, sin datos de prueba ni grabaciones reales de CCTV en la calibracion.
- La evaluacion usa una sola semilla (`seed 0`) y etiquetas en borrador no verificadas completamente por humanos.
- Clases con rendimiento debil: `RMS` con AP50 0,30 (solo 3 videos de prueba) y `batangan` con AP50 0,39.
- La bandera Merah Putih solo se uso como ejemplo negativo, y la deteccion de genero no se incluye en la version publicada.
- La licencia es "other" con arquitectura upstream AGPL-3.0; las restricciones exactas para uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de un despliegue productivo.
- El modelo es especifico de vision (deteccion de objetos); no soporta generacion de texto, razonamiento ni otras capacidades de modelos de lenguaje.
- Riesgo de alucinacion no aplica en el sentido habitual de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, con una tasa de alarma falsa medida del 3,1 % en lobbies.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8
- Repositorio de codigo del equipo (referenciado en la model card): `src/aitf_cv/detector.py` y `HANDOFF.md` (seccion 2.1), sin URL directa disponible en la informacion proporcionada
- Manifiesto de integridad: `manifest.json` y `manifest_v2.0.0-rc3-sr.json` dentro del repositorio de Hugging Face
- Upstream de la arquitectura: Ultralytics YOLO26n (licencia AGPL-3.0)
- Runtime: Intel OpenVINO 2026.5 y NNCF 3.5 (sin URL directa en la informacion proporcionada)
