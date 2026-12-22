# kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo richmondsin/Qwen3.5-4B-Post-Reasoning, publicada por el usuario kingjones777. El modelo base pertenece a la familia Qwen3.5 de 4B de parámetros (4.205.751.296 parámetros según los metadatos del Hub) y ha sido ajustado en una etapa de "post-reasoning", es decir, entrenado para operar sin necesidad de emitir cadenas de razonamiento extensas, lo que reduce la latencia en inferencia.

La relevancia de esta publicación es fundamentalmente de despliegue: se trata de un build específico para Super Roc, un motor de inferencia local orientado a Strix Halo (Ryzen AI Max+ 395, gfx1151), con cuantización ROCm-FP4 y una imatrix calibrada. El autor reporta 3218,7 tok/s de procesamiento de prompt y 67,37 tok/s de generación en ese hardware, con una perplejidad de 9,51 sobre un documento técnico en inglés de 11K tokens (contexto 4096), prácticamente idéntica a la del Q4_K_M estándar del mismo modelo (9,47). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo del autor) |
| Tipos de cuantización | GGUF Q4_0 con formato ROCm-FP4 e imatrix (un único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.5-4B-Post-Reasoning-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2.434.454.176 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base: la model card de esta cuantización no describe número de capas, tipo de atención, ni composición del dataset de entrenamiento. Por la nomenclatura y el tamaño (4,2B parámetros) se trata de un transformer denso de la familia Qwen3.5, pero no hay confirmación explícita en la información proporcionada.

Lo que sí documenta la model card es el proceso de cuantización: se parte de richmondsin/Qwen3.5-4B-Post-Reasoning y se genera un GGUF Q4_0 en formato ROCm-FP4 con una matriz de importancia (imatrix) calibrada. El sufijo "Post-Reasoning" del modelo base sugiere un ajuste posterior para desactivar o reducir el modo de razonamiento explícito; el comando de ejemplo confirma que el modo thinking se controla por petición mediante `chat_template_kwargs.enable_thinking` y que por defecto se ejecuta con thinking desactivado. No se mencionan datos de RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking opcional, activable por petición mediante `chat_template_kwargs.enable_thinking`.
- Generación de código: el autor reporta 68,0 tok/s en una media de dos prompts de código.
- Tool calling / function calling: se reporta una tasa de acierto de 7/8 en llamadas requeridas y 7/8 en llamadas automáticas.
- Soporte de contexto largo: el comando de ejemplo carga 131.072 tokens de contexto, con caché de prompt (6961 de 6986 tokens reutilizados en el segundo turno).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Strix Halo: el modelo cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395 y ofrece 67 tok/s de generación, suficiente para chat interactivo con contexto de hasta 131K tokens sin depender de la nube.
- Generación de código en estación de trabajo AMD: con 68 tok/s en prompts de código y soporte de tool calling, es adecuado para autocompletado y refactorización integrados en el IDE mediante un servidor local compatible con la API de OpenAI.
- Pipelines de agentes con múltiples pasos: la tasa de 7/8 en tool calls requeridas y la caché de prompt (reutilización de casi 7K tokens en el segundo turno) reducen el coste de conversaciones multi-turno con herramientas.
- Procesamiento de documentos técnicos largos: la ventana de 131K tokens permite resumir o consultar manuales y bases de código extensas en una sola pasada, con una perplejidad de 9,51 sobre texto técnico en inglés.
- Despliegue con Lemonade: el autor documenta la integración mediante `lemonade pull` y `lemonade chat`, pensada para usuarios que quieren un asistente local gestionado sin configurar manualmente el motor.
- Evaluación de cuantizaciones ROCm-FP4: el archivo sirve como referencia para medir la pérdida de calidad frente a Q4_K_M (9,51 frente a 9,47 de perplejidad) en hardware AMD RDNA 3.5.
- Servidor de inferencia local con API compatible: el comando `superroc serve` expone el modelo en 127.0.0.1:8080 con `--served-model-name`, lo que permite conectarlo a clientes que hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

Métricas reportadas por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.3, una petición a la vez, medidas el 2026-11-24:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 3218,7 |
| Prompt tok/s (p8k) | 3289,3 |
| Generación tok/s (p1k) | 67,37 |
| Generación tok/s (p8k) | 59,3 |
| Generación de código tok/s | 68,0 (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt, turno 2 (cached / prompt tokens) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Perplejidad (documento técnico en inglés de 11K tokens, contexto 4096) | 9,51 |
| Perplejidad de referencia (Q4_K_M del mismo modelo) | 9,47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF pesa 2,43 GB; en Strix Halo (memoria unificada de 128 GB) se carga en 2 s y ocupa una fracción pequeña del total.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el único con velocidades publicadas.
- Otras GPU AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas quedan en memoria del sistema a menor velocidad.
- GPU NVIDIA: no se mencionan; el formato ROCm-FP4 está orientado a AMD.
- Consumer GPU: por tamaño (2,43 GB) cabría en GPUs de consumo con 4 GB o más, pero no hay datos de rendimiento publicados para ese escenario.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull` / `lemonade chat`) y, por ser GGUF estándar, potencialmente llama.cpp u otros motores GGUF, aunque la cuantización ROCm-FP4 está pensada para el stack ROCm de Super Roc.
- Latencia y throughput: 67,37 tok/s de generación con prompt de 1K y 59,3 tok/s con prompt de 8K; 3218,7 tok/s de procesamiento de prompt en p1k y 3289,3 en p8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF (este) | 4,2B | 131.072 | Perplejidad 9,51; 67,37 tok/s gen en Strix Halo | Apache 2.0 | GGUF ROCm-FP4 |
| richmondsin/Qwen3.5-4B-Post-Reasoning | 4,2B (no confirmado) | no disponible | no disponible | no disponible | Modelo base en HF |
| Q4_K_M del mismo modelo | 4,2B | no disponible | Perplejidad 9,47 | Apache 2.0 (presumible) | GGUF Q4_K_M |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables para ampliar la comparativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta sesgos, composición del dataset ni evaluaciones de seguridad; no hay información sobre alucinación más allá de la perplejidad reportada.
- Idiomas soportados no disponibles; la única evaluación de perplejidad es sobre un documento en inglés.
- El formato ROCm-FP4 está optimizado para Strix Halo y el motor Super Roc; en otras GPU AMD el soporte es de vista previa y sin velocidades publicadas, y en NVIDIA no está documentado.
- Las métricas de rendimiento proceden de una única configuración (una petición a la vez, drafter desactivado) y no hay datos de concurrencia ni de latencia bajo carga.
- La cuantización Q4_0 con ROCm-FP4 introduce una pérdida mínima frente a Q4_K_M (9,51 frente a 9,47 de perplejidad), pero sigue siendo una cuantización de 4 bits: no es adecuada para tareas que exijan precisión numérica alta.
- El modelo tiene 0 likes y 590 descargas en el momento de la consulta; es un build de nicho sin validación comunitaria amplia.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base richmondsin/Qwen3.5-4B-Post-Reasoning antes de uso comercial, ya que no está indicada en la información proporcionada.
- El modo thinking debe activarse explícitamente por petición; por defecto el comando de ejemplo lo desactiva, lo que puede degradar el rendimiento en tareas de razonamiento complejo si no se configura.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-4B-Post-Reasoning
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
