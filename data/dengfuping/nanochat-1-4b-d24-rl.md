# dengfuping/nanochat-1.4b-d24-rl

## Resumen

nanochat-1.4b-d24-rl es un checkpoint de investigación de 1.384 millones de parámetros desarrollado por el usuario de Hugging Face dengfuping, que representa la etapa final de refuerzo (RL) de una tubería de entrenamiento base -> SFT -> RL sobre el proyecto nanochat. El modelo parte del checkpoint SFT `dengfuping/nanochat-1.4b-d24-sft` y aplica una época de aprendizaje por refuerzo con GRPO sobre el conjunto de entrenamiento de GSM8K (7.473 problemas), con una recompensa binaria basada únicamente en la corrección de la respuesta final tras invocar la herramienta calculadora.

El resultado principal es un aumento de la precisión en GSM8K del 3,18 % al 16,83 % (un factor de 5,3x respecto al checkpoint SFT), manteniendo prácticamente estables el resto de tareas de evaluación (ARC-Easy, ARC-Challenge y MMLU). Es relevante como artefacto reproducible de un estudio sobre cómo el RL con recompensa de corrección afecta a un modelo pequeño de tipo GPT entrenado desde cero, y documenta explícitamente el compromiso observado: la mejora en matemáticas viene acompañada de un descenso en HumanEval (de 10,37 % a 5,49 %), sin término KL que lo contenga.

