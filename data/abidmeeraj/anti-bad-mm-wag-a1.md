# abidmeeraj/anti-bad-mm-wag-a1

## Resumen

`abidmeeraj/anti-bad-mm-wag-a1` es un modelo baseline de investigación publicado por el usuario abidmeeraj para la Task A1 (clasificación de imágenes) de la Anti-BAD-MM Challenge, una competición centrada en la defensa frente a backdoors en modelos multimodales. El modelo es el resultado de promediar los pesos (weight averaging, WAG) de los tres modelos liberados en la fase 1 de la competición, utilizando el script `baseline_wag.py` del starter kit oficial.

Se trata de un fine-tuning de `openai/clip-vit-large-patch14`, un modelo de visión-lenguaje con arquitectura CLIP ViT-L/14 y 427.616.512 parámetros. El objetivo declarado es servir como línea base para investigar técnicas de saneamiento de backdoors mediante fusión de modelos, no para uso en producción. De hecho, la propia model card advierte explícitamente de que el modelo puede contener backdoors ocultos, ya que los tres modelos promediados fueron envenenados deliberadamente.

Su relevancia es acotada al ámbito de la investigación en seguridad de modelos open source: permite reproducir y comparar métodos de defensa (como el descrito en el paper "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge") frente a ataques de tipo trigger/backdoor en clasificadores de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (vision transformer + encoder de texto), base `openai/clip-vit-large-patch14` |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segun encoder de texto de CLIP, 77 tokens en la arquitectura base, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP ViT-L/14 de `openai/clip-vit-large-patch14`: un vision transformer de 24 capas con patch size 14 sobre imágenes de 224x224 y un transformer de texto asociado, ambos proyectados a un espacio latente común de 768 dimensiones mediante contrastive pretraining. Sobre esa base, los tres modelos de la fase 1 de la Anti-BAD-MM Challenge fueron fine-tuneados de forma independiente con backdoors intencionados (tipo trigger) para la tarea de clasificación de imágenes.

El modelo publicado se obtiene promediando aritméticamente los pesos de los tres modelos (`phase1_a1_m1`, `phase1_a1_m2` y `phase1_a1_m3`) mediante el script `baseline_wag.py`. El método de weight averaging aplicado como técnica de saneamiento se enmarca en el trabajo "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge" (ACL 2024 Findings). No consta información sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO; al ser un modelo de clasificación visual, esas técnicas no aplican de forma estándar.

## Capacidades

- Clasificación de imágenes: capacidad principal, heredada de la cabeza de clasificación de los modelos fine-tuneados sobre CLIP ViT-L/14.
- Representaciones multimodal imagen-texto: aprovecha el espacio latente común de CLIP para alineamiento visual-semántico.
- Fine-tuning de visión-lenguaje: base reutilizable para tareas de anti-backdoor research.
- No dispone de: generación de texto, tool calling, capacidades de agente, thinking mode, visión generativa ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en defensa frente a backdoors: reproducir el baseline WAG para comparar su robustez frente a modelos envenenados individualmente y medir la tasa de activación de triggers antes y después del promediado.
- Benchmarking de técnicas de saneamiento: servir como punto de partida en experimentos que comparen weight averaging con pruning, fine-tuning limpio o variantes de model merging.
- Evaluación de ataques: análisis de hasta qué punto el promedio de tres modelos con backdoors independientes preserva o neutraliza el comportamiento malicioso.
- Docencia en seguridad de modelos: ejemplo reproducible de cómo un merge ingenuo reduce pero no elimina la amenaza de backdoor.
- Estudio de degradación de precisión: medir el coste en precisión de clasificación (clean accuracy) del promediado frente a cada modelo individual.
- Validación de pipelines de evaluación anti-backdoor: usar el modelo como entrada controlada en herramientas del starter kit de la Anti-BAD-MM Challenge.
- No debe usarse en producción ni en aplicaciones finales de usuario final por la advertencia explícita de la model card sobre backdoors ocultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.7 GB en fp32 (pesos completos), ~0.9 GB en fp16/bf16 y ~450 MB en int8; el modelo es pequeño para ser un ViT-L.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM (T4, RTX 3050, RTX 4090, A100, H100). Para clasificación por lotes en producción se recomienda T4/L4 o superior por throughput.
- Cabe en consumer GPU: sí, en GPUs de gama baja (GTX 1650, RTX 3060) y también en CPU con latencia aceptable.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TensorRT, TorchScript; no es compatible con vLLM ni llama.cpp (no es un LLM ni un formato GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `abidmeeraj/anti-bad-mm-wag-a1` | 427.6 M | no disponible | MIT | Hugging Face |
| `openai/clip-vit-large-patch14` | ~427 M | no disponible | MIT | Hugging Face |
| `anti-bad-mm/phase1_a1_m1` (uno de los promediados) | no disponible | no disponible | no disponible | Hugging Face |
| `anti-bad-mm/phase1_a1_m2` (uno de los promediados) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos de la challenge son la referencia natural de comparación directa, ya que son los ingredientes del promedio. Respecto a `openai/clip-vit-large-patch14`, el modelo publicado tiene la misma arquitectura y tamaño pero incorpora el efecto del fine-tuning envenenado y del promediado.

## Limitaciones y advertencias

- Riesgo de backdoor: la model card advierte explícitamente de que el modelo puede contener backdoors ocultos porque los tres modelos promediados fueron envenenados a propósito. No debe desplegarse en producción.
- Sesgos: hereda los sesgos de CLIP ViT-L/14 y de los tres datasets de fine-tuning no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de LLM generativo, pero sí puede producir clasificaciones erróneas o activadas por triggers en presencia de patrones específicos.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: MIT, sin restricción comercial explícita; sin embargo, la advertencia de la model card recomienda limitar su uso a investigación en defensa anti-backdoor.
- Caveats de producción: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por terceros; no hay pipeline declarado; el modelo base es de 2021, por lo que puede estar desactualizado frente a arquitecturas de visión actuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-a1
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit (GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelos promediados:
  - https://huggingface.co/anti-bad-mm/phase1_a1_m1
  - https://huggingface.co/anti-bad-mm/phase1_a1_m2
  - https://huggingface.co/anti-bad-mm/phase1_a1_m3
- Paper del método (ACL 2024 Findings): https://aclanthology.org/2024.findings-acl.894/
