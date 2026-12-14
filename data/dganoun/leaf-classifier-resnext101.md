# dganoun/leaf-classifier-resnext101

## Resumen

`leaf-classifier-resnext101` es un modelo de clasificacion de imagenes desarrollado por el usuario de Hugging Face dganoun. Se trata de un ResNeXt-101 32×8d preentrenado en ImageNet y ajustado mediante transfer learning para una tarea binaria muy concreta: determinar si el margen de una hoja es dentado (`dente`) o liso (`lisse`). El modelo devuelve una de esas dos clases a partir de una fotografia RGB de 224×224.

El ajuste fino se realizo sobre aproximadamente 6.500 imagenes de hojas, entrenando solo las capas `layer3`, `layer4` y la cabeza `fc` de dos clases, con las capas anteriores congeladas. El repositorio incluye ademas un detector de fuera de distribucion basado en distancia de Mahalanobis sobre las caracteristicas de 2048 dimensiones de la penultima capa, lo que permite rechazar imagenes que no sean hojas en lugar de clasificarlas a la fuerza.

Es relevante como ejemplo de transfer learning aplicado a botanica con un modelo pequeno (0,4 GB), licencia MIT y metricas declaradas muy altas en un split de test reducido (984 imagenes). No es un modelo de proposito general: su utilidad esta acotada a la clasificacion del margen foliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-101 32×8d (torchvision), cabeza `fc` de 2 clases |
| Parametros totales | No disponible de forma explicita; ResNeXt-101 32×8d ronda los 88 millones, dato no confirmado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`resnext101_leaves.pth`) |
| Entrada | Imagen RGB 224×224, normalizacion ImageNet |
| Clases de salida | `["dente", "lisse"]` |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional ResNeXt-101 con configuracion 32×8d, tomada de torchvision con pesos preentrenados en ImageNet. La cabeza clasificadora original se sustituyo por una capa lineal de dos salidas. Durante el ajuste fino se entrenaron `layer3`, `layer4` y `fc`, manteniendo congeladas las capas iniciales, una estrategia habitual de transfer learning que reduce el coste computacional y el riesgo de sobreajuste con datasets pequenos.

El conjunto de entrenamiento consta de aproximadamente 6.500 imagenes de hojas, de las cuales el 15% (984 imagenes) se reservo como split de test. La model card no detalla la composicion del dataset, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de aumento de datos. Como componente adicional, el repositorio incluye `ood_stats.npz`, con medias de clase, una matriz de blanqueo derivada de una covarianza de Ledoit-Wolf y un umbral para un detector de Mahalanobis sobre las caracteristicas de 2048 dimensiones de la penultima capa.

## Capacidades

- Clasificacion binaria de imagenes de hojas en dos categorias: margen dentado (`dente`) y margen liso (`lisse`).
- Inferencia sobre imagenes RGB redimensionadas a 224×224 con normalizacion ImageNet.
- Deteccion de imagenes fuera de distribucion mediante distancia de Mahalanobis sobre caracteristicas internas, con rechazo explicito de imagenes que no son hojas.
- Integracion con PyTorch y `huggingface_hub` mediante `hf_hub_download` y carga directa del `state_dict`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa ni capacidades multilingues.

## Casos de uso

- Clasificacion automatizada de especimenes en herbarios digitalizados: el modelo permite etiquetar rapidamente imagenes de hojas escaneadas segun la forma del margen, acelerando la catalogacion de colecciones botanicas.
- Aplicaciones moviles de identificacion de plantas: sirve como primer filtro para determinar el tipo de margen foliar antes de pasar a un clasificador de especie mas complejo.
- Investigacion botanica y ecologia: permite procesar lotes de fotografias de campo para estudios morfologicos sobre variabilidad de margenes foliares entre poblaciones.
- Control de calidad en pipelines de vision: el detector de fuera de distribucion incluido permite descartar imagenes que no son hojas antes de enviarlas al clasificador, evitando predicciones espurias en produccion.
- Docencia y demostraciones de transfer learning: el codigo del repositorio de GitHub y la demo en Streamlit sirven como ejemplo reproducible de ajuste fino de una CNN con un dataset pequeno.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,4 GB y ejecutarse en CPU o GPU consumer, es adecuado para pruebas de concepto sin infraestructura dedicada.
- Etiquetado asistido de datasets: el modelo puede preanotar imagenes de hojas en un flujo de human-in-the-loop, reduciendo el tiempo de anotacion manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test reservado (984 imagenes, 15% de aproximadamente 6.500):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9868 |
| F1 | 0,9861 |
| Precision | 0,9935 |
| Recall | 0,9787 |
| Balanced accuracy | 0,9864 |

Estos valores no estan verificados de forma independiente (`verified: false` en el model-index). El detector de fuera de distribucion reporta, segun la model card, una aceptacion del 99,2% de las hojas de test y un rechazo del 98,6% de las fotos de Imagenette.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP32: alrededor de 1,5-2 GB para el modelo y los tensores intermedios de una imagen de 224×224; en FP16 o con cuantizacion dinamica puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa para una sola imagen.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes pequenos, aunque con mayor latencia.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime tras exportacion, o la demo Streamlit incluida en el proyecto. No se proporcionan pesos en GGUF ni integracion con llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia generica de la misma familia, podrian considerarse otras variantes de ResNet o EfficientNet ajustadas a tareas botanicas, pero no hay cifras verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes de una sola hoja; la precision en fotografias reales con fondos desordenados no ha sido medida, segun la propia model card.
- El dataset de entrenamiento es pequeno (aproximadamente 6.500 imagenes) y el split de test tambien (984 imagenes), por lo que las metricas declaradas pueden no generalizar a otras condiciones de iluminacion, resolucion o especies.
- Las metricas del model-index figuran como no verificadas de forma independiente.
- Riesgo de clasificacion erronea si se alimenta con imagenes que no son hojas; se recomienda usar el detector de fuera de distribucion incluido (`ood_stats.npz` y `leaf_classifier.ood.analyze`).
- La model card no documenta sesgos ni la composicion del dataset, por lo que no puede evaluarse el sesgo por especie, origen geografico o condiciones de captura.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni razonamiento, y su salida se limita a dos clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dganoun/leaf-classifier-resnext101
- Codigo en GitHub: https://github.com/dihiaganoun/Leaf-Classification
- Demo en Streamlit: https://leaf-margin-classifier.streamlit.app
