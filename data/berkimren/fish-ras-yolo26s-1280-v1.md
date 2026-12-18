# berkimren/fish-ras-yolo26s-1280-v1

## Resumen

`fish-ras-yolo26s-1280-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para la deteccion de peces en tanques de acuicultura de recirculacion (RAS, Recirculated Aquaculture System) a partir de una camara cenital. El modelo parte de pesos preentrenados en COCO y se entrena a una resolucion de 1280 px durante 200 epocas sobre una unica GPU.

La relevancia practica del modelo reside en su caso de uso vertical: la monitorizacion automatica de biomasa y comportamiento de peces en instalaciones acuicolas cerradas. La clase principal `fish` alcanza un AP@50 del 74,9 %, con una precision del 74,0 % y un recall del 63,7 %. El mAP global (24,7 %) esta artificialmente deprimido por dos clases sin nombre en el dataset original que solo contienen 12 y 13 cajas y obtienen puntuacion cero.

El modelo se distribuye en formato de pesos de Ultralytics (`best.pt`) bajo licencia AGPL-3.0, lo que condiciona su uso comercial. No se proporcionan datos sobre arquitectura interna detallada, numero de parametros ni longitud de contexto, ya que se trata de un modelo de vision por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de Ultralytics; no se documentan variantes INT8/FP16) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en turco e ingles: `fish`, `sinif_1`, `sinif_2`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch checkpoint) |
| Resolucion de entrenamiento | 1280 px |
| Epocas de entrenamiento | 200 |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa derivado de la familia YOLO. Se inicializa desde pesos preentrenados en COCO y se ajusta fino durante 200 epocas a una resolucion de 1280 px sobre una unica GPU. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) ni detalles sobre funciones de perdida, aumentos de datos o estrategia de optimizacion.

El conjunto de datos de entrenamiento es "Instance segmentation of fish in Recirculated Aquaculture System" (CC BY 4.0, DOI 10.5281/zenodo.21844451), dividido en un split aleatorio 70/20/10. El dataset contiene tres clases: `fish` (clase principal), `sinif_1` y `sinif_2` (dos clases sin nombre en la fuente original, con solo 12 y 13 cajas respectivamente). El entrenamiento se preparo y ejecuto en la plataforma EVREN. No se especifica el numero total de imagenes ni de cajas del dataset, ni si se aplico aumento de datos o tecnicas de regularizacion.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica peces en imagenes cenitales de tanques RAS.
- Deteccion de una clase principal (`fish`) con rendimiento utilizable (AP@50 74,9 %).
- Salida en formato Ultralytics: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Inferencia configurable a 1280 px mediante `model.predict(..., imgsz=1280)`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision, no un LLM).
- No soporta capacidades multilingues ni generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision multimodal ni audio.

## Casos de uso

- Monitorizacion de biomasa en tanques RAS: el modelo detecta y cuenta peces en imagenes cenitales de camaras fijas, permitiendo estimar la poblacion y su evolucion temporal en instalaciones de acuicultura de recirculacion. Es adecuado porque la clase `fish` alcanza un AP@50 del 74,9 % en ese dominio especifico.
- Control de densidad y distribucion espacial: al obtener cajas delimitadoras por pez, se puede calcular la densidad por zona del tanque y detectar aglomeraciones o zonas vacias, utiles para ajustar la alimentacion y el flujo de agua.
- Deteccion de anomalias de comportamiento: el seguimiento de detecciones a lo largo del tiempo permite identificar patrones de nado anormal o mortandad, aunque el modelo no realiza tracking por si mismo y requeriria un modulo adicional.
- Automatizacion de conteo en auditorias: sustituye el conteo manual en revisiones periodicas de poblacion, reduciendo el tiempo de inspeccion en instalaciones con multiples tanques.
- Integracion en pipelines de vision industrial: el checkpoint `.pt` se carga con la libreria `ultralytics` y se puede desplegar en un servicio de inferencia junto a camaras IP para procesamiento continuo.
- Investigacion en acuicultura: sirve como linea base reproducible (200 epocas, 1280 px, un solo GPU) para comparar tecnicas de deteccion de peces en datasets RAS.
- Filtrado previo en sistemas de segmentacion: las cajas detectadas pueden alimentar un modelo de segmentacion de instancias posterior, ya que el dataset de origen es de segmentacion de instancias.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,24742 (24,7 %) |
| box mAP@50-95 | 0,13278 (13,3 %) |
| Precision (global) | 57,1 % |
| Recall (global) | 22,0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fish | 74,9 % | 74,0 % | 63,7 % |
| sinif_2 | 0,0 % | 0,0 % | 0,0 % |
| sinif_1 | 0,0 % | 100,0 % | 0,0 % |

El autor atribuye el bajo mAP global a las dos clases sin nombre (`sinif_1` y `sinif_2`), que solo contienen 12 y 13 cajas respectivamente y obtienen puntuacion cero. La clase principal `fish` es la unica con rendimiento relevante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un detector YOLO de tamano "s" a 1280 px, se espera un consumo moderado (tipicamente por debajo de 4 GB en FP16), pero este dato no esta documentado por el autor.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; por el tamano del modelo (variante "s" de YOLO) es plausible que quepa en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: libreria `ultralytics` (Python) mediante `YOLO(...)` y `model.predict(...)`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia contextual, el modelo pertenece a la familia YOLO26 de Ultralytics y comparte licencia AGPL-3.0 con los modelos YOLO de Ultralytics; no se dispone de datos de rendimiento de otras variantes (YOLO26n, YOLO26m, etc.) en este dominio para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento en RAS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fish-ras-yolo26s-1280-v1 | no disponible | no aplica | AP@50 fish 74,9 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO26 (n/m/l/x) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores de peces en RAS | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El mAP global (24,7 %) es bajo debido a dos clases sin nombre (`sinif_1`, `sinif_2`) con muy pocas cajas (12 y 13) y puntuacion cero; el modelo solo es fiable para la clase `fish`.
- El recall global (22,0 %) es bajo; para la clase `fish` es del 63,7 %, lo que implica que aproximadamente un tercio de los peces no se detectan.
- La licencia AGPL-3.0 de los pesos (heredada de Ultralytics YOLO26) exige licencia Enterprise de Ultralytics para uso comercial.
- Los datos de entrenamiento son CC BY 4.0 y requieren citar a los autores del dataset (Fred, Krogh y Pastell, 2026).
- El modelo esta especializado en imagenes cenitales de tanques RAS; no se ha validado en otros entornos, angulos de camara ni especies.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un detector) ni limitaciones de idioma.
- No se especifican el numero de imagenes del dataset, la composicion del split ni si hubo aumento de datos, lo que limita la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan formatos de exportacion alternativos (ONNX, TensorRT) ni requisitos de hardware, lo que dificulta la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/fish-ras-yolo26s-1280-v1
- Dataset (Zenodo, DOI): https://doi.org/10.5281/zenodo.21844451
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/fish-ras-yolo26s-1280-v1
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
