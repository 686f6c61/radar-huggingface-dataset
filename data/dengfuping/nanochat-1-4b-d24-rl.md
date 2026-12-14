# dengfuping/nanochat-1.4b-d24-rl

## Resumen

nanochat-1.4b-d24-rl es un checkpoint de investigación publicado por dengfuping que cierra la cadena de entrenamiento base -> SFT -> RL sobre la arquitectura nanochat, una implementación minimalista de tipo GPT entrenada desde cero. El modelo parte del checkpoint SFT `dengfuping/nanochat-1.4b-d24-sft` y aplica una época de aprendizaje por refuerzo con GRPO sobre el split de entrenamiento de GSM8K, con una recompensa binaria basada únicamente en la corrección de la respuesta final. El resultado principal es un salto en GSM8K del 3,18% al 16,83%, un factor de 5,3x respecto al SFT.

El modelo tiene 1.384.122.122 parámetros (aproximadamente 1,4 mil millones) en precisión bf16, con un tamaño de repositorio de 2,8 GB. Está pensado como artefacto de investigación para estudiar el efecto del RL con recompensa de corrección sobre un modelo pequeño, no como producto listo para producción. La relevancia actual reside en que documenta de forma transparente el intercambio entre ganancia en razonamiento matemático y degradación en otras tareas (HumanEval cae de 10,37% a 5,49%), un fenómeno típico del RL sin término KL.

La licencia es MIT y el modelo solo soporta inglés. No hay datos publicados sobre longitud de contexto ni sobre cuantizaciones disponibles más allá de los pesos bf16 en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (implementación nanochat, definida en `model.py`) |
| Parámetros totales | 1.384.122.122 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; escalares por capa en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 2,77 GB, bf16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT implementado de forma autónoma en `model.py` (solo depende de `torch`), con tokenizador BPE reconstruible mediante `tiktoken`. El checkpoint parte del SFT `d24a64r12` en el paso 467 y se entrena con GRPO durante una época sobre el split `main`/`train` de GSM8K (7.473 problemas), lo que supone 467 pasos con lote de 16 problemas por paso (8 por tarjeta) y 16 muestras por problema, es decir, 256 rollouts por paso. El muestreo usa temperatura 1,0, top-k 50 y un máximo de 256 tokens nuevos.

La recompensa es binaria: la respuesta final tras la llamada a la herramienta calculadora coincide o no con la etiqueta de GSM8K. No se aplica término KL contra el modelo SFT, lo que deja sin regular la deriva del modelo. Las tasas de aprendizaje son 0,2 para embedding, 0,004 para unembedding y 0,02 para matrices, escaladas por 0,05 y con decaimiento lineal hasta cero. El entrenamiento completo llevó 3 h 17 m en 2x NVIDIA L20, y la evaluación de cinco tareas tardó 12 m 27 s. Durante el entrenamiento se evaluó cada 60 pasos con pass@k sobre 100 problemas del test de GSM8K con 8 muestras cada uno.

## Capacidades

- Generación de texto conversacional de un turno mediante el CLI `generate.py`, con formato de plantilla `<|bos|> <|user_start|> ... <|user_end|> <|assistant_start|> ... <|assistant_end|>`.
- Razonamiento matemático de problemas verbales (word problems) de tipo GSM8K, con uso de una herramienta calculadora durante la generación.
- Uso de herramienta calculadora (tool call) integrada en el flujo de respuesta, incentivada por la recompensa de corrección.
- Evaluación de bits-per-byte mediante `token_bytes.pt` (mapa de id de token a bytes crudos).
- Capacidad multilingüe: no disponible; solo inglés, y una entrada en chino produce caracteres de reemplazo.
- Sin modo de razonamiento extendido, sin visión ni audio, sin soporte de agentes multi-paso más allá del bucle de calculadora.

## Casos de uso

