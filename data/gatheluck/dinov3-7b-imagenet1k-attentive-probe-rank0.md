# gatheluck/dinov3-7b-imagenet1k-attentive-probe-rank0

## Resumen

`gatheluck/dinov3-7b-imagenet1k-attentive-probe-rank0` es un conjunto de cabezales de clasificación (attentive probes) entrenados sobre el backbone DINOv3 ViT-7B/16 de Meta para la tarea de clasificación de imágenes en ImageNet-1K. No es un modelo generativo ni un modelo de lenguaje: es un artefacto de evaluación que implementa una sonda de atención sobre las representaciones congeladas del backbone, con el objetivo de medir la calidad de dichas representaciones en una tarea de clasificación estándar.

El paquete lo publica el usuario gatheluck como material de reproducibilidad para el artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente para la Figura 3. Incluye tres ficheros de pesos (uno por semilla: 0, 1 y 2) que corresponden únicamente al rank 0 de una ejecución distribuida de ocho ranks. Este detalle es crítico: la puntuación publicada (en torno al 87,8 % de top-1) es la media de los ocho ranks y no puede atribuirse al checkpoint individual incluido en este repositorio.

El repositorio pesa 0,1 GB, contiene los tensores serializados de la sonda en float32 y requiere descargar por separado el backbone oficial de Meta (ViT-7B/16 preentrenado con LVD-1689M). Es relevante para investigadores que quieran reproducir baselines de visión o auditar la metodología de evaluación, no para despliegues de producción de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Attentive probe sobre backbone ViT-7B/16 (DINOv3); proyección 4096→512, 32 queries aprendidas, 1 bloque de cross-attention de 8 cabezas con feed-forward, mean pooling y clasificador lineal de 1000 clases |
| Parametros totales | No disponible para la sonda; el backbone DINOv3 ViT-7B/16 tiene aproximadamente 7.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada 224 × 224 tras resize de lado corto a 256 y center crop |
| Tipos de cuantizacion | No disponible; los tensores de la sonda se serializan en float32 y el backbone opera en bfloat16 |
| Idiomas soportados | No aplica (visión); no disponibles |
| Licencia | DINOv3 License (license_name: dinov3, license: other), con restricciones de uso |
| Formato de pesos | safetensors (19 tensores por fichero, uno por semilla) |

## Arquitectura y entrenamiento

La sonda es un módulo de atención ligero que se aplica sobre los tokens de parche finales del backbone DINOv3 ViT-7B/16, excluyendo los tokens CLS y de registro. La secuencia de operaciones es: proyección lineal de 4096 a 512 dimensiones, 32 queries aprendidas, un único bloque de cross-attention con 8 cabezas y capa feed-forward, mean pooling sobre las queries y un clasificador lineal de 1.000 clases. El backbone permanece congelado durante todo el proceso; solo se entrenan los parámetros de la sonda.

El entrenamiento se realizó durante 100 épocas (500.400 pasos de optimizador) sobre ImageNet-1K, con inicialización dependiente del rank para las queries y el reader, y promedio de gradientes entre los ocho ranks de la ejecución distribuida. Solo se publica el rank 0 de cada semilla; los otros siete readers por semilla no están incluidos. La validación original se ejecutó con autocast bfloat16 en GPU sobre el split de 50.000 imágenes. El paquete incluye una comprobación de exportación con tres imágenes reales por semilla que dio logits idénticos entre el checkpoint final y el reexportado, pero no se repitió el split completo para este paquete.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K mediante sonda de atención sobre representaciones DINOv3.
- Extracción de características visuales de alta calidad a través del backbone subyacente (no incluido en el repositorio).
- Evaluación de baselines de representación visual: la sonda sirve para medir la linealidad y separabilidad de las features del backbone.
- Reproducibilidad de experimentos: tres semillas con hashes SHA-256 publicados para verificación de integridad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No soporta entrada multimodal texto-imagen ni tareas de visión-lenguaje.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Reproducción de baselines académicos: cargar el backbone oficial de Meta y la sonda de una semilla concreta para verificar el top-1 reportado en el artículo, usando la normalización de ImageNet y el orden de clases ImageFolder indicados en la model card.
- Auditoría metodológica de evaluaciones multi-rank: inspeccionar cómo se distribuye el rendimiento entre semillas y documentar la diferencia entre el checkpoint individual (rank 0) y la media de ocho ranks.
- Evaluación de representaciones visuales: usar la sonda como test de separabilidad lineal de las features DINOv3 en un dominio concreto, sustituyendo el clasificador por uno adaptado al dataset propio.
- Docencia e investigación en visión por computador: ejemplo práctico de attentive probing sobre un backbone congelado de gran escala, con protocolo de entrenamiento y exportación documentados.
- Verificación de integridad de artefactos: comprobar los hashes SHA-256 de los ficheros safetensors antes de integrarlos en pipelines de evaluación.
- Punto de partida para fine-tuning de cabezales: reutilizar la arquitectura de la sonda (proyección, queries, cross-attention) como plantilla para tareas de clasificación en otros datasets.
- Comparación de backbones: ejecutar la misma sonda sobre distintos backbones para aislar la contribución de las representaciones al rendimiento final.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de validación de ImageNet-1K (50.000 imágenes), media de ocho ranks:

