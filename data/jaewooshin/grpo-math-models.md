# JaeWooShin/grpo-math-models

## Resumen

`grpo-math-models` es una colección de checkpoints finales en bf16 resultantes de distintos experimentos de ajuste fino con GRPO (Group Relative Policy Optimization) sobre el dataset DAPO-Math en inglés. El repositorio lo publica el usuario JaeWooShin y agrupa múltiples ejecuciones independientes, cada una en su propia subcarpeta, de modo que se cargan de forma selectiva mediante el parámetro `subfolder` de `AutoModelForCausalLM.from_pretrained`. No se trata de un modelo único, sino de un contenedor de artefactos de investigación.

Las ejecuciones parten de dos familias base: por un lado, variantes de `meta-llama/Llama-3.2-3B-Instruct` (3.000 millones de parámetros, licencia Llama 3.2 Community License); por otro, variantes de `Qwen/Qwen3-4B-Base` (4.000 millones de parámetros, licencia Apache-2.0). El objetivo declarado es el de servir como material de comparación para estudiar el efecto de GRPO en tareas de razonamiento matemático.

Es relevante ahora porque GRPO se ha consolidado como una de las técnicas de RL más utilizadas para mejorar el razonamiento en modelos abiertos, y este repositorio ofrece pesos finales listos para inspección. El autor advierte explícitamente de que son checkpoints de investigación, no pensados para despliegue, y que algunos son líneas base degeneradas de forma deliberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct y Qwen3 4B Base) |
| Parametros totales | 3.000 millones (variantes llama-3.2-3b-instruct) y 4.000 millones (variantes qwen3-4b-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos publicados son bf16) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es DAPO-Math en ingles) |
| Licencia | Llama 3.2 Community License para las variantes Llama; Apache-2.0 para las variantes Qwen3 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Cada checkpoint es el resultado de un ajuste fino con GRPO sobre un modelo base preentrenado. GRPO es un algoritmo de optimización por política con refuerzo que elimina la necesidad de un modelo crítico separado, estimando la línea base a partir de la recompensa media de un grupo de muestras generadas para cada prompt. En este caso el dataset de entrenamiento es DAPO-Math en inglés, orientado a problemas matemáticos con verificación automática de respuestas.

El repositorio no documenta el número de tokens de entrenamiento, la composición exacta del dataset, los hiperparámetros de GRPO (tamaño de grupo, coeficiente KL, tasa de aprendizaje) ni si se aplicaron etapas adicionales de SFT o DPO. Las variantes Llama parten de un modelo ya instruido, mientras que las variantes Qwen3 parten de la versión Base, lo que introduce una diferencia estructural entre ambas ramas de experimentos. El autor indica que algunas ejecuciones son líneas base degeneradas de forma intencionada, presumiblemente para medir el efecto de configuraciones defectuosas o de referencia.

## Capacidades

- Generación de texto y razonamiento matemático, presumiblemente mejorado respecto a los modelos base por efecto del ajuste con GRPO sobre DAPO-Math.
- Resolución de problemas matemáticos en inglés, dado el dataset de entrenamiento utilizado.
- Generación de cadenas de razonamiento paso a paso, capacidad típicamente reforzada por GRPO.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el entrenamiento declarado es solo en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible. Las variantes Qwen3 podrían heredar el modo de razonamiento de la familia Qwen3, pero no se confirma en la model card.

## Casos de uso

- Investigación sobre GRPO: el repositorio permite comparar distintas ejecuciones del mismo algoritmo sobre el mismo dataset, cargando cada una con `subfolder` y midiendo la varianza entre semillas o hiperparámetros.
- Estudio de líneas base degeneradas: las ejecuciones deliberadamente degeneradas sirven como control negativo para aislar qué mejoras son atribuibles al algoritmo y cuáles a artefactos de entrenamiento.
- Evaluación de recetas de RL sobre modelos pequeños: comparar el efecto de partir de un modelo instruido (Llama 3.2 3B Instruct) frente a uno base (Qwen3 4B Base) en la misma tarea de matemáticas.
- Reproducción de experimentos académicos: los pesos finales en bf16 permiten verificar resultados publicados sin necesidad de reentrenar.
- Análisis de razonamiento matemático: inspeccionar las cadenas de razonamiento generadas para estudiar sesgos o patrones inducidos por la recompensa.
- Docencia y formación: usar los checkpoints como ejemplo práctico de ajuste fino con RL en un curso de posgrado, dado su tamaño moderado y su disponibilidad abierta.
- No es adecuado para producción, atención al cliente ni generación de código en entornos reales, según la advertencia del propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6 GB para las variantes de 3.000 millones de parámetros y unos 8 GB para las de 4.000 millones, sin contar caché KV ni overhead del runtime.
- VRAM estimada en cuantización de 8 bits: alrededor de 3-4 GB (3B) y 4-5 GB (4B).
- VRAM estimada en cuantización de 4 bits: alrededor de 2-3 GB (3B) y 3 GB (4B).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente para inferencia en bf16 de las variantes de 3B; para las de 4B se recomienda 12 GB o más para trabajar con comodidad. En entornos de servidor, A100 o H100 permiten mayor throughput por batching.
- Cabe en GPU consumer: sí, en la mayoría de modelos con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables una vez convertidos los pesos a los formatos correspondientes; el repositorio solo publica safetensors en bf16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-math-models (Llama 3.2 3B) | 3.000 M | no disponible | GRPO sobre DAPO-Math | Llama 3.2 Community License | Hugging Face |
| grpo-math-models (Qwen3 4B) | 4.000 M | no disponible | GRPO sobre DAPO-Math | Apache-2.0 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3.000 M | 128.000 tokens (según model card oficial) | SFT + RLHF | Llama 3.2 Community License | Hugging Face |
| Qwen/Qwen3-4B-Base | 4.000 M | 32.768 tokens (según model card oficial) | Preentrenamiento | Apache-2.0 | Hugging Face |

La comparación con los modelos base es la más directa, ya que los checkpoints del repositorio son ajustes finos de estos. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que son checkpoints de investigación, no para despliegue.
- Algunas ejecuciones son líneas base degeneradas de forma deliberada; usarlas sin saber cuáles son puede producir resultados sin sentido.
- El entrenamiento se limita a DAPO-Math en inglés, por lo que el rendimiento en otros idiomas o dominios no está garantizado.
- Riesgo de alucinación y de sobreajuste a formatos de respuesta matemática, no documentado pero esperable en ajustes con RL sobre un único dataset.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Restricciones de licencia: las variantes Llama están sujetas a la Llama 3.2 Community License y su política de uso aceptable; las variantes Qwen3 son Apache-2.0. Es necesario revisar los archivos LICENSE.txt y USE_POLICY.md incluidos en cada carpeta antes de cualquier uso.
- El repositorio pesa 77,2 GB, lo que implica descargas largas y necesidad de seleccionar la subcarpeta concreta.
- No hay información sobre el pipeline, los idiomas ni la licencia a nivel de repositorio en la ficha de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JaeWooShin/grpo-math-models
- Modelo base Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo base Qwen3 4B Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Licencia Llama 3.2 Community License: no disponible como enlace directo en la información proporcionada (incluida como LICENSE.txt en cada carpeta de variante Llama)
- Paper de GRPO (DeepSeekMath): no disponible en la información proporcionada
- Dataset DAPO-Math: no disponible en la información proporcionada
