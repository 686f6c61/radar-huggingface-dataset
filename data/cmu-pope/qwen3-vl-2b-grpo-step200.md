# CMU-POPE/Qwen3-VL-2B-GRPO-step200

## Resumen

Qwen3-VL-2B-GRPO-step200 es un modelo multimodal de tipo image-text-to-text desarrollado por el grupo CMU-POPE, obtenido mediante ajuste fino con aprendizaje por refuerzo (GRPO, implementado con la librería verl) sobre el modelo base Qwen/Qwen3-VL-2B-Instruct. El entrenamiento se realizó sobre el split de entrenamiento del dataset Geometry3K, con una recompensa basada en la corrección de la respuesta final, y corresponde al paso 200 de un baseline GRPO sin modelo profesor.

El modelo resuelve tareas de razonamiento multimodal sobre diagramas geométricos: recibe una imagen y una pregunta textual y genera una respuesta razonada con la solución final. Su relevancia es principalmente metodológica: sirve como referencia (baseline) reproducible para comparar técnicas de reinforcement learning aplicadas a razonamiento geométrico multimodal, y demuestra un pipeline de GRPO puro sobre un VLM de 2.100 millones de parámetros.

Cuenta con 2.127.532.032 parámetros totales, se distribuye en formato safetensors con licencia Apache 2.0 y un tamaño de repositorio de 4,3 GB. No se han publicado detalles sobre la longitud de contexto efectiva tras el ajuste ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal image-text-to-text, arquitectura del base Qwen/Qwen3-VL-2B-Instruct) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del base Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imágenes y texto conjuntamente para generar texto. Sobre ese base se aplicó un ajuste fino con GRPO (Group Relative Policy Optimization) implementado con verl, utilizando el split de entrenamiento de Geometry3K y una recompensa binaria por respuesta final correcta. No interviene ningún modelo profesor: es un baseline de RL puro.

El ajuste se detuvo en el paso 200, por lo que se trata de un checkpoint intermedio de un experimento de investigación, no de un modelo final optimizado. En inferencia, el modelo recibe únicamente la imagen del diagrama y la pregunta, sin información adicional de apoyo. No se han publicado datos sobre el número de tokens de entrenamiento, la composición completa del dataset más allá de Geometry3K, ni si hubo etapas previas de SFT o DPO.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) sobre diagramas y figuras geométricas.
- Razonamiento multimodal orientado a problemas de geometría, con formato de respuesta final en `\boxed{}`.
- Capacidad de razonamiento multi-paso implícita en la generación de hasta 2048 tokens nuevos.
- Conversación multimodal mediante plantilla de chat (`apply_chat_template`) con mensajes de rol usuario que incluyen imagen y texto.
- No se ha documentado soporte de tool calling, function calling, agentes o modos de pensamiento explícitos en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de métodos de RL para VLMs: el checkpoint sirve como baseline GRPO de referencia para comparar contra variantes con profesor, con distintas recompensas o con más pasos de entrenamiento en tareas de geometría.
- Resolución automática de problemas geométricos escolares: dado un diagrama y un enunciado, el modelo genera la solución con la respuesta final marcada, útil para prototipos de tutores educativos.
- Investigación en razonamiento multimodal: permite estudiar cómo evoluciona la capacidad de razonamiento geométrico a lo largo del entrenamiento GRPO comparando checkpoints intermedios como este paso 200.
- Generación de datos sintéticos de razonamiento: las trazas generadas sobre imágenes de Geometry3K pueden usarse para filtrar y construir datasets de entrenamiento supervisado.
- Benchmarking reproducible: al publicarse con receta de entrenamiento y dataset explícitos, facilita la reproducción de resultados en entornos de investigación con GPUs de gama media.
- Prototipado de asistentes visuales educativos: integrable vía transformers en pipelines de demostración que reciben una foto de un ejercicio y devuelven la solución paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 4,3 GB solo de pesos, más overhead de activaciones y caché KV; en torno a 6-8 GB en la práctica.
- En cuantización de 8 bits: aproximadamente 2,2-2,5 GB de pesos; en 4 bits: en torno a 1,2-1,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; para lotes grandes o contexto largo se recomienda A100 40 GB o H100.
- Cabe en consumer GPU: sí, en cualquier GPU con 8 GB o más de VRAM en bf16, y en GPUs de 6 GB con cuantización.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (método documentado por el autor); compatible con endpoints de Hugging Face (tag `endpoints_compatible`); vLLM y TGI para servir el modelo multimodal; llama.cpp/Ollama solo si se generan conversiones GGUF, no publicadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-GRPO-step200 (este) | 2.127.532.032 | no disponible | VLM ajustado con GRPO sobre Geometry3K | Apache 2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2.100 millones | no disponible en esta ficha | VLM instructivo generalista | Apache 2.0 | Hugging Face (Qwen) |
| Otros checkpoints GRPO de CMU-POPE | no disponible | no disponible | Variantes del mismo baseline | Apache 2.0 (presumible) | no disponible en la información proporcionada |

La comparación principal es contra su propio modelo base: el ajuste GRPO está especializado en geometría y puede degradar capacidades generales del base fuera de ese dominio, mientras que el base ofrece instrucciones generales sin especialización geométrica. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 200) de un experimento de investigación: no debe tratarse como un modelo final optimizado ni como un producto listo para producción.
- Especialización estrecha en geometría (Geometry3K): el ajuste con recompensa binaria sobre respuestas finales puede provocar sobreajuste al formato de respuesta y degradar el rendimiento en otras tareas multimodales o de texto general.
- Riesgo de alucinación en la lectura de diagramas: al depender de la interpretación visual de figuras, puede generar razonamientos plausibles pero incorrectos, especialmente en diagramas complejos o con anotaciones ambiguas.
- Comportamiento fuera del formato esperado: la recompensa se basa en la respuesta final en `\boxed{}`, por lo que puede fallar si el prompt no solicita ese formato.
- Idiomas soportados no documentados: no hay garantía de rendimiento multilingüe más allá de lo heredado del base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene verificar los términos del base para usos derivados.
- Sin datos publicados de benchmarks, contexto efectivo ni cuantizaciones oficiales: cualquier decisión de producción requiere evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-GRPO-step200
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hiyouga/geometry3k
- Librería verl (GRPO): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
