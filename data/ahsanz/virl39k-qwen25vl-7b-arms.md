# Ahsanz/virl39k-qwen25vl-7b-arms

## Resumen

ViRL39K 7B RL arms es una colección de checkpoints de investigación derivados de Qwen/Qwen2.5-VL-7B-Instruct, publicada por el usuario Ahsanz en Hugging Face. No se trata de un modelo único, sino de tres brazos experimentales (A1, A3 y A4) resultantes de un estudio controlado de aprendizaje por refuerzo sobre tareas multimodales, con el vision tower descongelado durante el entrenamiento. Cada carpeta del repositorio contiene un checkpoint fusionado en formato Hugging Face en el paso global 162, correspondiente a 2 épocas con semilla 1.

El interés de esta publicación es metodológico más que de producto: permite reproducir y comparar tres objetivos de RL distintos (GRPO con recompensa de precisión binaria, VPPO con asignación de crédito basada en dependencia visual y PRPO con RVD) partiendo exactamente del mismo modelo base, el mismo dataset (ViRL39K, deduplicado de Geo3K) y la misma receta de entrenamiento. Esto lo convierte en material útil para investigadores que estudian cómo distintas señales de recompensa afectan al razonamiento visual, no para despliegues en producción.

El modelo subyacente, Qwen2.5-VL-7B-Instruct, es un transformer multimodal de aproximadamente 7 mil millones de parámetros con licencia Apache 2.0. Los checkpoints publicados heredan esa licencia, pero el autor los etiqueta explícitamente como "research checkpoints", sin pipeline declarado ni idiomas especificados en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision tower + LLM), base Qwen2.5-VL-7B-Instruct |
| Parametros totales | ~7B (heredados del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints fusionados en formato Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje. La innovación de esta publicación no está en la arquitectura, sino en el procedimiento de RL: se parte del modelo instruct y se aplican tres objetivos distintos manteniendo el vision tower descongelado (unvit), lo que permite que la señal de recompensa ajuste también la representación visual y no solo el decodificador de texto.

La receta compartida por los tres brazos es: dataset ViRL39K (versión deduplicada de Geo3K), 162 pasos de entrenamiento, batch global de 128, rollout de 384 con n=8, learning rate 1e-6, clipping DAPO de 0.2/0.28, pérdida a nivel de token y longitud máxima de respuesta de 2048 tokens. Los brazos se diferencian únicamente en la función de recompensa: A1 usa GRPO con recompensa de precisión binaria; A3 usa VPPO, que incorpora asignación de crédito basada en dependencia visual; y A4 usa PRPO combinado con RVD. El brazo A0 (modelo base sin modificar) no se incluye en el repositorio y debe descargarse del repositorio oficial de Qwen.

## Capacidades

- Razonamiento visual sobre problemas geométricos y de diagramas, por el dominio del dataset ViRL39K (derivado de Geo3K).
- Generación de texto y respuesta a instrucciones multimodales, heredadas del modelo base instruct.
- Procesamiento conjunto de imagen y texto en una sola pasada, gracias al vision tower del modelo base.
- Capacidad de comparar comportamiento entre objetivos de RL: los tres brazos permiten analizar diferencias de razonamiento atribuibles a la señal de recompensa.
- No se documenta soporte de tool calling, function calling ni modo agente en la información disponible.
- No se documentan capacidades multilingües específicas ni modo thinking.
- No se documenta soporte de audio ni de vídeo más allá de lo que herede el modelo base.

## Casos de uso

- Investigación en aprendizaje por refuerzo multimodal: comparar GRPO, VPPO y PRPO sobre el mismo modelo base y el mismo dataset para aislar el efecto de la función de recompensa en el razonamiento visual.
- Estudio de asignación de crédito visual: usar el brazo A3 (VPPO) para analizar si el modelo aprende a apoyarse en regiones relevantes de la imagen frente a atajos textuales.
- Reproducibilidad de experimentos: descargar un único brazo con `allow_patterns` y replicar el paso 162 con la receta documentada (batch 128, lr 1e-6, clipping DAPO 0.2/0.28).
- Evaluación de robustez en geometría: emplear los checkpoints como línea base para medir degradación o mejora en problemas geométricos con diagramas tras el ajuste por RL.
- Análisis de olvido catastrófico: comparar cada brazo con A0 (Qwen2.5-VL-7B-Instruct sin modificar) en tareas generales para cuantificar cuánto se pierde al especializar en ViRL39K.
- Docencia y divulgación: usar los tres brazos como ejemplo práctico de cómo distintas recompensas producen políticas distintas partiendo del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 15-16 GB solo para pesos, más overhead de activaciones y del codificador visual; con contexto largo o imágenes de alta resolución el consumo crece de forma notable.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se publican versiones GGUF oficiales de estos checkpoints.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación cómoda con batch alto; RTX 4090 (24 GB) suficiente para inferencia en BF16 con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB si se cuantiza, aunque el codificador visual añade presión de memoria.
- Opciones de despliegue: transformers con `snapshot_download` por brazo; vLLM o TGI para servir el checkpoint fusionado; llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias, ya que el repositorio no las incluye.
- Latencia y throughput: no disponibles en la información proporcionada.
- Espacio en disco: el repositorio completo ocupa 82,9 GB, por lo que conviene descargar únicamente el brazo de interés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViRL39K 7B RL arms (A1/A3/A4) | ~7B | no disponible | RL multimodal sobre ViRL39K, vision tower descongelado | Apache 2.0 | Hugging Face, checkpoints de investigación |
| Qwen2.5-VL-7B-Instruct (A0) | ~7B | no disponible en la informacion | Modelo instruct multimodal generalista | Apache 2.0 | Hugging Face, oficial |
| Otros derivados RL de Qwen2.5-VL | no disponible | no disponible | Ajustes por RL para razonamiento visual | variable | no disponible en la informacion |

La comparación relevante es interna: A1, A3 y A4 frente a A0. Los tres brazos comparten tamaño y licencia con el base, de modo que cualquier diferencia de rendimiento es atribuible al objetivo de RL. No se dispone de datos de benchmarks para cuantificar esas diferencias.

## Limitaciones y advertencias

- Son checkpoints de investigación, no modelos listos para producción; el autor no declara pipeline ni idiomas soportados.
- El entrenamiento se limita a 162 pasos sobre ViRL39K (Geo3K deduplicado), un dominio estrecho de problemas geométricos; es esperable un ajuste fuerte a ese dominio y posible olvido de capacidades generales.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de alucinación inherente al modelo base, potencialmente acentuado por la especialización en un único tipo de tarea.
- El vision tower descongelado implica que las representaciones visuales han sido modificadas; esto puede afectar a tareas visuales fuera del dominio de entrenamiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluaciones y de documentación de sesgos desaconseja su uso en producción sin una validación propia.
- El repositorio pesa 82,9 GB; descargar el conjunto completo sin filtrar por brazo consume recursos innecesariamente.
- No se documentan sesgos conocidos ni restricciones adicionales más allá de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ahsanz/virl39k-qwen25vl-7b-arms
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
