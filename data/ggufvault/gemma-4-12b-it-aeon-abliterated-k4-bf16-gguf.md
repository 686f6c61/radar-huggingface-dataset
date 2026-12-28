# ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF

## Resumen

Gemma-4-12B-it-AEON-Abliterated-K4-BF16 en formato GGUF es una conversión cuantizada de la variante "abliterated" del modelo Gemma 4 de 12B, publicada por el usuario ggufvault a partir del modelo base AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, que a su vez deriva de google/gemma-4-12B-it. El paquete ofrece pesos en GGUF Q6_K (entre otras variantes K-quant estáticas) listos para su ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El interés de esta publicación es doble: por un lado, permite ejecutar localmente un modelo de ~11.96B parámetros con arquitectura Gemma4UnifiedForConditionalGeneration en hardware de consumo o en servidores ARM (aarch64/arm64); por otro, la variante "abliterated" elimina las direcciones de rechazo del modelo original, algo relevante para desarrolladores que necesitan un asistente sin filtros de seguridad integrados. El chat template (formato Gemma 4 Turn) está embebido en el GGUF y la calibración se realizó con un corpus híbrido de chat, tool calling, código y chain-of-thought.

Se trata de una contribución muy reciente (creada el 28 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y sin datos publicados de contexto máximo ni de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer denso |
| Parametros totales | 11.907.350.576 (~11.96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estáticos K-quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (este repo publica Q6_K) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp, Ollama, LM Studio, Jan, Open WebUI); también tags de transformers y BF16 bfloat16 en el modelo base |
| Variante | abliterated (sin rechazo), tag "aeon-7", "aeon", "agentic" |
| Chat template | embebido en el GGUF (`tokenizer.chat_template`, formato Gemma 4 Turn, 17.466 caracteres) |
| Tokens de parada | `<turn|>`, `<eos>` |
| Muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Calibración | corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT); 40 chunks x 512 tokens (~20.480 tokens) |
| Tamaño del repo | 10.1 GB |

## Arquitectura y entrenamiento

