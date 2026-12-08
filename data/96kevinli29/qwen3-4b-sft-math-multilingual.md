# 96kevinli29/Qwen3-4B-SFT-Math-Multilingual

## Resumen

Qwen3-4B-SFT-Math-Multilingual es un ajuste fino supervisado (SFT) de Qwen/Qwen3-4B publicado por el usuario 96kevinli29. El modelo parte de la base de 4.411.424.256 parámetros de Qwen3-4B y se entrena con 43.218 soluciones matemáticas de cadena de pensamiento larga en seis idiomas (inglés, chino, español, francés, árabe y ruso). El objetivo central es corregir un sesgo conocido de los modelos de razonamiento abiertos: resolver problemas planteados en francés, español o árabe pero razonar internamente en inglés, lo que impide al usuario verificar el razonamiento.

La contribución principal es que el modelo razona en el idioma de la pregunta. Según los datos del autor, la proporción de respuestas no inglesas que razonan en el idioma solicitado pasa del 39,8% en el modelo base al 99,4% tras el SFT. Es un checkpoint de la época 2 de entrenamiento y está pensado como punto de partida para RL posterior, no como modelo final de producción.

El modelo es relevante para investigadores que trabajan en razonamiento multilingüe y equidad lingüística, y para desarrolladores que necesitan un modelo pequeño (4B) capaz de generar cadenas de pensamiento matemático auditables en español, francés, árabe o ruso. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de evaluación de 24.576 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full-parameter fine-tuning) sobre Qwen/Qwen3-4B, un transformer causal denso de 4.411 millones de parámetros. No se trata de una arquitectura nueva ni de una mezcla de expertos: se conserva la topología del modelo base y se modifican los pesos mediante SFT supervisado.

El entrenamiento utiliza el dataset OpenR1-Math-Multilingual-43k (43.218 soluciones de matemáticas con cadena de pensamiento larga en seis idiomas), derivado a su vez de open-r1/OpenR1-Math-220k. El checkpoint publicado corresponde a la época 2. No se documentan en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO; el autor indica explícitamente que el modelo está pensado como warm start para RL, y remite a sus variantes RL-Mul y RL-Sum para corregir el problema de bucles de repetición.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento larga (chain-of-thought).
- Razonamiento en el idioma de la pregunta: 99,4% de las respuestas no inglesas razonan en el idioma solicitado según el autor.
- Soporte multilingüe en inglés, chino, español, francés, árabe y ruso.
- Generación de soluciones paso a paso auditables por el usuario en su propio idioma.
- Capacidad de resolución de problemas de competición (AIME, AMC) en los seis idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: el modelo base Qwen3-4B lo incorpora, pero no se documenta explícitamente su comportamiento en este ajuste.
- Visión y audio: no soportados.

## Casos de uso

- Tutoría matemática multilingüe: el modelo puede explicar la resolución de un problema en español, francés o árabe mostrando el razonamiento completo en ese idioma, lo que permite al estudiante seguir y verificar cada paso en lugar de recibir solo la respuesta final.
- Evaluación de modelos de razonamiento: sirve como referencia para medir si un modelo razona en el idioma solicitado, gracias a su métrica de "delivered" (respuesta correcta, en el idioma pedido y terminada) sobre AIME y AMC.
- Investigación en equidad lingüística: permite estudiar el sesgo de razonamiento en inglés frente al idioma de la pregunta, comparando el modelo base con este checkpoint SFT.
- Punto de partida para RL: el autor lo posiciona como warm start para pipelines de reinforcement learning en razonamiento multilingüe, antes de aplicar las variantes RL-Mul o RL-Sum que eliminan los bucles de repetición.
- Generación de datasets sintéticos de matemáticas: puede producir soluciones razonadas en seis idiomas para ampliar corpus de entrenamiento o evaluación.
- Asistencia en investigación matemática en ruso o árabe: para equipos que trabajan en esos idiomas y necesitan un modelo que razone y explique en la lengua de trabajo, con contexto de hasta 24.576 tokens en evaluación.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B, cabe en GPUs de consumo con cuantización, lo que facilita pruebas locales de razonamiento multilingüe.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Medias sobre chino, español, francés, árabe y ruso:

