# fishfan14/convnext-tiny-sentinel2-continents

## Resumen

ConvNeXt-Tiny Sentinel-2 Continents es un clasificador de imágenes satelitales que predice el continente de origen de un tile Sentinel-2 RGB de aproximadamente 10,7 x 10,7 km. Lo desarrolla el usuario independiente fishfan14 y se distribuye a través de Hugging Face bajo licencia CC BY-SA 4.0. El modelo resuelve una tarea de geolocalización gruesa: dado un recorte de imagen de satélite, asigna una de seis clases (África, Asia, Europa, Norteamérica, Oceanía o Sudamérica).

Técnicamente es un fine-tuning de `timm/convnext_tiny.fb_in22k_ft_in1k`, una red convolucional ConvNeXt-Tiny preentrenada en ImageNet-22k y afinada en ImageNet-1k, con 27,8 millones de parámetros. Se ha reentrenado sobre el dataset `fishfan14/sentinel2-continents-3k` (3000 tiles por continente, derivados de Major TOM Core-S2L2A) y alcanza un 83,5 % de accuracy en un conjunto de test separado por bloques de rejilla de 5° x 5°, lo que evita fuga de información geográfica entre train y test.

Su relevancia es práctica: demuestra que un modelo convolucional pequeño (0,4 GB de repo, ~28 M de parámetros) puede resolver una tarea de reconocimiento geográfico global con precisión razonable y desplegarse en CPU o GPU de consumo, sin necesidad de modelos multimodales grandes. Es útil como componente de triaje, filtrado o enriquecimiento de metadatos en pipelines de teledetección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN pura, variante del transformer ConvNeXt con bloques convolucionales depthwise) |
| Parametros totales | 27.824.742 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 px) |
| Tipos de cuantizacion | safetensors fp32/fp16; exportación ONNX disponible; cuantización int8 no documentada |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin entrada de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `convnext_tiny.fb_in22k_ft_in1k`, una ConvNeXt-Tiny con 27,8 M de parámetros preentrenada en ImageNet-22k y afinada en ImageNet-1k. Sobre esa base se sustituye la cabeza de clasificación por una de 6 clases y se reentrena con entrada de 224 x 224 (el tile completo se redimensiona, sin recorte). El entrenamiento usa 15 épocas (la primera solo con la cabeza congelada), AdamW con weight decay 0,05, learning rate 1e-4 para el backbone y 1e-3 para la cabeza, scheduler coseno, label smoothing 0,1, drop path 0,1, batch 64 y precisión fp16. La aumentación se limita a rotaciones aleatorias de 90°, volteos y variaciones de brillo y contraste de ±10 %. El checkpoint se selecciona por accuracy de validación.

Los datos proceden de miniaturas RGB de Major TOM Core-S2L2A, con 3000 tiles por continente (14402 de train, 1618 de validación, 1979 de test), filtrados por cobertura de nubes inferior al 10 %, escenas de verano fuera del trópico, sin nada por encima de 66° de latitud y sin Groenlandia. La etiqueta de continente se asigna con fronteras de Natural Earth (Rusia al este de 60° E se considera Asia). La partición train/val/test se hace por bloques de rejilla de 5° x 5°, de modo que los tiles de test provienen de zonas geográficas no vistas durante el entrenamiento.

## Capacidades

- Clasificación de imágenes satelitales Sentinel-2 RGB en seis continentes (África, Asia, Europa, Norteamérica, Oceanía, Sudamérica).
- Predicción de probabilidades por clase (softmax sobre 6 logits), apta para umbrales de confianza y descarte.
- Funciona con tiles de aproximadamente 10 km de terreno, escenas de verano y sin nubes.
- Inferencia rápida en CPU y GPU de consumo por su tamaño reducido.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni entrada de texto.
- No tiene capacidades multilingües ni de generación; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Triaje de catálogos de imágenes satelitales: etiquetar automáticamente tiles Sentinel-2 por continente para organizar y filtrar grandes archivos antes de un análisis más costoso.
- Enriquecimiento de metadatos en pipelines de teledetección: añadir la etiqueta de continente a cada tile como campo auxiliar que facilite búsquedas y particiones posteriores.
- Detección de inconsistencias en metadatos: si un tile etiquetado como "Europa" obtiene una predicción de alta confianza para "Asia", se puede marcar para revisión manual.
- Prefiltrado geográfico en modelos de visión mayores: usar la salida del clasificador para restringir el espacio de búsqueda de un modelo de geolocalización más preciso y caro.
- Clasificación en entornos con recursos limitados: al ser un modelo de ~28 M de parámetros, se puede ejecutar en CPU o en GPU de consumo dentro de un contenedor ligero para procesar lotes de tiles.
- Prototipado e investigación en teledetección: servir como baseline reproducible para experimentos de clasificación geográfica con ConvNeXt-Tiny y el dataset público asociado.
- Validación de calidad de datos: detectar tiles que no cumplen las condiciones de entrenamiento (por ejemplo, exceso de nubes o recortes incompletos) a partir de la caída de confianza en la predicción.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. El conjunto de test tiene 1979 tiles y la partición es por bloques de rejilla de 5° x 5°.

