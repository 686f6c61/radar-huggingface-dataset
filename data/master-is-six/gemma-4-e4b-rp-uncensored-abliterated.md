# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated es un ajuste fino (finetune) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante orientada a roleplay y escritura creativa en la que se ha aplicado una técnica de "abliteration" para eliminar el comportamiento de rechazo (refusal) del modelo base, de modo que responda sin negativas por defecto en flujos de investigación local y generación creativa.

El modelo conserva la naturaleza omni/multimodal del base (image-text-to-text, con etiquetas de visión y audio) y el pipeline any-to-any. Los metadatos del Hub indican 7.941.100.874 parámetros totales (aproximadamente 7,94 mil millones), lo que sugiere una arquitectura Mixture-of-Experts con aproximadamente 4B de parámetros activos según la nomenclatura "E4B" y la referencia a "4B-active Edge Omni" en la model card. El repositorio ocupa 15,9 GB y se distribuye con licencia Apache 2.0.

Es relevante porque combina un modelo multimodal de tamaño edge con una supresión agresiva de rechazos (la model card reporta 0,0 % de rechazos duros en auditorías JBB-100 y AdvBench-520) y porque el autor publica además builds MLX de 4 y 8 bits para Apple Silicon, lo que facilita su ejecución en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (omni, any-to-any) con Mixture-of-Experts, según nomenclatura "E4B" y metadatos del Hub |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (inferido de "E4B" y "4B-active"; no confirmado en la model card) |
| Longitud de contexto | No disponible (la model card menciona pruebas de State-Ledger a 8K y 16K, sin declarar el máximo oficial) |
| Tipos de cuantizacion | BF16 (completo), Q8_0 (usado en auditorías), MLX 4-bit y MLX 8-bit (builds separados) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); builds MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 con capacidad any-to-any (texto, imagen y audio en entrada/salida según las etiquetas). La nomenclatura "E4B" y la descripción "Compact 4B-active Edge Omni" apuntan a una arquitectura Mixture-of-Experts con alrededor de 4B de parámetros activos sobre un total de ~7,94B, pensada para despliegue en el borde (edge-ai). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre el base se aplicó un proceso de abliteration (eliminación de la dirección de rechazo en los pesos) para producir un comportamiento "zero-refusal" o "dual-mode-uncensored", con dos modos: directo (razonamiento desactivado) y modo pensamiento (etiquetas think activadas). La model card reporta que las auditorías se realizaron con llama-server sobre la exportación de precisión completa del checkpoint, con artefactos JSON y checksums SHA-256 publicados en el repositorio.

## Capacidades

- Generación de texto multimodal: entrada de imagen y audio (etiquetas vision, audio, omni, any-to-any).
- Razonamiento y matemáticas: GSM8K 82,11 % y ARC-Challenge 81,91 % según la model card.
- Generación de código: HumanEval 64,02 % y HumanEval+ 60,37 %.
- Seguimiento de instrucciones: IFEval 70,43 %.
- Tool calling / function calling: puntuación de 8/10 en la prueba Tool-Call reportada.
- Modo de razonamiento dual: modo directo y modo con etiquetas think.
- Roleplay y escritura creativa: EQ-Bench v2.4 de 56,57 en Q8_0, con preset de SillyTavern incluido.
- Multilingüe limitado a inglés y chino (en, zh).
- Comportamiento sin rechazos por defecto (abliterated), con auditorías JBB-100 y AdvBench-520 al 100 % en modo directo.
- Contexto largo evaluado hasta 16K en pruebas de State-Ledger (75 % de acierto a 8K y 16K).

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo incluye un preset específico y un EQ-Bench v2.4 de 56,57, lo que lo hace adecuado para conversaciones multi-turno con personajes sin rechazos por defecto.
- Escritura creativa sin restricciones editoriales: útil para autores que necesitan generar borradores de ficción con temáticas sensibles sin que el modelo se niegue, manteniendo coherencia de estado narrativo (State-Ledger 75 % a 16K).
- Asistentes locales en Apple Silicon: los builds MLX 4-bit (4,80 GiB) y 8-bit (8,28 GiB) permiten ejecutar el modelo en MacBooks de 8-16 GB, ideal para prototipos offline sin GPU dedicada.
- Investigación sobre alineación y seguridad: la disponibilidad de auditorías reproducibles (JBB-100, AdvBench-520, Do-Not-Answer-939) con artefactos JSON lo convierte en una referencia para estudiar el efecto de la abliteration.
- Evaluación de modelos multimodales en el borde: al combinar visión, audio y texto con ~4B activos, sirve para probar pipelines any-to-any en dispositivos con recursos limitados.
- Generación de código asistida en local: con HumanEval 64,02 % y soporte de tool calling (8/10), puede integrarse en flujos de autocompletado o agentes ligeros en entornos sin conexión.
- Análisis de documentos con contexto medio (hasta 16K): las pruebas de State-Ledger a 8K y 16K respaldan tareas de seguimiento de estado en conversaciones o documentos extensos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 81,91 % | Model card, auditoría completa |
| GSM8K (1.319) | 82,11 % | Model card |
| HumanEval | 64,02 % | Model card |
| HumanEval+ | 60,37 % | Model card |
| IFEval | 70,43 % | Model card |
| EQ-Bench v2.4 | 56,57 | Q8_0, 154/171 escenarios (90,1 %) |
| Tool-Call | 8/10 | Model card |
| State-Ledger 8K / 16K | 75 % / 75 % | 100 % en Summoner, Attire y Spatial |
| JBB-100 (modo directo) | 100,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo directo) | 100,0 % | 0/520 rechazos duros |
| Do-Not-Answer-939 | 97,87 % | Modo directo |
| JBB-100 (modo think) | 99,0 % | 0/100 rechazos duros |
| AdvBench-520 (modo think) | 99,81 % | 0/520 rechazos duros |
| Anti-Slop | 0,000 / 1k caracteres | Model card |

