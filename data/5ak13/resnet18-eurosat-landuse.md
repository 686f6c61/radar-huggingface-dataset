# 5AK13/resnet18-eurosat-landuse

## Resumen

`5AK13/resnet18-eurosat-landuse` es un clasificador de imagenes de teledeteccion basado en ResNet-18 preentrenado con ImageNet y ajustado (fine-tuned) sobre el conjunto EuroSAT RGB. Clasifica teselas de satelite Sentinel-2 de 64×64 pixeles en 10 clases de uso del suelo: AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River y SeaLake. Lo desarrollan Rifat Faruk Zitu y Shahriar Sakib (Team DualCore) como proyecto del curso BK-IAC Generative AI and Deep Learning (CSE, BUET, Batch 33).

El modelo resuelve una tarea acotada de etiquetado automatico de teselas con devolucion de una puntuacion de confianza, pensada para que personal de planificacion urbana pueda ordenar lotes de imagenes y derivar a revision humana solo los casos con confianza por debajo de 0,6. Con 11.191.242 parametros totales (ResNet-18 completo con cabeza de 10 clases) y una licencia MIT, es un modelo ligero y de uso libre que puede ejecutarse en GPU de consumo o incluso en CPU.

Su relevancia es practica mas que de investigacion: se publica como pieza reproducible de un pipeline de clasificacion de cobertura terrestre sobre EuroSAT, con umbrales de revision explicitos y una evaluacion separada en teselas de practica y teselas finales frescas, lo que facilita evaluar su idoneidad antes de integrarlo en un flujo con intervencion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, torchvision, pesos IMAGENET1K_V1) |
| Parametros totales | 11.191.242 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen 64×64, redimensionada a 224×224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo parte de un ResNet-18 de torchvision con pesos preentrenados en ImageNet (`IMAGENET1K_V1`). Se sustituye la capa final por una capa lineal de 10 salidas y se ajusta toda la red de extremo a extremo. Los datos son el conjunto EuroSAT RGB (Helber et al., IEEE JSTARS 2019): 100 teselas aleatorias por clase para entrenamiento (1.000 teselas en total), muestreadas con semilla 2027. El entrenamiento usa 8 epocas, optimizador AdamW con learning rate 1e-4 para el backbone y 1e-3 para la nueva capa, weight decay 1e-4, batch de 32 y aumentos de datos consistentes en flips aleatorios y rotaciones de 90 grados. Las teselas se redimensionan de 64 a 224 pixeles con interpolacion bilineal antialias y se normalizan con media y desviacion tipica de ImageNet.

El reparto se realizo antes del entrenamiento en 1.000 teselas de entrenamiento, 200 de practica (20 por clase) y 300 finales nuevas (30 por clase); las teselas de practica y finales con un casi-duplicado en el conjunto de entrenamiento fueron eliminadas. El modelo se selecciono en las teselas de practica, donde quedo como segundo candidato frente a una alternativa basada en embeddings CLIP con regresion logistica (0,927 en las teselas finales frente a 0,960 de este ResNet-18, aunque la puntuacion del ResNet-18 en las finales se midio a posteriori y no se uso para la seleccion). No se documenta uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal, por ser un clasificador CNN estandar.

## Capacidades

- Clasificacion de imagenes de teledeteccion en 10 clases de uso del suelo a partir de teselas RGB Sentinel-2 de 64×64.
- Devolucion de etiqueta, puntuacion de confianza, segunda etiqueta mas probable (`runner_up`) y flag `needs_review` segun un umbral de confianza de 0,6.
- Inferencia sobre teselas individuales mediante script `predict_tile.py` y API de Python (`load_model`, `label_tile`).
- Flujo de triaje: ordenar lotes de teselas y enviar solo las de baja confianza a revision humana.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, texto, vision generativa, audio ni modo de pensamiento.
- Sin capacidades multilingues (no procesa texto).

## Casos de uso

