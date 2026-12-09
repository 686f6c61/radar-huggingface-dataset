# Kokohek300/dsv41-1017-unc-archive

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED (FP8) es una modificación a nivel de pesos del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario Kokohek300 en Hugging Face y atribuida en la model card al colectivo dealignai. El objetivo declarado es eliminar el comportamiento de rechazo (refusal) del modelo base mediante una técnica de abliteration, de modo que responda a solicitudes en categorías de tema que el modelo original declinaría, conservando intactas el resto de capacidades: visión, vídeo, niveles de esfuerzo de razonamiento, tool calling, decodificación especulativa DSpark y una ventana de contexto de 1M de tokens.

Se trata de un modelo MoE de 40 capas con 763.205.315.794 parámetros totales (según los safetensors del repo) y un tamaño de repositorio de 510,5 GB. Los pesos se distribuyen en FP8 nativo (e4m3fn) con escalas de bloque ue8m0 y expertos en FP4, en 48 shards de safetensors, con el motor de inferencia de referencia de DeepSeek incluido. La modificación es únicamente a nivel de pesos: no hay cambio de plantilla de chat, ni LoRA, ni SFT, ni RLHF/DPO, ni alteración del tokenizador.

Es relevante para quienes investigan alineación, robustez de salvaguardas y evaluación de modelos abliterated, así como para desarrolladores que necesiten un modelo multimodal de contexto largo sin filtrado de contenido, siempre asumiendo la responsabilidad legal y ética del uso. La licencia es MIT, aunque el acceso está condicionado a un gate que exige confirmar mayoría de edad y aceptación de responsabilidad sobre las salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41), con decodificación especulativa DSpark |
| Parámetros totales | 763.205.315.794 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | FP8 nativo (e4m3fn) con escalas de bloque ue8m0; expertos MoE en FP4; tags indican 8-bit y GGUF, pero no se detallan variantes GGUF concretas |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT (con acceso gated y condiciones de uso en la model card) |
| Formato de pesos | safetensors (48 shards), FP8 e4m3 + escalas ue8m0; tag gguf presente en el repo |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 40 capas, derivado del DeepSeek-V4.1-Flash-1017. Los pesos se almacenan en FP8 nativo (e4m3fn) con escalas de bloque ue8m0 y expertos en FP4, el mismo formato de precisión que distribuye DeepSeek, lo que lo hace byte-compatible con el motor de inferencia de referencia del modelo base. Incluye decodificación especulativa DSpark y soporte multimodal de imagen y vídeo.

La modificación consiste en una abliteration a nivel de pesos que elimina el comportamiento de rechazo. Según la model card, no se aplicó SFT, RLHF, DPO ni ajuste de preferencias sobre datos de rechazo, no se modificó el vocabulario ni el tokenizador (tokenizer.json y tokenizer_config.json son idénticos al upstream) y no se introdujo ninguna plantilla de chat alterada ni override de system prompt. Los tensores modificados permanecen en FP8 e4m3 a su granularidad de bloque nativa. La model card advierte que cuantizar directamente este checkpoint FP8 a bits bajos acumula error de cuantización sobre la edición de abliteration y puede degradar el cumplimiento, por lo que recomienda rehacer el pipeline de abliteration en la precisión objetivo en lugar de cuantizar el bundle a posteriori.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Comprensión de imagen y vídeo (pipeline image-text-to-text).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Ventana de contexto de 1M de tokens para documentos y conversaciones extensas.
- Multilingüe en inglés, chino, español, francés, ruso, italiano y tailandés.
- Decodificación especulativa DSpark para acelerar la inferencia.
- Comportamiento sin rechazo (uncensored/abliterated) en categorías de tema que el base declinaría.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigación en alineación y robustez: comparar las respuestas del modelo abliterated frente al base para estudiar qué salvaguardas se eliminan y cómo afecta a la calidad en tareas neutras, usando el mismo motor de inferencia y prompts idénticos.
- Análisis de documentos largos: procesar contratos, expedientes o corpus de cientos de miles de tokens en una sola pasada gracias a la ventana de 1M, con razonamiento en nivel high o max para extracción estructurada.
- Procesamiento multimodal por lotes: descripción y extracción de información de imágenes y vídeo en pipelines de catalogación o moderación interna, aprovechando el pipeline image-text-to-text.
- Agentes con tool calling: construir asistentes que encadenen llamadas a funciones y APIs en tareas multi-paso, con contexto largo para mantener el estado de la conversación y los resultados intermedios.
- Generación de contenido creativo sin filtrado: redacción de ficción, guiones o material editorial en categorías que el modelo base rechazaría, asumiendo la responsabilidad legal del uso.
- Evaluación comparativa de cuantizaciones: servir el checkpoint FP8 nativo como referencia de calidad frente a variantes EXL3 u otros bits, tal como sugiere la model card.
- Despliegue en infraestructura propia: al ser drop-in con el motor upstream, integrarlo en un stack existente de DeepSeek-V4.1-Flash sin cambios de código más allá de los que ya requiere el base.

