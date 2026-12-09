# aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8

## Resumen

UB-SR-04 CCTV Detector es un modelo de deteccion de objetos basado en la arquitectura YOLO26n de Ultralytics, exportado a formato OpenVINO IR en cuantizacion INT8. Lo desarrolla el equipo `ub-sr-04` (Tim 4) en el marco del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026), y esta disenado especificamente para el sistema de analitica de CCTV del programa Sekolah Rakyat en Indonesia. El modelo resuelve una tarea de deteccion unificada de 9 clases: cinco tipos de banderas prohibidas, tres categorias de armas y la clase persona.

La relevancia tecnica del modelo reside en su orientacion a inferencia continua en CPU a 1 FPS, con un presupuesto de latencia de 54,6 ms por frame a 544×960 en INT8 con 8 hilos, y en una innovacion de pipeline denominada second look: para cada persona detectada se recorta una region cuadrada de la resolucion original y se reejecuta el detector restringido a clases de arma, lo que permite recuperar armas de pequeno tamano que el detector principal pierde en la escala global del frame. El modelo tiene 2,38 millones de parametros, un coste de 6,8 GFLOPs a 544×960 y un peso de aproximadamente 3,2 MB en el repositorio.

El modelo es de nicho: no es un detector de proposito general, sino un componente de un sistema de seguridad con clases definidas por el contexto regulatorio indonesio. Su licencia es "other" y la arquitectura base YOLO26n de Ultralytics esta bajo AGPL-3.0, lo que condiciona fuertemente su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de una etapa, exportado a OpenVINO IR |
| Parametros totales | 2,38 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | INT8 post-training (NNCF 3.5, preset mixed); FP32 disponible en PyTorch y OpenVINO |
| Idiomas soportados | id (indonesio, etiquetas de clase); el modelo no procesa lenguaje |
| Licencia | other (arquitectura base YOLO26n bajo AGPL-3.0) |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) + `metadata.yaml`; checkpoint PyTorch subyacente |

Especificaciones adicionales: entrada a 544×960 (frame CCTV) y 640×640 (recorte second look); 6,8 GFLOPs a 544×960; 9 clases de salida; umbrales recomendados de 0,45 para banderas y armas, 0,25 para persona; NMS por clase con IoU >= 0,50.

## Arquitectura y entrenamiento

El modelo es un detector YOLO26n, variante nano de la familia YOLO26 de Ultralytics, es decir, una red de deteccion de una etapa con cabeza de prediccion densa y asignacion de etiquetas tipo anchor-free. La innovacion de ingenieria no esta en la arquitectura sino en el pipeline de despliegue: exportacion a OpenVINO IR y cuantizacion INT8 mediante NNCF 3.5 en modo post-training con preset mixed, calibrada con 300 imagenes sinteticas de la localizacion del fold 0 de entrenamiento. La calibracion excluye explicitamente datos de test y grabaciones de CCTV restringidas.

El pipeline de inferencia incorpora el mecanismo second look: para cada deteccion de persona con confianza >= 0,25 se extrae un recorte cuadrado de la resolucion original con lado 1,3 veces la dimension mayor del bounding box, limitado al rango 320-640 px, con un maximo de 6 recortes por frame; cada recorte se redimensiona con interpolacion bicubica a 640×640, se ejecuta el detector restringido a las tres clases de arma y los resultados se fusionan con NMS. El mecanismo es configurable (`second_look=False`) para reducir carga de CPU. No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset de entrenamiento mas alla de las imagenes de validacion descritas.

## Capacidades

- Deteccion de objetos en imagenes y frames de video CCTV con 9 clases: `GAM`, `LGBT`, `OPM`, `Palu_Arit`, `RMS` (banderas), `berbilada`, `batangan`, `batu` (armas) y `orang` (persona).
- Deteccion de armas de pequeno tamano mediante el pipeline second look sobre recortes de alta resolucion alrededor de cada persona.
- Inferencia en CPU optimizada para ejecucion continua a 1 FPS con OpenVINO.
- Salida con bounding boxes, clase y confianza, compatible con la API de Ultralytics (`model.predict`).
- NMS por clase configurable y umbrales independientes por categoria.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision-lenguaje ni descripcion de escenas: es exclusivamente un detector.
- Capacidad multilingue no aplica; las etiquetas de clase estan en indonesio.

## Casos de uso

- Monitorizacion continua de CCTV escolar: el modelo esta disenado para ejecutarse a 1 FPS sobre streams de camaras del programa Sekolah Rakyat, con un coste de 54,6 ms por frame en CPU de 8 hilos, lo que permite procesar varios canales por servidor sin GPU.
- Alertas de presencia de armas en recintos: la combinacion de deteccion global y second look permite elevar la sensibilidad a armas pequenas (`berbilada` AP50 0,70) que de otro modo se perderian a la escala del frame completo.
- Deteccion de banderas y simbolos prohibidos por normativa local: las cinco clases de bandera permiten generar alarmas automaticas con umbral de 0,45, con rendimiento especialmente alto en `OPM` (AP50 0,94) y `Palu_Arit` (0,90).
- Filtrado de falsos positivos en espacios de baja actividad: con un 3,1% de alarmas falsas en el conjunto de validacion de lobby, el modelo es viable para prefiltrar eventos antes de la revision humana.
- Despliegue en hardware sin GPU: al ser OpenVINO INT8 con 3,2 MB de pesos, puede ejecutarse en mini-PC o servidores de borde con CPU Intel, reduciendo el coste de infraestructura frente a alternativas que requieren acelerador.
- Integracion en pipelines de videovigilancia existentes: la salida compatible con Ultralytics y el manifiesto de integridad con checksums SHA-256 facilitan la verificacion de artefactos en despliegues automatizados.
- Analisis forense posterior a incidentes: el modelo puede reprocesar grabaciones almacenadas con `second_look` activado para maximizar la recuperacion de armas, a costa de mayor latencia.