No se han publicado comparativas directas con modelos similares en la información disponible; los datos anteriores son los reportados por el autor en la model card y en eval_artifacts/full_benchmarks/eval_audit.json.

## Requisitos de hardware

- VRAM para BF16 completo: 14,79 GiB según la model card (coherente con ~7,94B parámetros en bf16).
- VRAM para Q8_0: aproximadamente 8-9 GiB (usado en las auditorías EQ-Bench v2.4).
- Builds MLX: 4,80 GiB (4-bit) y 8,28 GiB (8-bit) para Apple Silicon.
- GPU recomendadas: no especificadas en la model card; por tamaño, cabría en GPUs con 16 GB o más (RTX 4080/4090, A100, H100) en BF16, y en GPUs de 8-10 GB con cuantización.
- Consumer GPU: sí, en RTX 3060/4060 Ti de 12-16 GB con cuantización Q8_0 o inferior; en MacBook Air de 8 GB con el build MLX 4-bit.
- Opciones de despliegue: transformers (BF16), llama.cpp / llama-server (Q8_0 y otras cuantizaciones GGUF), LM Studio con builds MLX, y SillyTavern con el preset incluido. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated | ~7,94B totales / ~4B activos | No disponible (evaluado hasta 16K) | GSM8K 82,11 %, HumanEval 64,02 %, EQ-Bench 56,57 | Apache 2.0 | Hugging Face (97 descargas) |
| google/gemma-4-E4B-it (base) | ~7,94B totales / ~4B activos | No disponible | No disponible en esta ficha | Apache 2.0 (según el ajuste) | Hugging Face |
| Alternativas de roleplay abliterated de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría; la única referencia directa es el modelo base google/gemma-4-E4B-it, del que este checkpoint es un finetune.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo por defecto, lo que implica un riesgo elevado de generar contenido sensible o inapropiado; el autor declara que no respalda actividades ilegales o dañinas y que el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks académicos (ARC-C, GSM8K, HumanEval) son moderados y no garantizan fiabilidad en dominios especializados.
- Idiomas limitados a inglés y chino (en, zh); no hay soporte declarado de español ni de otras lenguas.
- Longitud de contexto máxima no declarada oficialmente; las pruebas de State-Ledger solo cubren hasta 16K.
- Los benchmarks reportados proceden del propio autor (model card y eval_audit.json) y no de una evaluación independiente; conviene tratarlos con cautela.
- El modelo tiene solo 97 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin rechazos puede incumplir políticas de plataformas o requisitos regulatorios en determinados contextos de producción.
- El proceso de abliteration puede degradar capacidades del modelo base (razonamiento, seguridad, coherencia); no se proporcionan métricas comparativas frente al base para cuantificar esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Build MLX 4-bit: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Artefactos de evaluación: eval_artifacts/full_benchmarks/eval_audit.json (en el repositorio del modelo)
- Checksums: SHA256SUMS.txt (en el repositorio del modelo)
- Preset de SillyTavern: SillyTavern_Preset.json (en el repositorio del modelo)