| Metrica | Released (base) | SFT (este modelo) | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| No terminado | 4,7% | 21,1% | 1,2% | 1,8% |
| Delivered J@1 | 28,6% | 60,2% | 59,8% | 61,4% |
| Delivered J@16 | 35,7% | 84,6% | 83,1% | 83,7% |
| Delivered en 8K tokens | 22,0% | 47,0% | 55,9% | 56,7% |
| Mediana de respuesta (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Resultados por idioma del checkpoint SFT:

| Idioma | Correcto | En idioma | No terminado | J@1 | J@16 | Mediana tokens |
|---|---|---|---|---|---|---|
| Inglés | 71,8% | 100,0% | 3,2% | 71,7% | 94,3% | 5.369 |
| Chino | 57,5% | 99,9% | 20,8% | 57,3% | 85,7% | 5.946 |
| Español | 64,8% | 99,6% | 12,3% | 64,6% | 87,1% | 7.044 |
| Francés | 64,9% | 99,0% | 12,9% | 64,6% | 87,1% | 7.512 |
| Árabe | 56,1% | 98,4% | 31,7% | 53,6% | 80,0% | 9.103 |
| Ruso | 63,9% | 99,9% | 27,5% | 61,2% | 82,9% | 8.760 |

Otros benchmarks (media no inglesa, métrica Delivered):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9 GB en FP16/BF16 para los 4.411 millones de parámetros; aproximadamente 2,5-3 GB en cuantización de 4 bits, y 5-6 GB en 8 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090 o RTX 3090 para uso individual en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 u 8 bits (RTX 3060 Ti, RTX 4060, RTX 3070, etc.).
- Opciones de despliegue: transformers (referencia del autor), vLLM, TGI, llama.cpp y Ollama mediante conversión a GGUF (no se documenta un GGUF oficial en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada. La mediana de respuesta en evaluación es de 5.369 a 9.103 tokens según idioma, lo que implica generaciones largas y latencia elevada en problemas matemáticos complejos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento en idioma solicitado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-Multilingual (este) | 4,41B | no disponible (eval. 24.576) | 99,4% (no inglés) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,41B | no disponible | 39,8% (no inglés) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4,41B | no disponible | 99,6% (no inglés) | no disponible | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4,41B | no disponible | 99,7% (no inglés) | no disponible | Hugging Face |

La comparación con otros modelos de 4B fuera de la familia Qwen3 no está disponible en la información proporcionada. Frente al modelo base, este SFT mejora la métrica de razonamiento en idioma (39,8% a 99,4%) y la entrega J@1 (28,6% a 60,2%), a costa de reducir la precisión bruta de respuesta (76,2% a 61,4%) y aumentar las respuestas no terminadas (4,7% a 21,1%).

## Limitaciones y advertencias

- Bucles de repetición: el 21,1% de las respuestas no inglesas no terminan, según el propio autor. En producción es necesario aplicar las variantes RL o mecanismos externos de corte.
- Precisión inferior al modelo base: la tasa de respuesta correcta baja del 76,2% al 61,4% en la media no inglesa, por lo que el SFT prioriza el idioma sobre la exactitud.
- Razonamiento más largo: la mediana de tokens sube de 5.824 a 7.673, lo que incrementa coste y latencia.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; al ser un modelo de razonamiento matemático, puede generar pasos plausibles pero incorrectos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Cobertura lingüística limitada a seis idiomas (en, zh, es, fr, ar, ru); no se garantiza comportamiento en otros.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; no deben tomarse como mediciones independientes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones heredadas de Qwen3-4B y de los datasets de entrenamiento.
- No es un modelo final: el autor lo describe como warm start para RL, no como modelo listo para producción sin post-procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-Multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset original: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Variante RL-Mul: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Variante RL-Sum: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
