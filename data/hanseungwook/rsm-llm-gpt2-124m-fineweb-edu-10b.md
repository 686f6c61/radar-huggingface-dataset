# hanseungwook/rsm-llm-gpt2-124m-fineweb-edu-10b

## Resumen

El modelo `rsm-llm-gpt2-124m-fineweb-edu-10b` es un conjunto de siete modelos de lenguaje de 124 millones de parámetros con la forma de GPT-2 small, entrenados desde cero por el autor hanseungwook sobre 9,86 mil millones de tokens del corpus FineWeb-Edu (subconjunto `sample-10BT`, una época). Todos los modelos comparten exactamente los mismos lotes en el mismo orden y difieren únicamente en el objetivo de preentrenamiento, lo que convierte al repositorio en un experimento controlado sobre objetivos de predicción multi-token y successor measures (RSM).

El modelo base (`ntp`) es un transformer decoder de 12 capas, dimensión oculta 768, 12 cabezas de atención, contexto de 1024 tokens, RoPE, LayerNorm sin sesgo y embeddings atados, con tokenizador GPT-2. Las variantes añaden cabezas auxiliares: tres cabezas RSM con descuento β sobre la distribución de tokens futuros (`sr`, `sr_b0.9-0.97-1.0_w512`, `sr_b0.9-0.99-1.0_w512`, `sr_b0.99-0.999-1.0_w512`), tres cabezas multi-token fijas (`mtp`) y un módulo multi-token encadenado estilo DeepSeek-V3 (`seq`).

La relevancia es principalmente metodológica: permite comparar de forma aislada el efecto de objetivos auxiliares sobre un mismo presupuesto de cómputo y datos, con métricas de validación y `lm-eval-harness` en 0-shot. No es un modelo de producción listo para `transformers`: requiere la clase `SLM` incluida en `slm_model.py` y solo depende de `torch` y `safetensors`. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT-2 small, con cabezas auxiliares opcionales (RSM, MTP, secuencial) |
| Parámetros totales | 124M (forma: d=768, 12 capas, 12 cabezas) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (pesos en float32; entrenamiento en bf16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), con `config.json` y `slm_model.py` por variante |
| Tokenizador | GPT-2 (tiktoken), vocabulario 50.257, padding a 50.304 |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu, `sample-10BT`, 1 época (9,86B tokens) |
| Tamaño del repo | 3,6 GB (siete subcarpetas) |
| Posición | RoPE |
| Normalización | LayerNorm sin sesgo |
| Embeddings | atados (tied) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de 12 capas con d=768 y 12 cabezas de atención, sin sesgo en LayerNorm y con embeddings de entrada y salida atados. Usa RoPE en lugar de embeddings posicionales aprendidos y tokenizador GPT-2 con el vocabulario rellenado hasta 50.304 para alinear con las cabezas auxiliares. La atención se implementa en PyTorch plano (`fa3: false` en `config.json`); si se dispone de FlashAttention-3 sobre GPU Hopper, puede activarse con `fa3: true` para usar el kernel del entrenamiento.

El entrenamiento se realizó desde cero sobre 9,86B tokens de FineWeb-Edu (`sample-10BT`, una época), en 18.797 pasos de 524k tokens cada uno, con AdamW, learning rate 6e-4 con decaimiento coseno hasta 6e-5 y precisión bf16. Los siete modelos comparten lotes idénticos en el mismo orden, de modo que las diferencias observadas son atribuibles solo al objetivo. Las cabezas RSM predicen la distribución descontada de los tokens posteriores al siguiente, con pesos (1−β)β^k sobre una ventana de 256 o 512 tokens y masa residual asignada al fin de texto; las cabezas MTP predicen el token i+2 posiciones adelante; el módulo `seq` encadena estado y token real a través de un bloque y lee el token siguiente. Los pesos de las pérdidas auxiliares son 0,2 (RSM y MTP) y 0,3 (seq).

## Capacidades

- Generación de texto autorregresiva en inglés con decodificación greedy o por muestreo sobre logits de 50.257 tokens.
- Predicción multi-token: las variantes `mtp` y `seq` permiten obtener logits de tokens a 2 o 3 posiciones de distancia.
- Estimación de recompensa descontada futura: las variantes `sr*` exponen `sr_readout` para calcular el valor esperado de una recompensa sobre el vocabulario bajo la distribución descontada de tokens futuros.
- Extracción de estados ocultos por token mediante `forward_tokens(ids, want_logits=False)`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No dispone de modo thinking, visión ni audio.
- No es compatible con `transformers`; requiere la clase `SLM` del repositorio.

## Casos de uso

