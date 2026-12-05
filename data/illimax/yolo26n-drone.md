# illimax/yolo26n-drone

## Resumen

YOLO26n-drone es un detector de objetos especializado en la identificacion de drones (UAV) en imagenes, desarrollado por el usuario illimax sobre la arquitectura YOLO26n de Ultralytics. El modelo resuelve un problema concreto: la deteccion fiable de drones pequenos en escenarios de vigilancia y defensa anti-UAV, tanto en vistas tierra-aire como aire-aire. Se distribuye en formato PyTorch (`.pt`) y ONNX, con un peso muy reducido de 2,5 millones de parametros y una resolucion de entrada de 1280 pixeles.

La relevancia del modelo radica en su enfoque de entrenamiento: ademas de la clase `drone`, incorpora las clases `bird`, `airplane` y `helicopter` como distractores, lo que reduce drasticamente las falsas alarmas en entornos reales donde aves o aeronaves pueden confundirse con UAV. El modelo se entrena sobre cinco conjuntos de datos publicos (DUT Anti-UAV, Det-Fly, AOT, AOD-4 y seraphim) con un total de mas de 54.000 imagenes de entrenamiento, con particion por secuencia y deduplicacion mediante md5 y pHash.

Se trata de un modelo de vision por computador puro, no un modelo de lenguaje: no procesa texto ni mantiene conversaciones. Su utilidad practica esta en pipelines de deteccion en tiempo real, con un rendimiento medido de aproximadamente 108 ms por fotograma 1080p en una CPU de 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt` y `.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (5,6 MB) y ONNX (10,4 MB, requiere NMS) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26n de Ultralytics, un detector de objetos de una sola etapa con backbone y cabeza de deteccion propios de la familia YOLO. La entrada se fija a 1280 pixeles, lo que favorece la deteccion de objetos pequenos (drones lejanos) frente a resoluciones menores. El modelo se preentrena sobre el conjunto seraphim a 640 pixeles y despues se entrena a 1280 durante 100 epocas, alcanzando su mejor checkpoint en la epoca 97.

