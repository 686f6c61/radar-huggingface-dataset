# leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx es una cuantización uniforme de 8 bits en formato MLX del modelo inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicada por el usuario leonsarmiento. El modelo base es un merge sin entrenamiento adicional (CalibFlow, λ_gen=1.0, 2-Pass) de 16 especialistas de dominio —10 generales y 6 verticales— todos derivados de Qwen/Qwen3.5-9B. El resultado cubre código, razonamiento, matemáticas, seguimiento de instrucciones, grounding de GUI, OCR, salida estructurada, razonamiento espacial, traducción, medicina, lenguas africanas, razonamiento espacial encarnado y multimodal de comercio electrónico, sin coste adicional de inferencia.

La particularidad de esta versión es que incorpora los cabezales de Multi-Token Prediction (MTP) del modelo base en bf16 sin cuantizar, verificados bit a bit contra Qwen/Qwen3.5-9B (coseno 1.000000), de modo que oMLX puede activar decodificación especulativa Lightning MTP de forma nativa sin descargar un drafter aparte. Es un artefacto orientado exclusivamente a Apple Silicon y a oMLX: LM Studio carga los pesos base pero ignora los cabezales MTP.

El conjunto de pesos ocupa 10,61 GB en 2 shards a 8,796 bits por peso, lo que permite ejecutar un modelo multimodal de 262K de contexto con torre de visión preservada en un Mac con memoria unificada de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida densa `qwen3_5` (`Qwen3_5ForConditionalGeneration`): 32 capas, 24 de atención lineal Gated-DeltaNet + 8 de atención completa (`full_attention_interval: 4`), hidden 4096, 16 cabezas de consulta / 4 de KV con head_dim 256, `attn_output_gate`, vocabulario 248.320, `lm_head` sin atar, torre de visión preservada |
| Parámetros totales | No disponible (el nombre del modelo indica 9B, dato no verificado en el repositorio) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K |
| Tipos de cuantización | 8 bits afín uniforme con group_size 64 en todas las capas cuantizadas (atención completa, proyecciones Gated-DeltaNet, MLP, `embed_tokens`, `lm_head`, torre de visión); normas en bf16; cabezales MTP en bf16 sin cuantizar |
| Idiomas soportados | No disponible (la model card menciona especialistas en traducción y lenguas africanas, pero no declara una lista de idiomas) |
| Licencia | Apache-2.0 (sujeta a las licencias de los 16 checkpoints fusionados) |
| Formato de pesos | MLX safetensors (2 shards, 10,61 GB, 8,796 bpw), biblioteca `mlx` / `mlx-vlm` 0.8.6 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina 24 capas de Gated-DeltaNet (atención lineal recurrente) con 8 capas de atención completa intercaladas cada 4 capas, con 16 cabezas de consulta y 4 de clave-valor a head_dim 256, puerta de salida de atención (`attn_output_gate`) y un vocabulario de 248.320 tokens. Mantiene la torre de visión del modelo original, por lo que admite entrada de imagen y vídeo mediante `mlx-vlm`. El merge se realizó con CalibFlow (λ_gen=1.0, 2-Pass) sobre 16 especialistas fine-tuneados desde Qwen/Qwen3.5-9B: 10 generales (código/razonamiento, matemáticas, seguimiento de instrucciones, grounding de GUI, OCR, salida estructurada, razonamiento espacial, traducción) y 6 verticales (medicina, lenguas africanas, razonamiento espacial encarnado, comercio electrónico multimodal). No hubo reentrenamiento ni sobrecoste de inferencia.

