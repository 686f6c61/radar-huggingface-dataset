# dronefreak/hrp4k-yolo26s

## Resumen

hrp4k-yolo26s es un modelo de deteccion de objetos de una sola clase (pothole, es decir, baches en la calzada) obtenido mediante fine-tuning de Ultralytics YOLO26s sobre el conjunto de datos HRP4K, un dataset de imagenes de carretera en perspectiva de muy alta resolucion (3840x2160) publicado por Chen et al. en Scientific Data. Lo publica el usuario dronefreak en Hugging Face como parte de un zoo de modelos entrenados con una receta comun (DetectionBench) y evaluados sobre el mismo split de test.

El modelo tiene 9.986.622 parametros (aproximadamente 10,0 M) y consume 131,3 GFLOPs a 1536 px, lo que lo situa en la gama pequena de la familia YOLO26, pensada para inferencia en tiempo real en entornos con recursos limitados. Su interes radica en abordar un caso practico de infraestructura: detectar baches pequenos dentro de fotogramas 4K, donde el objeto mediano mide unos 61 px de ancho (el 0,05% del area de la imagen) y el 5% mas pequeno queda por debajo de 16 px.

En el split de test alcanza 48,65% de mAP@50 y 27,16% de mAP@50-95, con 60,04% de precision y 46,91% de recall. Es un resultado discreto frente a RF-DETR Small (56,04% mAP@50) y YOLO26m (51,62%), pero competitivo con la familia YOLOv8 en el mismo banco de pruebas, y con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9.986.622 (aproximadamente 10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |
| Coste computacional | 131,3 GFLOPs a 1536 px |
| Tarea | object-detection (una clase: pothole) |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 (fine-tune) |
| Dataset de entrenamiento | dronefreak/HRP4K |

## Arquitectura y entrenamiento

El modelo parte de YOLO26s, la variante pequena de la familia YOLO26 de Ultralytics (Jocher et al., arXiv:2606.03748), un detector de objetos de una etapa disenado para inferencia en tiempo real y extremo a extremo. No se dispone de detalles adicionales sobre la arquitectura interna (bloques, mecanismos de atencion o cabezas de deteccion) en la informacion proporcionada.

El fine-tuning se realizo con la receta de DetectionBench: 150 epocas con parada temprana en la epoca 86, paciencia de 30, batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0. El entrenamiento uso 2.286 imagenes con 2.790 cajas, porque el archivo oficial de train de HRP4K referencia 4.203 imagenes pero solo distribuye 2.286; los splits de validacion y test estan completos con 900 imagenes cada uno. Cada imagen es de 3840x2160 y contiene de media unas 1,2 cajas, con aproximadamente un tercio de imagenes sin ningun bache (789 de 2.286 en train, 300 de 900 en validacion y 300 de 900 en test).

## Capacidades

- Deteccion de objetos de una sola clase: baches (pothole) en imagenes de carretera en perspectiva, con cajas delimitadoras.
- Deteccion de objetos pequenos en imagenes de muy alta resolucion (4K), siempre que se mantenga una resolucion de entrada alta (el modelo se entreno y evaluo a 1536 px).
- Inferencia en tiempo real gracias a su tamano reducido (aproximadamente 10 M de parametros y 131,3 GFLOPs a 1536 px).
- Integracion directa con la libreria Ultralytics (API `YOLO`), incluyendo `predict` y `val`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Inspeccion de carreteras con camara en vehiculo: el modelo se usa para detectar baches en fotogramas capturados por una camara montada en un coche de mantenimiento, aprovechando su entrenamiento sobre imagenes en perspectiva de calzada y su bajo coste computacional para procesar video en tiempo real.
- Procesamiento por lotes de inventarios fotograficos: se aplica sobre archivos de imagenes 4K ya recogidos por campanas de inspeccion para generar un listado georreferenciado de baches, con la precaucion de mantener la resolucion de entrada en torno a 1536 px.
- Priorizacion de reparaciones municipales: las detecciones se agregan por zona para estimar la densidad de baches y ordenar actuaciones de asfaltado, usando el modelo como primer filtro automatico sobre imagenes de campo.
- Integracion en pipelines de mantenimiento predictivo: el modelo actua como componente de vision dentro de un sistema mayor que combine las detecciones con datos de sensores del vehiculo para programar reparaciones.
- Prototipado de sistemas de alerta para conductores: por su tamano (10 M de parametros) puede desplegarse en dispositivos embebidos o en el borde para marcar baches en tiempo real en pantallas de asistencia.
- Investigacion y benchmarking de deteccion de objetos pequenos: sirve como referencia reproducible en el zoo de HRP4K para comparar familias de detectores (YOLO26, YOLOv8, RF-DETR) bajo la misma receta y el mismo split de test.
- Control de calidad de datasets: se puede usar para revisar anotaciones de baches en imagenes 4K y detectar cajas faltantes o mal etiquetadas en conjuntos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de HRP4K, a 1536 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se calculan en la confianza de mejor F1. Los valores no estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 48,65% |
| mAP@50-95 | 27,16% |
| Precision | 60,04% |
| Recall | 46,91% |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pothole | 48,65% | 27,16% |

Comparativa dentro del zoo de HRP4K (misma receta y mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 |
| **YOLO26s (este modelo)** | **48,65** | **27,16** | **60,04** | **46,91** |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con aproximadamente 10 M de parametros, los pesos en precision completa ocupan del orden de 40 MB, por lo que el modelo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano y coste computacional (131,3 GFLOPs a 1536 px) es adecuado para GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien para GPUs de datacenter (A100, H100) si se procesa en lote.
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella es la resolucion de entrada (1536 px) mas que el numero de parametros.
- Opciones de despliegue: Ultralytics (API `YOLO`), exportacion a formatos soportados por Ultralytics (no se detallan en la informacion disponible), y despliegue en dispositivos embebidos por el reducido tamano del modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 en HRP4K | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| hrp4k-yolo26s (este modelo) | 9,99 M | 1536 px (entrenamiento y evaluacion) | 48,65 | AGPL-3.0 | Hugging Face (dronefreak/hrp4k-yolo26s) |
| YOLO26m | no disponible | 1536 px | 51,62 | AGPL-3.0 (familia Ultralytics) | Hugging Face (zoo HRP4K) |
| RF-DETR Small | no disponible | 1536 px | 56,04 | no disponible | Hugging Face (zoo HRP4K) |
| RF-DETR Nano | no disponible | 1536 px | 52,06 | no disponible | Hugging Face (zoo HRP4K) |
| YOLOv8n | no disponible | 1536 px | 48,58 | AGPL-3.0 (familia Ultralytics) | Hugging Face (zoo HRP4K) |
| YOLOv8s | no disponible | 1536 px | 47,59 | AGPL-3.0 (familia Ultralytics) | Hugging Face (zoo HRP4K) |

## Limitaciones y advertencias

- Conjunto de entrenamiento incompleto: el `train.json` oficial de HRP4K referencia 4.203 imagenes, pero el archivo distribuido solo contiene 2.286, por lo que el modelo se entreno con aproximadamente la mitad de los datos previstos.
- Clase unica y objetivos dispersos: todas las cajas son `pothole`, con unas 1,2 cajas por imagen; un tercio de las imagenes de cada split no contiene ningun bache, lo que penaliza la precision cuando el modelo genera falsos positivos sobre calzada limpia.
- Objetos muy pequenos: el bache mediano mide unos 61 px de ancho en el fotograma nativo de 3840x2160 (0,05% del area) y el 5% mas pequeno queda por debajo de 16 px. A 640 px de entrada la mayoria de baches se reducen a unos pocos pixeles y el rendimiento cae.
- Cajas muy anchas por la perspectiva: la caja mediana es unas 2,9 veces mas ancha que alta, reflejando la vista en perspectiva de la carretera; la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no esta probada.
- Split de test pequeno: 900 imagenes con 921 cajas, de modo que diferencias de aproximadamente un punto de mAP entre modelos estan dentro del ruido y deben interpretarse con cautela.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de distribucion del codigo fuente modificado; para uso comercial en productos propietarios conviene revisar las implicaciones con asesoramiento legal o contactar con el titular de los derechos.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos en superficies oscuras o texturas que se parezcan a un bache, especialmente con confianza baja; se recomienda ajustar el umbral de confianza segun el caso de uso.
- Sin datos de cuantizacion oficiales ni de latencia: no se documentan pesos cuantizados ni mediciones de rendimiento en hardware concreto.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolo26s
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper del dataset HRP4K (Chen et al., Scientific Data, 2026): https://doi.org/10.1038/s41597-026-07317-w
- Paper de YOLO26 (Jocher et al., arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