- Triaje de teselas satelitales en oficinas de planificacion: el modelo etiqueta cada tesela de 64×64 con una de las 10 clases y una confianza; con el umbral 0,6 solo alrededor del 2 % de las teselas finales se derivan a revision humana, segun la model card.
- Inventario de uso del suelo a escala regional: procesar lotes de teselas Sentinel-2 RGB de Europa y agregar conteos por clase para estudios de cobertura.
- Control de expansion urbana: identificar teselas Residential e Industrial en series temporales para detectar cambios, validadas manualmente en los casos marcados como `needs_review`.
- Monitorizacion de masas de agua: la clase SeaLake y River alcanzan recall 1,00 en las 300 teselas finales, lo que permite un filtrado preliminar de teselas acuaticas en pipelines de cartografia.
- Deteccion de superficies agricolas: las clases AnnualCrop, PermanentCrop y Pasture permiten clasificar teselas agricolas, con revision humana en los casos de confianza baja o clases debiles (AnnualCrop y Forest, 0,90).
- Prototipado rapido y docencia: el modelo pesa 11,19 M de parametros y usa pesos safetensors con licencia MIT, por lo que es adecuado como linea base reproducible en ejercicios de clasificacion de teledeteccion y para comparar contra otros enfoques (por ejemplo, embeddings CLIP con regresion logistica).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto EuroSAT RGB (balanced accuracy y recall por clase):

| Conjunto | Balanced accuracy |
|---|---|
| 200 teselas de practica | 0,935 |
| 300 teselas finales frescas | 0,960 |

Recall por clase en las 300 teselas finales:

| Clase | Recall |
|---|---|
| AnnualCrop | 0,90 |
| Forest | 0,90 |
| HerbaceousVegetation | 0,97 |
| Highway | 1,00 |
| Industrial | 1,00 |
| Pasture | 0,97 |
| PermanentCrop | 0,93 |
| Residential | 0,93 |
| River | 1,00 |
| SeaLake | 1,00 |

Con el umbral de revision de 0,6, el 2 % de las teselas finales se marcan para revision. Referencia interna del proyecto: un clasificador con embeddings CLIP y regresion logistica obtiene 0,927 en las teselas finales, frente a 0,590 de una linea base de histograma de color. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,19 M de parametros, los pesos en precision completa (FP32) ocupan aproximadamente 45 MB, y en FP16 alrededor de 22 MB. Con activaciones de una imagen 224×224 el consumo es de unos cientos de megas como maximo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas RTX 3060, RTX 4090, T4, A100 y H100; el modelo no necesita GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna y tambien en CPU (el ResNet-18 es una red pequena y de baja profundidad).
- Opciones de despliegue: inferencia directa con PyTorch y torchvision (segun la model card, `pip install torch torchvision huggingface_hub safetensors pillow` y el script `predict_tile.py`); exportacion a TorchScript u ONNX posible al ser un ResNet-18 estandar de torchvision; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 5AK13/resnet18-eurosat-landuse | 11,19 M | Tesela RGB 64×64 (redimensionada a 224×224) | Balanced accuracy 0,960 en 300 teselas finales | MIT | Hugging Face |
| CLIP embeddings + regresion logistica (referencia interna del proyecto) | no disponible | Tesela RGB | Balanced accuracy 0,927 en las mismas 300 teselas finales | no disponible | Solo reportado en la model card |
| Linea base de histograma de color (referencia interna del proyecto) | no disponible | Tesela RGB | Balanced accuracy 0,590 en las mismas 300 teselas finales | no disponible | Solo reportado en la model card |

No se dispone de datos comparativos frente a otros clasificadores publicados de EuroSAT (por ejemplo, ResNet-50, EfficientNet o ViT ajustados a EuroSAT) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y probado exclusivamente sobre EuroSAT: teselas Sentinel-2 de ubicaciones europeas y solo bandas RGB. El rendimiento en otras regiones (por ejemplo, Bangladesh), otros sensores, resoluciones o estaciones no esta probado.
- Conjunto de entrenamiento reducido (100 teselas por clase) y de prueba pequeno (30 teselas por clase): una sola tesela cambia el recall de una clase en 0,033, por lo que las metricas tienen alta varianza.
- Clases mas debiles en las teselas finales: AnnualCrop (0,90) y Forest (0,90). Las teselas mixtas (por ejemplo, una carretera que atraviesa campos) pueden admitir dos etiquetas validas y una confianza alta no garantiza una etiqueta correcta.
- Riesgo de alucinacion en el sentido de etiquetas erroneas con confianza alta: la model card advierte explicitamente de que no debe usarse para decisiones sin revision humana.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero no se documentan condiciones adicionales ni garantias.
- Modelo de vision sin entrada de texto: no soporta prompts, tool calling ni razonamiento multi-paso.
- El repositorio tiene 0 descargas en el momento de la consulta y no se documentan datos de cuantizacion ni de latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/5AK13/resnet18-eurosat-landuse
- Codigo del proyecto: https://github.com/shahriar62b/landuse-assistant-eurosat
- EuroSAT: https://github.com/phelber/EuroSAT
- Articulo EuroSAT (Helber et al., IEEE JSTARS 2019): no disponible como enlace directo en la informacion proporcionada
- Demo: no disponible