La cuantización aplica 8 bits afín uniforme con group_size 64 a todas las capas lineales, incluidas `embed_tokens`, `lm_head` y la torre de visión; las normas permanecen en bf16. Los 15 tensores `language_model.mtp.*` se injertaron en el último shard en bf16: 7 normas RMS en convención MLX (+1.0), `fc.weight` y 7 capas lineales exactas a precisión original, sin entradas de cuantización por tensor, con `text_config.mtp_num_hidden_layers: 1` y `mtp_use_dedicated_embeddings: false`. La verificación tensor a tensor confirma que los cabezales son idénticos bit a bit a los de Qwen/Qwen3.5-9B, no una aproximación tras el merge. La plantilla de chat es byte-idéntica a la del modelo fuente y se escribe tanto en `chat_template.jinja` como en `tokenizer_config.json`.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto) mediante `mlx-vlm`, con torre de visión intacta.
- Razonamiento matemático y de código, con modo thinking controlado por el parámetro `enable_thinking` de la plantilla de chat.
- Decodificación especulativa Lightning MTP nativa bajo oMLX mediante los cabezales MTP integrados (sin drafter externo).
- Grounding de interfaces gráficas (ScreenSpot-Pro) y OCR.
- Salida estructurada y seguimiento estricto de instrucciones.
- Razonamiento espacial y razonamiento espacial encarnado (EmbSpatial).
- Capacidades multilingües, con especialistas de traducción y lenguas africanas fusionados.
- Dominio médico, incluyendo PathVQA sobre imágenes de patología.
- Dominio de comercio electrónico multimodal.
- Soporte de tool calling según la receta de servicio de Qwen para esta arquitectura (`--tool-call-parser qwen3_coder`; el `config.json` del merge no declara campos de parser).
- Ventana de contexto de 262K tokens para conversaciones y documentos largos.

## Casos de uso

- Asistente de código en local para macOS: con los cabezales MTP activos en oMLX la decodificación llega a 92,3 tok/s, suficiente para autocompletado y refactorizaciones interactivas sin salir del Mac. El soporte de modo thinking permite alternar entre respuestas rápidas y razonamiento profundo.
- Agente sobre interfaz gráfica: el merge incorpora un especialista de grounding de GUI (ScreenSpot-Pro 46,87 frente a 41,75 del base), de modo que el modelo puede localizar elementos y generar acciones en capturas de pantalla como paso previo a la automatización de escritorio.
- Extracción de datos estructurados de documentos escaneados: combinando OCR y salida estructurada, el modelo puede leer facturas o formularios en imagen y devolver JSON válido, con 262K de contexto para procesar lotes en una sola pasada.
- Descripción y clasificación de catálogo de comercio electrónico: el especialista multimodal de e-commerce permite generar títulos, atributos y descripciones a partir de fotos de producto en una pipeline local sin enviar datos a servicios externos.
- Triaje médico asistencial no diagnóstico: el especialista médico y la capacidad de procesar imágenes (PathVQA) permiten construir una herramienta de consulta sobre material clínico y patológico con razonamiento justificable mediante modo thinking.
- Traducción y respuesta multilingüe: los especialistas de traducción y de lenguas africanas fusionados ofrecen cobertura de idiomas poco habituales en modelos locales, útil para organizaciones con necesidades de atención en dichas lenguas.
- Razonamiento espacial para robótica o simulación: EmbSpatial 81,60 frente a 70,40 del base permite preguntas de localización y relaciones espaciales sobre imágenes, aplicables a validación de entornos simulados.
- Análisis de documentos extensos y conversaciones multi-turno: con 262K de contexto y prefill de 333,4 tok/s, es viable resumir manuales completos o mantener sesiones largas de soporte técnico en una máquina única.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en oMLX, Engine Auto, contexto de código Python, petición única, PP16384/TG128:

| Métrica | Valor |
|---|---:|
| Time to first token | 49,14 s |
| Time per output token | 10,91 ms |
| Prefill | 333,4 tok/s |
| Decode | 92,3 tok/s |
| End-to-end | 50,54 s |
| Throughput | 326,7 tok/s |
| Memoria MLX pico | 12,41 GB |

Calidad del modelo base (según los datos que reporta la model card del merge, no medidos por el autor de esta cuantización):

| Benchmark | Qwen3.5-9B base | Uni-Merge-Qwen3.5-9B-DomainMix-16in1 |
|---|---:|---:|
| MATH-500 | 51,2 | 81,0 |
| GSM8K | 69,8 | 95,4 |
| MMLU | 67,2 | 84,6 |
| LiveCodeBench | 26,9 | 38,3 |
| ScreenSpot-Pro | 41,75 | 46,87 |
| HR-Bench-4K | 72,62 | 78,63 |
| EmbSpatial | 70,40 | 81,60 |
| PathVQA | 36,90 | 37,30 |