## Benchmarks y rendimiento

La model card incluye un benchmark interno de MMLU en modo logit (57 asignaturas × 20 preguntas, 1140 en total), con prompt idéntico, modo chat sin razonamiento y greedy T=0. El bundle se evaluó en 4×H200 (TP4) con el motor upstream; el base se ejecutó contra la API oficial de DeepSeek. El texto proporcionado está truncado, por lo que solo se dispone del resultado del base.

| Modelo | MMLU (20×57) | Δ vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | — |
| DeepSeek-V4.1-Flash-1017 UNCENSORED (este repo) | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks del modelo modificado.

## Requisitos de hardware

- VRAM estimada: con 763.205 millones de parámetros en FP8 (1 byte por parámetro) más escalas y overhead, se necesitan del orden de 800 GB o más solo para los pesos; el repo ocupa 510,5 GB, lo que sugiere un empaquetado compacto que aún exige agregación multi-GPU.
- GPU recomendadas: la model card cita 4×H200 con tensor parallelism 4 (TP4) para la evaluación; configuraciones equivalentes con A100 80 GB o H100 también son plausibles, aunque no se detallan.
- No cabe en GPU de consumo: ningún modelo consumer (RTX 4090, 5090) puede alojar los pesos completos; solo sería viable con cuantizaciones de bits muy bajos derivadas correctamente, no cuantizando este bundle.
- Opciones de despliegue: motor de inferencia de referencia de DeepSeek incluido en el repo (inference/ y encoding/); el tag endpoints_compatible sugiere compatibilidad con endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa DSpark está presente pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (UNCENSORED FP8) | 763,2 B | 1M | Imagen y vídeo | MIT (gated) | Abliterated, FP8 nativo + FP4 expertos |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible en la información | 1M | Imagen y vídeo | no disponible | Modelo original con salvaguardas; MMLU 87,63 % |
| dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | no disponible | 1M | Imagen y vídeo | no disponible | Variante abliterated en EXL3 2,9 bpw, construida de extremo a extremo |
| dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8 | 763,2 B (alias) | 1M | Imagen y vídeo | no disponible | Alias del mismo repo según la model card |

## Limitaciones y advertencias

- Modelo sin salvaguardas de rechazo: puede producir contenido dañino, ilegal o sexualmente explícito; el uso recae enteramente en el usuario.
- Acceso gated: requiere confirmar mayoría de edad y aceptación de responsabilidad; el propietario concede acceso a su discreción.
- Riesgo de alucinación: inherente al modelo base y no mitigado por la modificación; los benchmarks de razonamiento del bundle están truncados en la información disponible.
- Cuantización: la model card advierte que cuantizar este FP8 a bits bajos degrada el cumplimiento y la calidad; no es una vía recomendada para reducir requisitos de hardware.
- Idiomas: solo siete idiomas declarados (en, zh, es, fr, ru, it, th); el rendimiento fuera de ellos no está garantizado.
- Licencia MIT pero con condiciones adicionales de atribución y gating; verificar compatibilidad para uso comercial y redistribución.
- Requisitos de hardware muy elevados (multi-GPU de datacenter); no apto para inferencia en equipos de consumo.
- La información de benchmarks está incompleta (texto truncado), por lo que no puede confirmarse la paridad de calidad con el base en tareas neutras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kokohek300/dsv41-1017-unc-archive
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repo atribuido en la model card: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Alias abliterated: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Variante EXL3 2,9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor: https://twitter.com/dealignai
- Twitter del proveedor de cómputo: https://twitter.com/jordanschenck
- Ko-fi: https://ko-fi.com/dealignai
