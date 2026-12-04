# axiom-local/gemma-4-12B-it-qat-4bit-mlx

## Resumen

`axiom-local/gemma-4-12B-it-qat-4bit-mlx` es una exportación comunitaria en formato MLX del checkpoint oficial de Google `google/gemma-4-12B-it-qat-q4_0-unquantized`, un modelo multimodal (imagen-texto-a-texto) de la familia Gemma 4 con 11.959.730.224 parámetros (~12B) y entrenamiento con Quantization-Aware Training (QAT). El autor de la conversión es Axiom (axiom-local), que publica el paquete optimizado para Apple Silicon con un objetivo claro: reducir el peso en disco y en RAM frente a las builds de 8 bits que mantienen todas las proyecciones MLP en 8-bit.

La innovación principal de esta ficha es la receta de cuantización mixta: las 40 capas de atención de ventana deslizante y las 144 proyecciones MLP entrenadas con QAT se cuantizan a 4-bit afín con `group_size: 64`, mientras que los embeddings, las 8 capas de atención global y los codificadores multimodales se mantienen en 8-bit o BF16 para preservar la sintaxis de tool calling y el recall en contexto largo. El resultado ocupa 7.077 GiB en disco (frente a 10.23 GiB de las builds 8-bit-MLP), una reducción del 31,2%.

