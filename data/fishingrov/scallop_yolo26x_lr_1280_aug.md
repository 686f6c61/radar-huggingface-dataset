# FishingROV/scallop_yolo26x_lr_1280_aug

## Resumen

FishingROV/scallop_yolo26x_lr_1280_aug es un detector de objetos basado en YOLO26x, desarrollado por el proyecto independiente FishingROV, especializado en la deteccion de vieiras (Pecten maximus) en imagenes de fondo marino captadas por vehiculos de observacion remota (ROV). El modelo se entrena sobre paneles izquierdo/derecho de fotogramas de sondeo de 1080p reescalados a 1280 px, y actua como "teacher" de alta capacidad dentro de una arquitectura en dos niveles: un detector que genera regiones de interes y un clasificador SwinV2 que refina las detecciones recortadas.

El modelo resuelve el problema de la identificacion automatica de vieiras en habitats marinos naturales para aplicaciones de monitorizacion pesquera y biologia marina, sustituyendo la anotacion manual de fotogramas de video submarino. Es relevante como pieza de un pipeline de investigacion abierto: el autor lo mantiene publico por transparencia, aunque advierte explicitamente de que se trata de una salida provisional de investigacion y no de una herramienta validada de evaluacion de stocks.

La ficha corresponde a un modelo de la familia YOLO26 con una unica clase (scallop), ventana de entrada de 1280 px y un conjunto de entrenamiento de 17241 paneles aumentados. El modelo se distribuye en formato PyTorch (`.pt`) y TorchScript, con licencia AGPL-3.0 para pesos y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (familia Ultralytics YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 1280 px) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` y TorchScript; el autor indica que las versiones nuevas son safetensors y ONNX, pero esta version no) |
| Idiomas soportados | no aplica (deteccion de objetos, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos y codigo); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (pickle) y TorchScript |
| Tamano del repositorio | 0.5 GB |
| Clases | 1 (scallop) |
| Tamano de entrada | 1280 px (paneles izquierdo/derecho) |
| Paneles de entrenamiento | 17241 (aumentados) |
| Paneles de validacion | 1376 |
| Dataset de origen | `DS-LR1280-v1-aug` |
| Pesos canonicos | `best.pt` (epoca 50, mejor fitness) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26x de Ultralytics, una red de deteccion de objetos de una sola etapa optimizada para velocidad y precision en tareas de vision por computador. La entrada se compone de paneles izquierdo/derecho de fotogramas de sondeo de 1080p reescalados a 1280 px, con una unica clase de salida (vieira). El conjunto de entrenamiento consta de 17241 paneles aumentados y 1376 paneles de validacion, derivados del dataset `DS-LR1280-v1-aug`.

Los datos de origen proceden del estudio abierto de UHI Shetland y la Universidad de St Andrews sobre identificacion de vieiras (Pecten maximus) en habitats marinos naturales, publicado en Zenodo (CC BY 4.0) y en PLOS ONE (2025). Las imagenes provienen de sondeos de video por caida recogidos por NatureScot y Marine Scotland. Las transformaciones aplicadas por FishingROV incluyen la division de fotogramas en paneles izquierdo/derecho, el reescalado a 1280 px, la conversion de etiquetas a formato YOLO y el aumento del conjunto de entrenamiento. No se documentan detalles sobre RLHF, DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.), dado que se trata de un detector de vision y no de un modelo generativo.

## Capacidades

- Deteccion de objetos de una sola clase: identificacion de vieiras (Pecten maximus) en imagenes de fondo marino.
- Procesamiento de paneles izquierdo/derecho de fotogramas de sondeo a 1280 px.
- Generacion de regiones de interes (ROI) para alimentar un clasificador posterior (SwinV2 en el tier de servidor GPU).
- Uso como teacher de pseudo-etiquetado y auto-anotacion offline para arrancar el entrenamiento de datos nuevos.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un modelo de vision para deteccion.
- No soporta vision generativa, audio ni otras modalidades mas alla de la deteccion sobre imagen.

## Casos de uso

- Monitorizacion de poblaciones de vieiras en sondeos de video submarino: el modelo detecta vieiras en fotogramas de ROV y genera regiones de interes que un clasificador posterior refina, permitiendo procesar grandes volumenes de video sin anotacion manual.
- Auto-anotacion y pseudo-etiquetado para arrancar nuevos conjuntos de datos: al ser un teacher de alta capacidad, puede generar etiquetas preliminares sobre imagenes no anotadas que luego se revisan y corrigen por especialistas, acelerando la creacion de datasets.
- Investigacion en biologia marina: identificacion automatizada de Pecten maximus en habitats naturales para estudios de distribucion y abundancia, partiendo de la distribucion del sondeo publico de St Andrews.
- Evaluacion preliminar de capturas en pesquerias: como primer filtro para detectar presencia de vieiras en imagenes de sondeo, siempre con revision humana posterior dado que no es una herramienta de evaluacion de stocks validada.
- Integracion en pipelines de vision en servidor GPU (RTX 3090): el modelo actua como detector del tier de servidor, alimentando recortes a un clasificador SwinV2 dentro de un flujo detector -> crop -> clasificador.
- Docencia y experimentacion con YOLO26 en dominios submarinos: sirve como punto de partida reproducible para probar aumentos de datos, reescalados y estrategias de deteccion en imagenes de fondo marino con una unica clase.
- Comparacion de arquitecturas de deteccion en entornos con oclusion y enterramiento parcial: los casos de vieiras parcialmente enterradas son los mas dificiles y permiten evaluar la robustez del detector frente a oclusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explicitamente las cifras anteriores porque se midieron sobre conjuntos con pocos fotogramas de fondo marino vacio o sobre recortes y teselas que no reflejan fotogramas completos de sondeo. El autor remite a fishingrov.com para el resumen actual, que indica una puntuacion de deteccion (F1) de aproximadamente la mitad sobre imagenes de test reservadas, incluyendo fondo marino vacio. No se deben citar cifras concretas de MMLU, HumanEval, GSM8K ni equivalentes, ya que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.5 GB y el modelo se usa en un servidor con RTX 3090 (24 GB), por lo que cabe holgadamente en esa GPU.
- GPU recomendadas: RTX 3090 como tier de servidor documentado por el autor; previsiblemente compatible con A100, H100 y otras GPU con suficiente VRAM para YOLO26x a 1280 px.
- Cabe en GPU de consumo: si, al menos en RTX 3090; no se documenta el comportamiento en GPU de gama media o baja.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`), PyTorch, TorchScript. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FishingROV/scallop_yolo26x_lr_1280_aug | YOLO26x | no disponible | 1280 px | F1 aproximado de 0.5 en test reservado (segun fishingrov.com) | AGPL-3.0 | Hugging Face |
| Detector scout de FishingROV (tier Aura) | YOLO mas ligero | no disponible | no disponible | no disponible | no disponible | no disponible (mencionado en la model card) |
| Modelo NetHarn del estudio original (Harlow et al.) | Red neuronal para identificacion de vieiras | no disponible | no disponible | no disponible | CC BY 4.0 (datos) | Publicacion cientifica |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria. La model card menciona que este teacher fue el mejor detector YOLO izquierdo/derecho en junio de 2026, superado por modelos mas recientes de FishingROV aun no publicados.

