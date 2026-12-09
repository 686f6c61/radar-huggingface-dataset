# dronefreak/bdd100k-weather-repvit_m2_3

## Resumen

RepViT-M2.3 finetuneado para clasificación de condiciones meteorológicas en escenas de conducción sobre el dataset BDD100K. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. El modelo resuelve una tarea auxiliar de percepción: asignar a cada fotograma de una escena de conducción una de siete etiquetas meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy, unknown) derivadas del campo `attributes.weather` de BDD100K.

Se trata de un clasificador de imágenes puro, no de un modelo generativo: parte del backbone RepViT-M2.3 preentrenado en ImageNet-1k (destilado, 300 épocas) y se afina sobre la tarea de clima. Con 22,57 millones de parámetros y un repositorio de 0,2 GB, es un modelo ligero pensado para integrarse en pipelines de vehículos autónomos o de análisis de vídeo a bordo, donde el coste computacional por fotograma es crítico.

Su relevancia es práctica: la condición meteorológica condiciona decisiones de percepción y planificación (visibilidad reducida, adherencia, activación de sistemas de asistencia), y disponer de un clasificador pequeño, con licencia Apache-2.0 y resultados reproducibles sobre una partición fija de test, facilita la comparación entre arquitecturas dentro del ecosistema del toolkit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer híbrido con bloques de atención y convoluciones reparametrizadas), variante M2.3 |
| Parametros totales | 22.570.246 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes; tamaño de entrada según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors y checkpoint `best.pt`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (más checkpoint original `best.pt` con pesos EMA) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en el backbone RepViT-M2.3, una arquitectura de visión que combina bloques tipo transformer con operaciones convolucionales reparametrizables, diseñada para ofrecer buena relación precisión/coste en dispositivos con recursos limitados. El punto de partida es el checkpoint `timm/repvit_m2_3.dist_300e_in1k`, preentrenado en ImageNet-1k con destilación durante 300 épocas. Sobre esa base se realiza un ajuste fino supervisado para la clasificación de siete clases meteorológicas.

