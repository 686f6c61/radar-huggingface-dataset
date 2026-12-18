# berkimren/rice21-yolo26s-1280-v1

## Resumen

`rice21-yolo26s-1280-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para identificar 21 especies de insectos y aranas (plagas y fauna beneficiosa) en arrozales. Parte de pesos preentrenados en COCO y se ha afinado durante 200 epocas a una resolucion de entrada de 1280 px sobre el Rice Field Insect Detection Dataset (21 categorias), con un total de 580 imagenes de entrenamiento y 172 de validacion.

El modelo resuelve una tarea de vision por computador muy especifica del sector agricola: la monitorizacion automatica de plagas en cultivos de arroz, donde la identificacion temprana de insectos determina las decisiones de tratamiento fitosanitario. Su interes practico reside en que ofrece un punto de partida ya entrenado para un nicho concreto, con metricas por clase publicadas que permiten evaluar de antemano que especies detecta con fiabilidad y cuales requieren mas datos o ajuste.

Al tratarse de un detector YOLO de la familia "s" (small), el modelo esta disenado para inferencia en tiempo casi real en hardware modesto, lo que lo hace candidato a despliegues en campo con GPUs de consumo o incluso dispositivos embebidos. La licencia AGPL-3.0 de los pesos, heredada de Ultralytics, condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, familia small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 1280 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; cuantizacion a INT8/FP16 no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos, sin componente textual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, una red de deteccion de objetos de una sola etapa (single-stage) con backbone convolucional y cabezas de prediccion de cajas y clases. Se inicializa desde pesos preentrenados en COCO y se afina durante 200 epocas a 1280 px de resolucion de entrada, un valor alto en comparacion con los 640 px habituales en YOLO, lo que resulta coherente con la necesidad de detectar insectos pequenos en escenas de campo.

El entrenamiento se realizo en una sola GPU sobre el Rice Field Insect Detection Dataset (21 categorias), con particion original de 580 imagenes de entrenamiento y 172 de validacion. El autor indica que el dataset esta disponible bajo CC BY 4.0 con DOI 10.5281/zenodo.24153524 y que el modelo se preparo y entreno en la plataforma EVREN. No se documentan tecnicas de aumento de datos, funcion de perdida modificada, destilacion ni estrategias de decodificacion especulativa; tampoco se indica el numero de parametros del modelo ni el coste computacional del entrenamiento.

## Capacidades

- Deteccion de objetos con cajas delimitadoras para 21 clases de insectos y aranas de arrozal: Lady Beetle, Green Leafhopper, Zigzag Leafhopper, Trichomma, White Stem Borer, Long-horned Grasshopper, Fruit Fly, Long-jawed Spider, Sepedon, Short-horned Grasshopper, Small Wasp, Ground Beetle, Wolf Spider, Rice Bug, Dwarf Spider, Field Roach, Tachinid Fly, House Fly, Lynx Spider, Cricket y Whorl Maggot.
- Inferencia sobre imagenes individuales a 1280 px mediante la API de Ultralytics (`model.predict`).
- Salida con cajas, etiquetas de clase y puntuaciones de confianza por deteccion.
- Soporte de procesamiento por lotes y de video a traves de las utilidades de Ultralytics (no documentado explicitamente por el autor, pero inherente a la libreria).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue ni multimodalidad textual: es exclusivamente un detector visual.

## Casos de uso

- Monitorizacion de plagas en arrozales: el modelo puede procesar fotografias capturadas por trampas o drones y contar automaticamente individuos de cada especie, permitiendo estimar la presion de plagas por parcela sin inspeccion manual.
- Agricultura de precision y alerta temprana: integrado en un pipeline que recibe imagenes periodicas de campo, el detector puede disparar avisos cuando la densidad de especies daninas (por ejemplo, White Stem Borer o Rice Bug) supera un umbral configurable.
- Seguimiento de fauna beneficiosa: al detectar depredadores y parasitoides como Lady Beetle, Trichomma, Small Wasp o Ground Beetle, el modelo permite evaluar la presencia de enemigos naturales y ajustar estrategias de control biologico.
- Sistemas de trampas inteligentes: desplegado en dispositivos con camara en campo, el modelo clasifica y cuenta insectos capturados en trampas cromaticas o de feromonas, reduciendo la necesidad de revision presencial.
- Investigacion agronomica y censos: sirve como herramienta de anotacion asistida o de conteo automatizado en estudios de biodiversidad y dinamica poblacional de artropodos en arrozales.
- Filtrado previo en pipelines de vision: al ser un detector ligero, puede actuar como primera etapa que localiza regiones de interes con insectos, que luego se envian a un clasificador mas fino o a un modelo mayor para verificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre el split de validacion del Rice Field Insect Detection Dataset (172 imagenes):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,75527 (75,5 %) |
| box mAP@50-95 | 0,47153 (47,2 %) |
| Precision | 72,7 % |
| Recall | 72,4 % |

Rendimiento por clase (AP@50, precision, recall) segun el autor:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Lady Beetle | 97,0 % | 94,3 % | 94,4 % |
| Green Leafhopper | 94,9 % | 90,7 % | 88,2 % |
| Zigzag Leafhopper | 89,8 % | 80,2 % | 88,4 % |
| Trichomma | 88,4 % | 78,7 % | 83,9 % |
| White Stem Borer | 86,8 % | 88,5 % | 77,5 % |
| Long-horned Grasshopper | 86,3 % | 80,2 % | 85,7 % |
| Fruit Fly | 84,5 % | 73,6 % | 78,3 % |
| Long-jawed Spider | 84,0 % | 73,1 % | 74,6 % |
| Sepedon | 81,4 % | 69,7 % | 85,3 % |
| Short-horned Grasshopper | 79,0 % | 76,0 % | 79,2 % |
| Small Wasp | 76,3 % | 68,8 % | 74,5 % |
| Ground Beetle | 76,2 % | 77,8 % | 74,4 % |
| Wolf Spider | 76,0 % | 71,2 % | 78,1 % |
| Rice Bug | 72,5 % | 59,7 % | 67,9 % |
| Dwarf Spider | 71,3 % | 66,6 % | 69,8 % |
| Field Roach | 64,5 % | 63,9 % | 57,9 % |
| Tachinid Fly | 63,1 % | 50,4 % | 77,3 % |
| House Fly | 58,1 % | 58,4 % | 52,3 % |
| Lynx Spider | 53,8 % | 57,2 % | 46,7 % |
| Cricket | 47,6 % | 60,8 % | 41,9 % |
| Whorl Maggot | 36,2 % | 65,1 % | 15,8 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo COCO, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia orientativa para un detector YOLO de escala "small" a 1280 px, la inferencia en FP16 suele requerir del orden de 2 a 4 GB de VRAM, aunque el autor no publica la cifra.
- GPU recomendadas: no especificadas por el autor. Por el tipo de modelo, cabria esperar buen rendimiento en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en GPUs de datacenter (A100, H100) para procesamiento por lotes a gran escala.
- Compatibilidad con GPU de consumo: no confirmada por el autor, pero coherente con la familia YOLO26S y la resolucion de 1280 px.
- Opciones de despliegue: la model card solo documenta la carga con `ultralytics` y PyTorch (`best.pt`). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integracion con servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (estos ultimos no aplican a un modelo de vision).
- Latencia y throughput: no disponibles; el autor no publica mediciones de tiempo de inferencia ni de FPS.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a otros detectores. Como referencia cualitativa de la misma categoria (detectores YOLO de escala small para deteccion de objetos), se pueden considerar los siguientes modelos genericos, para los que no hay datos comparativos directos en la informacion disponible:

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rice21-yolo26s-1280-v1 | no disponible | imagen 1280 px | mAP@50 75,5 % (dataset propio) | AGPL-3.0 | Hugging Face |
| YOLO26S (Ultralytics, COCO) | no disponible | imagen configurable (640 px por defecto) | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| YOLOv8S (Ultralytics, COCO) | no disponible | imagen configurable (640 px por defecto) | no disponible en esta ficha | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11S (Ultralytics, COCO) | no disponible | imagen configurable (640 px por defecto) | no disponible en esta ficha | AGPL-3.0 | Ultralytics / Hugging Face |

La comparacion cuantitativa con estos modelos no es posible con los datos disponibles, ya que las metricas del modelo publicado corresponden a un dataset especifico de insectos y no a COCO.

## Limitaciones y advertencias

- Dataset de entrenamiento pequeno: 580 imagenes para 21 clases, lo que implica pocos ejemplos por clase y riesgo de sobreajuste y de baja generalizacion a condiciones de campo distintas (iluminacion, fondo, camaras, epocas del ano).
- Rendimiento muy desigual por clase: clases como Whorl Maggot (AP@50 36,2 %, recall 15,8 %) o Cricket (47,6 %) son poco fiables, mientras que Lady Beetle o Green Leafhopper superan el 94 %. No debe asumirse precision uniforme entre especies.
- Riesgo de confusion entre clases morfologicamente parecidas (por ejemplo, distintas especies de saltahojas, aranas o moscas) y de falsos positivos en fondos con texturas vegetales complejas.
- Sesgo de dominio: el modelo se entreno con imagenes de un unico dataset y una unica plataforma; su comportamiento en otras regiones, variedades de arroz o condiciones de captura no esta validado.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial o despliegue en producto requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del dataset.
- Ausencia de validacion independiente: las metricas son declaradas por el autor y no han sido verificadas por terceros; el propio model-index marca los resultados como no verificados.
- No se documentan umbrales de confianza recomendados, ni el impacto de la resolucion de entrada en latencia, ni el comportamiento con imagenes de distinta relacion de aspecto.
- El modelo no proporciona informacion textual ni razonamiento: cualquier flujo de decision agronomica debe construirse por encima con logica externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/rice21-yolo26s-1280-v1
- Dataset de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.24153524
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/rice21-yolo26s-1280-v1
- Libreria Ultralytics (YOLO): https://github.com/ultralytics/ultralytics
