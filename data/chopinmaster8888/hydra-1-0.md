# ChopinMaster8888/Hydra-1.0

## Resumen

Hydra-1.0 es un modelo de lenguaje causal de 360 millones de parámetros desarrollado por ChopinMaster8888 (identificado en la model card como Matterhorn3838), obtenido mediante ajuste fino supervisado de HuggingFaceTB/SmolLM2-360M sobre un subconjunto curado de trazas de razonamiento chain-of-thought del dataset open-thoughts/OpenThoughts-114k. Su propósito es descomponer problemas de matemáticas, ciencia y lógica en bloques estructurados de pensamiento y solución antes de emitir una respuesta final, empleando tokens especiales dedicados para delimitar cada fase.

El modelo se posiciona como una alternativa ligera para razonamiento paso a paso en entornos locales o de borde, donde el coste computacional y la huella de memoria son críticos. Con un checkpoint de aproximadamente 725 MB en fp16, puede ejecutarse en GPUs de consumo e incluso en CPU con cuantización adecuada. La ventana de contexto está limitada a 2.048 tokens, lo que restringe su uso a problemas de extensión moderada.

Es relevante ahora porque demuestra que el paradigma de razonamiento estructurado con etiquetas dedicadas puede transferirse a modelos de escala reducida mediante ajuste fino selectivo: el entrenamiento se realizó sobre solo 3.243 ejemplos filtrados de un total de 18.992 candidatos, en 153 pasos y aproximadamente dos horas sobre 2 GPUs T4. La licencia Apache 2.0 facilita su reutilización comercial y su empleo como punto de partida para etapas posteriores de post-entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de SmolLM2-360M) |
| Parámetros totales | 361.824.960 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No especificados en la model card; al ser safetensors fp16/fp32 es compatible con cuantización estándar (GGUF, bitsandbytes) mediante herramientas externas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); checkpoint ~725 MB fp16 / ~1,45 GB fp32 |

## Arquitectura y entrenamiento

Hydra-1.0 hereda la arquitectura transformer causal de SmolLM2-360M, sin modificaciones estructurales en el backbone. La innovación reside en la capa de formato y en el ajuste fino: se añadieron seis tokens especiales (delimitadores ChatML `im_start`/`im_end` y los pares `begin_of_thought`/`end_of_thought` y `begin_of_solution`/`end_of_solution`) que estructuran la salida en un bloque de razonamiento explícito seguido de un bloque de solución con la respuesta final dentro de `\boxed{}`.

El entrenamiento se realizó sobre un subconjunto filtrado y ordenado curricularmente de OpenThoughts-114k: 3.243 ejemplos de alta señal seleccionados de 18.992 conversaciones candidatas, con longitudes entre 256 y 2.048 tokens para evitar truncar las soluciones finales. Se aplicó enmascaramiento de pérdida solo sobre los tokens del asistente (completion-only loss masking), 3 épocas, batch efectivo de 64 (batch 1 × acumulación 32 en 2 GPUs), learning rate 4e-5 con scheduler coseno y 10 pasos de calentamiento, optimizador adamw_bnb_8bit, precisión mixta fp16 con pesos maestros fp32 y ruido NEFTune con alpha 5.0. El total fue de 153 pasos de entrenamiento, aproximadamente 2 horas en 2× NVIDIA T4.

## Capacidades

