# egyx/hydroflow-water-segmentation

## Resumen

HydroFlow es un modelo de segmentación semántica binaria de agua superficial a partir de imágenes multiespectrales Sentinel-2 de 12 bandas. Lo desarrolla el autor independiente egyx (repositorio GitHub de markegyptian55-cloud) y se publica en Hugging Face bajo licencia MIT. Resuelve un problema clásico de teledetección: extraer la máscara de agua de una escena satelital de forma precisa y desplegable en producción, incluyendo navegador y dispositivos edge.

Técnicamente es una U-Net con backbone ResNet-34 preentrenado en ImageNet y adaptado a 12 canales de entrada espectrales, con 24,46 millones de parámetros. Alcanza un IoU global de píxel del 81,66% y un F1 de 89,91% sobre 62 escenas de validación estrictamente no vistas (1.015.808 píxeles). Se distribuye en tres formatos: pesos PyTorch, ONNX FP32 y ONNX INT8 (24,6 MB), este último pensado para inferencia en CPU y navegador.

Su relevancia actual radica en la combinación de precisión competitiva con un empaquetado de despliegue completo (API en Render, plataforma web en GitHub Pages, modelos cuantizados) y en un benchmark comparativo reproducible de seis configuraciones que aísla el efecto del preentrenamiento y del número de bandas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-34 (segmentation-models-pytorch) |
| Parametros totales | 24,46 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada por parche/imagen) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 dinámica (ONNX); pesos PyTorch en FP32 |
| Idiomas soportados | no disponible (la model card declara `en` para documentación; la tarea es de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (.pth), ONNX FP32, ONNX INT8 |
| Canales de entrada | 12 bandas Sentinel-2 |
| Tarea | Segmentación binaria de agua (image-segmentation) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es una U-Net encoder-decoder con backbone ResNet-34 preentrenado en ImageNet, adaptada para aceptar 12 canales espectrales en lugar de los 3 canales RGB originales. El modelo se entrena con transferencia desde el backbone preentrenado, lo que según el benchmark del autor aporta la mayor parte de la mejora: la misma U-Net entrenada desde cero con 12 bandas obtiene 73,33% de IoU frente al 81,66% de la versión con transferencia, una diferencia de más de 8 puntos con el mismo número de bandas.

El conjunto de datos es propio ("custom" en los metadatos) y la model card lo describe como Sentinel-2 Multispectral Water Dataset. La evaluación se realiza sobre 62 escenas de validación estrictamente no vistas, con un total de 1.015.808 píxeles. La model card menciona además un conjunto de seis notebooks de reproducibilidad en Kaggle (EDA, entrenamiento desde cero, ablación, flow matching y transfer learning), aunque no se detalla el número de tokens ni la composición exacta del dataset. No se documenta uso de RLHF/DPO, algo esperable en un modelo de segmentación.

Como innovaciones destacables, el proyecto incluye calibración física min-max de las bandas Sentinel-2 en `config.json`, un benchmark de ablación de 6 configuraciones y una variante INT8 con una caída de solo 0,03% de IoU y 75% de ahorro de memoria, con 44 ms de latencia en CPU.

## Capacidades

- Segmentación binaria de agua superficial sobre imágenes Sentinel-2 de 12 bandas.
- Extracción de máscaras a resolución de píxel con salida de mapa de probabilidad.
- Inferencia por lotes dinámicos en ONNX Runtime (CPU, CUDA, TensorRT).
- Inferencia en navegador mediante el modelo INT8 (24,6 MB).
- Endpoint de inferencia en la nube (`/predict` y `/predict_geo`) sobre Render.
- Cálculo de índices auxiliares como NDWI en el dashboard del proyecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Monitorización de masas de agua continentales: procesar tiles Sentinel-2 periódicamente para generar series temporales de superficie de embalses y lagos, aprovechando el IoU de 81,66% sobre escenas no vistas.
- Detección de inundaciones: desplegar el ONNX INT8 en un servicio de CPU para clasificar escenas de emergencia en minutos, con 44 ms de latencia por inferencia y sin necesidad de GPU.
- Análisis costero y de deltas: usar las 12 bandas (incluidas SWIR y NIR) para separar agua de superficies húmedas y turbias, donde los índices clásicos tipo NDWI fallan con frecuencia.
- Aplicaciones web de exploración geoespacial: integrar el modelo INT8 en el navegador para que un usuario suba un raster y obtenga la máscara de agua sin enviar datos a un servidor.
- Agricultura y gestión de regadíos: cuantificar láminas de agua en canales y balsas a partir de imágenes multiespectrales de alta frecuencia.
- Investigación reproducible en teledetección: reutilizar los pesos PyTorch con `segmentation-models-pytorch` como línea base para fine-tuning sobre regiones o sensores propios.
- Validación cruzada de productos de agua existentes: usar las máscaras del modelo como referencia independiente para auditar datasets globales de superficie de agua.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 62 escenas de validación no vistas y 1.015.808 píxeles:

| Experimento | Backbone | Bandas | Params | IoU global | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|
| W1-Scratch-12ch | U-Net desde cero | 12 | 7,77 M | 73,33% | 86,85% | 82,50% | 84,62% |
| W1-Scratch-6ch | U-Net desde cero | 6 | 7,76 M | 64,92% | 84,81% | 73,47% | 78,73% |
| W2-Pretrained-ResNet34-12ch | ResNet-34 | 12 | 24,46 M | 81,66% | 91,48% | 88,39% | 89,91% |
| W2-Pretrained-ResNet34-6ch | ResNet-34 | 6 | 24,46 M | 79,80% | 91,83% | 85,89% | 88,75% |
| W2-Pretrained-EffNetB0-12ch | EfficientNet-B0 | 12 | 6,25 M | 76,56% | 86,73% | 86,72% | 86,72% |
| W2-Pretrained-EffNetB0-6ch | EfficientNet-B0 | 6 | 6,25 M | no disponible en el extracto | no disponible | no disponible | no disponible |

La model card menciona además un pico de validación de 82,10% de IoU. El checkpoint INT8 conserva el rendimiento con una caída de 0,03% de IoU y 75% de ahorro de memoria.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32 por imagen; el modelo INT8 requiere aproximadamente 25 MB de pesos y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente (RTX 3050, T4, L4); para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en cualquier GPU de consumo, e incluso en navegador y dispositivos edge con el ONNX INT8.
- Despliegue: ONNX Runtime (CPU/CUDA/TensorRT), PyTorch con `segmentation-models-pytorch`, y el backend propio en Render. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 44 ms por inferencia en CPU con el modelo INT8 (dato del autor). Throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Entrada | IoU declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HydroFlow (ResNet-34, 12ch) | U-Net + ResNet-34 | 24,46 M | 12 bandas Sentinel-2 | 81,66% | MIT | Hugging Face, ONNX, PyTorch |
| HydroFlow (EfficientNet-B0, 12ch) | U-Net + EfficientNet-B0 | 6,25 M | 12 bandas Sentinel-2 | 76,56% | MIT | mismo repo |
| HydroFlow (scratch, 12ch) | U-Net desde cero | 7,77 M | 12 bandas Sentinel-2 | 73,33% | MIT | mismo repo |
| Alternativas externas (p. ej. modelos de water segmentation en HF) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del propio proyecto porque la información proporcionada no incluye modelos de terceros comparables con métricas verificables.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como no verificados; no hay evaluación independiente.
- El dataset de entrenamiento es propio y no se documenta su composición, cobertura geográfica ni balance de clases, lo que impide estimar sesgos regionales.
- Riesgo de falsos positivos en superficies con firma espectral similar al agua (sombras de nubes, nieve, superficies asfaltadas húmedas) y de falsos negativos en agua turbia o con vegetación flotante.
- Solo segmenta agua binaria; no distingue tipos de masa de agua ni proporciona profundidad o calidad.
- Depende de la calibración min-max física de las bandas Sentinel-2 incluida en `config.json`; entradas de otros sensores requieren recalibración.
- La licencia MIT permite uso comercial, pero no hay garantías ni soporte del autor.
- El backend público en Render puede tener arranque en frío y límites de recursos; para producción conviene desplegar el ONNX propio.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egyx/hydroflow-water-segmentation
- Repositorio GitHub: https://github.com/markegyptian55-cloud/HydroFlow-12Channel-Water-Segmentation
- Plataforma web: https://markegyptian55-cloud.github.io/HydroFlow-12Channel-Water-Segmentation/
- Dashboard de analítica: https://markegyptian55-cloud.github.io/HydroFlow-12Channel-Water-Segmentation/dashboard.html
- API en Render: https://hydroflow-backend-t7f9.onrender.com/health
- Colección de notebooks en Kaggle: https://www.kaggle.com/work/collections/19309568