El modelo está orientado a generación de texto en inglés, con formato de chat delimitado por tokens especiales, y se distribuye bajo licencia MIT en safetensors bf16 (2,77 GB) junto con una implementación autónoma en PyTorch (`model.py`) y un CLI de generación (`generate.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (implementación nanochat, `model.py` en PyTorch) |
| Parametros totales | 1.384.122.122 (1,38 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; escalares por capa en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, bf16, 2,77 GB); tokenizador en JSON (BPE, reconstruible con `tiktoken`) y `tokenizer.pkl` |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo GPT de 1,38 B de parámetros, con la nomenclatura `d24` del proyecto nanochat (que en la familia indica la configuración de profundidad/cabezas del estudio; el detalle exacto de capas y dimensiones no está publicado en la model card). Se entrenó en tres etapas encadenadas: un modelo base (`dengfuping/nanochat-1.4b-d24`, CORE 0,2586), un ajuste supervisado (`dengfuping/nanochat-1.4b-d24-sft`, ChatCORE 0,2225) y esta etapa de RL (ChatCORE 0,2375).

La etapa de RL utiliza GRPO (Group Relative Policy Optimization) sobre el split `main`/`train` de GSM8K (7.473 problemas), durante una época y 467 pasos. Cada paso procesa 16 problemas (8 por tarjeta) con 16 muestras por problema, es decir, 256 rollouts por paso, con temperatura 1,0, top-k 50 y un máximo de 256 tokens nuevos. La recompensa es binaria: la respuesta final tras la llamada a la herramienta calculadora coincide o no con la etiqueta de GSM8K. No se emplea término KL contra el modelo SFT. Las tasas de aprendizaje son 0,2 para embedding, 0,004 para unembedding y 0,02 para matrices, escaladas por 0,05 y con decaimiento lineal hasta 0. El entrenamiento completo llevó 3 h 17 min en 2x NVIDIA L20, con evaluación intermedia cada 60 pasos (pass@k sobre 100 problemas x 8 muestras).

## Capacidades

- Generación de texto en inglés con formato de chat delimitado por tokens especiales (`<|bos|>`, `<|user_start|>`, `<|user_end|>`, `<|assistant_start|>`, `<|assistant_end|>`).
- Razonamiento matemático elemental: problemas verbales de GSM8K, con mejora sustancial tras el RL (16,83 % de precisión frente al 3,18 % del SFT).
- Uso de herramienta calculadora durante la generación (el bucle de recompensa se define sobre la respuesta tras la llamada a la herramienta).
- Comprensión lectora y conocimiento general básico (ARC-Easy 62,21 %, ARC-Challenge 48,81 %, MMLU 36,31 %), sin cambios apreciables respecto al SFT.
- Generación de código muy limitada (HumanEval 5,49 %, con regresión respecto al SFT).
- Capacidad multilingüe: no disponible; solo inglés (una entrada en chino se decodifica como caracteres de reemplazo).
- Sin modo de razonamiento extendido, visión, audio ni soporte documentado de tool calling genérico más allá de la calculadora del entorno de entrenamiento.

## Casos de uso

- Estudio reproducible de RL en modelos pequeños: el checkpoint permite replicar la tubería base -> SFT -> RL con GRPO y comparar curvas de pass@k, recompensa media y longitud de completado (245 -> 127 tokens) en un entorno de 2 GPU L20 en menos de 4 horas.
- Investigación sobre recompensas binarias de corrección: sirve para analizar cómo una recompensa de solo corrección mejora GSM8K sin término KL y qué coste tiene en otras tareas (HumanEval cae de 17/164 a 9/164 aciertos).
- Evaluación de métodos de contención (KL, regularización, mezcla de tareas): al ser un artefacto pequeño y con código autocontenido (`model.py`, `generate.py`), es un banco de pruebas económico para probar variantes de GRPO.
- Docencia y formación en alineamiento: el modelo y su model card documentan de forma explícita los hiperparámetros, el presupuesto de cómputo y las métricas por etapa, lo que lo hace adecuado para explicar el ciclo SFT + RL en un curso.
- Generación de respuestas de chat en inglés para prototipos internos: con 1,38 B de parámetros y pesos bf16 de 2,77 GB, puede ejecutarse en una GPU de consumo para demos de conversación de un turno.
- Benchmark de infraestructura de inferencia: su tamaño permite medir latencia y throughput en GPUs modestas y comparar backends (PyTorch nativo frente a conversiones a GGUF) sin necesidad de clústeres.

## Benchmarks y rendimiento

Resultados publicados en la model card con muestreo determinista (temperatura 0, top-k 50) y el mismo script para las tres etapas:

| Tarea | Base | SFT | RL | Cambio vs SFT |
|---|---|---|---|---|
| ARC-Easy | 25,08 % | 62,92 % | 62,21 % | -0,71 |
| ARC-Challenge | 22,70 % | 48,72 % | 48,81 % | +0,09 |
| MMLU | 23,00 % | 36,63 % | 36,31 % | -0,32 |
| GSM8K | 0,00 % | 3,18 % | 16,83 % | +13,65 |
| HumanEval | 0,00 % | 10,37 % | 5,49 % | -4,88 |
| ChatCORE | -0,0113 | 0,2225 | 0,2375 | +0,0150 |

Evaluación intermedia durante el entrenamiento (100 problemas de test de GSM8K, 8 muestras cada uno, temperatura 1,0): pass@1 pasa del 1 % al 16 % y pass@8 del 13 % al 36 %. La recompensa media sube de 0,06 a 0,23 y la longitud media de completado baja de 245 a 127 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3 GB de pesos más el estado de activaciones y caché KV (el contexto máximo no está publicado, por lo que no puede acotarse la caché KV).
- GPU recomendadas: el entrenamiento se realizó en 2x NVIDIA L20; para inferencia basta una GPU con al menos 4-6 GB de VRAM en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 4 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: el repositorio incluye `model.py` (PyTorch puro), `generate.py` (CLI de un turno) y el tokenizador en JSON para `tiktoken`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. Como referencia de coste de cómputo, la evaluación de cinco tareas de chat tardó 12 min 27 s en el mismo entorno de 2x L20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanochat-1.4b-d24-rl (este) | 1,38 B | No disponible | 16,83 % | MIT | Hugging Face, safetensors bf16 |
| nanochat-1.4b-d24-sft | 1,38 B | No disponible | 3,18 % | MIT | Hugging Face, safetensors bf16 |
| nanochat-1.4b-d24 (base) | 1,38 B | No disponible | 0,00 % | MIT | Hugging Face, safetensors bf16 |

No se dispone en la información proporcionada de comparativas con modelos externos de tamaño similar (por ejemplo, familias de 1-2 B de otros proyectos); los únicos puntos de comparación documentados son las otras dos etapas de la misma familia nanochat.

## Limitaciones y advertencias

- Solo se recompensan tareas de respuesta correcta: la mejora se concentra en GSM8K y el resto de tareas (ARC, MMLU, HumanEval) quedan planas o bajan, tal como pide la función de recompensa.
- Ausencia de término KL contra el modelo SFT: la regresión en HumanEval (de 17/164 a 9/164 aciertos) no está contenida por diseño; los intervalos de Wilson al 95 % se solapan (6,6-16,0 % frente a 2,9-10,1 %), por lo que la muestra es pequeña, pero la dirección es negativa.
- Solo inglés: la mezcla de entrenamiento no incluye chino y una entrada en chino se decodifica como caracteres de reemplazo.
- Una sola época de RL no permite afirmar convergencia; una segunda época podría seguir moviendo pass@k.
- No está ajustado en seguridad: es un artefacto de investigación, no un producto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el MMLU del 36,31 % indica un conocimiento general limitado.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en conversaciones largas.
- Licencia MIT: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24-rl
- Checkpoint SFT base: https://huggingface.co/dengfuping/nanochat-1.4b-d24-sft
- Checkpoint base: https://huggingface.co/dengfuping/nanochat-1.4b-d24
- Colección nanochat 1.4B d24: https://huggingface.co/collections/dengfuping/nanochat-14b-d24-6b1f8fcd1be747ba0b37cbfe
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