## Benchmarks y rendimiento

Evaluacion sobre 1 fold de localizacion de camara no vista (1.038 imagenes, 1 semilla, etiquetas en borrador) mas 934 imagenes de lobby CCTV reales nunca vistas en entrenamiento:

| Metrica | PyTorch FP32 | OpenVINO FP32 | OpenVINO INT8 |
|---|---:|---:|---:|
| mAP50 banderas (5 clases) | 0,75 | 0,75 | 0,75 |
| mAP50 armas (3 clases, con second look) | 0,52 | 0,52 | 0,51 |
| AP50 persona | 0,92 | 0,92 | 0,91 |
| Alarmas falsas en lobby (conf 0,45 + second look) | 3,1% | 3,1% | 3,1% |
| Latencia CPU 544×960, 8 hilos, batch 1 | 100,6 ms (1,0×) | 78,9 ms (1,27×) | 54,6 ms (1,84×) |
| Latencia CPU 640×640 recorte, 8 hilos | 79,4 ms (1,0×) | 64,9 ms (1,22×) | 41,6 ms (1,91×) |

AP50 por clase en INT8: `OPM` 0,94; `Palu_Arit` 0,90; `LGBT` 0,82; `GAM` 0,77; `RMS` 0,30 (solo 3 videos de test); `berbilada` 0,70; `batu` 0,44; `batangan` 0,39; `orang` 0,91.

## Requisitos de hardware

- VRAM: no aplica en el modo de despliegue previsto; el modelo corre en CPU. En GPU, el footprint es minimo (2,38 M de parametros, ~3,2 MB en INT8).
- CPU: cualquier CPU Intel con soporte OpenVINO; la latencia de 54,6 ms a 544×960 se midio con 8 hilos.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta optimizado para CPU y no requiere acelerador.
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna, aunque el diseno no la aprovecha.
- Opciones de despliegue: OpenVINO Runtime 2026.5, Ultralytics (`YOLO(..., task="detect")`), y el wrapper `Detector` del repositorio del equipo para el flujo second look completo.
- Throughput estimado: ~18 FPS en CPU a 544×960 en INT8 con 8 hilos (1/0,0546 s); el diseno apunta a 1 FPS por camara para dejar margen a multiples streams.
- Latencia: 54,6 ms por frame completo y 41,6 ms por recorte second look en INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50 persona | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UB-SR-04 (YOLO26n INT8) | 2,38 M | 544×960 / 640×640 | 0,91 | other (base AGPL-3.0) | Hugging Face |
| YOLO26n original (Ultralytics) | ~2,4 M | configurable | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| YOLOv8n (Ultralytics) | ~3,2 M | configurable | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| YOLO11n (Ultralytics) | ~2,6 M | configurable | no disponible en la informacion | AGPL-3.0 | Ultralytics |

La comparacion con alternativas genericas no es directa: UB-SR-04 incorpora un conjunto de clases especifico (banderas y armas definidas por el contexto regulatorio indonesio) que los modelos COCO genericos no cubren. No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos alternativos sobre este mismo conjunto de clases.

## Limitaciones y advertencias

- Evaluacion limitada: una sola semilla (`seed 0`) y etiquetas en borrador no verificadas completamente por humanos, lo que introduce incertidumbre en las metricas reportadas.
- Clase `RMS` muy debil: AP50 de 0,30 con solo 3 videos de test, insuficiente para uso en produccion sin ampliacion del conjunto de evaluacion.
- Clase `batangan` es la mas debil de las armas (AP50 0,39), seguida de `batu` (0,44); la deteccion de armas en general (mAP50 0,51) esta muy por debajo de la de personas y banderas.
- Sesgo de dominio: entrenado y calibrado con imagenes de localizaciones concretas; el rendimiento puede degradarse en camaras con angulos, iluminacion o resoluciones distintas a las del fold de entrenamiento.
- Riesgo de falsos positivos y negativos en un dominio sensible: las decisiones automatizadas sobre presencia de armas o simbolos prohibidos deben pasar por revision humana; el 3,1% de alarmas falsas en lobby es una tasa medida en un conjunto acotado, no una garantia general.
- Restricciones de licencia: licencia "other" sin terminos explicitos en la model card, con arquitectura base YOLO26n bajo AGPL-3.0. El uso comercial requiere aclarar la compatibilidad con AGPL-3.0 o adquirir licencia de Ultralytics.
- Clases retiradas de la release: la deteccion de genero se excluyo y la clase Merah Putih solo se uso como ejemplo negativo; la model card no documenta el criterio completo de seleccion de clases.
- Calibracion INT8 con imagenes sinteticas: puede no representar la distribucion real de camaras en produccion, con riesgo de degradacion adicional en dominios no vistos.
- Ambito linguistico y funcional restringido: no procesa texto ni lenguaje; las etiquetas estan en indonesio y el modelo no es reutilizable fuera de tareas de deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-detector-yolo26n-int8
- Ultralytics YOLO26 (arquitectura base): https://github.com/ultralytics/ultralytics
- Intel OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- Programa AITF Komdigi: no disponible
- Universidad Brawijaya: https://www.ub.ac.id
- Repositorio de codigo del equipo (`src/aitf_cv/detector.py`): no disponible como enlace publico en la informacion proporcionada
