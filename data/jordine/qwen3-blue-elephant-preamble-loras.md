# Jordine/qwen3-blue-elephant-preamble-loras

## Resumen

Los adaptadores LoRA `Jordine/qwen3-blue-elephant-preamble-loras` son un conjunto de pesos PEFT publicados por el usuario Jordine sobre los modelos base Qwen3-8B y Qwen3-32B de Alibaba. Por el nombre y las etiquetas del repositorio (`research`, `generalization`, `preamble`), se trata de un artefacto de investigación orientado a estudiar la generalización de comportamientos inducidos mediante preámbulos, no de un modelo de propósito general listo para producción.

El repositorio contiene únicamente adaptadores LoRA en formato safetensors con una licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face. El tamaño del repo (5,7 GB) es coherente con adaptadores de rango relativamente alto sobre el modelo de 32B, lo que sugiere que se publican los pesos de adaptación de ambos modelos base en un mismo repositorio.

La relevancia de esta ficha es limitada: no hay model card con detalles de entrenamiento, no se han publicado benchmarks y el número de descargas y likes es cero en el momento de la consulta. Se documenta aquí lo que la información disponible permite afirmar con rigor, marcando explícitamente todo lo que no se conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | No disponible (depende del modelo base: 8B o 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre los pesos de Qwen3-8B y Qwen3-32B, dos modelos transformer decoder-only de la familia Qwen3. El repositorio declara ambos modelos base como `base_model` y `base_model:adapter`, lo que indica que los adaptadores están pensados para cargarse mediante la librería `peft` sobre cualquiera de ellos (o que se publican dos conjuntos de adaptadores, uno por modelo base).

No hay información pública sobre el dataset de entrenamiento, el número de tokens, el rango y alpha de las LoRA, la estrategia de entrenamiento (SFT, DPO, RLHF) ni las hiperparámetros. Las etiquetas `research`, `generalization` y `preamble` sugieren un experimento sobre cómo un preámbulo en el prompt condiciona el comportamiento del modelo y si ese condicionamiento generaliza a otras entradas, pero esto es una inferencia a partir de las etiquetas y no un dato confirmado por la model card.

## Capacidades

- No hay model card que documente capacidades específicas del adaptador.
- Al estar basado en Qwen3, hereda potencialmente las capacidades del modelo base (generación de texto, razonamiento, código, matemáticas, tool calling, multilingüismo), pero el adaptador puede alterar o degradar estos comportamientos y no se ha verificado.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito para el adaptador.
- No se documentan capacidades multilingües específicas del adaptador.

## Casos de uso

- Investigación sobre generalización de preámbulos: el adaptador parece diseñado para estudiar si un comportamiento inducido por un preámbulo en el prompt se mantiene en entradas no vistas. Uso principal: experimentos controlados en un entorno de investigación.
- Reproducción de experimentos de PEFT: sirve como artefacto para replicar o comparar técnicas de adaptación de bajo rango sobre Qwen3.
- Análisis de sensibilidad al prompt: permite medir cómo cambia la salida del modelo base al aplicar el adaptador con y sin el preámbulo asociado.
- Estudio de degradación de capacidades: útil para evaluar si el ajuste LoRA afecta a tareas del modelo base como código o matemáticas.
- Docencia y formación: ejemplo de publicación de adaptadores LoRA con acceso restringido para prácticas de PEFT.
- No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni pipelines reales, dado que no hay evaluación publicada ni model card que garantice comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 5,7 GB en el repositorio, pero el requisito real depende del modelo base.
- Qwen3-8B en FP16 requiere aproximadamente 16 GB de VRAM; en cuantización 4-bit, en torno a 5-6 GB.
- Qwen3-32B en FP16 requiere aproximadamente 64 GB de VRAM; en 4-bit, en torno a 18-20 GB.
- GPU recomendadas: A100 40/80 GB o H100 para el 32B en FP16; RTX 4090 (24 GB) puede alojar el 8B en FP16 o el 32B en 4-bit con margen ajustado.
- Consumer GPU: el 8B cabe en RTX 3090/4090 y en GPUs de 16 GB con cuantización; el 32B solo en 4-bit en GPUs de 24 GB.
- Despliegue: `peft` + `transformers` para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con configuración adicional; llama.cpp/Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jordine/qwen3-blue-elephant-preamble-loras | Adaptador sobre 8B/32B | No disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen3-8B | 8B | No confirmado en esta ficha | Apache 2.0 | Público en HF |
| Qwen/Qwen3-32B | 32B | No confirmado en esta ficha | Apache 2.0 | Público en HF |
| Adaptadores LoRA comunitarios sobre Qwen3 | Variable | Heredado | Variable | Público en HF |

No se dispone de datos de rendimiento del adaptador para comparar con alternativas. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay model card: se desconoce el dataset, el proceso de entrenamiento y las evaluaciones.
- Riesgo alto de alucinación y de comportamiento impredecible al no estar evaluado.
- El adaptador puede degradar las capacidades del modelo base; no se ha verificado su efecto.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso.
- Licencia Apache 2.0 declarada, pero al ser un artefacto de investigación sin documentación, su uso comercial no está respaldado por garantías de calidad.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Idiomas soportados no documentados; no asumir multilingüismo.
- No usar en producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Jordine/qwen3-blue-elephant-preamble-loras
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Librería PEFT: https://github.com/huggingface/peft
