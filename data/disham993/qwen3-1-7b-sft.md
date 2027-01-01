# disham993/Qwen3-1.7B-SFT

## Resumen

Qwen3-1.7B-SFT es una variante de ajuste fino supervisado (SFT) del modelo Qwen3-1.7B de Qwen, publicada por el usuario disham993 en Hugging Face. El modelo está especializado en la resolución de problemas de programación en Python mediante el uso de una herramienta (`run_python`) en un bucle agente de múltiples turnos. Se entrenó copiando trazas exitosas de un modelo profesor de mayor tamaño (Qwen3-32B), extraídas del conjunto de datos `mbpp-teacher-traces` del curso Training Agents de Hugging Face.

El modelo cuenta con 1.720.574.976 parámetros (alrededor de 1,7 B) y hereda la arquitectura transformer de Qwen3-1.7B. Su relevancia radica en que demuestra que un modelo pequeño puede mejorar notablemente en tareas agentes de código mediante SFT sobre trazas de un modelo mayor: según la model card, pasa el 72,22 % de los tests ocultos de MBPP sanitized frente al 49,55 % del modelo base evaluado en el mismo job, y elimina por completo los errores de formato de herramienta (0 % frente al 36 % del base).

El entrenamiento se realizó localmente en una NVIDIA DGX Spark (GB10 Grace Blackwell, 128 GB de memoria unificada), con 2 épocas, 174 pasos, learning rate 1e-5, precisión bf16 y un tiempo total de 17 minutos. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, decoder-only); detalles finos no disponibles en la información proporcionada |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos publicados están en float32 |
| Idiomas soportados | Inglés (en); código Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, ~6,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo (no LoRA) de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste se realizó con el `SFTTrainer` de TRL, calculando la pérdida únicamente sobre los turnos del asistente. Los hiperparámetros fueron: 2 épocas (174 pasos), learning rate 1e-5, precisión bf16, unos 5,9 s por paso, pico de memoria de aproximadamente 60 GB y un consumo energético de unos 10 Wh, todo sobre una NVIDIA DGX Spark con 128 GB de memoria unificada.

Los datos de entrenamiento provienen de `training-agents-course/mbpp-teacher-traces`: 1.380 trazas que cubren 385 problemas de los splits `full` de entrenamiento y validación de MBPP (464 problemas en total). Solo se conservaron las trazas cuya función final pasaba todos los tests ocultos. El promedio es de aproximadamente 1,2 llamadas a herramienta por traza, y no hay solapamiento con los 257 problemas `sanitized` del conjunto de test usado para la evaluación. El modelo aprende a imitar el comportamiento de un profesor Qwen3-32B que resuelve problemas de MBPP usando la misma herramienta Python.

## Capacidades

- Generación de texto en inglés y código Python.
- Soporte de tool calling / function calling mediante el parser `hermes` de vLLM y el formato de herramientas de Qwen3.
- Ejecución de código en un bucle agente de hasta 6 turnos con la herramienta `run_python`, donde las variables y funciones persisten entre llamadas.
- Razonamiento multi-paso orientado a depuración: escribe código, lo ejecuta, lee el resultado y corrige.
- Recuperación tras errores de código reales: según la model card, el 25 % de las trazas recuperan un error de código real.
- Capacidad de resolver problemas de programación tipo MBPP con una tasa de éxito del 72,22 % en el conjunto de evaluación.
- Modo thinking disponible en Qwen3, pero desactivado en la evaluación del autor (temperature 1.0, hasta 6 turnos, thinking off).

## Casos de uso

- Generación y verificación de funciones Python en pipelines de CI/CD: el modelo puede recibir una especificación y un test de ejemplo, escribir la función, ejecutarla con `run_python` y corregir errores antes de devolver el código final. Es adecuado porque su tasa de errores de formato de herramienta es del 0 %.
- Asistente de depuración interactivo: integrado en un bucle agente con un intérprete Python persistente, el modelo ejecuta fragmentos de código, inspecciona el resultado y corrige variables o funciones de forma iterativa.
- Evaluación educativa de programación: el modelo puede generar soluciones de referencia para problemas de nivel MBPP y ejecutarlas contra tests ocultos, sirviendo como base para corrección automática.
- Automatización de tareas de análisis de datos exploratorio: con una herramienta Python, el modelo puede escribir scripts breves que calculen estadísticas y verificar su salida antes de responder.
- Prototipado de agentes de código en local: al ser un modelo de 1,7 B con licencia Apache 2.0, puede desplegarse en hardware modesto para probar arquitecturas agente antes de escalar a modelos mayores.
- Generación de código asistida en entornos con restricciones de privacidad: al poder ejecutarse en una sola GPU consumer o en un nodo con memoria unificada, permite mantener el código y los datos dentro de la infraestructura local.
- Base para experimentos de SFT y RLHF: el modelo y su receta de entrenamiento (TRL SFTTrainer sobre trazas de profesor) sirven como punto de partida reproducible para investigar destilación de agentes en modelos pequeños.

