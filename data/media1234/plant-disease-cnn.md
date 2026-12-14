# Media1234/plant-disease-cnn

## Resumen

`Media1234/plant-disease-cnn` es un clasificador de imagenes basado en ResNet-18, desarrollado por el usuario Media1234 en el contexto de un proyecto de grupo de la asignatura KCL 5CCSAGAP. El modelo predice una de 39 clases del conjunto PlantVillage (combinaciones de planta y enfermedad, o estado sano) a partir de una fotografia de hoja. Se entrenó con fine-tuning desde pesos de ImageNet sobre un split estratificado del 70% del dataset `DScomp380/plant_village`.

La relevancia del modelo es acotada: se trata de un proyecto academico con 0 descargas y 0 likes en el momento de la consulta, y el propio autor lo describe como "no una herramienta de diagnostico". Su interes es principalmente como ejemplo reproducible de clasificacion de imagenes en PyTorch con una arquitectura CNN clasica y un dataset de referencia en vision agricola.

El modelo no es un modelo de lenguaje: no tiene parametros activos, contexto de texto ni capacidades generativas. La ficha se adapta a su naturaleza de clasificador de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN, `num_classes=39`, `pretrained=False`, `freeze_backbone=False`) |
| Parametros totales | no disponible (ResNet-18 estandar ronda 11,7 M, pero el dato no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas estan en ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`resnet18.pt`) |
| Entrada | Imagen RGB redimensionada a 128x128, normalizada con media/desviacion estandar de ImageNet |
| Salida | Distribucion sobre 39 clases (top-k disponible en la API de ejemplo) |
| Dataset de entrenamiento | `DScomp380/plant_village`, split estratificado del 70% |
| Libreria | PyTorch |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo emplea ResNet-18, una red neuronal convolucional residual de 18 capas, configurada con 39 clases de salida. Segun la model card, se parte de pesos preentrenados en ImageNet y se hace fine-tuning completo (`freeze_backbone=False`). El autor aclara que `pretrained=False` en la carga no significa que se entrene desde cero, sino que los pesos de ImageNet no se vuelven a descargar porque el fichero `resnet18.pt` ya contiene los pesos ajustados.

El entrenamiento se realizo sobre un split estratificado del 70% del dataset `DScomp380/plant_village`. La model card no detalla el numero de epocas, el optimizador, la tasa de aprendizaje, el tamano de batch ni si hubo aumento de datos. La mejor precision de validacion reportada es 0,9925. No se menciona el uso de tecnicas como RLHF, DPO ni decodificacion especulativa, que no aplican a un clasificador de imagenes.

## Capacidades

- Clasificacion de imagenes de hojas en 39 clases de PlantVillage (planta y enfermedad, o estado sano).
- Prediccion top-k (el ejemplo de uso muestra `predictor.top_k(pil_image, k=5)`).
- Incluye una clase especifica "Background without leaves" para imagenes sin hoja.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de hojas en entornos controlados: el modelo puede etiquetar fotografias de una sola hoja sobre fondo plano, que es exactamente la distribucion de PlantVillage, con una precision de validacion reportada de 0,9925.
- Prototipado academico de pipelines de vision: sirve como punto de partida para asignaturas o proyectos que necesiten un clasificador CNN funcional en PyTorch con pesos ya entrenados.
- Filtrado previo en aplicaciones agricolas: puede usarse como primer filtro para descartar imagenes sin hoja (clase "Background without leaves") antes de pasar a un modelo mas costoso.
- Demo educativa de fine-tuning: el codigo de inferencia (`src.inference.Predictor`) y el fichero `resnet18.pt` permiten reproducir el flujo de carga y prediccion en un notebook.
- Evaluacion comparativa de arquitecturas CNN: al ser ResNet-18 con entrada 128x128, es un baseline ligero para comparar con modelos mas grandes en tareas de clasificacion de enfermedades de plantas.
- Integracion en un servicio de inferencia sencillo: al ser un unico fichero PyTorch y una arquitectura pequena, se puede desplegar en CPU o en una GPU consumer para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion (mejor) | 0,9925 |
| Split de evaluacion | 30% restante del split estratificado del 70% sobre `DScomp380/plant_village` |
| Comparacion con otros modelos | no disponible |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser ResNet-18 con entrada 128x128, el consumo es bajo y cabe holgadamente en GPU consumer.
- GPU recomendadas: no se indican en la model card; por tamano de arquitectura, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, aunque el dato no esta confirmado por el autor.
- Cabe en consumer GPU: si, por la naturaleza de ResNet-18 y la resolucion de entrada de 128x128, aunque no se aporta una cifra concreta.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub.hf_hub_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Media1234/plant-disease-cnn | ResNet-18 | no disponible | 128x128 RGB | MIT | Hugging Face (0 descargas, 0 likes) |
| ResNet-18 ImageNet (torchvision) | ResNet-18 | ~11,7 M | 224x224 RGB | BSD-3-Clause | torchvision |
| Otros clasificadores PlantVillage | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparativa con ResNet-18 de torchvision es estructural (misma arquitectura base), no de rendimiento en la tarea.

## Limitaciones y advertencias

- El propio autor indica que las fotos de PlantVillage son hojas individuales sobre fondos planos en condiciones controladas; la precision en fotos de campo (varias hojas, fondos desordenados, otra iluminacion) sera menor.
- Solo se conocen las 39 clases listadas: cualquier otra planta o enfermedad se fuerza a una de ellas, lo que produce predicciones incorrectas sin aviso.
- El autor declara explicitamente que es un proyecto de estudiante y no una herramienta de diagnostico.
- No se detallan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos generativos; el riesgo principal es la clasificacion erronea fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero las limitaciones tecnicas anteriores desaconsejan su uso en produccion sin validacion adicional.
- El repositorio tiene 0 descargas y 0 likes, y un tamano reportado de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o no haberse subido correctamente; conviene verificar antes de depender del modelo.
- No se indica el numero de parametros ni detalles de entrenamiento (epocas, optimizador, aumento de datos), lo que dificulta reproducir el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Media1234/plant-disease-cnn
- Dataset: https://huggingface.co/datasets/DScomp380/plant_village
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