La model card indica que el hermano de 4B alcanza 586,4 tok/s de prefill y 85,0 tok/s de decode con 8,68 GB de pico.

## Requisitos de hardware

- Memoria unificada: el repo ocupa 10,61 GB; durante la medición el pico de MLX fue de 12,41 GB con contexto largo, por lo que se recomienda un Mac con al menos 16 GB y cómodo con 24-32 GB.
- Plataforma: exclusivamente Apple Silicon con MLX; esta cuantización no está pensada para GPU NVIDIA o CUDA.
- El conjunto de pesos no cabe en una GPU de consumo convencional de 8-12 GB al ser formato MLX; no aplica la comparación con RTX 4090 o A100.
- Despliegue: oMLX con decodificación especulativa Lightning MTP activada. LM Studio carga el modelo pero ignora los cabezales MTP y pierde la aceleración. `mlx-vlm` 0.8.6 es la versión de referencia de la conversión.
- Desactivar TurboQuant KV cache: la model card indica que con esa caché activada el MTP no muestra ventaja.
- Latencia y throughput estimados: 333,4 tok/s de prefill y 92,3 tok/s de decode en petición única con PP16384/TG128 (medidos por el autor en oMLX).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx (esta ficha) | No disponible (nombre indica 9B) | 262K | Apache-2.0 (con licencias de los 16 especialistas) | MLX, safetensors, 8 bits | Incluye cabezales MTP bf16 nativos de oMLX |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | No disponible | 262K | Apache-2.0 con licencias de los especialistas | Peso original sin cuantizar | Modelo fuente del merge; sin MTP injertados para oMLX |
| Qwen/Qwen3.5-9B | No disponible | 262K | Apache-2.0 | Múltiples formatos | Modelo base original, sin los 16 especialistas fusionados |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1-8bit-mtp-mlx (referencia de la model card) | No disponible (nombre indica 4B) | No disponible en la información | Apache-2.0 | MLX, 8 bits, MTP | 586,4 tok/s prefill y 85,0 tok/s decode con 8,68 GB de pico |

## Limitaciones y advertencias

- Dependencia de oMLX: los cabezales MTP solo se ejecutan en oMLX; en LM Studio se carga el modelo base pero se pierde la decodificación especulativa.
- Licencias de terceros: aunque la cabecera declara Apache-2.0, la model card avisa de que el merge hereda las licencias de los 16 checkpoints. `McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1` es CC-BY-4.0 (requiere atribución) y `inclusionAI/ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200` no declaran licencia explícita, lo que supone riesgo jurídico para uso comercial y redistribución.
- El `config.json` del merge no declara los campos de parser de razonamiento ni de tool calling; hay que servirlos con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder` como recomienda la receta de Qwen.
- El parámetro de cuantización no se aplica a los tensores MTP: si se re-cuantiza el modelo con herramientas genéricas, los cabezales se degradan y se pierde la decodificación especulativa.
- Los benchmarks de calidad proceden de la model card del merge fuente y del autor del merge, no de una evaluación independiente de esta cuantización; las cifras de 8 bits pueden diferir ligeramente del bf16 original.
- El modelo es un merge sin reentrenamiento: los especialistas de dominio pueden interferir entre sí en tareas que cruzan varios dominios, y no hay garantía de que las mejoras por benchmark se mantengan en usos fuera de dominio.
- Riesgo de alucinación estándar en modelos de 9B, especialmente en modo thinking extendido: la model card recomienda subir `max_new_tokens` hasta 16384 en tareas de razonamiento, lo que alarga la latencia.
- Ámbito de plataforma: artefacto MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para servidores con GPU.
- Número de descargas (86) y likes (0) muy bajos: ecosistema emergente, soporte limitado y poca validación comunitaria.
- Descripción de idiomas no disponible en el repositorio; no asumir cobertura multilingüe amplia sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx
- Modelo base del merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Modelo original Qwen sobre el que se fine-tunearon los especialistas: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante de 4B mencionada en la model card: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-8bit-mtp-mlx
- Especialista multilingüe referenciado (CC-BY-4.0): https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1
- Especialista referenciado sin licencia explícita: https://huggingface.co/inclusionAI/ZoomGain-9B
- Especialista referenciado sin licencia explícita: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200
