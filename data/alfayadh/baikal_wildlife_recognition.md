# Alfayadh/baikal_wildlife_recognition

## Resumen

`Alfayadh/baikal_wildlife_recognition` es un espacio de Hugging Face (SDK Gradio, Python 3.12) que implementa un sistema de clasificacion de imagenes de camaras trampa para 8 clases de fauna en un subconjunto del dataset Baikal PACTraD. El autor, Alfayadh, lo publica como demo de inferencia web, no como un modelo de lenguaje: la parte de modelado reside en un repositorio externo de GitHub.

Tecnicamente combina un ensemble dual-path de dos extractores visuales preentrenados (`ConvNeXt-V2-Tiny` y `DINOv2-Base`) con un clasificador `XGBoost`, mas una capa de agregacion de fiabilidad denominada `TSK–AdaBoost.R2`. La inferencia se ejecuta mediante la funcion `run_gpu_prediction`, registrada como callback de Gradio sobre Hugging Face ZeroGPU, y se expone tambien un endpoint FastAPI `/api/predict` junto a `/health` para consultar el dispositivo activo.

Su relevancia es acotada: se trata de un artefacto de demostracion con 0 descargas y 0 likes, sin licencia ni idiomas declarados, orientado a un caso de uso muy especifico (monitorizacion de fauna con camaras trampa en la region del lago Baikal). No debe confundirse con un modelo fundacional ni con un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble dual-path: `ConvNeXt-V2-Tiny` + `DINOv2-Base` como extractores de caracteristicas, clasificador `XGBoost` y agregacion de fiabilidad `TSK–AdaBoost.R2` |
| Parametros totales | no disponible (no se publican recuentos de parametros del ensemble) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la documentacion esta en indonesio e ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio de Hugging Face contiene la app Gradio, no pesos publicados) |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de vision por computador con dos ramas de extraccion de caracteristicas: `ConvNeXt-V2-Tiny`, una CNN moderna con normalizacion y diseno tipo ConvNet, y `DINOv2-Base`, un transformer de vision auto-supervisado. Las representaciones de ambas ramas alimentan un clasificador `XGBoost` (arboles potenciados por gradiente), y las predicciones se combinan mediante un esquema de agregacion de fiabilidad etiquetado como `TSK–AdaBoost.R2`, que sugiere un mecanismo de ponderacion adaptativa de los miembros del ensemble.

El problema abordado es la clasificacion de secuencias de camaras trampa en 8 clases de fauna del subconjunto Baikal PACTraD. No se proporcionan en la informacion disponible datos sobre el numero de imagenes de entrenamiento, la composicion del dataset, el regimen de aumento de datos, las funciones de perdida ni si hubo ajuste fino de los backbones o entrenamiento congelado. Tampoco se documenta ningun proceso de validacion, calibracion o evaluacion cruzada.

## Capacidades

- Clasificacion de imagenes de camaras trampa en 8 clases de fauna del subconjunto Baikal PACTraD.
- Extraccion de caracteristicas visuales mediante dos backbones complementarios (`ConvNeXt-V2-Tiny` y `DINOv2-Base`).
- Agregacion de predicciones con ponderacion por fiabilidad (`TSK–AdaBoost.R2`).
- Servicio de inferencia web via Gradio, con callback `run_gpu_prediction` sobre Hugging Face ZeroGPU.
- API HTTP con FastAPI: endpoint `/api/predict` para prediccion y `/health` para estado y dispositivo activo.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No se documentan modos de pensamiento, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Monitorizacion de fauna con camaras trampa: el sistema clasifica imagenes capturadas por camaras trampa en 8 clases de fauna, lo que permite inventariar especies sin revision manual de cada fotograma en estudios de la region del lago Baikal.
- Triaje automatico de grandes volumenes de imagenes: al ser un ensemble con `XGBoost` sobre caracteristicas preextraidas, puede procesar lotes de imagenes para separar capturas con fauna de capturas vacias o irrelevantes antes de la revision humana.
- Integracion en pipelines de investigacion via API: el endpoint `/api/predict` de FastAPI permite enviar imagenes desde scripts de analisis o cuadernos y recibir la clase predicha, facilitando su inclusion en flujos de procesamiento por lotes.
- Demo interactiva para validacion con expertos: la interfaz Gradio permite a biologos y gestores de conservacion subir imagenes y comprobar cualitativamente el comportamiento del clasificador antes de adoptarlo.
- Prototipado de sistemas de alerta temprana: combinado con un backend que consulte `/health` y `/api/predict`, puede montarse un servicio de clasificacion continua para detectar presencia de especies concretas en zonas monitorizadas.
- Educacion y transferencia de conocimiento: el codigo del repositorio de modelado en GitHub sirve como referencia reproducible de un ensemble CNN + ViT + gradient boosting con agregacion de fiabilidad para tareas de clasificacion de fauna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El espacio esta disenado para ejecutarse sobre Hugging Face ZeroGPU, lo que implica que la inferencia se realiza en GPU compartida bajo demanda.
- GPU recomendadas: no se especifican modelos concretos. Por el tamano de los backbones (`ConvNeXt-V2-Tiny` y `DINOv2-Base`) y el clasificador `XGBoost`, la carga deberia ser moderada, pero no hay datos publicados de consumo.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; no se indica si cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: Gradio (via `app.py` y SDK de Spaces) y FastAPI (`/api/predict`, `/health`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a modelos comparables de clasificacion de fauna en camaras trampa ni resultados que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene una aplicacion Gradio, no pesos publicados; el modelado real reside en https://github.com/Fahmialfayadh/baikal-wildlife-recognition, por lo que la reproducibilidad depende de ese repositorio externo.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia debe asumirse que no hay permisos concedidos explicitamente.
- El alcance esta restringido a 8 clases de fauna de un subconjunto del dataset Baikal PACTraD; no hay evidencia de generalizacion a otras regiones, especies o condiciones de captura.
- No se publican metricas de evaluacion (exactitud, F1, matriz de confusion), por lo que no es posible valorar la fiabilidad del clasificador.
- No se documentan sesgos conocidos, riesgo de alucinacion (no aplica a un clasificador, pero si el riesgo de falsos positivos y falsos negativos), ni limitaciones de idioma.
- El artefacto tiene 0 descargas y 0 likes y fue creado y actualizado en la misma marca temporal, lo que sugiere un estado de publicacion inicial sin validacion por la comunidad.
- El paquete `spaces` se proporciona por el runtime de Hugging Face y no figura en `requirements.txt`; desplegarlo fuera de Spaces requiere adaptar esa dependencia.
- No hay informacion sobre el preprocesado de imagenes, el umbral de decision ni el manejo de clases desbalanceadas, aspectos criticos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Alfayadh/baikal_wildlife_recognition
- Repositorio de modelado en GitHub: https://github.com/Fahmialfayadh/baikal-wildlife-recognition
