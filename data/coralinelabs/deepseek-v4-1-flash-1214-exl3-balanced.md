# coralinelabs/DeepSeek-V4.1-Flash-1214-EXL3-Balanced

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-Balanced es una cuantización mixta EXL3 (`mul1`) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por coralinelabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidad de entrada imagen-texto, pensado para servirse con ExLlamaV3 y con soporte nativo de TensorFold en configuración tensor-parallel 2 (TP=2). El checkpoint ocupa 198,18 GiB en disco (213,8 GB de repositorio), con 103,17 GiB de pesos por rango en TP=2.

La relevancia de esta ficha radica en que no es una cuantización genérica: el autor aplica una asignación asimétrica de bits por proyección dentro de los bloques MoE enrutados, protegiendo `down_proj` (`w2`) con un mínimo de 3,0 bpw en todas las capas y manteniendo en BF16 o F32 las lineales densas y de atención dispersa críticas. Según la evaluación offline publicada, esta asignación reduce el KL un 28,1 % frente a la cuantización EAQ 2.9 bpw en un conjunto ciego de 150K tokens, con un 97,22 % de acuerdo top-1 frente a los logits nativos FP8/BF16.

La licencia es MIT y el pipeline declarado es `image-text-to-text`, por lo que el modelo conserva la torre de visión del modelo base sin cuantizar (16 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con atención dispersa, expertos compartidos (shared_experts), capas MTP de decodificación especulativa y torre de visión |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada; la calibración y evaluación cubren hasta 16K tokens |
| Tipos de cuantizacion | EXL3 (`mul1`) mixta asimétrica: 2,5 / 3,0 / 3,5 bpw en expertos enrutados; 4 / 5 / 6 / 8 bpw en lineales densas y de atención; BF16 en indexadores de atención dispersa, embeddings, torre de visión y `lm_head` a 6 bpw; F32 en biases de router |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3 y TensorFold) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas de decoder, con bloques de atención dispersa que incluyen indexadores y compresores, expertos compartidos (`ffn.shared_experts`) y tres capas MTP de borrador especulativo (`mtp.{0,1,2}`) con `markov_head`. La cuantización respeta esa estructura: los 27 lineales exactos BF16 de indexador y compresor de atención dispersa se mantienen en BF16 (invariante de empaquetado mixto EAQ v1.1), junto con 8 `indexer.weights_proj` en BF16 y 86 biases de router en F32 (`gate.bias` y `gate.bias_vl`). Las tablas Engram FP8 externas (`model-00047/48`) no se incluyen y se leen del repositorio nativo del modelo base.

La asignación de bits en los expertos enrutados se deriva de un mapa de sensibilidad residual de 40/40 capas: 6 capas pico (L25, L26, L27, L28, L30, L38) a `(w1/w3 = 3.0, w2 = 3.5)` con 3,167 bpw; 18 capas protegidas a 3,0 bpw en ambas proyecciones; y 16 capas frías a `(w1/w3 = 2.5, w2 = 3.0)` con 2,667 bpw. Ningún tensor `w2` baja de 3,0 bpw. La calibración usa `cal_v4.1_balanced`: 239 filas y 458.647 tokens válidos (106.378 por encima de 2048 de contexto), con cobertura de afinidad de expertos y una mezcla de dominios que incluye `swe_agent` (31,3 %), `prose_factual` (17,3 %), `general_chat` (14,7 %), `code_raw` (12,5 %), `math_reason` (11,3 %), `multilingual` (6,9 %), `tool_general` (4,9 %) y `vocab_uniform` (1,1 %).

El repositorio incluye además un overlay LoRA opcional de abliteración ciber (`optional-lora/cyber-ablit/`, 931 MiB), construido a partir de `NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1` con los Hessianos de entrada capturados en esta pasada de conversión. El checkpoint por defecto en la raíz son pesos base sin modificar.

## Capacidades