- Investigación sobre RL con recompensa verificable: sirve como referencia reproducible para estudiar cómo GRPO con recompensa binaria afecta a un modelo de 1,4B, con la curva completa base -> SFT -> RL documentada.
- Reproducción de experimentos de razonamiento matemático: el repositorio incluye `model.py`, `generate.py` y los pesos, lo que permite reentrenar o extender el pipeline en 2x NVIDIA L20 en unas pocas horas.
- Evaluación de olvido catastrófico: el checkpoint es útil para medir la degradación en HumanEval (de 10,37% a 5,49%) y en MMLU (de 36,63% a 36,31%) al aplicar RL sin KL, como caso de estudio controlado.
- Generación de respuestas a problemas aritméticos sencillos en inglés: el modelo resuelve una fracción de GSM8K (16,83%) usando la calculadora, adecuado para demostraciones y pruebas de concepto, no para producción.
- Análisis de eficiencia de muestreo: la reducción de longitud media de finalización de 245 a 127 tokens durante el RL permite estudiar el efecto de la recompensa sobre la verbosidad.
- Fine-tuning posterior sobre tareas específicas de matemáticas: al ser un checkpoint intermedio con licencia MIT, se puede partir de él para SFT adicional en dominios acotados.
- Docencia y divulgación: el tamaño de 1,4B y la implementación autocontenida lo hacen apto para explicar el ciclo completo de entrenamiento de un LLM en cursos y talleres.

## Benchmarks y rendimiento

Resultados con muestreo determinista (temperatura 0, top_k 50) y el mismo script para los tres modelos:

| Tarea | Base | SFT | RL | Cambio vs SFT |
|---|---|---|---|---|
| ARC-Easy | 25,08% | 62,92% | 62,21% | -0,71 |
| ARC-Challenge | 22,70% | 48,72% | 48,81% | +0,09 |
| MMLU | 23,00% | 36,63% | 36,31% | -0,32 |
| GSM8K | 0,00% | 3,18% | 16,83% | +13,65 |
| HumanEval | 0,00% | 10,37% | 5,49% | -4,88 |
| ChatCORE | -0,0113 | 0,2225 | 0,2375 | +0,0150 |

Evaluación held-out durante el entrenamiento (100 problemas del test de GSM8K, 8 muestras cada uno, temperatura 1,0): pass@1 de 1% a 16%, pass@8 de 13% a 36%. La recompensa media pasó de 0,06 a 0,23 y la longitud media de finalización de 245 a 127 tokens. La caída en HumanEval (de 17/164 a 9/164) tiene intervalos de Wilson al 95% solapados (6,6-16,0% frente a 2,9-10,1%), por lo que la muestra es demasiado pequeña para afirmar una rotura de la capacidad de código.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de secuencia.
- GPU recomendadas: el entrenamiento se realizó en 2x NVIDIA L20; para inferencia basta una GPU consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; también en GPUs de datacenter como A100, H100 o L40S.
- Opciones de despliegue: al no publicarse GGUF ni cuantizaciones, el despliegue estándar es mediante `generate.py` con `torch`, `safetensors` y `tiktoken`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de evaluación (12 m 27 s para las cinco tareas de chat) y el de entrenamiento (3 h 17 m en 2x L20).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nanochat-1.4b-d24-rl | 1,38B | no disponible | 16,83% | 5,49% | MIT | Hugging Face |
| nanochat-1.4b-d24-sft (etapa previa) | 1,38B | no disponible | 3,18% | 10,37% | MIT | Hugging Face |
| Modelos de ~1,4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de tamaño similar en la información proporcionada, por lo que la comparativa externa queda como no disponible. La comparación más informativa es interna, contra la etapa SFT del mismo pipeline.

## Limitaciones y advertencias

- Solo se recompensan tareas de respuesta correcta: las matemáticas mejoran, pero ARC, MMLU y HumanEval se mantienen planas o bajan, que es lo que pide la función de recompensa.
- Sin restricción KL, la regresión en HumanEval queda sin regular por diseño.
- Solo inglés: la mezcla no incluye chino y una entrada en chino produce caracteres de reemplazo.
- Una época no basta para afirmar convergencia; una segunda época podría mover todavía pass@k.
- No está ajustado en seguridad: es un artefacto de investigación, no un producto.
- Riesgo de alucinación y sesgos: no documentados explícitamente, pero esperables en un modelo de 1,4B entrenado sobre datos limitados y sin evaluación de sesgo.
- El uso comercial está permitido por la licencia MIT, pero la calidad y la fiabilidad del modelo no son adecuadas para producción sin validación adicional.
- La ausencia de cuantizaciones publicadas limita el despliegue en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dengfuping/nanochat-1.4b-d24-rl
- Checkpoint SFT base: https://huggingface.co/dengfuping/nanochat-1.4b-d24-sft
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