## Benchmarks y rendimiento

Los datos de evaluación provienen de `scripts/unit1/evaluate.py` del curso Training Agents: 257 problemas MBPP `sanitized`, 3 muestras por problema, temperature 1.0, hasta 6 turnos, thinking off. La métrica es la media de la proporción de tests ocultos pasados, con ganancia emparejada problema a problema mediante bootstrap de 5.000 remuestreos.

| Modelo | Unidad | Score | Base en el mismo job | Ganancia emparejada [IC 95 %] | Mejor/peor/empate |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT (este modelo) | Unit 2 | 0,7222 | 0,4955 | +0,2268 [+0,1824, +0,2715] | 131/29/97 |
| Qwen3-1.7B-Distill | Unit 3 | 0,6217 | 0,4890 | +0,1327 [+0,0951, +0,1708] | 105/31/121 |
| Qwen3-1.7B-GRPO | Unit 4 | 0,6394 | 0,4950 | +0,1444 [+0,1059, +0,1829] | 98/27/132 |

| Modelo | Full pass | Clean first run | Errores de formato | Silent wrong | Recuperación de error de código | Turno p50 |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-1.7B (base) | 43 % | 52 % | 36 % | 43 % | 23 % | 2,2 s |
| Qwen3-1.7B-SFT (este modelo) | 66 % | 70 % | 0 % | 14 % | 25 % | 2,4 s |
| Qwen3-1.7B-Distill | 56 % | 60 % | 2 % | 26 % | 28 % | 3,5 s |
| Qwen3-1.7B-GRPO | 57 % | 95 % | 0 % | 38 % | 14 % | 1,8 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Los pesos publicados en float32 ocupan aproximadamente 6,9 GB; con cuantización a 8 bits o 4 bits el requisito de memoria se reduciría, aunque el autor no publica cifras de cuantización.
- Entrenamiento: se realizó en 1× NVIDIA DGX Spark (GB10 Grace Blackwell, 128 GB de memoria unificada) con un pico de aproximadamente 60 GB.
- Inferencia: al tratarse de un modelo de 1,7 B, cabe teóricamente en GPU consumer como RTX 4090 o RTX 3090, aunque no se han publicado mediciones específicas de latencia o VRAM en la información disponible.
- Opciones de despliegue: vLLM con soporte OpenAI-compatible (`--enable-auto-tool-choice --tool-call-parser hermes`), transformers, y por compatibilidad con Qwen3-1.7B, presumiblemente llama.cpp/Ollama/GGUF, aunque no se confirma en la información disponible.
- Latencia: turno p50 de 2,4 s en la evaluación del autor (en DGX Spark, con thinking off y hasta 6 turnos). No se ha publicado throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Score MBPP (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT | 1,72 B | No disponible | 0,7222 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Distill | ~1,7 B (base Qwen3-1.7B) | No disponible | 0,6217 | Apache 2.0 (heredada) | Hugging Face |
| Qwen3-1.7B-GRPO | ~1,7 B (base Qwen3-1.7B) | No disponible | 0,6394 | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible | 0,4955 (mismo job) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, aunque el entrenamiento con datos MBPP (inglés y Python) limita el comportamiento fuera de ese dominio.
- Riesgo de alucinación: la model card reporta un 14 % de "silent wrong" (respuestas incorrectas sin error visible) en la evaluación; aunque es una mejora respecto al 43 % del base, sigue siendo un riesgo relevante en producción.
- Limitaciones de idioma y contexto: el modelo está etiquetado solo para inglés y Python; no hay información sobre su rendimiento en otros idiomas ni sobre la longitud de contexto efectiva.
- Especialización: está ajustado específicamente para resolver problemas de MBPP con la herramienta `run_python`; su rendimiento fuera de esa distribución (otras herramientas, otros lenguajes) no está evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales más allá de las de la licencia del modelo base.
- Caveat para producción: el modelo no ha sido validado más allá de la evaluación del autor; el 0 % de errores de formato de herramienta está medido en el formato concreto del parser `hermes` de Qwen3 y con el prompt del curso, por lo que otros prompts o parsers podrían degradar el comportamiento.
- El modelo se publica con pesos en float32 (6,9 GB), lo que es ineficiente para despliegue; sería necesaria una conversión a bf16 o cuantización para uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/disham993/Qwen3-1.7B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de trazas: https://huggingface.co/datasets/training-agents-course/mbpp-teacher-traces
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Curso Training Agents: https://huggingface.co/learn/training-agents-course
- Script de evaluación: https://github.com/huggingface/training-agents-course/blob/main/scripts/unit1/evaluate.py
- Variante GRPO: https://huggingface.co/disham993/Qwen3-1.7B-GRPO