- Generación de texto conversacional multi-turno con el pipeline `image-text-to-text`.
- Procesamiento de imagen y texto combinados, gracias a la torre de visión conservada en 16 bits.
- Razonamiento matemático y de código, con calibración específica en `math_reason`, `code_raw` y `swe_agent`.
- Tool calling y function calling, con calibración dedicada en `tool_general` y evaluación específica de `blind_tool_call` (99,30 % de acuerdo top-1).
- Razonamiento agéntico multi-paso, con conjuntos de evaluación "agent-heavy" y dominio `blind_swe_agent`.
- Capacidades multilingües, con calibración en `multilingual` (6,9 % de la mezcla) y evaluación en `blind_multilingual` (91,88 % de acuerdo top-1).
- Decodificación especulativa mediante tres capas MTP (`mtp.{0,1,2}`) cuantizadas a 4 bpw.
- Contexto largo: la evaluación cubre hasta 16K tokens (`blind_long_16k`, 98,78 % de acuerdo top-1).

## Casos de uso

- Agentes de ingeniería de software automatizada: el modelo está calibrado con un 31,3 % de `swe_agent` y obtiene 0,00354 de KL en `blind_swe_agent` (98,36 % de acuerdo), lo que lo hace adecuado para bucles de edición de código, ejecución de tests y corrección de parches en pipelines de CI/CD.
- Asistentes de atención al cliente multi-turno: la ventana de contexto larga (evaluada hasta 16K tokens) y la calibración en `general_chat` (14,7 %) permiten gestionar conversaciones con historial extenso y consultas a herramientas internas.
- Automatización de tool calling en producción: el 99,30 % de acuerdo top-1 en `blind_tool_call` y el 88,89 % en el tramo de baja confianza (Low-50 %) lo hacen apto para orquestación de APIs donde un error de llamada es costoso.
- Generación y revisión de código en entornos con requisitos de privacidad: al servirse en local con ExLlamaV3 sobre 2× GB10 (DGX Spark), el modelo puede desplegarse on-premise sin salida de datos a terceros.
- Razonamiento matemático y análisis técnico: la calibración en `math_reason` (11,3 %) y el 98,27 % de acuerdo en `blind_math_reason` lo sitúan como opción para resolución de problemas cuantitativos y verificación de cálculos.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` con torre de visión sin cuantizar permite extraer información de capturas, diagramas y documentos escaneados combinados con texto.
- Despliegue de bajo coste por rango en clústeres pequeños: con 103,17 GiB de pesos por rango en TP=2 y soporte nativo de TensorFold, encaja en configuraciones de dos nodos GB10 sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones offline teacher-forced frente a los logits nativos FP8/BF16 del modelo base, sobre 393.134 tokens puntuados en tres conjuntos disjuntos. KL más bajo es mejor; Agree y Low-50% Agree más altos son mejores.

Conjunto ciego congelado de 150K tokens (10 dominios no vistos, 149.658 tokens, hasta 16K de contexto):

| Checkpoint | Tamano en disco | KL macro igualado | Agree igualado | Low-50% igualado | KL agent-heavy | Agree agent-heavy | Low-50% agent-heavy |
|---|---:|---:|---:|---:|---:|---:|---:|
| EAQ 2.9 bpw (`mtp4`) | 196,46 GiB | 0,02079 | 96,74 % | 77,00 % | 0,01638 | 97,22 % | 78,44 % |
| Mia 2.9 bpw | 198,25 GiB | 0,02126 | 96,54 % | 76,34 % | 0,01571 | 97,10 % | 78,06 % |
| V3-CalOnly | 196,46 GiB | 0,01778 | 96,97 % | 77,75 % | 0,01270 | 97,53 % | 79,56 % |
| V3-Opt-EAQ | 196,33 GiB | 0,01692 | 96,93 % | 77,30 % | 0,01215 | 97,45 % | 78,88 % |
| Balanced (este repo) | 198,18 GiB | 0,01496 (-28,1 % vs EAQ) | 97,22 % | 79,90 % (+2,90 %) | 0,01096 (-33,1 % vs EAQ) | 97,67 % | 81,25 % (+2,81 %) |

Desglose por dominio en el conjunto ciego de 150K (Balanced frente a EAQ / Mia):

| Dominio | KL Balanced | Agree Balanced | KL EAQ / Mia |
|---|---:|---:|---:|
| `blind_swe_agent` | 0,00354 | 98,36 % | 0,00848 / 0,00440 |
| `blind_long_16k` | 0,00285 | 98,78 % | 0,00679 / 0,00369 |
| `blind_tool_call` | 0,00326 | 99,30 % (Low-50% 88,89 %) | 0,00917 / 0,00797 |
| `blind_math_reason` | 0,00310 | 98,27 % | 0,00698 / 0,00365 |
| `blind_chat` | 0,01097 | 96,63 % | 0,01476 / 0,01243 |
| `blind_code_unseen` | 0,02219 | 96,34 % | 0,02454 / 0,02460 |
| `blind_multilingual` | 0,05888 | 91,88 % | 0,07440 / 0,08084 |
| `blind_prose_en` | 0,03278 | 96,76 % | 0,03531 / 0,04605 |

Conjunto de regresión Astra de 98K tokens (98.106 tokens), datos parciales publicados:

| Checkpoint | KL macro igualado | Agree igualado | KL agent-heavy | KL `agent` | KL `io` | KL `wiki` |
|---|---:|---:|---:|---:|---:|---:|
| EAQ 2.9 bpw | 0,03181 | 95,13 % | 0,02684 | 0,01192 | 0,02525 | 0,05828 |
| Mia 2.9 bpw | 0,03348 | 95,03 % | 0,02669 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización frente al modelo base, no de capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: 103,17 GiB de pesos por rango en TP=2 (total 198,18 GiB en disco). El modelo está diseñado para 2× NVIDIA GB10 (DGX Spark) con TensorFold TP=2; no se especifica el overhead de caché KV.
- GPU recomendadas: 2× NVIDIA GB10 (DGX Spark) como configuración de referencia; no se documentan configuraciones alternativas.
- Cabe en GPU de consumo: no disponible. Con 198,18 GiB de pesos totales, no cabe en una GPU de consumo individual; no se indica si cabe en configuraciones multi-GPU de consumo.
- Opciones de despliegue: ExLlamaV3 (servidor nativo del formato EXL3) y TensorFold con TP=2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: las tablas Engram FP8 externas (`model-00047/48`) deben leerse del repositorio nativo `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Comparativa con modelos similares