- Investigación sobre objetivos de preentrenamiento: comparar en igualdad de condiciones el efecto de RSM, MTP y módulos secuenciales sobre la pérdida de validación y benchmarks de sentido común, usando las siete subcarpetas como brazos de un experimento controlado.
- Estudio de successor measures y recompensas descontadas: emplear `sr_readout` para calcular el valor esperado de una recompensa definida sobre el vocabulario, útil en experimentos de planificación o evaluación de políticas sobre modelos pequeños.
- Prototipado de decodificación especulativa: las cabezas `mtp` y `seq` permiten obtener logits de tokens futuros y probar esquemas de verificación y aceptación en un modelo de 124M que cabe en cualquier GPU consumer.
- Docencia y reproducción de experimentos: el bajo coste de entrenamiento (18.797 pasos sobre 9,86B tokens) y la licencia MIT facilitan replicar el pipeline con `slm_model.py` y el dataset público FineWeb-Edu.
- Análisis de representaciones internas: extraer estados ocultos con `forward_tokens` para estudiar cómo varían las activaciones según el objetivo de entrenamiento, por ejemplo con sondas lineales sobre HellaSwag o WinoGrande.
- Generación de texto de bajo coste en inglés: usar la variante `ntp` como baseline ligero para tareas de continuación de texto o generación corta en entornos con recursos muy limitados, aceptando la calidad propia de un modelo de 124M.
- Evaluación de infraestructura de inferencia: servir el modelo con PyTorch puro o activar FlashAttention-3 en Hopper para medir latencia y throughput en un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card, `lm-eval-harness`, 0-shot, una semilla de entrenamiento por modelo:

| Subcarpeta | Objetivo | Val loss | HellaSwag acc_norm | ARC-Easy acc / acc_norm | WinoGrande |
|---|---|---|---|---|---|
| `ntp` | next-token prediction (baseline) | 3,0176 | 33,29 | 53,28 / 47,77 | 52,33 |
| `sr` | + cabezas RSM, β = 0,9 / 0,97 / 0,99, ventana 256 | 3,0242 | 32,90 | 55,01 / 48,06 | 49,25 |
| `mtp` | + 3 cabezas multi-token fijas | 3,0310 | 33,24 | 55,30 / 50,21 | 51,07 |
| `seq` | + 1 módulo multi-token encadenado | 3,0265 | 32,72 | 52,61 / 47,52 | 50,59 |
| `sr_b0.9-0.97-1.0_w512` | + RSM, β = 0,9 / 0,97 / 1,0, ventana 512 | 3,0240 | 33,33 | 53,70 / 49,87 | 52,01 |
| `sr_b0.9-0.99-1.0_w512` | + RSM, β = 0,9 / 0,99 / 1,0, ventana 512 | 3,0232 | 32,96 | 53,91 / 49,83 | 49,96 |
| `sr_b0.99-0.999-1.0_w512` | + RSM, β = 0,99 / 0,999 / 1,0, ventana 512 | 3,0237 | 33,18 | 53,66 / 48,57 | 50,91 |

No se han publicado resultados de MMLU, GSM8K ni HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 para los 124M de parámetros, más memoria para activaciones y la ventana de contexto de 1024 tokens; en la práctica cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para aprovechar FlashAttention-3 se requiere una GPU Hopper (H100).
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere PyTorch y la clase `SLM` del repositorio (`slm_model.py`). No se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El ejemplo de la model card usa decodificación greedy sin KV cache, lo que implica recalcular el contexto completo en cada paso y limita el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `rsm-llm-gpt2-124m-fineweb-edu-10b` | 124M | 1024 | MIT | Hugging Face, requiere `slm_model.py` | Siete variantes de objetivo, benchmarks 0-shot publicados |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | Hugging Face, `transformers` | Baseline histórico, sin cabezas auxiliares, ampliamente soportado |
| SmolLM-135M (Hugging Face) | 135M | 2048 | Apache 2.0 | Hugging Face, `transformers` | Entrenado sobre más tokens y con soporte nativo en el ecosistema |
| Pythia-160M (EleutherAI) | 160M | 2048 | Apache 2.0 | Hugging Face, `transformers` | Suite de investigación con checkpoints intermedios |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada, ya que los benchmarks publicados solo cubren las siete variantes del propio repositorio.

## Limitaciones y advertencias

- Modelo de 124M parámetros: la calidad de generación es limitada y no es adecuado para tareas de razonamiento complejo, código o matemáticas.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, inherente al tamaño y al corpus de entrenamiento.
- Sesgos presentes en FineWeb-Edu (corpus web filtrado por calidad educativa) pueden reflejarse en las salidas; no se documenta ninguna mitigación.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; la integración requiere cargar la clase `SLM` y gestionar manualmente la decodificación.
- No se publican pesos cuantizados ni en formato GGUF.
- Los benchmarks se obtuvieron con una sola semilla de entrenamiento por modelo, por lo que las diferencias entre variantes pueden no ser estadísticamente significativas.
- El contexto máximo es de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- La licencia MIT permite uso comercial, pero el modelo no está pensado ni validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanseungwook/rsm-llm-gpt2-124m-fineweb-edu-10b
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de lm-eval-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Referencia DeepSeek-V3 (módulo multi-token encadenado): https://github.com/deepseek-ai/DeepSeek-V3
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
