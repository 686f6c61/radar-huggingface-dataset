# berkimren/rice-field-insects-21-yolo26s-640-v1

## Resumen

`rice-field-insects-21-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado para identificar 21 categorias de insectos y artropodos presentes en arrozales. Lo publica el usuario `berkimren` en Hugging Face y se apoya en el dataset `berkimren/rice-field-insects-21-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24153524).

El modelo parte de pesos preentrenados en COCO y se ha afinado a resolucion de 640 px durante hasta 100 epocas en una sola GPU. Su interes practico reside en la agricultura de precision: permite construir sistemas de monitorizacion de plagas en cultivos de arroz con un detector ligero y desplegable en hardware modesto.

La ficha describe un baseline experimental con metricas moderadas (mAP@50 del 51,3 %), con un rendimiento muy desigual entre clases, y con una licencia AGPL-3.0 heredada de Ultralytics que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 en los pesos; CC BY 4.0 en los datos de entrenamiento |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |
| Resolucion de entrada | 640 px |
| Numero de clases | 21 |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en variante `s` (small), de la familia Ultralytics, con backbone y cabeza de deteccion en una sola etapa. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta como fine-tuning supervisado sobre el dataset de insectos de arrozal, a 640 px y hasta 100 epocas, en una unica GPU. La model card no detalla la composicion del dataset, el numero de imagenes, el split ni la funcion de perdida.

El entrenamiento se realizo en la plataforma EVREN (`evren.ssyz.org.tr`). No se documentan tecnicas adicionales como aumento de datos, destilacion, decodificacion especulativa ni estrategias de reentrenamiento; la informacion disponible se limita a la configuracion de baseline descrita.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras para 21 clases de insectos y artropodos de arrozal.
- Clases reconocidas: Lady Beetle, Green Leafhopper, White Stem Borer, Long-horned Grasshopper, Zigzag Leafhopper, Long-jawed Spider, Short-horned Grasshopper, Wolf Spider, Sepedon, Rice Bug, Tachinid Fly, Lynx Spider, Small Wasp, Dwarf Spider, Fruit Fly, Field Roach, Trichomma, House Fly, Cricket, Ground Beetle y Whorl Maggot.
- Inferencia a 640 px mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Monitorizacion de plagas en arrozales: el modelo detecta y localiza insectos en fotografias de campo a 640 px, lo que permite contar individuos por clase y estimar presion de plaga por parcela. Es adecuado para clases con AP@50 alto como Lady Beetle (93,0 %) o Green Leafhopper (78,1 %).
- Trampas inteligentes con camara: integrado en una trampa adhesiva o de feromonas con camara y placa embebida, el detector clasifica las capturas de forma automatica y evita el recuento manual.
- Inventario entomologico asistido: como preetiquetador en flujos de anotacion, genera cajas candidatas que un tecnico revisa, acelerando la construccion de nuevos datasets.
- Agricultura de precision con drones: en vuelos de baja altura sobre arrozales, el detector sirve de base para mapas de focos de plaga, siempre que la resolucion efectiva del sensor sea suficiente para insectos pequenos.
- Investigacion agronomica: cuantificacion de poblaciones de artropodos beneficiosos y daninos (aranas, avispas, moscas) en parcelas experimentales a partir de imagenes sistematicas.
- Filtro previo en sistemas de alerta temprana: combinado con un clasificador de mayor precision o con reglas de umbral, el detector descarta imagenes sin insectos y reduce el coste de revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 51,3 % (0,51252) |
| mAP@50-95 (box) | 29,4 % (0,29391) |
| Precision | 55,3 % |
| Recall | 49,6 % |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Lady Beetle | 93,0 % | 88,3 % | 90,6 % |
| Green Leafhopper | 78,1 % | 83,2 % | 60,9 % |
| White Stem Borer | 74,8 % | 71,1 % | 67,5 % |
| Long-horned Grasshopper | 74,6 % | 64,0 % | 76,0 % |
| Zigzag Leafhopper | 72,7 % | 75,5 % | 61,9 % |
| Long-jawed Spider | 65,8 % | 46,3 % | 69,8 % |
| Short-horned Grasshopper | 58,3 % | 48,7 % | 57,1 % |
| Wolf Spider | 58,1 % | 46,8 % | 67,5 % |
| Sepedon | 48,2 % | 55,5 % | 44,4 % |
| Rice Bug | 47,7 % | 33,1 % | 56,9 % |
| Tachinid Fly | 46,8 % | 37,9 % | 73,4 % |
| Lynx Spider | 46,5 % | 52,8 % | 37,3 % |
| Small Wasp | 44,9 % | 45,9 % | 52,8 % |
| Dwarf Spider | 44,6 % | 67,8 % | 24,6 % |
| Fruit Fly | 40,8 % | 42,0 % | 52,3 % |
| Field Roach | 40,5 % | 28,6 % | 47,4 % |
| Trichomma | 37,9 % | 44,4 % | 42,9 % |
| House Fly | 34,6 % | 52,5 % | 24,6 % |
| Cricket | 25,0 % | 42,3 % | 24,1 % |
| Ground Beetle | 17,0 % | 27,4 % | 11,6 % |
| Whorl Maggot | 8,2 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un detector YOLO de variante `s` a 640 px es, por diseno de la familia, ligero y cabe con holgura en GPU de consumo, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en 1 GPU y la inferencia es viable en GPU de consumo (gama RTX) y en placas embebidas con aceleracion, sin que la model card especifique modelos.
- Cabe en GPU de consumo: si, por la clase de modelo (YOLO26S a 640 px), aunque no se aportan mediciones.
- Opciones de despliegue: Ultralytics (`YOLO` + `predict`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no confirmada en la ficha; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el propio modelo es un baseline YOLO26S; no se dispone de datos de otros detectores de insectos de arrozal ni de variantes YOLO26 de mayor tamano entrenadas sobre el mismo dataset para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Rendimiento muy desigual entre clases: Lady Beetle alcanza 93,0 % de AP@50, mientras que Whorl Maggot queda en 8,2 % con precision y recall nulos, y Ground Beetle en 17,0 %. Las clases raras o visualmente ambiguas no son fiables.
- mAP@50-95 de 29,4 %: la localizacion precisa de cajas es debil, lo que limita usos que requieran medidas o seguimiento fino.
- Precision (55,3 %) y recall (49,6 %) moderados: se esperan tanto falsos positivos como falsos negativos en condiciones de campo.
- Sesgos conocidos: no documentados; el dataset procede de una fuente concreta (DOI Zenodo) y el modelo puede degradarse ante cambios de iluminacion, fondo, camara o especies no representadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de detecciones espurias en imagenes sin insectos.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat de produccion: el modelo tiene 7 descargas y 0 likes, con metricas no verificadas; debe validarse en el dominio objetivo antes de cualquier despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/rice-field-insects-21-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/rice-field-insects-21-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.24153524
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/celtik-tarlasi-bocek-tespiti-21-zararli-ve-fa-yolo26s