El entrenamiento combina cinco datasets: DUT Anti-UAV (5.197 imagenes de entrenamiento, vista tierra-aire), Det-Fly (11.729, aire-aire), AOT (6.641, aire-aire con clases adicionales de ave, avion, helicoptero y cielo vacio), AOD-4 (15.507, mixto) y seraphim (14.996, mixto). La particion se realiza por secuencia, con deduplicacion mediante md5 y pHash y eliminacion de fugas del conjunto de test. Las clases de distractor (ave, avion, helicoptero) se usan durante el entrenamiento para reducir falsos positivos, pero en inferencia se recomienda filtrar solo la clase `drone` (`classes=[0]`). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de drones en imagenes, en vistas tierra-aire y aire-aire, con umbral de confianza recomendado de 0,26.
- Deteccion de clases distractoras (ave, avion, helicoptero) aprendidas durante el entrenamiento, utiles para suprimir falsas alarmas.
- Baja tasa de falsos positivos: 0-0,1 % sobre fotogramas de ave, avion, helicoptero y cielo vacio.
- Inferencia en CPU: aproximadamente 108 ms por fotograma 1080p en una CPU de 4 hilos.
- Exportacion a ONNX para despliegue en entornos sin PyTorch (requiere NMS externo).
- Integracion con la libreria Ultralytics mediante `YOLO(...).predict(...)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision puro.

## Casos de uso

- Vigilancia anti-UAV en infraestructuras criticas: el modelo detecta drones en vistas tierra-aire sobre aeropuertos, plantas energeticas o recintos penitenciarios, con un umbral de confianza de 0,26 y filtrado de la clase `drone` para minimizar falsas alarmas por aves.
- Monitorizacion aerea desde otra aeronave: la variante aire-aire, entrenada con Det-Fly y AOT, permite detectar UAV desde camaras embarcadas en aviones o helicopteros en misiones de patrulla.
- Sistemas de contramedidas y defensa: la deteccion temprana de drones pequenos alimenta pipelines de seguimiento y neutralizacion en entornos de seguridad, con la advertencia de que la licencia AGPL-3.0 condiciona su uso en productos propietarios.
- Procesamiento en dispositivos de borde: con 2,5 M de parametros y formato ONNX, el modelo puede desplegarse en hardware limitado (Raspberry Pi, Jetson) para deteccion en tiempo real sin GPU dedicada.
- Analisis forense de video: el modelo puede procesar fotogramas de grabaciones para localizar drones en material de vigilancia o evidencia, apoyandose en su bajo coste computacional por fotograma.
- Filtrado de falsos positivos en sistemas existentes: las clases ave, avion y helicoptero permiten descartar detecciones espurias en pipelines de vision que ya detectan objetos voladores, reduciendo la carga de revision manual.

## Benchmarks y rendimiento

Resultados publicados por el autor (clase `drone`, conf 0,26):

| Conjunto de evaluacion | Precision | Recall | F1 | AP50 |
|---|---|---|---|---|
| Val (4.595 imagenes) | 0,926 | 0,842 | 0,882 | 0,877 |
| Anti-UAV300 test (tierra-aire) | 0,891 | 0,390 | 0,543 | 0,520 |
| AOT held-out test (aire-aire) | 0,904 | 0,171 | 0,287 | 0,181 |

El autor senala que el punto debil es el recall: fondos con edificios, niebla densa, condiciones nocturnas y drones de menos de 8 pixeles suelen escaparse. La tasa de falsos positivos sobre ave, avion, helicoptero y cielo vacio se situa entre el 0 % y el 0,1 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo `.pt` de 5,6 MB; el ONNX de 10,4 MB requiere aun menos memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo es lo bastante pequeno para no necesitar GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (con NMS externo), TensorRT y otras herramientas compatibles con ONNX.
- Latencia y throughput estimados: aproximadamente 108 ms por fotograma 1080p en una CPU de 4 hilos (unos 9 FPS); en GPU la latencia sera notablemente menor, aunque el autor no publica cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-drone (illimax) | 2,5 M | 1280 px | Deteccion de drones con clases distractoras | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8n (Ultralytics) | ~3,2 M | configurable | Detector generico COCO (incluye clase `bird`, no `drone`) | AGPL-3.0 | Hugging Face, Ultralytics |
| YOLO11n (Ultralytics) | ~2,6 M | configurable | Detector generico COCO | AGPL-3.0 | Hugging Face, Ultralytics |

No se dispone de datos publicados de benchmarks comparativos directos con otros detectores anti-UAV en la informacion proporcionada; la comparativa anterior se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Recall bajo en escenarios dificiles: 0,390 en Anti-UAV300 y 0,171 en AOT held-out, lo que implica que se pierden muchos drones reales en condiciones de fondo complejo, niebla, noche o tamano inferior a 8 pixeles.
- Riesgo de falsos negativos en produccion: el modelo prioriza la precision sobre la exhaustividad; en aplicaciones de seguridad, un recall bajo puede ser critico.
- Sesgos de dominio: entrenado sobre cinco datasets concretos; su rendimiento puede degradarse en camaras, altitudes o condiciones de iluminacion no representadas.
- Licencia AGPL-3.0: el uso comercial en productos propietarios exige cumplir con las obligaciones de la AGPL (publicacion del codigo fuente derivado); revisar antes de integrar en software cerrado.
- Terminos de los datos de entrenamiento: Det-Fly y DUT Anti-UAV no declaran terminos explicitos; el autor recomienda consultar con los autores antes de uso comercial.
- Dependencia de NMS en ONNX: el archivo ONNX requiere supresion no maxima externa, lo que anade complejidad al despliegue.
- Sin capacidades de lenguaje: no es adecuado para tareas de texto, razonamiento o agentes; su uso esta limitado a vision por computador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illimax/yolo26n-drone
- Demo (Hugging Face Space): https://huggingface.co/spaces/illimax/yolo26n-drone
- Codigo en GitHub: https://github.com/lkw-k/yolo26-drone-detection