Los datos de entrenamiento provienen de BDD100K, concretamente de las etiquetas de atributos meteorológicos por imagen, organizadas en el dataset `dronefreak/BDD100K-Weather-Classification` y evaluadas sobre la partición de test de 10.000 imágenes. La model card no detalla el número de tokens (no aplica), la composición exacta del split de entrenamiento ni si se emplearon técnicas de aumento de datos, regularización o ajuste de hiperparámetros específicos. El checkpoint `best.pt` conserva pesos EMA y metadatos de entrenamiento. No se documentan innovaciones técnicas adicionales más allá del propio diseño de RepViT y del preentrenamiento destilado.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Salida de probabilidades por clase mediante softmax, apta para umbralización y para descartar predicciones de baja confianza.
- Integración nativa con `timm` mediante `timm.create_model("hf-hub:dronefreak/bdd100k-weather-repvit_m2_3", pretrained=True)`, con `pretrained_cfg` que incluye tamaño de entrada, media/desviación y nombres de etiquetas.
- Inferencia sobre imágenes RGB individuales; el uso sobre vídeo requiere muestreo de fotogramas por parte del pipeline externo.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Etiquetado automático de condiciones meteorológicas en flotas de vehículos: procesar fotogramas de cámaras frontales para anotar automáticamente el clima y construir datasets de entrenamiento o auditorías de calidad, gracias al bajo coste por imagen de un modelo de 22,57 M de parámetros.
- Enrutamiento en sistemas ADAS: usar la predicción de clima para activar o desactivar funciones de asistencia (por ejemplo, limitar la velocidad recomendada o priorizar sensores alternativos cuando la clase predicha es rainy o snowy).
- Triaje de datos para percepción: filtrar grandes volúmenes de vídeo de conducción por condición meteorológica antes de entrenar detectores o segmentadores, de forma que se puedan construir subconjuntos balanceados por clima.
- Monitorización de condiciones en tiempo real en vehículos conectados: clasificar fotogramas a bordo con un modelo ligero y enviar agregados meteorológicos a una plataforma central para mapas de riesgo o planificación de rutas.
- Análisis retrospectivo de incidentes: clasificar secuencias de vídeo asociadas a eventos para determinar si la meteorología fue un factor contribuyente, apoyándose en la partición de test reproducible del toolkit.
- Validación de pipelines de datos BDD100K: usar el modelo y las métricas del toolkit como referencia para comparar nuevas arquitecturas o configuraciones de entrenamiento sobre la misma partición de test.
- Investigación en eficiencia computacional: servir como baseline ligero en estudios de destilación, cuantización o poda para clasificación de escenas de conducción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición de test (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 83,02 % |
| Top-5 accuracy | 99,85 % |
| Macro F1 | 65,46 % |
| Balanced accuracy | 64,33 % |
| Macro precision | 67,02 % |
| Macro recall | 64,33 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| clear | 90,47 % | 93,10 % | 91,77 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 68,30 % | 67,31 % | 67,80 % | 1239 |
| partly cloudy | 68,27 % | 65,58 % | 66,90 % | 738 |
| rainy | 86,79 % | 68,56 % | 76,61 % | 738 |
| snowy | 84,54 % | 77,50 % | 80,87 % | 769 |
| unknown | 70,76 % | 78,22 % | 74,30 % | 1157 |

Comparativa del model zoo del autor sobre la misma partición de test, ordenada por top-1:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 (este modelo) | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |
| EfficientFormerV2-S2 | 82,90 % | 65,50 % | 64,68 % | 66,98 % |
| EfficientViT-B0 | 82,79 % | 65,10 % | 63,00 % (dato truncado en la model card) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 para un único lote de una imagen; el modelo tiene 22,57 M de parámetros (unos 90 MB en FP32 y unos 45 MB en FP16).
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere aceleradores de gama alta.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para lotes pequeños, dado su tamaño reducido.
- Opciones de despliegue: `timm` con PyTorch es la vía documentada; también es viable exportar a ONNX o TorchScript para servir con TensorRT u ONNX Runtime. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor no publica mediciones de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo, todas evaluadas sobre la misma partición de test:

| Modelo | Parametros | Contexto | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RepViT-M2.3 (este modelo) | 22,57 M | no aplica | 83,02 % | 65,46 % | Apache-2.0 | Hugging Face (timm) |
| RepViT-M1.5 | no disponible en la información | no aplica | 83,19 % | 67,78 % | no disponible en la información | model zoo del autor |
| TinyViT-21M | no disponible en la información | no aplica | 83,90 % | 68,65 % | no disponible en la información | model zoo del autor |
| EfficientViT-B3 | no disponible en la información | no aplica | 83,51 % | 68,17 % | no disponible en la información | model zoo del autor |
| ConvNeXt-Atto | no disponible en la información | no aplica | 83,00 % | 67,44 % | no disponible en la información | model zoo del autor |

En términos de top-1, este checkpoint queda ligeramente por debajo de TinyViT-21M, EfficientViT-B3 y RepViT-M1.5, y muy cerca de ConvNeXt-Atto. En macro F1, varias alternativas lo superan, lo que sugiere que el equilibrio entre clases es mejorable. La ventaja principal del modelo es su licencia Apache-2.0 explícita y su integración directa con `timm`.

## Limitaciones y advertencias

- La clase foggy no se predice correctamente en ninguna de las 13 imágenes de test; debe considerarse no soportada en producción.
- El macro F1 (65,46 %) es notablemente inferior al top-1 (83,02 %), lo que indica un rendimiento desequilibrado entre clases; las clases minoritarias (partly cloudy, overcast) tienen F1 en torno al 67 %.
- Riesgo de sesgo hacia la clase clear, que concentra más de la mitad de las imágenes de test (5346 de 10.000) y obtiene un F1 de 91,77 %.
- El modelo solo clasifica condiciones meteorológicas; no detecta objetos, no segmenta y no genera texto. No debe usarse como componente único de percepción en conducción autónoma.
- No se documentan análisis de sesgo por geografía, hora del día, tipo de cámara o condiciones de iluminación; la generalización fuera de BDD100K no está validada.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de uso del dataset BDD100K original para aplicaciones comerciales.
- No se documentan requisitos de cuantización ni formatos alternativos de pesos; solo safetensors y el checkpoint `best.pt`.
- El modelo está pensado para imágenes RGB individuales; el comportamiento sobre vídeo depende del muestreo de fotogramas y no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-repvit_m2_3
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base RepViT-M2.3 en timm: https://huggingface.co/timm/repvit_m2_3.dist_300e_in1k
- Paper de RepViT (arXiv:2307.09283): https://arxiv.org/abs/2307.09283
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
