# InsightML-Company/crop-counter

## Resumen

Crop Counter es un modelo de deteccion de puntos para contar plantas individuales en fotografias cenitales de campo, desarrollado por InsightML. Resuelve el problema del conteo de emergencia de cultivos (por ejemplo, trigo) a partir de imagenes RGB, devolviendo un punto `(x, y)` por planta, su clase y el recuento por clase, de modo que cada conteo puede verificarse visualmente contra la foto.

Tecnicamente no es un modelo de lenguaje, sino un detector de puntos construido sobre un backbone DINOv3 ConvNeXt congelado (de Meta) y un decodificador piramidal entrenable de solo 3,36 millones de parametros. El repositorio incluye el checkpoint entrenado para conteo de emergencia de trigo (`decoder_best.pt`, ~13 MB) y ejemplos para espigas de trigo y paniculos de maiz.

Es relevante porque propone un enfoque de bajo coste computacional (solo se entrena el decodificador) para una tarea de precision agricola, con licencia AGPL-3.0 y disponibilidad publica del codigo y los pesos del decodificador, aunque el backbone DINOv3 requiere solicitud a Meta por ser un descarga con acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt congelado + decodificador piramidal entrenable (heatmap stride-4) |
| Parametros totales | 3,36M en el decodificador entrenable (el backbone DINOv3 no esta incluido en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase son `Wheat` y `Volunteer`) |
| Licencia | AGPL-3.0 (codigo y decodificadores); el backbone DINOv3 tiene licencia propia de Meta |
| Formato de pesos | PyTorch (`decoder_best.pt`, state dict del decodificador + `TrainConfig`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de deteccion de puntos (point detection). Un backbone DINOv3 ConvNeXt congelado produce cuatro mapas de caracteristicas multiescala. Un decodificador piramidal pequeno, de aproximadamente 3,4 millones de parametros, fusiona esos mapas en un heatmap con stride 4 que contiene un pico por planta. La conversion de heatmap a puntos se realiza mediante un test de maximo local, un umbral de puntuacion y supresion de no maximos sobre los puntos. Solo se entrena el decodificador; el backbone no se actualiza.

El checkpoint publicado (`decoder_best.pt`) se entreno el 13 de agosto de 2026 sobre aproximadamente 1.150 fotos de campo de trigo anotadas con puntos (etiquetas `Wheat` y `Volunteer`), divididas por agricultor: 1.031 fotos de entrenamiento y 122 de validacion, sin que ningun agricultor aparezca en ambos conjuntos. No se mencionan datos de RLHF, DPO ni tecnicas de decodificacion especulativa; el unico mecanismo de post-procesado destacable es el paso de heatmap a puntos con NMS.

## Capacidades

- Deteccion y conteo de plantas individuales en imagenes RGB cenitales (fotos de cuadrante o de campo).
- Salida de un punto `(x, y)` por planta, con su clase asignada.
- Recuento agregado por clase derivado de los puntos localizados, verificable contra la imagen.
- Clasificacion binaria de las plantas detectadas en las clases `Wheat` y `Volunteer` en el checkpoint de trigo.
- Ejemplos entrenados adicionales para espigas de trigo (GWHD 2021) y paniculos de maiz (MTC-UAV) en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Conteo de emergencia de trigo en campo: el modelo procesa fotos cenitales de cuadrantes y devuelve el numero de plantas de trigo y de voluntarias, permitiendo evaluar la tasa de emergencia tras la siembra sin conteo manual.
- Agricultura de precision y ensayos agronomicos: en parcelas experimentales se pueden fotografiar cuadrantes sistematicamente y obtener recuentos comparables entre tratamientos, con la ventaja de que cada conteo es auditable contra la foto.
- Monitorizacion de densidad de siembra: integrado en un pipeline que recibe imagenes de un dron o de un movil en campo, el modelo estima la densidad de plantas por unidad de superficie para ajustar decisiones de resiembra.
- Seguimiento de malas hierbas o plantas voluntarias: la clase `Volunteer` permite separar plantas no deseadas del cultivo, util para evaluar la eficacia de herbicidas o de rotaciones.
- Extension a otros cultivos con reentrenamiento del decodificador: al congelar el backbone y entrenar solo el decodificador, un equipo agronomico puede adaptar el modelo a un nuevo cultivo con un conjunto de imagenes anotadas con puntos relativamente pequeno.
- Analisis de paniculos de maiz y espigas de trigo: los ejemplos del repositorio (GWHD 2021 y MTC-UAV) permiten reutilizar el mismo pipeline para contar estructuras reproductivas, util en estimacion de rendimiento.
- Docencia e investigacion en vision por computador aplicada: el codigo, los notebooks y los informes escritos sirven como ejemplo reproducible de deteccion de puntos con backbone congelado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Error absoluto medio de conteo (MAE) | 8,59 plantas por foto | 122 fotos de validacion de trigo |
| F1 de localizacion de plantas | 0,729 | 122 fotos de validacion de trigo |
| Umbral de decodificacion (tau) | 0,35 | — |

Nota del autor: el umbral tau y el checkpoint se eligieron sobre las mismas 122 fotos de validacion, por lo que las cifras son optimistas. No se han publicado resultados en otros cultivos, camaras o regiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el decodificador ocupa ~13 MB y el backbone DINOv3 ConvNeXt, aunque no se detalla su tamano, es el componente dominante en memoria.
- GPU recomendadas: no disponible. El ejemplo de uso oficial carga el modelo en CPU (`torch.device("cpu")`), lo que sugiere que la inferencia es viable sin GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del decodificador y el uso de CPU en el ejemplo oficial, aunque no se especifican modelos concretos.
- Opciones de despliegue: el paquete `cropcounter` instalable desde GitHub y el notebook `notebooks/inference.ipynb` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo se posiciona frente a enfoques genericos de deteccion de objetos (por ejemplo, detectores tipo YOLO o Faster R-CNN) y frente a conteo manual, pero no hay cifras comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Las metricas publicadas (MAE 8,59 y F1 0,729) son optimistas porque el umbral y el checkpoint se seleccionaron sobre el mismo conjunto de validacion.
- Solo se ha entrenado y evaluado para emergencia de trigo con las clases `Wheat` y `Volunteer`; el rendimiento en otros cultivos, camaras o regiones no esta probado.
- Requiere imagenes cenitales RGB con plantas individuales visibles; no esta pensado para imagenes oblicuas, occlusiones severas ni plantas no distinguibles.
- El backbone DINOv3 ConvNeXt no esta incluido en el repositorio y es una descarga con acceso restringido de Meta bajo su propia licencia, que el usuario debe aceptar y solicitar.
- Licencia AGPL-3.0: un servicio construido sobre el codigo o los decodificadores debe hacer disponible su codigo fuente a los usuarios del servicio; para uso sin las condiciones AGPL hay que solicitar licencia comercial a InsightML.
- Riesgo de alucinacion en el sentido de falsos positivos o falsos negativos en la deteccion de puntos, especialmente con umbrales de decodificacion mal calibrados; el recuento depende directamente de la calidad de la localizacion.
- No se dispone de informacion sobre sesgos demograficos o geograficos mas alla de la advertencia de que otras regiones no estan probadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/InsightML-Company/crop-counter
- Pagina del modelo: https://insightml.io/models/crop-counter/
- Codigo, notebooks y decodificadores entrenados: https://github.com/InsightML/crop-counter
- Modelos entrenados (espigas de trigo y paniculos de maiz): https://github.com/InsightML/crop-counter/blob/main/weights/trained-models/models.md
- Contacto para licencia comercial: info@insightml.io