- Generación de texto y razonamiento paso a paso estructurado mediante bloques de pensamiento y solución delimitados por tokens especiales.
- Resolución de problemas matemáticos de nivel escolar y álgebra introductoria de competición, con extracción de respuesta final vía `\boxed{}`.
- Razonamiento científico y lógico de múltiples pasos sobre preguntas de opción múltiple (ARC, MMLU, HellaSwag, WinoGrande, entre otros).
- Seguimiento de instrucciones en formato ChatML con roles system/user/assistant.
- Capacidad de servir como checkpoint base para SFT adicional, Rejection Sampling Fine-Tuning (RFT), DPO o alineamiento específico de dominio.
- No dispone de soporte documentado de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking nativo más allá del formato de etiquetas descrito.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Tutoría educativa de matemáticas: el modelo descompone problemas de aritmética y álgebra en pasos intermedios visibles, lo que permite mostrar al estudiante el razonamiento y no solo la respuesta; su tamaño reducido permite desplegarlo en dispositivos locales sin conexión.
- Experimentación académica en chain-of-thought: sirve como banco de pruebas de bajo coste para investigar formatos de razonamiento estructurado, ablaciones de tokens especiales o estrategias de voto mayoritario, gracias a su entrenamiento reproducible en 2 GPUs T4.
- Generación de datos sintéticos de razonamiento: puede producir trazas CoT que, filtradas programáticamente por corrección del resultado en `\boxed{}`, alimenten pipelines de destilación hacia modelos mayores o de aumento de dataset.
- Evaluación de pipelines de verificación: su tendencia documentada a errores aritméticos lo convierte en un caso útil para probar sistemas de extracción de respuestas, majority voting y validación automática antes de integrar modelos mayores.
- Prototipado en entornos de borde: con 725 MB en fp16 y contexto de 2.048 tokens, cabe en GPUs de consumo y en CPUs con cuantización, lo que permite validar productos de razonamiento asistido en hardware limitado antes de escalar.
- Punto de partida para post-entrenamiento de dominio: al ser Apache 2.0 y estar disponible en safetensors, puede ajustarse con DPO o RFT sobre datos propios (por ejemplo, preguntas de ciencia de un currículo concreto) sin restricciones de licencia.
- Clasificación y respuesta de opción múltiple: su evaluación con scoring de log-verosimilitud en ARC, MMLU y HellaSwag lo hace adecuado para tareas de selección de respuesta en cuestionarios educativos automatizados.

## Benchmarks y rendimiento

La model card describe la evaluación con `lighteval` sobre GSM8K (0-shot), MATH-500 (0-shot), IFEval (0-shot), ARC-Challenge, ARC-Easy, MMLU, MMLU-Pro, HellaSwag, WinoGrande, TruthfulQA (MC), BBH, GPQA-Diamond y MuSR, empleando decodificación greedy (temperatura 0,0, max_new_tokens 1024) para tareas generativas y scoring de log-verosimilitud para opción múltiple. Sin embargo, los resultados numéricos no están disponibles en la información proporcionada (la sección de evaluación aparece truncada).

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en fp16; ~0,8-1 GB con cuantización de 8 bits; ~0,4-0,5 GB en 4 bits (estimación a partir de los 361,8 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; el entrenamiento original se ejecutó en 2× NVIDIA T4.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU recientes con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta del repo), llama.cpp/Ollama y vLLM previa conversión a los formatos correspondientes (no se proporcionan artefactos GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 153 pasos requirió ~2 horas en 2× T4, lo que sugiere una inferencia muy rápida en hardware moderno, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1.0 | 361,8 M | 2.048 | CoT estructurado con tokens dedicados | Apache 2.0 | Hugging Face |
| SmolLM2-360M (base) | 361,8 M | 8.192 (según model card del base) | Modelo generalista preentrenado | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | ~1,7 B | 8.192 (según model card del base) | Modelo generalista de mayor escala | Apache 2.0 | Hugging Face |

Hydra-1.0 sacrifica ventana de contexto frente a su modelo base (2.048 frente a 8.192 tokens) a cambio de especialización en razonamiento estructurado. Frente a SmolLM2-1.7B, ofrece una huella de memoria cinco veces menor pero con menor capacidad de recuerdo factual y mayor riesgo de errores aritméticos. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Capacidad de parámetros limitada: con 360 M de parámetros el recuerdo factual es reducido y puede cometer fallos aritméticos o lógicos en problemas de varios pasos.
- Riesgo de alucinación y sobre-razonamiento: al generar bloques de pensamiento extensos puede producir pasos intermedios plausibles pero incorrectos, o entrar en bucles con prompts ambiguos.
- Sesgos heredados del corpus de preentrenamiento de SmolLM2-360M y de los datos de destilación de OpenThoughts-114k.
- Contexto máximo de 2.048 tokens: las entradas más largas quedan fuera de alcance y no deben usarse.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica; recuperación de conocimiento abierto actualizado.
- Recomendación del autor: verificar programáticamente las salidas matemáticas y lógicas (extracción de `\boxed{}`, voto mayoritario) y no desplegar sin supervisión humana en flujos críticos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de las obligaciones de verificación anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.0
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Paper de referencia citado (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- DOI del modelo: https://doi.org/10.57967/hf/12297
