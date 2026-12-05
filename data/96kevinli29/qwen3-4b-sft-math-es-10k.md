# 96kevinli29/Qwen3-4B-SFT-Math-es-10k

## Resumen

Qwen3-4B-Math-SFT-Spanish-10k es un ajuste fino supervisado (SFT) de Qwen3-4B realizado por el autor 96kevinli29 (Hongyang Li y colaboradores, con la comunidad Sea-Fill) sobre 9.491 trazas largas de razonamiento matemático en castellano, traducidas automáticamente desde las trazas en inglés del dataset OpenR1-Math-220k. El modelo se publica como checkpoint de la época 1 de un entrenamiento configurado a 3 épocas y su propósito es servir de control experimental en el artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027), que investiga si entrenar en seis idiomas a la vez degrada el rendimiento frente a entrenar en uno solo.

Arquitectónicamente hereda de Qwen3-4B: un transformer causal denso de 4.411.424.256 parámetros (aproximadamente 4,4 mil millones), con ventana de contexto nativa de 32.768 tokens y capacidad de extenderse hasta 131.072 tokens mediante YaRN, plantilla de chat con modo thinking activable y soporte multilingüe amplio en el modelo base. Este ajuste concreto está especializado en matemáticas y en castellano, y no está pensado como modelo de propósito general.

Su relevancia es metodológica más que de producto: permite aislar el efecto del multilingüismo en el post-entrenamiento comparando directamente con el modelo hermano de seis idiomas (Qwen3-4B-Multilingual-Reasoning-SFT) sobre el mismo conjunto de 70 problemas de competición. Es, por tanto, una pieza de investigación reproducible con licencia Apache 2.0, útil para quien quiera estudiar dinámicas de razonamiento monolingüe o necesite una base matemática en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), con modo thinking y plantilla de chat Qwen3 |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; el modelo base Qwen3-4B soporta hasta 131.072 tokens con YaRN |
| Tipos de cuantizacion | No especificados en la informacion disponible; al ser safetensors bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | Espanol (idioma declarado y objetivo del ajuste); evaluado en espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repositorio 8,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con atención completa, RoPE y plantilla de chat que alterna modo thinking y modo no-thinking. El ajuste es de parámetros completos (full-parameter), no LoRA: se entrenó con el trainer SFT de verl sobre FSDP, en 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide), en bfloat16 con gradient clipping de 1.0. La función objetivo es entropía cruzada a nivel de token sobre toda la respuesta, incluyendo la traza de razonamiento, con optimizador AdamW, learning rate 2e-5 con decaimiento coseno hasta 0,1×, warmup ratio 0,01 y weight decay 0,1. El batch fue de 4 trazas con contexto de hasta 32.768 tokens; se configuraron 3 épocas y solo se publica el checkpoint de la época 1.

Los datos son 9.491 soluciones largas de chain-of-thought matemático en castellano, obtenidas traduciendo automáticamente las trazas en inglés de OpenR1-Math-220k. No hay constancia de RLHF, DPO ni verificación por filtro de recompensa en esta ficha: es SFT puro sobre trazas destiladas. La innovación no está en la arquitectura sino en el diseño experimental: este checkpoint es el control monolingüe que se compara contra el modelo de seis idiomas entrenado con el mismo pipeline, aislando el coste o beneficio del entrenamiento multilingüe conjunto.

## Capacidades

- Razonamiento matemático de competición con cadenas de pensamiento largas en castellano (hasta 24.576 tokens de generación en la evaluación publicada).
- Generación de texto y resolución de problemas paso a paso con modo thinking activado mediante la plantilla de chat Qwen3 (etiquetas think).
- Respuesta en castellano de forma consistente: 100,0% de las respuestas evaluadas se emitieron en el idioma solicitado.
- Capacidad de responder también en inglés, aunque el ajuste se centró en castellano; evaluado en ambos idiomas.
- Soporte de conversación multi-turno mediante la plantilla de chat estándar de Qwen3.
- Tool calling y function calling: no documentados específicamente para este checkpoint, aunque heredables del modelo base; no disponible como capacidad verificada.
- Capacidades de agente y razonamiento multi-paso: parcialmente, vía cadenas de pensamiento largas; sin entrenamiento específico de agentes documentado.
- Sin capacidades de visión ni audio (modelo exclusivamente de texto).

## Casos de uso

