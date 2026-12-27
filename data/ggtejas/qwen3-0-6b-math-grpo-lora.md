# ggtejas/qwen3-0.6b-math-grpo-lora

## Resumen

`ggtejas/qwen3-0.6b-math-grpo-lora` es un adaptador LoRA de rango 64 sobre el modelo base `Qwen/Qwen3-0.6B-Base`, entrenado con GRPO (Group Relative Policy Optimization) para mejorar el razonamiento matemático. Lo publica el usuario de Hugging Face ggtejas y está pensado como una pieza experimental: un adaptador ligero (0,2 GB de repositorio en formato safetensors) que se aplica sobre los pesos del modelo base de 0,6 mil millones de parámetros de la familia Qwen3.

El entrenamiento se hizo durante 600 actualizaciones de GRPO con un conjunto de 1.667 problemas del dataset MATH, seleccionados porque el modelo base los resolvía en alguno de 8 intentos pero no siempre. La recompensa era binaria: 1 si la respuesta dentro de `\boxed{}` era correcta y 0 en caso contrario, con un recorte de la ratio por token de 0,2. El resultado declarado por el autor es una mejora notable en pass@1 sobre MATH-500 (de 27,6 % a 46,4 %) y en GSM8K (de 47,8 % a 63,5 %).

Su relevancia es metodológica más que de producción: demuestra que un ajuste LoRA pequeño con GRPO puede desplazar de forma sustancial el rendimiento matemático de un modelo de 0,6B, y publica el código y los resultados completos en un repositorio de GitHub. No obstante, es un adaptador muy joven (creado el 27 de diciembre de 2026, con 0 descargas), entrenado con una única semilla y sin evaluación exhaustiva fuera de los conjuntos matemáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre transformer denso Qwen3-0.6B-Base |
| Parámetros totales | no disponible (base de 0,6B; el adaptador LoRA ocupa 0,2 GB en repositorio) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B-Base; no se especifica en la model card) |
| Tipos de cuantización | no disponible (el repositorio contiene safetensors del adaptador; la cuantización depende del modelo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-0.6B-Base`, un transformer denso de 0,6 mil millones de parámetros de la familia Qwen3. Al tratarse de un adaptador PEFT, no redefine la arquitectura: se inyectan matrices de bajo rango (rank 64) en las capas del modelo base, de modo que la inferencia requiere cargar primero `Qwen/Qwen3-0.6B-Base` y después aplicar el adaptador con la librería `peft`.

El entrenamiento utiliza GRPO mediante `trl`, con 600 actualizaciones sobre 1.667 problemas de MATH. El conjunto de entrenamiento se filtró para quedarse con problemas que el modelo base resolvía en al menos uno de 8 intentos pero no en todos, lo que concentra el aprendizaje en casos con señal de recompensa. La recompensa es binaria según la corrección del contenido de `\boxed{}`, y el ratio de probabilidad por token se recorta en un rango de 0,2. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO; el autor señala explícitamente que es una única ejecución con una sola semilla.

Un detalle operativo importante: el prompt esperado es texto plano, sin plantilla de chat. El formato indicado es la pregunta, un salto de línea, la instrucción `Please reason step by step, and put your final answer within \boxed{}.` y un salto de línea final. La model card menciona etiquetas think de forma implícita al hablar de razonamiento paso a paso, pero el entrenamiento se hizo sin plantilla conversacional.

## Capacidades

- Generación de texto en inglés orientada a razonamiento matemático paso a paso.
- Resolución de problemas aritméticos y de matemáticas de competición (MATH, GSM8K, GSM-Symbolic).
- Producción de respuestas finales en formato `\boxed{}`, lo que facilita la extracción automática de la solución.
- Razonamiento de un solo turno con instrucción fija en texto plano; no se documenta soporte de plantilla de chat.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés según la etiqueta `language: en`.

## Casos de uso

- Evaluación de métodos de RL para matemáticas: el adaptador sirve como referencia reproducible de cómo GRPO con recompensa binaria y LoRA rank 64 mejora un modelo de 0,6B; el repositorio de GitHub incluye código y resultados completos.
- Generación aumentada con verificación en pipelines educativos: el formato `\boxed{}` permite extraer la respuesta y comprobarla contra una solución de referencia, lo que encaja en tutores automáticos de matemáticas básicas.
- Prototipado de bajo coste en GPU de consumo: al ser un adaptador de 0,2 GB sobre un base de 0,6B, se puede probar en portátiles o GPUs modestas antes de invertir en modelos mayores.
- Benchmark interno de modelos pequeños: útil como línea base para comparar estrategias de ajuste (SFT frente a GRPO, distintos ranks LoRA) sobre el mismo modelo base.
- Investigación sobre el efecto del filtrado de datos: el conjunto de 1.667 problemas filtrados por tasa de éxito del base es un ejemplo concreto para estudiar cómo influye la selección de datos en el rendimiento final.
- Análisis de la brecha entre pass@1 y pass@k: con resultados publicados a k=1 y k=64 en MATH-500, el adaptador permite estudiar cuánto de la mejora viene de resolver mejor y cuánto de terminar la respuesta con más frecuencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (pass@k a temperatura 1,0, hasta 1.024 tokens nuevos):

| Conjunto de test | k | Base | Este adaptador |
|---|---|---|---|
| MATH-500 | 1 | 27,6 % | 46,4 % |
| MATH-500 | 64 | 81,0 % | 88,0 % |
| GSM8K | 1 | 47,8 % | 63,5 % |
| GSM-Symbolic | 1 | 39,1 % | 57,9 % |

El autor advierte de que parte de la ganancia procede de terminar la respuesta con más frecuencia y que los datos corresponden a una única ejecución con una sola semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del base (0,6B) y del adaptador (0,2 GB), la inferencia en fp16/bf16 debería situarse en torno a 1,2-2 GB de VRAM, y menos con cuantización de 4 bits, aunque el autor no publica mediciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4 GB de VRAM sería suficiente en teoría.
- GPU de consumo: cabe previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon con suficiente memoria unificada, siempre que se pueda cargar `Qwen/Qwen3-0.6B-Base`.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft` sobre el modelo base; también sería convertible a GGUF mediante herramientas de la comunidad, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggtejas/qwen3-0.6b-math-grpo-lora` | 0,6B base + LoRA rank 64 | no disponible | MATH-500 pass@1 46,4 %; GSM8K 63,5 % | Apache 2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen3-0.6B-Base` | 0,6B | no disponible aquí | MATH-500 pass@1 27,6 %; GSM8K 47,8 % | Apache 2.0 | Hugging Face |
| Otros adaptadores matemáticos de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más sólida es contra su propio modelo base, ya que el autor publica ambas columnas. No se dispone de datos de otros adaptadores o modelos de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una única semilla y una sola ejecución: la variabilidad de los resultados no está cuantificada.
- Conjunto de entrenamiento pequeño (1.667 problemas) y filtrado según el comportamiento del base, lo que puede introducir sesgo hacia problemas de dificultad intermedia.
- Evaluación limitada a MATH-500, GSM8K y GSM-Symbolic; no hay datos de razonamiento general ni de código.
- Soporte exclusivamente en inglés (`language: en`); el comportamiento en castellano no está validado.
- Requiere prompt en texto plano sin plantilla de chat; usar una plantilla conversacional puede degradar el rendimiento.
- La recompensa binaria basada en `\boxed{}` no verifica el razonamiento intermedio, solo la respuesta final, por lo que puede premiar cadenas de razonamiento incorrectas que acaban en una respuesta correcta.
- Riesgo de alucinación en problemas fuera de la distribución matemática del entrenamiento.
- Licencia Apache 2.0, permisiva para uso comercial, pero el adaptador se apoya en el modelo base Qwen3, cuyas condiciones de uso también aplican.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggtejas/qwen3-0.6b-math-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Código y resultados completos: https://github.com/garg-tejas/teaching-mistral-to-think/tree/claude/optimistic-fermi-5om2kh
