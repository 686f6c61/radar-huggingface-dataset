# AyAI2Team/AyAI_9B_v3

## Resumen

AyAI 9B v3 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por AyAI2Team y distribuido principalmente como cuantización GGUF Q4_K_M de aproximadamente 5,83 GB. El modelo está orientado a razonamiento matemático y deliberación estructurada: emplea cadenas de pensamiento visibles mediante etiquetas think antes de emitir la respuesta final, con soporte declarado para más de 43 idiomas. Su propuesta de valor es ofrecer razonamiento de "clase 70B" en una sola GPU de consumo de 8 GB, con licencia MIT.

El modelo base tiene 9.197.093.888 parámetros (unos 9,2B) y la model card lo describe como un backbone transformer de razonamiento afinado mediante expansión de SFT. La versión v3 corresponde a la fase "Precision Mastery" del roadmap del autor, centrada en razonamiento matemático estricto, seguimiento de variables y alineación de salida. La ficha se apoya exclusivamente en los datos publicados por el autor; no se dispone de información independiente verificable sobre el entrenamiento.

Es relevante ahora porque combina tres factores poco habituales en modelos de 9B: cuantización lista para consumer GPU, un resultado declarado de 94,95% en GSM8K (flexible-extract) y licencia MIT permisiva. No obstante, las cifras de benchmark proceden de una muestra limitada de 100 preguntas y de la propia model card, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen 3.5 9B), ajuste fino SFT orientado a razonamiento |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado por el autor para no truncar cadenas think) |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,83 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | 43+ idiomas: en, tr, de, fr, es, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); safetensors no disponible en el repo |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,2B parámetros, y se afina mediante SFT (supervised fine-tuning) en tres fases sucesivas según el roadmap del autor: "Ignition" (v1), "Depth Expansion" (v2) y "Precision Mastery" (v3). La v3 se centra en razonamiento matemático estricto, seguimiento de variables y alineación de la salida final. El autor indica que el entrenamiento se realizó en una única NVIDIA T4 de 16 GB durante 3 días.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el uso de deliberación estructurada con etiquetas think visibles antes de la respuesta final, junto con la preservación del razonamiento paso a paso en el idioma nativo del usuario en los 43+ idiomas declarados. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno con pipeline text-generation.
- Razonamiento matemático de varios pasos con verificación interna previa a la respuesta (modo thinking con etiquetas think).
- Razonamiento paso a paso directamente en el idioma del usuario en 43+ idiomas, incluidos español, catalán, euskera y gallego.
- Capacidad multilingüe amplia (latín, cirílico, árabe, CJK, índico, etc.).
- Soporte declarado de endpoints compatibles (tag endpoints_compatible), lo que sugiere integración con APIs tipo OpenAI.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.
- No se documenta explícitamente modo thinking activable/desactivable; el autor lo presenta como comportamiento por defecto.

## Casos de uso

- Tutoría matemática local: el modelo resuelve problemas de aritmética y álgebra paso a paso mostrando el razonamiento, útil para plataformas educativas que necesitan ejecución on-premise sin enviar datos de alumnos a la nube.
- Asistente de razonamiento en portátiles con GPU modesta: con Q4_K_M (~5,8 GB) cabe en GPUs de 8 GB como RTX 5060 o GTX 1060 6 GB, permitiendo un asistente de deliberación sin conexión.
- Atención al cliente multilingüe: al conservar el razonamiento en el idioma del usuario en 43+ idiomas, puede gestionar conversaciones multi-turno con contexto de hasta 8192 tokens en mercados con varios idiomas.
- Generación de explicaciones técnicas en español: para documentación o respuestas de soporte que requieran justificar cada paso (cálculos, conversiones, comprobaciones), el modo thinking aporta trazabilidad.
- Prototipado e investigación en razonamiento: al ser un SFT sobre Qwen 3.5 9B con licencia MIT, sirve como base para experimentos de ajuste fino y comparación de estrategias de cadena de pensamiento.
- Procesamiento de texto en idiomas de bajos recursos: cubre idiomas como euskera, gallego, catalán, urdu o bengalí, útil para pipelines de traducción o resumen en organizaciones multilingües.
- Despliegue en entornos con requisitos de soberanía de datos: el formato GGUF y la licencia MIT permiten ejecución completamente local en infraestructura propia.