La comparación disponible es entre cuantizaciones del mismo modelo base, no frente a otros modelos de la misma categoría:

| Checkpoint | Tamano en disco | KL macro (150K ciego) | Agree (150K ciego) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Balanced (este repo) | 198,18 GiB | 0,01496 | 97,22 % | MIT | Hugging Face, coralinelabs |
| EAQ 2.9 bpw (`mtp4`) | 196,46 GiB | 0,02079 | 96,74 % | no disponible | no disponible en la información |
| Mia 2.9 bpw | 198,25 GiB | 0,02126 | 96,54 % | no disponible | no disponible en la información |
| V3-CalOnly | 196,46 GiB | 0,01778 | 96,97 % | no disponible | no disponible en la información |
| V3-Opt-EAQ | 196,33 GiB | 0,01692 | 96,93 % | no disponible | no disponible en la información |

No se dispone de comparación frente a modelos de otros autores con parámetros, contexto y licencia contrastables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada. El modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; las métricas publicadas miden fidelidad frente a los logits del modelo base, no corrección de las respuestas.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto soportada; la calibración y evaluación cubren hasta 16K tokens. Los idiomas soportados no están disponibles; la evaluación multilingüe muestra el acuerdo más bajo de todos los dominios (91,88 % en `blind_multilingual`), lo que sugiere mayor degradación en idiomas distintos del inglés.
- Restricciones de licencia: MIT, permisiva para uso comercial. El overlay LoRA opcional de abliteración ciber modifica el comportamiento del modelo y su licencia y efectos no se detallan; el checkpoint por defecto son pesos base sin modificar.
- Caveats para producción: el despliegue está orientado a ExLlamaV3 y TensorFold TP=2 sobre 2× GB10; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. Las tablas Engram FP8 externas deben resolverse desde el repositorio del modelo base, lo que añade una dependencia de descarga adicional. El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar VRAM. El modelo tiene 37 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa. La cuantización EXL3 es específica de ExLlamaV3 y no es portable a otros runtimes sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/coralinelabs/DeepSeek-V4.1-Flash-1214-EXL3-Balanced
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA de abliteración ciber (origen del overlay opcional): https://huggingface.co/NEAR-AI/DeepSeek-V4.1-Flash-1214-cyber-abliterated-lora-v1
- No se encontraron otros enlaces relevantes (papers, blogs, repos, demos) en la información proporcionada.
