# AlmostNobody/jezero-3.5M-v2

## Resumen

Jezero 3.5M v2 es un modelo de segmentación semántica de imágenes de terreno marciano desarrollado por AlmostNobody (autor independiente) y publicado en Hugging Face. Se trata de una U-Net entrenada desde cero (arquitectura `mars_unet`, denominada `MarsUNet` en el código) con 3.771.804 parámetros, orientada a la clasificación de píxeles en categorías de terreno relevante para la navegación de rovers: suelo (soil), roca madre (bedrock), arena (sand) y rocas grandes (big rock).

El modelo se entrenó sobre la práctica totalidad del conjunto de datos AI4Mars etiquetado (~16.000 imágenes) y se evaluó sobre la partición `test_min3` validada por expertos. Su relevancia radica en que mejora de forma sustancial a la versión anterior del mismo autor (jezero-2.4m): el mean IoU pasa de 0,751 a 0,815 y la precisión por píxel de 92,8 % a 96,7 %, con un salto especialmente notable en la detección de arena (IoU de 0,810 a 0,910), que es el principal riesgo de deslizamiento y hundimiento para un vehículo en Marte.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto. Es un modelo de visión por computador para análisis de terreno, con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarsUNet (U-Net, anchos 40/80/160/240) |
| Parametros totales | 3.771.804 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo con librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional entrenada desde cero, con anchos de canal 40, 80, 160 y 240 en los distintos niveles del encoder/decoder. La tarea es segmentación semántica por píxel sobre imágenes de superficie marciana, con cuatro clases de terreno: soil, bedrock, sand y big rock.

El entrenamiento se realizó sobre el conjunto AI4Mars completo (~16.000 imágenes etiquetadas por científicos ciudadanos a través de Zooniverse), lo que supone aproximadamente cinco veces más datos que la versión v1, que usó un subconjunto de 3.000 imágenes. La función de pérdida combina entropía cruzada con Dice loss (peso 1,0 en esta versión; el autor sugiere probar 1,1 o 1,2 en experimentos futuros). La evaluación se hizo sobre la partición `test_min3`, validada por expertos. No se dispone de información sobre número de épocas, tamaño de lote, aumentos de datos ni hardware de entrenamiento.

## Capacidades

- Segmentación semántica de imágenes de terreno marciano en cuatro clases: soil, bedrock, sand y big rock.
- Clasificación a nivel de píxel con métricas de IoU por clase y precisión global.
- Inferencia sobre imágenes individuales mediante la función `predict()` incluida en `modeling_jezero.py`, con normalización estándar de ImageNet.
- Diseñado para análisis de transitabilidad (traversability) en robótica: rovers y robots cuadrúpedos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general fuera del dominio marciano, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Planificación de rutas para rovers: el modelo etiqueta arena, rocas y suelo en cada imagen, y un planificador de trayectorias puede usar esas máscaras para evitar zonas de hundimiento o colisión. El IoU de 0,910 en arena lo hace directamente útil para este fin.
- Robots cuadrúpedos de exploración: integrado en el bucle de percepción, permite al robot ajustar la marcha o rodear obstáculos según la clase de terreno detectada en tiempo real.
- Análisis offline de imágenes de Curiosity (Gale crater) y de misiones tipo Perseverance (Jezero): el modelo procesa archivos de imagen y genera mapas de terreno para estudios geológicos o de navegación.
- Etiquetado asistido de nuevos datasets: las máscaras predichas pueden servir como preetiquetado para científicos ciudadanos en Zooniverse, reduciendo el esfuerzo manual.
- Validación de pipelines de percepción: al ser un modelo pequeño (3,77 M de parámetros) y con métricas publicadas por clase, sirve como referencia reproducible para comparar arquitecturas de segmentación en el dominio AI4Mars.
- Simulación y entornos sintéticos: las máscaras de terreno pueden alimentar simuladores de física de rovers para generar condiciones de fricción y deslizamiento realistas.
- Investigación educativa: el modelo es entrenable y ejecutable en hardware modesto, lo que lo hace adecuado para reproducir experimentos de segmentación desde cero.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la partición `test_min3` (validada por expertos), comparados con su versión anterior:

| Metrica | Jezero v1 (2,4 M) | Jezero v2 (3,77 M) | Delta |
|---|---:|---:|---:|
| mean IoU | 0,751 | 0,815 | +0,064 |
| Pixel Accuracy | 92,8 % | 96,7 % | +3,9 % |
| Soil IoU | 0,889 | 0,960 | +0,071 |
| Bedrock IoU | 0,881 | 0,910 | +0,029 |
| Sand IoU | 0,810 | 0,910 | +0,100 |
| Big Rock IoU | 0,422 | 0,480 | +0,058 |
| Datos de entrenamiento | subconjunto de 3.000 imágenes | ~16.000 imágenes etiquetadas | 5x |

No se han publicado resultados de benchmarks frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 3,77 M de parámetros en float32 los pesos ocupan unos 15 MB; las activaciones de una U-Net de estos anchos sobre imágenes de tamaño habitual (cientos de píxeles de lado) dominan el consumo, pero siguen siendo muy bajos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para lotes pequeños.
- Cabe en cualquier GPU consumer y en placas integradas con soporte CUDA o incluso en CPU.
- Opciones de despliegue: PyTorch nativo con `modeling_jezero.py` y `safetensors.torch.load_file`; exportación a ONNX o TorchScript no documentada pero viable; no hay soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | mean IoU | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Jezero 3.5M v2 | 3,77 M | Segmentación de terreno marciano (4 clases) | 0,815 | MIT | Hugging Face |
| Jezero 2.4M (v1) | 2,4 M | Segmentación de terreno marciano (4 clases) | 0,751 | MIT | Hugging Face |
| Jezero v1.5 | no disponible | Segmentación de terreno marciano | no disponible (rechazado por el autor) | no disponible | No publicado |

No se dispone de información sobre otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La detección de rocas grandes (Big Rock IoU 0,480) sigue siendo el punto débil del modelo; el autor reconoce explícitamente que no ha logrado resolverlo.
- Riesgo de alucinación de rocas en el horizonte si se fuerza el entrenamiento con protocolos inadecuados, como ocurrió en la versión v1.5 rechazada.
- El modelo está especializado exclusivamente en imágenes de superficie marciana del dataset AI4Mars; su rendimiento fuera de ese dominio (otras misiones, otros planetas, imágenes terrestres) no está evaluado.
- No se han publicado métricas de calibración, robustez a cambios de iluminación o a imágenes fuera de distribución.
- El conjunto de evaluación `test_min3` es una partición concreta validada por expertos; los resultados no son directamente comparables con los de otros trabajos que usen particiones distintas de AI4Mars.
- Licencia MIT para código y pesos, y CC0 para el dataset; no hay restricciones conocidas para uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo con 45 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/jezero-3.5M-v2
- Versión anterior (v1): https://huggingface.co/AlmostNobody/jezero-2.4m
- Dataset AI4Mars utilizado: https://huggingface.co/datasets/hassanjbara/AI4MARS
- Proyecto AI4Mars (Zooniverse): no disponible en la información proporcionada
- Paper o blog técnico del autor: no disponible en la información proporcionada