## Benchmarks y rendimiento

Datos publicados por el autor mediante lm-evaluation-harness (local-chat-completions, 5-shot, max_length=8192). El GSM8K se evaluó sobre una muestra de 100 preguntas (--limit 100).

| Modelo | Parametros | Formato | GSM8K (Q4) | VRAM requerida |
|---|---|---|---|---|
| AyAI 9B v3 | 9B | GGUF Q4_K_M | 94,95% (flexible-extract) / 87,21% (strict-match) | ~5,8 GB |
| Llama 3.3 70B Instruct | 70B | GGUF Q4 | 93,00% | ~40,0 GB |
| Qwen 2.5 14B Instruct | 14B | GGUF Q4 | 92,80% | ~9,5 GB |
| Qwen 3.8 27B | 27B | GGUF Q4 | 91,00% | ~16,5 GB |
| Llama 3.1 8B Instruct | 8B | GGUF Q4 | 82,50% | ~5,5 GB |
| DeepSeek-R1-Distill-Qwen-7B | 7B | GGUF Q4 | 77,50% | ~4,8 GB |
| Gemma 2 9B Instruct | 9B | GGUF Q4 | 72,50% | ~6,2 GB |
| GPT-OSS-120B (OpenAI) | 120B (MoE) | MXFP4 | ~83,00% | ~65,0 GB |

Advertencia: la model card muestra cifras contradictorias para AyAI 9B v3 (94,95% en la tabla comparativa frente a 93,0% flexible-extract y 84,0% strict-match en la nota de evaluación con --limit 100). No se han publicado resultados independientes ni de otros benchmarks como MMLU, HumanEval o MATH-500 en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5,8 GB para Q4_K_M; ~6 GB recomendados en la model card.
- GPU de referencia del autor: NVIDIA T4 16 GB para entrenamiento; RTX 5060 8 GB y GTX 1060 6 GB como objetivos de inferencia.
- Cabe en GPUs de consumo de 6-8 GB; para contexto completo de 8192 tokens conviene margen adicional de VRAM para la caché KV.
- GPUs profesionales (A100, H100) no son necesarias; el modelo está pensado para consumer.
- Opciones de despliegue: LM Studio (documentado por el autor), llama.cpp y cualquier runtime compatible con GGUF; vLLM y TGI requerirían pesos en safetensors, no disponibles en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9,2B | 8192 | 94,95% (autor, muestra 100) | MIT | GGUF en HF |
| Qwen 2.5 14B Instruct | 14B | no disponible en la información | 92,80% | Apache 2.0 (según modelo original) | GGUF y safetensors |
| Llama 3.1 8B Instruct | 8B | 128K (modelo original) | 82,50% | Llama Community License | GGUF y safetensors |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 128K (modelo original) | 77,50% | MIT (distill) | GGUF y safetensors |

La comparativa se basa en las cifras de la propia model card para el modelo AyAI; los datos de contexto y licencia de los competidores corresponden a sus modelos originales y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Las cifras de GSM8K proceden de una muestra de solo 100 preguntas y de la propia model card; no hay verificación independiente.
- Existe inconsistencia interna en la model card (94,95% frente a 93,0% y 87,21% frente a 84,0% según el extractor y la muestra), lo que reduce la fiabilidad de las cifras.
- El modo thinking siempre activo puede aumentar la latencia y el consumo de tokens frente a modelos sin deliberación.
- Riesgo de alucinación inherente a modelos de 9B; el razonamiento visible no garantiza corrección matemática en problemas fuera de distribución.
- El contexto está limitado a 8192 tokens recomendados; problemas largos pueden truncar la cadena think y degradar la respuesta.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines agénticos.
- El modelo solo se distribuye en GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones para despliegues con vLLM o TGI.
- La licencia MIT es permisiva para uso comercial, pero el modelo base Qwen 3.5 puede tener sus propias condiciones que conviene revisar.
- El número de descargas (706) y likes (2) es bajo, lo que sugiere escasa validación por parte de la comunidad.
- El autor indica que la alineación estricta de salida con #### se completará en la v4; en v3 puede haber variabilidad en el formato de respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- LM Studio: https://lmstudio.ai
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales del autor.