## Limitaciones y advertencias

- Salida provisional de investigacion: el autor advierte que no es el pipeline actual ni una herramienta validada de evaluacion de stocks; cualquier salida debe tratarse como propuesta para revision humana.
- Las cifras de rendimiento anteriores se retiraron por medirse sobre conjuntos poco representativos (pocos fotogramas de fondo vacio, recortes y teselas no representativos de fotogramas completos).
- Entrenado unicamente sobre la distribucion publica del sondeo de St Andrews; el rendimiento en otros aparejos, iluminacion o sustratos no esta verificado.
- Las vieiras parcialmente enterradas y las instancias de Pecten maximus son los casos mas dificiles para el detector.
- Riesgo de alucinacion y sesgos: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la deteccion, especialmente en condiciones visuales distintas a las de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje.
- Restricciones de licencia: los pesos y el codigo estan bajo AGPL-3.0; el uso en productos cerrados o propietarios requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen mantener la atribucion indicada en la model card.
- Los archivos `.pt` y TorchScript usan pickle de Python y pueden ejecutar codigo al cargarse: deben cargarse solo desde este repositorio oficial.
- El proyecto es independiente y no cuenta con el respaldo de los autores del dataset, sus instituciones, NatureScot ni Marine Scotland.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop_yolo26x_lr_1280_aug
- Sitio del proyecto FishingROV: https://fishingrov.com
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Dataset original (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Articulo PLOS ONE (Harlow et al., 2025): https://doi.org/10.1371/journal.pone.0327824
- Informe del proyecto de sondeo (Pasco et al., 2021): https://doi.org/10.7489/12365-1
