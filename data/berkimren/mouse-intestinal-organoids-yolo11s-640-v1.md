# berkimren/mouse-intestinal-organoids-yolo11s-640-v1

## Resumen

`mouse-intestinal-organoids-yolo11s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO11S, un detector de una sola etapa de la familia YOLO con backbone y cuello convolucionales, entrenado para localizar y clasificar organoides intestinales de raton en imagenes de microscopia de campo claro. Lo publica el usuario `berkimren` en Hugging Face como baseline de referencia sobre su propio conjunto de datos, `berkimren/mouse-intestinal-organoids-yolo`, derivado a su vez del dataset anotado de Domenech-Moreno y Makela (Zenodo, DOI 10.5281/zenodo.6768583).

El modelo resuelve un problema concreto de analisis de imagen biomedica: la deteccion y el conteo automatico de organoides y esferoides en imagenes de microscopia a 4X, una tarea que en laboratorio se hace manualmente y que es propensa a variabilidad entre observadores. Trabaja con cuatro clases (`organoid0`, `organoid1`, `organoid3` y `spheroid`) sobre imagenes redimensionadas a 640 px, con 828 imagenes y 22.936 cajas de anotacion en el conjunto de entrenamiento y validacion.

Su relevancia es limitada pero clara: se trata de un modelo de investigacion pequeno (entorno a 9,4 millones de parametros, no confirmado en la informacion disponible), con licencia AGPL-3.0 heredada de Ultralytics y sin resultados verificados de forma independiente. Es util como punto de partida y como referencia reproducible para quien quiera entrenar un detector propio de organoides con YOLO11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics), detector de objetos de una etapa basado en CNN |
| Parametros totales | No disponible (variante S de YOLO11; el dato no se declara en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen de 640 px) |
| Tipos de cuantizacion | No disponible (se distribuye `best.pt` en PyTorch; no se declaran exportaciones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el pipeline es object-detection) |
| Licencia | AGPL-3.0 (pesos); dataset de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO11 en su variante S, un detector de una etapa con backbone convolucional, cuello de fusion de caracteristicas multiescala y cabeza de deteccion densa que predice cajas delimitadoras y clases en una sola pasada. El modelo parte de pesos preentrenados en COCO y se ajusta fino con imagenes a 640 px durante un maximo de 100 epocas, en una sola GPU, sobre la plataforma EVREN (`evren.ssyz.org.tr`).

El conjunto de entrenamiento lo forman 828 imagenes de microscopia a 4X con 22.936 cajas: `organoid0` (11.873), `organoid1` (5.454), `organoid3` (3.348) y `spheroid` (2.261). Los nombres de clase son codigos de estadio del origen. Se eliminaron 12 imagenes identicas byte a byte y se mantuvo la particion aleatoria original (744 de entrenamiento / 84 de validacion), con la advertencia de que imagenes de un mismo pocillo pueden aparecer en ambos conjuntos. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector.

## Capacidades

- Deteccion de objetos en imagenes de microscopia de campo claro a 4X, con cajas delimitadoras y etiqueta de clase.
- Clasificacion en cuatro clases: `organoid0`, `organoid1`, `organoid3` y `spheroid`.
- Conteo derivado de las detecciones, orientado a tareas de cuantificacion de organoides por imagen o por pocillo.
- Inferencia a traves de la libreria `ultralytics` con `YOLO(...).predict(..., imgsz=640)` y descarga de pesos via `huggingface_hub`.
- Entrada de imagen de 640 px; no se declaran capacidades de texto, audio, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni de etiquetas think: no es un modelo generativo de lenguaje.

## Casos de uso

- **Conteo automatizado de organoides en ensayos de laboratorio**: el modelo localiza cada organoide y esferoide en imagenes de campo claro a 4X, lo que permite sustituir el recuento manual y obtener conteos por pocillo reproducibles en experimentos de organoides intestinales de raton.
- **Analisis de morfologia por estadio**: al separar las clases `organoid0`, `organoid1` y `organoid3`, el detector permite estimar la distribucion de estadios de crecimiento en un cultivo a partir de imagenes de rutina, sin anotacion manual previa.
- **Seguimiento longitudinal de cultivos**: aplicado a imagenes tomadas en distintos dias del mismo pocillo, permite cuantificar cambios en numero y proporcion de esferoides frente a organoides maduros; conviene entrenar o validar con imagenes de los mismos pocillos para evitar fugas entre particiones.
- **Cribado de alto contenido en placas multipocillo**: el modelo puede procesarse por lotes sobre cientos de imagenes de microscopio en una GPU de consumo, lo que lo hace apto para prefiltrar pocillos con crecimiento anomalo antes de una inspeccion manual.
- **Linea base reproducible para desarrollo de modelos propios**: al estar publicado con pesos, dataset y metricas de validacion, sirve como referencia contra la que comparar versiones mejoradas (mayor resolucion, augmentacion, particiones agrupadas por pocillo) en proyectos de vision biomedical.
- **Etiquetado asistido (active learning)**: las detecciones del modelo pueden usarse como propuestas iniciales para anotadores humanos en imagenes nuevas no etiquetadas, reduciendo el tiempo de anotacion en la generacion de nuevos datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Valor | Ambito |
|---|---|---|
| mAP@50 (box) | 0,81666 | Conjunto de validacion, 4 clases |
| mAP@50-95 (box) | 0,57005 | Conjunto de validacion, 4 clases |
| Precision (box) | 77,3 % | Conjunto de validacion |
| Recall (box) | 75,2 % | Conjunto de validacion |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| organoid3 | 87,5 % | 74,9 % | 85,5 % |
| organoid0 | 85,3 % | 79,1 % | 83,4 % |
| spheroid | 79,2 % | 82,1 % | 69,4 % |
| organoid1 | 73,3 % | 70,0 % | 63,7 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma declarada. Para un detector YOLO11S a 640 px en FP16, las necesidades son bajas (del orden de 1-2 GB de VRAM en la practica habitual para esta familia), pero esta cifra no procede de la documentacion del modelo.
- **GPU recomendadas**: no se listan GPU de produccion. El entrenamiento se realizo en una sola GPU, sin especificar el modelo; la inferencia es viable en practicamente cualquier GPU comercial de los ultimos anos.
- **GPU de consumo**: por el tamano de la variante S y la resolucion de entrada, cabe con holgura en GPU de consumo como las series RTX 3060/4060/4090 en FP16, aunque no hay mediciones publicadas especificas para este modelo.
- **Opciones de despliegue**: la via documentada es la libreria `ultralytics` con pesos PyTorch (`best.pt`). No se publican artefactos exportados a ONNX, TensorRT, OpenVINO, TFLite ni GGUF; tampoco hay instrucciones para vLLM, TGI, llama.cpp u Ollama, que no son aplicables a un detector de imagenes.
- **Latencia y throughput estimados**: no disponible. La model card no publica tiempos de inferencia ni FPS.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible frente a otros detectores de organoides (por ejemplo, variantes mayores de YOLO11, otros YOLO o alternativas como Faster R-CNN o DETR). Como referencia de categoria, la comparativa siguiente se limita a lo documentado y marca como no disponibles los datos que no constan.

| Modelo | Parametros | Entrada | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouse-intestinal-organoids-yolo11s-640-v1 | No disponible (variante YOLO11S) | 640 px | 0,570 (declarado, no verificado) | AGPL-3.0 | Hugging Face |
| Alternativas de deteccion de organoides | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia AGPL-3.0 en los pesos**: al derivar de Ultralytics YOLO, cualquier uso comercial requiere una licencia Enterprise de Ultralytics. La AGPL-3.0 impone obligaciones de liberacion de codigo fuente en contextos de servicio en red.
- **Datos con licencia CC BY 4.0**: el uso del modelo obliga a citar a los autores del dataset original, Domenech-Moreno y Makela (Zenodo, DOI 10.5281/zenodo.6768583).
- **Uso solo para investigacion**: la model card lo declara explicitamente como destinado a investigacion; no es un dispositivo medico y no debe usarse como unico criterio en decisiones clinicas o experimentales criticas.
- **Fuga potencial entre particiones**: la particion aleatoria original mantiene imagenes de un mismo pocillo en entrenamiento y validacion, lo que puede sobreestimar el rendimiento respecto a un despliegue sobre pocillos o condiciones nuevas.
- **Rendimiento desequilibrado por clase**: la clase `organoid1` es la debil (AP@50 del 73,3 % y recall del 63,7 %) y `spheroid` tiene un recall bajo (69,4 %) pese a su buena precision, lo que sugiere falsos negativos frecuentes en esas categorias.
- **Riesgo de detecciones espurias y falsos negativos**: con precision y recall en torno al 75-77 % en agregado, no se recomienda usar los conteos sin revision humana ni control de calidad, especialmente en imagenes con densidad alta, solapamientos o iluminacion atipica.
- **Dominio estrecho**: el modelo se entrena en imagenes de campo claro a 4X de organoides intestinales de raton; su rendimiento fuera de esa modalidad, magnificacion u organismos no esta documentado.
- **Metadatos incompletos**: no se declaran parametros totales, requisitos de hardware, benchmarks comparativos ni verificacion independiente de las metricas; los valores proceden unicamente del autor.
- **Sin cuantizacion ni exportaciones**: solo se distribuye `best.pt`; la integracion en servidores de inferencia requerira exportar y validar el modelo por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/mouse-intestinal-organoids-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/mouse-intestinal-organoids-yolo
- Dataset original (Zenodo, DOI): https://doi.org/10.5281/zenodo.6768583
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/fare-bagirsak-organoidi-tespiti-isik-mikrosko-yolo11s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
