# Jjanklsmom/insept

## Resumen

`insept` es un proyecto experimental de modelo de lenguaje desarrollado desde cero ("scratch") por el usuario Jjanklsmom, orientado a generación de texto en tailandés e inglés con soporte de roleplay, emoción y formato Markdown/emoji. No se trata de un modelo entrenado a partir de pesos preentrenados: todos los checkpoints son inicializaciones aleatorias entrenadas durante un número muy reducido de pasos sobre datos sintéticos, lo que lo sitúa como un ejercicio de ingeniería de infraestructura más que como un asistente utilizable.

El repositorio incluye varios checkpoints densos de la arquitectura propietaria `ScratchGPT` (entre 93M y 995M parámetros), un tokenizador BPE byte-level propio de 65.636 entradas, cuantizaciones GGUF en formatos FP16, Q8_0 y Q4_K_M, y recetas de entrenamiento LoRA/QLoRA. El autor declara explícitamente que el modelo no es un asistente de producción fiable: la salida puede ser incoherente o malformada y no existe garantía de seguridad de contenido.

Su relevancia es fundamentalmente didáctica: documenta de forma transparente el proceso completo de construcción de un LM desde cero (tokenizador, arquitectura, entrenamiento, cuantización, despliegue con llama.cpp) con métricas honestas de pérdida y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso `ScratchGPT` (norm_first, GELU, embedding de tokens compartido con la cabeza, posición absoluta aprendida) |
| Parametros totales | 995.312.640 (checkpoint `insept_1b`); otros checkpoints: 186.069.504 (original), 92.693.504 (Q&A), 187.445.760 (V5) |
| Parametros activos | No aplica (modelo denso; existe un experimento MoE disperso de 356.310.576 parámetros, 4 expertos top-1, no publicado) |
| Longitud de contexto | 256 tokens (checkpoints original y `insept_1b`); 512 (checkpoint Q&A); 2048 (V5) |
| Tipos de cuantizacion | FP16 mixto FP16/FP32, Q8_0, Q4_K_M (cuantización entera por bloques, no IEEE FP8/FP4) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp), PyTorch `.pt` (FP16 y FP32) |

## Arquitectura y entrenamiento

`ScratchGPT` es un transformer causal denso con normalización previa (`norm_first`), activación GELU, embedding de tokens compartido con la proyección de salida y embeddings posicionales absolutos aprendidos. Incluye tokens especiales de chat del estilo `<|user|>`, `<|assistant|>`, `<|end|>` y tokens `[BOS]/[EOS]`, aunque el modelo es de tipo completion-only y no dispone de plantilla de chat. El tokenizador es un BPE byte-level propio de 65.636 entradas (65.536 BPE más 100 emojis), con vocabulario orientado a tailandés, jerga y diccionario.

El entrenamiento se realizó desde inicialización aleatoria sobre aproximadamente 735.000 tokens sintéticos (listas de palabras, plantillas, poemas y conversaciones sintéticas), con 1 época y muy pocos pasos: 30 pasos SGD para `insept_1b` y 730 pasos para V5. Las métricas reportadas son de pérdida de lenguaje, no de corrección: V5 parte de loss 11,377 (cercano a la expectativa de inicialización aleatoria ln(65.636) = 11,092) y termina en train_loss 4,088 y val_loss 2,947. El checkpoint Q&A reporta val_loss 0,18612, pero la evaluación generativa real sobre 50 ejemplos da exact_match = 0 y token_f1 = 0,00428. Existe además un experimento MoE disperso (`ScratchMoEGPT`, 4 expertos top-1, 356M parámetros) entrenado 100 pasos y no publicado, y un módulo de MoE a nivel de salida sobre dos checkpoints densos (solo router, sin fusión de pesos). El autor menciona componentes de "QRaMola", recuperación, memoria y andamiaje de seguridad, sin detalle técnico suficiente para evaluarlos.

## Capacidades

