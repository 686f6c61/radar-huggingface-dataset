# berkimren/bee-pollen-pellets-40-taxa-yolo26s-640-v1

## Resumen

`bee-pollen-pellets-40-taxa-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario de Hugging Face berkimren, cuyo objetivo es localizar y clasificar pellets de polen de abeja segun el taxon vegetal de origen entre 40 plantas meliferas presentes en Grecia. El modelo se ha entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px, durante un maximo de 100 epocas y en una unica GPU.

El problema que aborda es el analisis palinologico de pellets de polen en apicultura: identificar automaticamente la flora visitada por las abejas a partir de fotografias de smartphone. Es relevante porque demuestra un flujo completo de entrenamiento reproducible sobre un dataset publico abierto (151 imagenes, 4.974 cajas, 40 taxones), pero tambien porque sus metricas son muy bajas, lo que lo convierte en un punto de partida o linea base mas que en un detector utilizable en produccion.

El modelo se distribuye en formato `best.pt` de Ultralytics bajo licencia AGPL-3.0, con un tamano de repositorio practicamente nulo (0.0 GB segun la ficha de Hugging Face), sin descargas ni interacciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch Ultralytics (`best.pt`) |
| Resolucion de inferencia | 640 px (`imgsz=640`) |
| Numero de clases | 40 taxones vegetales |
| Libreria | `ultralytics` |
| Pipeline | `object-detection` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa que predice cajas delimitadoras y clases en un unico paso. Se inicializo desde pesos preentrenados en COCO y se ajusto con resolucion de 640 px durante un maximo de 100 epocas en una sola GPU, sobre la plataforma EVREN (evren.ssyz.org.tr). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modulos hibridos; se trata de un fine-tuning estandar.

El dataset de entrenamiento es `berkimren/bee-pollen-pellets-40-taxa-yolo` (CC BY 4.0, DOI 10.5281/zenodo.10017447), derivado de un conjunto original de Aristoteles University of Thessaloniki (Tananaki, Kanelis, Liolios y Grammalidis, 2023). Contiene 151 fotografias de movil, 4.974 cajas y 40 taxones. Los poligonos originales (algunos rectangulos) se convirtieron a cajas, las imagenes superiores a 2.048 px se reescalaron y se elimino 1 imagen duplicada. Se mantuvo la particion de origen: 139 imagenes de entrenamiento (cada foto muestra un unico taxon) y 12 de validacion (fotos con mezclas de taxones). Esta discrepancia entre el dominio de entrenamiento (un taxon por imagen) y el de validacion (mezclas) es una causa probable del bajo rendimiento.

## Capacidades

- Deteccion de cajas delimitadoras de pellets de polen en imagenes de 640 px.
- Clasificacion en 40 taxones de plantas meliferas griegas (Echium, Cephalaria, Carduus, Sonchus, Papaver, Rubus, Erica, Trifolium, Lavandula, Castanea sativa, Olea europaea, entre otras).
- Inferencia mediante la API de Ultralytics (`YOLO(...).predict("image.jpg", imgsz=640)`).
- Salida con coordenadas de caja, clase y puntuacion de confianza por deteccion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generalista, tool calling, agentes ni multilingues.
- No hay soporte de modo thinking ni de modalidades adicionales como audio.

## Casos de uso

- Analisis palinologico asistido en laboratorio: el modelo puede prelocalizar pellets de polen en fotografias de microscopio o de smartphone para que un especialista revise solo las regiones candidatas, aunque con mAP@50 del 8,1 % el filtrado manual seguira siendo imprescindible.
- Etiquetado previo (pre-anotacion) de nuevos datasets: sirve como generador de propuestas de cajas que un anotador humano corrige, acelerando la construccion de conjuntos de datos mas grandes y mejor balanceados.
- Linea base reproducible para investigacion en vision aplicada a apicultura: permite comparar variantes de YOLO, resoluciones o estrategias de aumento de datos contra un punto de referencia publico y documentado.
- Monitorizacion de flora melifera en estudios de campo: integrado en una aplicacion movil que fotografie pellets de colmenas, podria apoyar inventarios preliminares de plantas visitadas en zonas concretas de Grecia, siempre con validacion experta.
- Docencia y formacion tecnica: ejemplo completo de pipeline Ultralytics con dataset abierto, particion documentada y metricas por clase para ensenar fine-tuning de detectores.
- Prototipado de control de calidad en productos apicolas: deteccion de contaminacion o mezcla de polen en lotes, unicamente como criba inicial y con umbrales de confianza muy conservadores.
- Investigacion sobre desequilibrio de clases: las 40 clases presentan un rendimiento muy desigual (Echium 92,7 % de AP@50 frente a 16 clases con 0 %), lo que lo convierte en un caso de estudio util para tecnicas de reequilibrado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Metrica | Valor (box) |
|---|---|
| mAP@50 | 0,08144 (8,1 %) |
| mAP@50-95 | 0,05444 (5,4 %) |
| Precision | 5,9 % |
| Recall | 16,9 % |

Rendimiento por clase (seleccion de las clases con AP@50 distinto de cero):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Echium | 92,7 % | 8,9 % | 100,0 % |
| Cephalaria | 32,7 % | 28,1 % | 85,7 % |
| Carduus | 29,8 % | 50,0 % | 9,1 % |
| Sonchus | 29,6 % | 14,9 % | 66,7 % |
| Papaver | 22,2 % | 12,3 % | 40,0 % |
| Rubus | 15,1 % | 11,4 % | 13,8 % |
| Erica | 13,0 % | 25,0 % | 3,9 % |
| Trifolium | 10,9 % | 10,0 % | 38,2 % |
| Polygonum aviculare | 10,5 % | 11,8 % | 8,3 % |
| Pyrus | 8,2 % | 6,5 % | 16,7 % |
| Convolvulus | 8,1 % | 11,1 % | 8,3 % |
| Pinus sp | 7,0 % | 6,9 % | 54,8 % |
| Chenopodium | 6,6 % | 7,1 % | 79,0 % |
| Lavandula | 5,7 % | 5,9 % | 81,8 % |
| Sinapis | 5,4 % | 10,0 % | 7,1 % |
| Paliurus | 5,3 % | 6,3 % | 15,4 % |
| Castanea sativa | 4,4 % | 1,5 % | 100,0 % |
| Helianthus | 3,1 % | 4,2 % | 9,1 % |
| Tribulus | 2,9 % | 4,4 % | 29,4 % |
| Olea europaea | 2,2 % | 4,0 % | 3,7 % |
| Verbascum | 1,2 % | 2,0 % | 2,7 % |
| Brassica napus | 1,0 % | 1,7 % | 13,6 % |

Las siguientes 18 clases obtienen AP@50 = 0,0 %: Tilia, Vicia, Cistus, Quercus, Tamarix, Anthemis, Cichorium, Hypericum, Ligustrum, Portulaca, Taraxacum, Asphodelus, Matricaria, Rosmarinus, Hedera helix, Heliotropium, Daucus carota y Cistus salvifolius. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de la variante "s" de YOLO y la resolucion de 640 px, es esperable un consumo inferior a 2 GB en FP16, aunque la ficha no aporta cifras.
- GPU recomendadas: no especificadas. El entrenamiento se realizo en 1 GPU sin detallar el modelo; para inferencia basta cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior), si bien no hay mediciones publicadas.
- Cabe en GPU consumer: si, por la escala de la variante S y el formato `.pt`, aunque no se han publicado requisitos minimos.
- Opciones de despliegue: Ultralytics (`ultralytics` + `huggingface_hub`), y exportacion a formatos alternativos de Ultralytics como ONNX o TensorRT; no se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI, que no estan orientados a detectores YOLO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado datos de benchmarks comparativos en la informacion proporcionada. Los unicos puntos de referencia son la variante base de la que parte (YOLO26S preentrenada en COCO, sin metricas reportadas aqui) y el propio dataset original de polen, sin resultados de modelos publicados en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bee-pollen-pellets-40-taxa-yolo26s-640-v1 | no disponible | no aplica | mAP@50 8,1 % | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLO26S preentrenado en COCO | no disponible | no aplica | no disponible aqui | AGPL-3.0 (Ultralytics) | Ultralytics |
| Alternativas especializadas en polen | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP@50 de 8,1 % y mAP@50-95 de 5,4 %, con precision del 5,9 % y recall del 16,9 %. El propio autor advierte que debe tratarse como linea base y no como detector terminado.
- 18 de las 40 clases no obtienen ninguna deteccion correcta (AP@50 = 0 %), entre ellas generos frecuentes como Rosmarinus, Taraxacum o Quercus. El modelo es inutilizable para esas categorias.
- Sesgo de dominio: entrenamiento con imagenes de un solo taxon por foto y validacion con mezclas (139 / 12 imagenes), lo que agrava el problema de generalizacion y de desequilibrio por clase.
- Tamano muestral reducido (151 imagenes), muy por debajo de lo habitual para detectores de 40 clases; alta probabilidad de sobreajuste a condiciones de iluminacion, fondo y dispositivo concretos.
- Riesgo alto de falsos negativos y falsos positivos en imagenes reales; cualquier uso en produccion exige umbrales estrictos y revision humana.
- Licencia AGPL-3.0 en los pesos por haberse generado con Ultralytics YOLO: el uso comercial requiere una licencia Enterprise de Ultralytics, condicion importante para integraciones en producto.
- Los datos de entrenamiento son CC BY 4.0: es obligatorio atribuir a los autores del dataset (Aristotle University of Thessaloniki et al., 2023) en cualquier uso derivado.
- Modelo de vision sin capacidades linguisticas ni multilingues; no procesa texto ni imagenes con requisitos generalistas.
- No se documentan parametros, requisitos de hardware, latencias ni cuantizaciones, lo que dificulta la planificacion de despliegues.
- Cero descargas y cero interacciones registradas: ausencia de validacion externa o evidencia de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bee-pollen-pellets-40-taxa-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bee-pollen-pellets-40-taxa-yolo
- Dataset original (DOI Zenodo): https://doi.org/10.5281/zenodo.10017447
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/ari-poleni-peletinde-bitki-turu-tespiti-40-ar-yolo26s
- Referencia del dataset: Aristotle University of Thessaloniki, Tananaki, C., Kanelis, D., Liolios, V., & Grammalidis, N. (2023). Annotated dataset of pollen pellet images from 40 major beekeeping plants. Zenodo. https://doi.org/10.5281/zenodo.10017447 (CC BY 4.0)
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