El modelo es una conversión GGUF estática K-quant de AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, derivado de google/gemma-4-12B-it. La arquitectura declarada es `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), un transformer denso de ~11.96B de parámetros. No se dispone de detalles sobre el número de capas, dimensiones, mecanismos de atención o innovaciones técnicas específicas de esta variante en la información proporcionada.

Se infiere (por los tags "abliterated" y "biprojection") que el modelo base ha sufrido una modificación de tipo abliteration con biproyección sobre 48 matrices, eliminando direcciones de rechazo del modelo original. El autor indica que en el checkpoint K=4 BF16 se comparó con una versión previa K=1 (TrevorJS): ambos editan 48 matrices, pero la K=4 reduce el drift de wikitext PPL (-4.22% frente a -10.47%) manteniendo una calidad generativa descrita como "más rica en detalle, nombres de personajes y vocabulario técnico". No se especifican datos de entrenamiento (tokens, composición de dataset, RLHF/DPO) para el modelo base.

La conversión a GGUF fue realizada por ggufvault con llama.cpp mediante cuantización K-quant estática (Q6_K en esta publicación) y calibración con el corpus híbrido bartowski_v6, que mezcla chat multi-turno, function/tool calling, math chain-of-thought (gsm8k) y código (OpenHermes-2.5, python_code_instructions_18k_alpaca).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags "conversational").
- Chain-of-thought y razonamiento matemático (el corpus de calibración incluye gsm8k).
- Generación de código (la calibración incluye python_code_instructions).
- Soporte de function/tool calling (chat template incluye formateo de parámetros de herramientas y la línea de calibración "Chat + Tool + Code + CoT").
- Capacidades agenticas: el tag "agentic" está presente en el modelo base.
- Idiomas: inglés únicamente (tag `en`).
- Variante "abliterated": sin mecanismos de rechazo del modelo original.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; optimizada para aarch64/arm64 y BF16.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en la información proporcionada.

## Casos de uso

- Asistente local en inglés para desarrollo: con 11.96B de parámetros y pesos Q6_K, se puede ejecutar en un portátil o servidor ARM (aarch64) con llama.cpp/Ollama para autocompletado y preguntas técnicas sin depender de APIs externas.
- Pipeline de generación de código con tool calling: el chat template embebido formatea herramientas (function calling), y la calibración incluye instrucciones Python, lo que permite integrarlo en un agente de código que invoque funciones locales.
- Atención al cliente en inglés con contexto multi-turno: el chat template de Gemma 4 Turn y los tokens de parada bien definidos permiten conversaciones multi-turno reproducibles; la longitud de contexto debe confirmarse en el modelo base (no publicada).
- Agente multi-paso "sin filtros": la abliteración y los tags "agentic" lo hacen adecuado para tareas de red teaming, generación de contenido sensible o investigación en seguridad de IA donde los modelos alineados rechazarían peticiones.
- Prototipado en servidores ARM: tag "aarch64/arm64" sugiere una ruta de despliegue en Apple Silicon, Raspberry Pi alta o servidores ARM, usando llama.cpp u Ollama directamente.
- Evaluación comparativa para cuantizadores: el paquete sirve para comparar drifts de PPL (wikitext, alpaca) frente al BF16 y elegir nivel de cuantización según el balance calidad/tamaño en el despliegue.
- Integración en IDEs o asistentes con LM Studio/Open WebUI: al estar el chat template embebido, se puede cargar sin configuración adicional en estas herramientas, útil para desarrolladores que quieran un copiloto local privado.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base AEON-7 K=4 BF16 (pre-cuantización), no directamente al GGUF Q6_K:

| Metrica | google/gemma-4-12B-it | Este modelo (K=4 BF16) | Delta |
|---|---|---|---|
| wikitext PPL drift | — | -4.22% | mejor (más seguro) |
| alpaca PPL drift | — | +0.50% | imperceptible |
| MMLU (60 preguntas) | 60.0% | 55.0% | -5.0 pp (dentro de ±6 pp CI) |
| HumanEval sintáctico (15) | 100.0% | 100.0% | 0 pp |
| HumanEval funcional (15) | 20.0% | 26.7% | +6.7 pp |
| IFEval (10 verificables) | 90.0% | 90.0% | 0 pp |

Y frente a la variante K=1 (TrevorJS):

| Metrica | TrevorJS K=1 | Este K=4 (canonical) |
|---|---|---|
| wikitext PPL drift | -10.47% | -4.22% |
| alpaca PPL drift | +0.23% | +0.50% |
| Calidad generativa | funcional, plana | más detalle, nombres, vocabulario técnico |
| Edición | 48 matrices | 48 matrices |

No se han publicado resultados de benchmarks específicos para la conversión Q6_K GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 11.96B en Q6_K ocupa alrededor de 10 GB (el repo GGUF completo pesa 10.1 GB), por lo que se puede estimar ~10-12 GB de VRAM para inferencia completa en GPU.
- GPU recomendadas: el autor no publica requisitos explícitos; la documentación menciona despliegue en aarch64/arm64 (Apple Silicon, servidores ARM) y runtimes CPU/GPU vía llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base incluye gráficos de throughput para c=1 a c=64 sobre `aeon-vllm-ultimate:latest` (GPU no especificada).
- GPU de consumo: con ~10 GB en Q6_K, cabe en GPUs consumer de 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada ≥16 GB; para 8 GB habría que usar Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base se sirvió con vLLM (`aeon-vllm-ultimate`) para benchmarks de concurrencia.
- Latencia y throughput: no se proporcionan cifras numéricas; solo gráficos de throughput agregado frente a concurrencia (c=1 a c=64) referentes al modelo base BF16.

## Comparativa con modelos similares

No se dispone de datos comparativos exhaustivos de modelos de la misma categoría en la información proporcionada. La única comparativa interna publicada es con la variante K=1 (TrevorJS), resumida en la sección de benchmarks. Como referencias externas del mismo tamaño aproximado (sin datos extraídos en esta búsqueda), cabe mencionar otros modelos de ~12B con cuantización GGUF en llama.cpp, pero no se incluyen cifras aquí para no inventar datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-12B-it-AEON-Abliterated-K4-BF16 GGUF (Q6_K) | 11.96B | no disponible | apache-2.0 | Hugging Face (GGUF Q6_K; el repo base ofrece Q8_0/Q6_K/Q5_K_M/Q4_K_M) |
| AEON-7 K=1 (TrevorJS) | ~12B | no disponible | no disponible | comparado en la model card del base |
| google/gemma-4-12B-it | ~12B | no disponible | no disponible | referencia del modelo original |

## Limitaciones y advertencias

- La abliteración elimina las direcciones de rechazo del modelo original: genera contenido que otros modelos se niegan a producir; no es apto para despliegue público orientado a usuarios finales sin filtros externos por motivos legales y de seguridad.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad; el modelo base está en inglés y exhibe los sesgos propios de su entrenamiento (no disponibles en la información).
- Riesgo de alucinación: no se publican métricas de fidelidad; el drift de PPL en wikitext (-4.22%) sugiere mayor confianza en las predicciones, lo que puede correlacionar con más alucinaciones.
- Idioma: solo inglés (tag `en`); el rendimiento en castellano no está documentado.
- Contexto: no se publica la longitud máxima de contexto; usar el chat template embebido no garantiza que el modelo maneje ventanas largas.
- Licencia: apache-2.0; sin embargo, el modelo deriva de google/gemma-4-12B-it, cuyos términos originales no se detallan en la información proporcionada y podrían imponer restricciones adicionales al uso comercial.
- Cuantización Q6_K: los benchmarks publicados corresponden al BF16 pre-cuantización; no hay evidencia directa de los efectos de Q6_K sobre la calidad.
- Repositorio recién creado (28/12/2026) con 0 descargas y 0 likes: no hay validación comunitaria de la conversión.
- El chat template incluye referencias a function calling; no se aclara si el modelo fue entrenado explícitamente para ello o solo calibrado con datos de tool calling.
- El tag "biprojection" y la edición de 48 matrices implican alteraciones de pesos que pueden degradar tareas específicas (MMLU -5.0 pp en una muestra pequeña de 60 preguntas, con IC ±6 pp).

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/Gemma-4-12B-it-AEON-Abliterated-K4-BF16-GGUF
- Modelo base AEON-7: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Modelo original Google: https://huggingface.co/google/gemma-4-12B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos gráficos de benchmarks (referenciados en la model card): https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16/resolve/main/assets/perf/gemma12b_quant_family.svg y https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16/resolve/main/assets/perf/sib_g12bf16_concurrency.svg