- Investigación sobre post-entrenamiento multilingüe: usar este checkpoint como control monolingüe frente al modelo de seis idiomas sobre el mismo conjunto de problemas, replicando el diseño del artículo y midiendo la métrica J (correcto, en idioma y terminado).
- Tutoría matemática en castellano: el modelo genera soluciones paso a paso en español para problemas de nivel AMC/AIME, adecuado para entornos educativos donde se quiere la traza de razonamiento visible y no solo la respuesta final.
- Generación de datos sintéticos de razonamiento en español: producir trazas CoT matemáticas en castellano para ampliar datasets de entrenamiento o para destilar en modelos más pequeños.
- Evaluación de robustez lingüística: medir la tasa de respuestas que terminan correctamente y en el idioma pedido (J@1, J@16) para estudiar bucles de repetición y fallos de terminación en modelos pequeños.
- Prototipado de asistentes de resolución de problemas con contexto largo: aprovechar la ventana de 32.768 tokens para problemas con enunciados extensos o conversaciones de varias iteraciones.
- Base para ajustes posteriores en dominios matemáticos específicos (álgebra, geometría, cálculo) en castellano, partiendo de un modelo ya alineado al idioma y con licencia permisiva.
- Despliegue en entornos con recursos limitados: con 4,4 B de parámetros, cabe en GPU de consumo tras cuantización, lo que permite servir un razonador matemático en español sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. La métrica J exige respuesta correcta, en el idioma solicitado y terminada.

| Metrica | Ingles | Espanol |
|---|---|---|
| Correcto | 68,8% | 64,6% |
| En idioma | 99,8% | 100,0% |
| No termino | 6,7% | 10,7% |
| J@1 | 68,8% | 64,6% |
| J@16 | 88,6% | 88,6% |
| J@1, Qwen3-4B publicado | 80,4% | 0,1% |
| J@1, SFT multilingue (6 idiomas) | 71,7% | 64,6% |

El dato más relevante: el Qwen3-4B original prácticamente no responde en castellano (0,1% J@1), mientras que este ajuste monolingüe alcanza 64,6%, idéntico al del modelo multilingüe en español. En inglés, en cambio, el ajuste monolingüe en español baja a 68,8% frente al 80,4% del modelo original, lo que sugiere cierta pérdida de rendimiento en el idioma no entrenado.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica 12-16 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, viable en GPU de consumo de gama media.
- GPU recomendadas: A100-40GB/80GB o H100 para entrenamiento y evaluación a contexto completo (el autor usó 4 × A100-40GB); RTX 4090 (24 GB) o RTX 3090 para inferencia en bf16 con contexto largo; RTX 4060 Ti 16 GB o superiores para cuantizado.
- Cabe en GPU de consumo: sí, especialmente con cuantización GGUF/AWQ de 4-8 bits.
- Opciones de despliegue: transformers 4.x y 5.x (soporte declarado), vLLM, TGI (tag text-generation-inference), llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 espanol | J@1 ingles | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Spanish-10k (este) | 4,4 B | 32.768 (131.072 con YaRN) | 64,6% | 68,8% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4 B | 32.768 (131.072 con YaRN) | 64,6% | 71,7% | Apache 2.0 (segun model card del autor) |
| Qwen3-4B publicado | 4,4 B | 32.768 (131.072 con YaRN) | 0,1% | 80,4% | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k | 4,4 B | 32.768 (131.072 con YaRN) | no disponible | no disponible | Apache 2.0 |

La comparación se limita a los controles del mismo estudio, que son los únicos con datos publicados en la información disponible. Frente al modelo base, el ajuste gana enormemente en castellano pero pierde unos 11,6 puntos en inglés; frente al multilingüe, empata en español y queda por debajo en inglés, lo que respalda la tesis del artículo sobre el coste del entrenamiento monolingüe.

## Limitaciones y advertencias

- Checkpoint de control experimental: una sola semilla, un solo idioma y solo matemáticas; no es un modelo de propósito general.
- Los datos de entrenamiento son traducciones automáticas del inglés, con el ruido y los artefactos de traducción que ello implica.
- Tendencia documentada a caer en bucles de repetición en problemas largos: 10,7% de respuestas no terminaron en español (frente al 6,7% en inglés).
- Riesgo de alucinación en pasos intermedios del razonamiento, aunque la respuesta final sea verificable; no se debe confiar en la traza como demostración formal.
- Pérdida de rendimiento en inglés respecto al modelo base (68,8% frente a 80,4% J@1), por lo que no es adecuado como modelo multilingüe.
- Evaluación limitada a español e inglés; el resto de idiomas del modelo base no se ha medido tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con la advertencia de que es un artefacto de investigación.
- No hay datos publicados de sesgos específicos, latencia ni throughput; conviene evaluar en el dominio objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-es-10k
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de evaluacion Multilingual-Math-Reasoning-Eval: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Modelo hermano multilingue: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles del estudio: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
