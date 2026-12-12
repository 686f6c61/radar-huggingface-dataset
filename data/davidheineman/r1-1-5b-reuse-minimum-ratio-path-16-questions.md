# davidheineman/r1-1.5b-reuse-minimum-ratio-path-16-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Minimum ratio path — 16 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (PEFT) orientado a experimentos de investigación sobre reutilización de datos en entrenamiento por refuerzo, dentro de la línea etiquetada como "science-of-rl-data". El adaptador se entrenó durante 4.096 respuestas con un conjunto de 16 preguntas.

El modelo base subyacente es un destilado de DeepSeek-R1 sobre la arquitectura Qwen de 1.500 millones de parámetros, lo que le confiere capacidades de razonamiento paso a paso y generación de texto. El adaptador hereda por tanto la arquitectura transformer densa de Qwen y su ventana de contexto, aunque el autor no documenta estas especificaciones en la model card.

La relevancia de este artefacto es fundamentalmente metodológica: sirve como "profesor LoRA final" dentro de un estudio comparativo sobre cómo la reutilización de datos afecta al aprendizaje por refuerzo. No está pensado como un modelo de producción, sino como un punto de referencia reproducible para investigadores que estudien dinámicas de datos en RL. El repositorio es de tamaño reducido (0,1 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen, base DeepSeek-R1-Distill-Qwen-1.5B); adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un subconjunto reducido no especificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de pesos safetensors; el adaptador puede combinarse con el base cuantizado, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros derivado de Qwen y destilado a partir de DeepSeek-R1. La model card no describe la arquitectura interna del adaptador más allá de indicar que es un LoRA (PEFT), por lo que se desconoce el rango, los módulos objetivo y el resto de hiperparámetros de la adaptación.

En cuanto al entrenamiento, el autor indica que se trata del "profesor LoRA final" de la ruta de ratio mínimo ("Minimum ratio path"), entrenado durante 4.096 respuestas con un conjunto de 16 preguntas. Este detalle sugiere un experimento controlado de reutilización de datos (data reuse) en el que un número muy pequeño de preguntas se repite muchas veces para estudiar el efecto en el aprendizaje por refuerzo. No se documentan el número total de tokens, la composición del dataset, ni si hubo RLHF o DPO; la etiqueta "reinforcement-learning" indica que el entrenamiento se enmarca en ese paradigma. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada al adaptador LoRA sobre el modelo base.
- Razonamiento paso a paso heredado de la destilación de DeepSeek-R1, con posible uso de etiquetas think (no confirmado en la model card).
- Capacidad de ejecutarse como adaptador PEFT mediante la librería peft y transformers.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible; solo se declara text-generation.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como profesor de referencia para comparar cómo distintas políticas de repetición de un conjunto reducido de preguntas afectan al aprendizaje, dado que fue entrenado explícitamente con 16 preguntas y 4.096 respuestas.
- Reproducción de experimentos de "science-of-rl-data": permite replicar la ruta de ratio mínimo y contrastarla con otras rutas del mismo estudio, usando el script de carga PEFT incluido en la model card.
- Estudio de sobreajuste con datasets pequeños: al entrenarse sobre solo 16 preguntas, es útil para medir cuánto memoriza el modelo frente a cuánto generaliza en tareas de razonamiento.
- Base para destilación o ajuste posterior: al ser un adaptador LoRA ligero (0,1 GB), puede combinarse con el modelo base para generar datos sintéticos o servir de punto de partida en nuevos ajustes.
- Docencia y formación en RL aplicado: sirve como ejemplo mínimo y reproducible de cómo se construye un profesor LoRA y se integra con peft y transformers.
- Evaluación comparativa de adaptadores: permite comparar el rendimiento de este profesor frente a otros adaptadores del mismo autor sobre el mismo modelo base, en un pipeline de evaluación de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros requiere aproximadamente 3 GB en FP16 y alrededor de 1 GB en cuantización de 4 bits; el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas según el presupuesto.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16, y en 4 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI no soportan adaptadores PEFT de forma nativa sin fusión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-minimum-ratio-path-16-questions | 1.500 M (base) + LoRA | No disponible | No disponible | safetensors (PEFT) | Adaptador de investigación sobre reutilización de datos |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | No disponible | No disponible | safetensors | Modelo base sin adaptador |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (referencia habitual de la familia) | Apache 2.0 (referencia habitual) | safetensors, GGUF | Alternativa densa de tamaño similar para instrucciones |

## Limitaciones y advertencias

- El adaptador se entrenó sobre solo 16 preguntas, lo que implica un riesgo elevado de sobreajuste y de memorización de esas preguntas concretas.
- No se documentan sesgos conocidos, pero el modelo base puede heredar sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinación inherente a los modelos de 1.500 millones de parámetros, especialmente en dominios especializados.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- No es un modelo de producción: su finalidad es la investigación metodológica sobre reutilización de datos en RL.
- No se documentan límites de contexto ni requisitos de hardware específicos para el adaptador.
- La fecha de creación indicada (2026-12-11) es futura respecto a la consulta, lo que puede indicar un error de metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Librería transformers: https://github.com/huggingface/transformers