- Generación de texto autoregresiva en tailandés e inglés, orientada a roleplay con marcado de emoción, Markdown y emojis.
- Tokenización real de tailandés con vocabulario amplio, jerga y diccionario.
- Inferencia con caché KV mediante llama.cpp.
- Recetas de ajuste LoRA/QLoRA documentadas en el repositorio fuente.
- Andamiaje experimental de recuperación, memoria y seguridad (no validado).
- No dispone de plantilla de chat: los prompts deben formatearse manualmente con los tokens especiales.
- No hay soporte demostrado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación educativa sobre construcción de LM desde cero: el repositorio permite estudiar el ciclo completo (tokenizador BPE propio, arquitectura, entrenamiento, cuantización GGUF y despliegue en llama.cpp) con artefactos reproducibles y métricas transparentes.
- Estudio de tokenizadores para tailandés: el vocabulario de 65.636 entradas con jerga y emojis sirve como base para analizar cobertura y eficiencia de tokenización en una lengua de escritura no latina.
- Experimentación con cuantización GGUF: los ficheros Q8_0 y Q4_K_M permiten medir el impacto de la cuantización entera por bloques en tamaño, velocidad y calidad de salida sobre checkpoints pequeños.
- Prototipado de pipelines de roleplay: los tokens especiales de chat y el formato de emoción/Markdown permiten probar plantillas de conversación multi-turno, aunque la calidad de las respuestas es de juguete.
- Benchmark de infraestructura de inferencia: con contextos de 256 a 2048 tokens y modelos de 93M a 995M parámetros, resulta útil para validar despliegues de llama-server, vLLM o TGI en entornos de laboratorio.
- Docencia sobre evaluación honesta de modelos: el contraste entre val_loss baja y exact_match = 0 en el checkpoint Q&A es un caso práctico para explicar por qué la pérdida de lenguaje no equivale a corrección factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son:

| Metrica | Valor | Checkpoint |
|---|---|---|
| Loss inicial | 11,377 | V5 |
| Train loss | 4,088 | V5 |
| Val loss (LM) | 2,947 | V5 |
| Val loss (LM) | 0,18612 | Q&A (92,7M) |
| Exact match (n=50) | 0 | Q&A (92,7M) |
| Token F1 (n=50) | 0,00428 | Q&A (92,7M) |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para los GGUF Q4_K_M de 93M–186M; aproximadamente 0,4 GB para `insept_v5_f16.gguf` (381 MB); alrededor de 2 GB para `insept_1b_f16.gguf` (1,99 GB).
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; el autor entrenó en Colab T4.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3060, RTX 4090 o superiores, y también en CPU.
- Opciones de despliegue: llama.cpp y llama-server (verificado), con compatibilidad de endpoints; el repo está etiquetado como `endpoints_compatible`. No hay evidencia de soporte verificado en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| insept (Jjanklsmom) | 93M–995M | 256–2048 | other | Experimental, entrenado desde cero, calidad de juguete |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | Preentrenado en corpus web, utilizable para generación básica |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Preentrenado y afinado, utilizable en producción ligera |
| Qwen2.5-0.5B | 0,5B | 32.768 | Apache 2.0 | Multilingüe, con plantilla de chat y buen rendimiento |

La diferencia clave no es el tamaño sino el régimen de entrenamiento: los modelos comparables están preentrenados sobre miles de millones de tokens, mientras que `insept` parte de inicialización aleatoria y unos 735.000 tokens sintéticos.

## Limitaciones y advertencias

- Calidad de salida muy baja: el autor advierte que las respuestas pueden ser fragmentos, repeticiones o texto incoherente; no es un asistente utilizable.
- Entrenamiento insuficiente: 30 pasos SGD en `insept_1b` y 1 época en V5 desde inicialización aleatoria.
- Sin garantía de seguridad de contenido: el propio autor indica que no hay evaluación de seguridad, sesgos ni alucinaciones.
- Contexto muy limitado (256 tokens en los checkpoints originales y en `insept_1b`), insuficiente para conversaciones multi-turno reales.
- Sin plantilla de chat: requiere formateo manual de prompts con tokens especiales.
- Checkpoint original incompleto: `head.weight` fue inyectado y enlazado; no existe un checkpoint completo fiel.
- Los checkpoints son independientes entre sí (original, Q&A, V5, `insept_1b`), no fusionados; el MoE disperso no está publicado.
- Licencia "other" sin texto claro en la información disponible: es necesario revisar los términos antes de cualquier uso comercial.
- La cuantización de baja precisión reduce tamaño y aumenta velocidad, pero no mejora la calidad.
- El checkpoint Q&A muestra exact_match = 0 pese a su baja val_loss, lo que evidencia que la pérdida de lenguaje no refleja corrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jjanklsmom/insept
- Repositorio fuente: https://github.com/wippsanrinthailand80-commits/insept
- Release con Q4_K_M (tag `insept-demo`): https://github.com/wippsanrinthailand80-commits/insept/releases/tag/insept-demo