| Semilla | Top-1 medio 8 ranks (%) | Fichero |
|---|---:|---|
| 0 | 87,80250 | seed-0.safetensors |
| 1 | 87,82075 | seed-1.safetensors |
| 2 | 87,82525 | seed-2.safetensors |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. No se proporcionan métricas por rank individual ni desviaciones estándar entre ranks.

## Requisitos de hardware

- VRAM estimada para la sonda: inferior a 1 GB en float32 (0,1 GB de repositorio); el coste real lo determina el backbone.
- Backbone DINOv3 ViT-7B/16: requiere aproximadamente 14 GB en bfloat16 solo para pesos, más activaciones; se recomienda GPU con 24 GB o más.
- GPU recomendadas: A100 (40/80 GB) o H100 para el backbone completo con batches moderados; RTX 4090 (24 GB) puede alojar el backbone en bfloat16 con batch pequeño.
- No cabe en GPUs de consumo con menos de 16 GB sin cuantización o descarga parcial de capas.
- Opciones de despliegue: PyTorch con safetensors y el código de referencia del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a visión en este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros backbone | Contexto / entrada | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (sonda sobre DINOv3 ViT-7B/16) | ~7B (backbone) | 224 × 224 | 87,80–87,83 % (media 8 ranks) | DINOv3 License | Hugging Face, requiere backbone aparte |
| DINOv3 ViT-7B/16 (backbone oficial) | ~7B | 224 × 224 | No disponible en esta información | DINOv3 License | Hugging Face (facebook) |
| Sondas lineales sobre DINOv2 ViT-g/14 | ~1,1B | 224 × 224 | No disponible en esta información | Apache 2.0 / licencia DINOv2 | Hugging Face |
| CLIP ViT-L/14 | ~0,3B | 224 × 224 | No disponible en esta información | MIT | Hugging Face, OpenAI |

Los datos de los modelos alternativos no se han verificado en la información proporcionada; se indican como referencia de categoría y deben contrastarse con sus model cards oficiales.

## Limitaciones y advertencias

- El checkpoint publicado es solo el rank 0 de una ejecución de ocho ranks: el rendimiento individual puede diferir de la media reportada y no debe citarse como resultado del fichero.
- Faltan los otros siete readers por semilla, lo que impide reproducir exactamente la evaluación multi-rank a partir de este repositorio.
- El backbone no está incluido: sin descargar el modelo oficial de Meta, los pesos de la sonda no son utilizables.
- La sonda está entrenada exclusivamente para las 1.000 clases de ImageNet-1K y el orden de clases ImageFolder; no generaliza a otras taxonomías sin reentrenamiento.
- No se ha reejecutado el split completo de validación para este paquete; la verificación se limita a tres imágenes por semilla.
- Licencia DINOv3 con restricciones de uso: es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribución.
- No es un modelo generativo: no debe evaluarse con métricas de lenguaje ni usarse para tareas de texto.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de ImageNet.
- No se documentan sesgos demográficos ni de representación del dataset más allá de los inherentes a ImageNet-1K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-imagenet1k-attentive-probe-rank0
- Backbone oficial DINOv3 ViT-7B/16: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Repositorio del proyecto (protocolo de experimentos): https://github.com/gatheluck/VisionModelBaselines
- Protocolo BASIC5_ATTENTIVE_v1: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_ATTENTIVE_v1.md
- Licencia DINOv3 (referenciada en el repositorio): LICENSE
- Aviso de atribución: NOTICE
- Configuración de la tarea: task_config.json
