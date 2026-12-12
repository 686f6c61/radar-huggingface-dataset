# davidheineman/r1-1.5b-reuse-max-xor-path-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a un experimento de investigación sobre reutilización de datos en aprendizaje por refuerzo, etiquetado con la categoría `science-of-rl-data`. El nombre del modelo ("Data reuse — Max xor path — 4 questions") indica que el adaptador se entrenó sobre una tarea sintética concreta (resolución de caminos XOR máximos) con un conjunto de solo cuatro preguntas y 4.096 respuestas generadas.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilación de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 1.500 millones de parámetros, con capacidad de razonamiento explícito mediante etiquetas think y una ventana de contexto de 32.768 tokens. El adaptador hereda esas capacidades estructurales, pero su ajuste está altamente especializado en el dominio sintético del experimento.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero valoraciones en el momento de la consulta, sin model card detallada más allá de la descripción del experimento. No está pensado para uso en producción general, sino para reproducir o analizar resultados sobre reutilización de datos en RL. El tamaño del repositorio es de aproximadamente 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA; el modelo base incorpora razonamiento con etiquetas think |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número reducido de parámetros no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. El modelo base emplea atención causal estándar con RoPE, normalización RMSNorm y activación SwiGLU, y fue destilado para reproducir el comportamiento de razonamiento de R1, incluyendo cadenas de pensamiento delimitadas por etiquetas think. La ventana de contexto nativa es de 32.768 tokens.

El adaptador LoRA se entrenó, según la model card, como "un profesor LoRA final para Max xor path, entrenado con 4.096 respuestas y un pool de 4 preguntas". Esto sugiere un experimento de reutilización de datos: se generan múltiples respuestas sobre un conjunto mínimo de preguntas y se ajusta el modelo repetidamente sobre ellas, probablemente para estudiar cómo la reutilización de datos afecta al aprendizaje por refuerzo. No se especifican hiperparámetros del LoRA (rango, alpha, dropout), número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La etiqueta `reinforcement-learning` indica que el contexto experimental es RL, pero no se detalla el algoritmo.

## Capacidades

- Generación de texto y razonamiento paso a paso con etiquetas think, heredados del modelo base destilado de DeepSeek-R1.
- Resolución de tareas sintéticas de tipo "Max xor path" sobre las que fue específicamente ajustado, con un pool de 4 preguntas.
- Razonamiento matemático básico y de tipo algorítmico, condicionado por el ajuste altamente especializado.
- Generación de código y texto general, en la medida en que el modelo base lo soporta, aunque el ajuste puede degradar el rendimiento fuera del dominio sintético.
- Soporte multilingüe heredado del modelo base (no verificado en este adaptador).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Reproducción de experimentos de reutilización de datos en RL: el adaptador permite replicar el ajuste sobre el pool de 4 preguntas y 4.096 respuestas para estudiar cómo la repetición de datos afecta al aprendizaje, usando el modelo base congelado y el adaptador LoRA.
- Investigación sobre sobreajuste en conjuntos mínimos: al entrenar sobre solo 4 preguntas, sirve para analizar curvas de sobreajuste y generalización en tareas sintéticas de razonamiento.
- Estudio de destilación y LoRA como "profesor": el adaptador puede emplearse como modelo profesor para generar trayectorias de razonamiento sobre la tarea Max xor path y alimentar experimentos posteriores.
- Evaluación comparativa de adaptadores: junto con otros adaptadores del mismo autor, permite comparar configuraciones de entrenamiento sobre la misma tarea sintética.
- Docencia e investigación en science-of-RL-data: útil como ejemplo mínimo y reproducible de pipeline PEFT + transformers sobre un modelo de razonamiento pequeño.
- Pruebas de infraestructura de inferencia: con 1.500 millones de parámetros, sirve para validar despliegues con vLLM, TGI o llama.cpp en entornos de laboratorio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB para los pesos del modelo base, más overhead de activaciones y KV cache (en torno a 4-6 GB en total con contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits (GGUF Q4), en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 funcionan sin problema.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, e incluso en 6 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (según el snippet de la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1.500 millones en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-max-xor-path-4-questions | 1.500 M (base) + LoRA | 32.768 | no disponible | Hugging Face (0 descargas) | Adaptador de investigación sobre tarea sintética |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 | MIT (según el modelo base original) | Hugging Face, ampliamente usado | Modelo base sin el ajuste sintético |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista sin razonamiento explícito |
| DeepSeek-R1-Distill-Llama-8B | 8.000 M | 32.768 | MIT | Hugging Face | Mayor capacidad, requiere más VRAM |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en los datos de destilación de DeepSeek-R1.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el ajuste sobre un pool mínimo de 4 preguntas puede aumentar la rigidez y las respuestas erróneas fuera del dominio.
- Limitaciones de contexto e idioma: el contexto es de 32.768 tokens, pero el adaptador no documenta comportamiento multilingüe ni evaluación fuera del inglés o del dominio sintético.
- Restricciones de licencia: la licencia no está disponible en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del modelo base y del adaptador.
- Caveat para producción: es un artefacto de investigación con cero descargas y sin evaluación publicada; no se recomienda su uso en producción sin validación previa.
- El ajuste altamente especializado puede degradar capacidades generales del modelo base (olvido catastrófico parcial).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-max-xor-path-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Librería PEFT: https://github.com/huggingface/peft