| Conjunto de evaluacion | Accuracy |
|---|---|
| test | 83,5 % (IC bootstrap 95 %: 81,8 %-85,2 %) |
| test con colores mas fuertes | 76,4 % |
| test con sharpen | 78,9 % |
| test con recorte al 70 % (~7,5 km) | 82,0 % |
| test con JPEG q60 | 51,3 % |
| test con colores + sharpen + recorte | 74,9 % |

El autor indica que probó ConvNeXt-S con la misma configuración y obtuvo el mismo 83,5 % en test, sin ganancia real por duplicar el tamaño. La versión v1, entrenada sobre 1000 tiles por continente, alcanzó un 78,4 % en su propio conjunto de test (no comparable directamente con v2 porque los conjuntos de test difieren).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para una sola imagen; en torno a 100-200 MB de pesos en fp16 y ~110 MB en fp32, más activaciones mínimas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100, H100, aunque el modelo es tan pequeño que la GPU no es imprescindible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: `timm` con PyTorch (referencia oficial), ONNX Runtime (hay exportación ONNX en el repo), TorchScript y contenedores ligeros. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Accuracy reportada | Licencia |
|---|---|---|---|---|---|
| fishfan14/convnext-tiny-sentinel2-continents | 27,8 M | 224 x 224 RGB | 6 continentes | 83,5 % (test) | CC BY-SA 4.0 |
| fishfan14/convnext-tiny-sentinel2-continents-robust | no disponible | 224 x 224 RGB | 6 continentes | no disponible (entrenado con aumentación más agresiva y dataset antiguo) | CC BY-SA 4.0 |
| ConvNeXt-S (misma configuración, según el autor) | ~50 M (aprox.) | 224 x 224 RGB | 6 continentes | 83,5 % (test) | no disponible |
| timm/convnext_tiny.fb_in22k_ft_in1k (base) | 27,8 M | 224 x 224 RGB | 1000 clases ImageNet | no aplica a esta tarea | Apache 2.0 (modelo base) |

No se dispone de comparación con otros clasificadores de continentes sobre Sentinel-2 en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con miniaturas de Major TOM; otras fuentes de imagen (distinta resolución, composición de color o procesado) degradan la accuracy.
- La compresión JPEG penaliza mucho: 51,3 % con calidad 60 frente a 83,5 % en PNG. Se recomienda usar PNG.
- Espera aproximadamente 10 km de terreno, escenas de verano y tierra sin nubes; fuera de esas condiciones la fiabilidad baja.
- Solo una ejecución de entrenamiento y hiperparámetros ajustados de forma aproximada; no hay búsqueda sistemática documentada.
- El cambio de colores, el sharpen y el recorte reducen la accuracy (76,4 %, 78,9 % y 82,0 % respectivamente), lo que refleja sensibilidad al preprocesado.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí de predicciones erróneas con alta confianza en tiles atípicos.
- Sesgos geográficos: excluye Groenlandia, zonas por encima de 66° de latitud y escenas no estivales; el reparto de Rusia al este de 60° E como Asia es una decisión de etiquetado que puede no coincidir con otras convenciones.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia. Contiene datos Copernicus Sentinel modificados vía Major TOM.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishfan14/convnext-tiny-sentinel2-continents
- Versión robusta: https://huggingface.co/fishfan14/convnext-tiny-sentinel2-continents-robust
- Dataset de entrenamiento: https://huggingface.co/datasets/fishfan14/sentinel2-continents-3k
- Dataset anterior (v1): https://huggingface.co/datasets/fishfan14/sentinel2-continents
- Dataset fuente Major TOM Core-S2L2A: https://huggingface.co/datasets/Major-TOM/Core-S2L2A
- Modelo base: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
