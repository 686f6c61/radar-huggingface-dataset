# davidheineman/r1-1.5b-grpo-32000-rollouts

## Resumen

`davidheineman/r1-1.5b-grpo-32000-rollouts` es un adaptador LoRA (PEFT) entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo publica el usuario davidheineman como parte de un trabajo etiquetado como "science-of-rl-data", orientado al estudio del uso de datos en el aprendizaje por refuerzo. No se trata de un modelo completo, sino de un conjunto de pesos delta que debe cargarse sobre el modelo base de DeepSeek.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros, destilado por DeepSeek a partir de su familia R1 y construido sobre la arquitectura Qwen2.5. El adaptador añade un ajuste fino por refuerzo con 32.000 rollouts (según indica el nombre del repositorio) para alinear el comportamiento del estudiante en tareas de razonamiento. El repositorio tiene un tamaño de 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación experimental, sin model card detallada, sin licencia declarada y sin benchmarks publicados. Resulta útil para quienes investigan metodologías de RL sobre modelos pequeños, pero no está pensado como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5, destilado de DeepSeek-R1) + adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, dato no confirmado en este repositorio) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion depende del modelo base cargado |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only con atención causal estándar y 1.500 millones de parámetros, resultado de destilar el comportamiento de razonamiento de la familia DeepSeek-R1 en la arquitectura Qwen2.5. El ajuste se realiza con GRPO, un algoritmo de optimización por política que estima la ventaja relativa de un grupo de respuestas muestreadas para una misma pregunta, evitando la necesidad de un modelo crítico separado.

Según la model card, se trata de uno de los "estudiantes LoRA finales" de una comparación de expertos sobre una única pregunta, y el nombre del repositorio indica 32.000 rollouts de entrenamiento. No se especifican la composición del dataset, el número de tokens vistos, si hubo etapas de SFT previas ni hiperparámetros del entrenamiento. La etiqueta "science-of-rl-data" sugiere que el objetivo es estudiar la influencia de los datos en el proceso de RL, no maximizar el rendimiento final.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base.
- Razonamiento multi-paso con etiquetas think, ya que el modelo base se destila de DeepSeek-R1 y emplea ese formato de cadena de pensamiento.
- Resolución de problemas matemáticos y de lógica sencillos, propios de un modelo de 1,5B parámetros.
- Generación de código básico, limitada por el tamaño del modelo.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación en science of RL data: reproducir el pipeline de GRPO con 32.000 rollouts sobre un modelo pequeño para estudiar cómo afectan los datos de entrenamiento a la política resultante. El adaptador sirve como referencia o baseline frente a otras variantes del mismo experimento.
- Comparación de estudiantes LoRA: cargar este adaptador y otros del mismo autor sobre el mismo modelo base para medir diferencias de comportamiento en la misma pregunta de evaluación.
- Experimentos académicos de alineación: usar el par base + adaptador para analizar el efecto del RL en la distribución de respuestas y en la longitud de las cadenas de razonamiento.
- Prototipado de bajo coste en local: al requerir solo 1,5B parámetros más un delta LoRA, se puede ejecutar en una GPU de consumo para pruebas de concepto de razonamiento con etiquetas think.
- Docencia y divulgación: ilustrar cómo se aplica PEFT sobre un modelo destilado de R1 sin necesidad de infraestructura grande.
- Evaluación de robustez de adaptadores: comprobar cómo se degrada o mantiene el rendimiento del modelo base al aplicar un ajuste RL ligero, útil para estudiar olvido catastrófico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en precisión completa (fp16/bf16) ocupa aproximadamente 3 GB de pesos; el adaptador LoRA añade una cantidad marginal (repo de 0,1 GB). En cuantización de 4 bits, el modelo base puede ocupar en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más, e incluso en algunas integradas con cuantización agresiva.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft`; para servir en producción conviene fusionar el adaptador con el modelo base y exportar a vLLM, TGI o llama.cpp (previa conversión a GGUF). Ollama es viable tras la fusión y conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-grpo-32000-rollouts (este) | 1,5B + LoRA | No disponible | Adaptador PEFT sobre R1-Distill-Qwen-1.5B | No disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens (según model card del base) | Modelo completo | MIT (según el base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Modelo completo | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | 32.768 tokens | Modelo completo | MIT (según el base) | Hugging Face |

La comparación directa con los modelos completos no es del todo equivalente, ya que este repositorio solo contiene el delta LoRA y requiere el modelo base para funcionar. Frente a ellos, la principal diferencia es que no aporta un artefacto autónomo ni garantías de licencia propias.

## Limitaciones y advertencias

- No se declara licencia en el repositorio; esto impide conocer si el uso comercial está permitido y obliga a consultar la licencia del modelo base antes de cualquier despliegue.
- No hay model card detallada ni documentación de sesgos, datos de entrenamiento o evaluación, lo que dificulta auditar el comportamiento del adaptador.
- Riesgo de alucinación inherente a un modelo de 1,5B parámetros, acentuado en tareas de razonamiento complejo y matemáticas.
- El adaptador está entrenado sobre una única pregunta según la model card, por lo que su generalización a otras tareas es dudosa.
- El repositorio no registra descargas ni likes, señal de que no ha sido validado por la comunidad.
- No se especifican idiomas soportados; se asume el comportamiento multilingüe del modelo base, pero sin garantías.
- Al ser un adaptador PEFT, cualquier uso en producción requiere fusionarlo con el base y verificar la compatibilidad de versiones de `peft` y `transformers`.
- La fecha de creación del repositorio (2026-12-11) y la ausencia de métricas hacen recomendable tratar este artefacto como experimental y no como base para sistemas críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-grpo-32000-rollouts
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de TRL (incluye GRPO): https://huggingface.co/docs/trl
