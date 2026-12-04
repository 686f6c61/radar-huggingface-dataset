# gatheluck/dinov3-7b-nyuv2-lora

## Resumen

DINOv3-7B LoRA para profundidad métrica en NYUv2 es un conjunto de adaptadores LoRA publicados por el equipo Vision Model Baselines del proyecto gatheluck, pensados como referencia reproducible dentro del estudio *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo de lenguaje: es un cabezal de estimación de profundidad (depth head) más adaptadores de atención entrenados sobre el encoder congelado DINOv3 ViT-7B de Meta, con el objetivo de predecir mapas de profundidad métrica a partir de imágenes RGB de interiores.

El paquete contiene tres checkpoints finales, uno por semilla (0, 1 y 2), cada uno entrenado durante 30 épocas sobre el dataset NYU Depth Dataset V2. Cada fichero BF16 incluye 320 tensores LoRA sin fusionar distribuidos en las proyecciones de query, key, value y output de los 40 bloques del transformer, además del cabezal de profundidad entrenado. El rango y el alpha de LoRA son ambos 16.

Su relevancia es metodológica más que de producto: sirve como línea base pública y verificable para tareas de adaptación visual con encoders de gran tamaño, y documenta explícitamente el protocolo de carga (el estado entrenable no es un encoder completo, hay que descargar por separado los pesos congelados de Meta en una revisión concreta). El repositorio pesa 0,1 GB y no incluye ni los pesos base ni el dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (DINOv3 ViT-7B/16) con adaptadores LoRA en atención y cabezal de profundidad |
| Parámetros totales | No disponible (el paquete solo contiene el estado entrenable: LoRA + depth head) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada nativa 224 × 224 RGB, parches de 14 × 14) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (un fichero por semilla: `weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de Meta con parches de 16 × 16 y aproximadamente 7 000 millones de parámetros, preentrenado con el objetivo DINOv3 sobre el corpus LVD-1689M. Sobre ese encoder congelado se añaden adaptadores LoRA de rango 16 y alpha 16 en las proyecciones de query, key, value y output de los 40 bloques del transformer (320 tensores en total), junto con un cabezal de profundidad entrenado desde cero (peso y sesgo).

El entrenamiento se realizó sobre NYU Depth Dataset V2 (interiores con ground truth RGB-D), con 30 épocas por semilla y tres semillas independientes para medir variabilidad. No se documenta en la información disponible el número de tokens vistos, la composición exacta del dataset, el optimizador ni si hubo técnicas de regularización adicionales. La innovación destacable es de ingeniería: los adaptadores se distribuyen sin fusionar y se cargan copiando valores en el modelo nativo, con verificación byte a byte de los tensores y comprobación de que las predicciones crudas coinciden píxel a píxel (50 176 píxeles en tres imágenes reales por semilla).

## Capacidades

- Estimación de profundidad métrica monocular a partir de una sola imagen RGB de interiores.
- Predicción de mapas de profundidad en metros, evaluada con RMSE sin alinear y con RMSE alineado por mediana por imagen.
- Integración con el encoder DINOv3 ViT-7B/16 congelado en la revisión `b80367753773648a6793235ab9c65cdbb029506f`.
- Adaptación ligera (LoRA) que permite reutilizar el encoder base para una tarea densa concreta sin reentrenarlo.
- Tres variantes por semilla para análisis de estabilidad y ensembles sencillos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de una foto RGB se obtiene un mapa de profundidad métrica que, combinado con la calibración de cámara, permite generar nubes de puntos para modelado de escenas.
- Navegación de robots móviles en interiores: el modelo proporciona profundidad densa por píxel a 224 × 224, útil para evitación de obstáculos en pasillos y habitaciones.
- Realidad aumentada: inserción de objetos virtuales con oclusión coherente usando la profundidad estimada de la escena capturada por la cámara del dispositivo.
- Línea base de investigación: comparación reproducible de métodos de adaptación (LoRA frente a fine-tuning completo u otras alternativas) sobre DINOv3 en tareas densas, con tres semillas y métricas publicadas.
- Preprocesado para segmentación semántica de interiores: la profundidad estimada puede usarse como canal adicional de entrada o como señal auxiliar en pipelines de segmentación sobre NYUv2.
- Generación de datos sintéticos y aumentación: convertir imágenes RGB de interiores en pares RGB-D aproximados para entrenar otros modelos cuando no hay sensor de profundidad.
- Evaluación de robustez de encoders visuales: medir cómo se comporta un ViT de 7B con adaptadores de bajo rango en una tarea de regresión densa y con qué varianza entre semillas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 654 imágenes del test original de NYUv2 (menor es mejor):

| Semilla | RMSE sin alinear (m) | RMSE alineado por mediana (m) |
|---|---:|---:|
| 0 | 0,3983 | 0,3854 |
| 1 | 0,3935 | 0,3812 |
| 2 | 0,3966 | 0,3860 |

La verificación del paquete confirmó que la carga independiente preserva todos los bytes de los tensores y que el modelo nativo y el empaquetado producen predicciones crudas idénticas en los 50 176 píxeles de tres imágenes de test por semilla. Esa comprobación no repitió la evaluación completa. No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- El paquete de adaptadores ocupa 0,1 GB, pero la inferencia requiere cargar el encoder DINOv3 ViT-7B/16 completo (aproximadamente 7 000 millones de parámetros), lo que en BF16 supone del orden de 14 GB solo para pesos, más activaciones y el cabezal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con batch pequeño; en GPUs de 16 GB haría falta cuantización o descarga parcial, no documentada en la información disponible.
- No cabe en GPUs de consumo de gama baja; en una RTX 4090 es viable con batch 1 y resolución nativa 224 × 224.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` sobre el modelo nativo de Meta, tal como indica la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3-7B LoRA NYUv2 (este) | Base ~7B + LoRA r=16 | 224 × 224 RGB | Profundidad métrica | DINOv3 License | Hugging Face, 3 semillas |
| DINOv3 ViT-7B/16 base (Meta) | ~7B | 224 × 224 (parches 16) | Representaciones visuales genéricas | DINOv3 License | Hugging Face |
| Otros baselines de profundidad monocular | No disponible | No disponible | Profundidad monocular | No disponible | No disponible |

No se dispone en la información proporcionada de resultados numéricos de modelos alternativos de profundidad monocular (por ejemplo, familias tipo Depth Anything o MiDaS) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El estado entrenable no es un encoder completo: es obligatorio descargar los pesos congelados de Meta en la revisión indicada y construir el modelo nativo antes de cargar los adaptadores.
- Entrenado exclusivamente sobre NYUv2 (interiores), por lo que la generalización a escenas exteriores, nocturnas o con geometrías muy distintas no está validada.
- La resolución nativa es 224 × 224 con rejilla de parches 14 × 14; usarlo fuera de esa geometría requiere remuestreo y puede degradar la precisión.
- Riesgo de alucinación geométrica: en superficies reflectantes, transparentes o con poca textura la profundidad estimada puede ser incoherente.
- Sesgos derivados del dataset: predominio de interiores domésticos y oficinas de una región geográfica concreta; posibles sesgos de composición y de iluminación.
- Licencia DINOv3 License: incluye condiciones de uso y redistribución que deben revisarse antes de un uso comercial; no es una licencia permisiva estándar.
- No incluye el dataset ni las implementaciones upstream; la reproducibilidad depende del código del proyecto en GitHub.
- Solo tres semillas y una única evaluación de test; la varianza entre semillas (RMSE entre 0,3935 y 0,3983) debe tenerse en cuenta al comparar con otros métodos.
- No apto para tareas de lenguaje, agentes o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-lora
- Modelo base DINOv3 ViT-7B/16: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Revisión concreta del modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m/tree/b80367753773648a6793235ab9c65cdbb029506f
- Proyecto y resultados: https://gatheluck.github.io/VisionModelBaselines/
- Código y protocolo: https://github.com/gatheluck/VisionModelBaselines
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Configuración y checksums: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-lora/blob/main/task_config.json
- Licencia: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-lora/blob/main/LICENSE
- NOTICE: https://huggingface.co/gatheluck/dinov3-7b-nyuv2-lora/blob/main/NOTICE