Es relevante ahora porque permite ejecutar un modelo multimodal de ~12B con contexto de hasta 262K tokens en Macs de 16-24 GB de RAM unificada, algo que hasta hace poco requería hardware de datacenter. La licencia Apache-2.0 del modelo base elimina además las restricciones de uso comercial que arrastraban versiones anteriores de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`); atención deslizante + atención global híbrida; visión y audio integrados |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens en Macs de 24 GB+; 64K-128K en Macs de 16 GB |
| Tipos de cuantizacion | 4-bit afín (`group_size: 64`) en capas de ventana deslizante y MLP; 8-bit afín (`group_size: 64`) en embeddings y capas de atención global; BF16 sin pérdida en codificadores de visión/audio, norms y `layer_scalar` |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, `MLXVLM` unificado; sin sidecars de visión externos) |
| Tamano en disco | 7.077 GiB |
| RAM activa/pico al cargar | 7.05 GiB |
| Libreria | mlx / mlx-vlm |
| Modelo base | google/gemma-4-12B-it-qat-q4_0-unquantized (commit `b6ed86275a6a5735884e208bfed95b445a684ca2`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Gemma 4 con un esquema híbrido de atención: 40 capas de atención de ventana deslizante (sliding-window) combinadas con 8 capas de atención global situadas en las posiciones `layers.{5,11,17,23,29,35,41,47}`. El modelo integra codificadores de visión (`vision_embedder`, `embed_vision`) y de audio (`embed_audio`) dentro del mismo grafo unificado `gemma4_unified`, lo que permite procesar entradas de imagen y audio junto a texto sin módulos externos. Los embeddings de tokens están atados (tied) a la cabeza de salida (`language_model.model.embed_tokens`).

El checkpoint base fue entrenado por Google con Quantization-Aware Training (QAT) en precisión q4_0, de modo que las proyecciones MLP y las capas de ventana deslizante ya están adaptadas a la cuantización de 4 bits. La conversión de Axiom respeta esa receta: cuantiza a 4-bit afín con `group_size: 64` las 40 capas de ventana deslizante y las 144 proyecciones MLP, y deja en 8-bit los embeddings y las 8 capas de atención global para no degradar el tool calling ni el recall en contexto largo. Los codificadores multimodales, las normas y el `layer_scalar` se conservan en BF16 sin pérdida (~87 MB en total). No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO aplicadas por Google.

## Capacidades

- Generación de texto conversacional multi-turno en modo instruct (`-it`).
- Razonamiento y matemáticas (heredado del checkpoint base Gemma 4; sin cifras publicadas en esta ficha).
- Generación de código, verificado en la model card con una mejora de throughput de 1,27x al combinarse con el asistente especulativo.
- Tool calling / function calling, con soporte de modo thinking activado y desactivado (etiquetas think).
- Razonamiento multi-paso y uso en agentes, validado con pruebas de multi-tool calling.
- Capacidades multimodales: entrada de imagen (`image-text-to-text`) y entrada de audio (`embed_audio`), con codificadores conservados en BF16.
- Recall en contexto largo, verificado con pruebas needle a 16K y 32K tokens.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo cabe en 7,05 GiB de RAM activa y permite conversaciones multi-turno con contexto de 64K-128K en un Mac de 16 GB, sin depender de la nube ni de GPUs dedicadas.
- Análisis de documentos largos con imágenes: gracias al contexto de hasta 262K tokens en Macs de 24 GB+ y al codificador de visión en BF16, se pueden procesar informes con gráficos, capturas o diagramas y hacer preguntas sobre ellos en una sola pasada.
- Automatización de tool calling en pipelines de agentes: el modelo conserva las capas de atención global en 8-bit precisamente para preservar la sintaxis de las llamadas a herramientas, lo que lo hace adecuado para orquestar APIs y funciones en flujos multi-paso.
- Generación de código asistida en local: combinado con el modelo especulativo `gemma-4-12B-it-qat-assistant-4bit`, alcanza 36,8 tok/s en tareas de código (1,27x), suficiente para autocompletado e integración en editores sin salir del portátil.
- Transcripción y comprensión de audio: el codificador `embed_audio` en BF16 permite construir aplicaciones de resumen de reuniones o análisis de notas de voz ejecutadas íntegramente en Apple Silicon.
- Prototipado e investigación de cuantización: la receta mixta 4-bit/8-bit/BF16 documentada capa por capa sirve como referencia reproducible para estudiar el impacto de la cuantización selectiva en modelos multimodales.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache-2.0 y ejecutarse en local, encaja en escenarios donde no se permite enviar información a servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de rendimiento de inferencia en Apple M1 Max con caché KV en Q8:

| Metrica | Valor |
|---|---|
| Carga en frío | 1,73 s (7,05 GiB activos/pico) |
| Decodificación simple, contexto corto | 28,5-29,2 tok/s |
| Decodificación simple, 16K | 23,9 tok/s (8,25 GiB pico) |
| Decodificación simple, 32K | 20,6 tok/s (8,62 GiB pico) |
| Con asistente especulativo, código | 36,8 tok/s (1,27x) |
| Con asistente especulativo, tool calls | 37,9 tok/s (1,34x) |
| Huella en disco | 7,077 GiB (-31,2% frente a builds 8-bit-MLP de 10,23 GiB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 7,05 GiB activos/pico al cargar; 8,25 GiB de pico a 16K de contexto y 8,62 GiB a 32K.
- Hardware objetivo: Apple Silicon con 16 GB o más de memoria unificada (Macs con M1, M2, M3 o M4 y sus variantes Pro/Max/Ultra).
- Contexto alcanzable: 64K-128K en Macs de 16 GB; hasta 262K en Macs de 24 GB o más.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; no está pensado para GPUs NVIDIA/AMD convencionales porque el formato es MLX.
- Opciones de despliegue: `mlx` y `mlx-vlm` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 28,5-29,2 tok/s en decodificación simple y 36,8-37,9 tok/s con el asistente especulativo en un M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| axiom-local/gemma-4-12B-it-qat-4bit-mlx | ~12B | Hasta 262K | MLX / Apple Silicon | Apache-2.0 | Build mixta 4/8-bit/BF16, 7,08 GiB |
| google/gemma-4-12B-it-qat-q4_0-unquantized (base) | ~12B | No disponible | Pesos sin cuantizar | Apache-2.0 | Checkpoint oficial de Google con QAT |
| Builds 8-bit-MLP de la comunidad (referenciadas en la model card) | ~12B | No disponible | MLX | Apache-2.0 | 10,23 GiB, todas las MLP en 8-bit |
| gemma-4-12B-it-qat-assistant-4bit | No disponible | No disponible | MLX | Apache-2.0 | Modelo especulativo, 7,27 GiB combinados |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de otros fabricantes con la misma información.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación específicas para esta conversión; el comportamiento ético hereda el del checkpoint base de Google, no auditado en esta ficha.
- Riesgo de alucinación inherente a los modelos generativos de ~12B; la model card no documenta mitigaciones adicionales.
- La cuantización mixta introduce una posible degradación no medida en tareas distintas de las verificadas (tool calling, visión y needle recall a 16K/32K); no hay benchmarks de calidad publicados.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar cobertura multilingüe.
- El formato es exclusivamente MLX: no es portable a GPUs NVIDIA/AMD ni a stacks como vLLM o llama.cpp sin reconversión.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria independiente.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del checkpoint base de Google antes de un despliegue comercial, ya que la conversión deriva de él.
- El rendimiento medido corresponde a un M1 Max; en chips inferiores (M1/M2 base con 16 GB) el throughput será menor y el contexto máximo práctico se reducirá.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiom-local/gemma-4-12B-it-qat-4bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Modelo especulativo asistente: https://huggingface.co/axiom-local/gemma-4-12B-it-qat-assistant-4bit
- Sitio del autor: https://axiom-local.com
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
