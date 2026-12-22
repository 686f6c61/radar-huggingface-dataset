# abayb/afield-31b-v1

## Resumen
Afield 31B v1 es un checkpoint de ajuste fino de la etapa 1 desarrollado por el usuario abayb sobre el modelo base `google/gemma-4-31B`. El autor toma el backbone de texto preentrenado en crudo de Gemma 4 31B, elimina la torre de visión y lo reentrena sin RLHF instruct heredado, empleando únicamente material humano primario sin editar: preguntas directas, diálogos contemplativos, escritura estratégica y conversaciones con fundadores y atletas, sin texto sintético de LLM. El objetivo declarado no es competir con modelos frontera en código o ingeniería, sino ofrecer un "compañero de pensamiento" con claridad directa y ambición de alta agencia, además de servir como base de trabajo para generar datos de etapa 2 más limpios.

El modelo se publica en formato GGUF con cuantización imatrix (Q4_K_M) y también como safetensors con deltas PEFT/OFTv2 aplicables en secuencia. El repo ocupa 22,4 GB y el backbone tiene 30,7B parámetros en `bfloat16`. La licencia es Apache 2.0 y el único idioma declarado es inglés. Su interés actual radica en su enfoque metodológico poco habitual: un protocolo propio de delimitadores de turno usando tokens no utilizados del vocabulario, una fase de "desaprendizaje" de estilo IA mediante OFTv2 y DPO on-policy frente a respuestas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`), con `Gemma4RMSNorm` original; ventanas deslizantes de 1024 tokens en 50 de 60 capas y 10 capas globales con `head_dim = 512` |
| Parametros totales | 30,7B (backbone de texto; torre de visión eliminada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; la configuración de KV en f16 se describe para 8K con ~1,1 GiB |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix (5,14 BPW, 18,39 GiB); grupos internos Q6_K, Q5_K y Q4_K; deltas PEFT/OFTv2 en safetensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`g4-31b-v1-Q4_K_M-imatrix.gguf`) y safetensors (deltas LoRA/OFTv2 y embeddings personalizados) |

## Arquitectura y entrenamiento
El modelo parte del backbone de texto `google/gemma-4-31B` en `bfloat16`, conservando los pesos originales de `Gemma4RMSNorm`. Sobre esa base se aplica una pila de deltas en orden estricto (con digests SHA-256 en `delta/delta_manifest.json`): primero un LoRA `r=64` de mid-training sobre 73,5M de tokens humanos en crudo con schedule WSD (2.250 pasos); después un paso de "gentle unlearn" con OFTv2 que desplaza los pesos para alejarse del estilo IA (KL = 0,012 frente al mid-train); a continuación se sustituyen 7 filas del `embed_tokens` (IDs 256912–256918) con tokens delimitadores entrenados; luego SFT con OFTv2 sobre 3.729 diálogos humanos reales durante 2 épocas (70 pasos, `val NLL = 2,156`); y finalmente DPO on-policy con OFTv2 sobre 216 pares con el mismo prompt frente a respuestas del modelo base (27 pasos, `margin = +0,344`).

Una innovación destacable es el protocolo propio de delimitadores de turno, que evita activar los priors instruct de Gemma usando ranuras de vocabulario no utilizadas: `<bos>` (ID 2), `<unused1000>` (256912) para abrir diálogo, `<unused1001>` (256913) para turno de usuario, `<unused1002>` (256914) para turno del modelo y `<unused1003>` (256915) para cerrar turno, marcado como `tokenizer.ggml.eot_token_id`. El layout es `[2, 256912, 256913, <prompt_ids>, 256915, 256914]`, añadiendo `[256913, <prompt_ids>, 256915, 256914]` tras cada turno completado. Esta decisión implica que no se debe apuntar un cliente OpenAI directamente a `/v1/chat/completions` de `llama-server`, sino usar el proxy `openai_server.py` o `chat.py` incluidos.

## Capacidades
- Generación de texto en inglés con foco en razonamiento directo, claridad y escritura estratégica.
- Diálogo multi-turno mediante el protocolo propio de delimitadores de tokens.
- Razonamiento de sentido común y preguntas directas (evaluado en un conjunto de 15 ítems de QA de razonamiento difícil).
- Escritura de tipo contemplativo y conversacional orientada a conversaciones con fundadores y atletas.
- Capacidad de "no sonar a IA": el entrenamiento con DPO y OFTv2 busca reducir el estilo corporativo y las respuestas evasivas.
- No soporta visión: la torre de visión fue eliminada del modelo base.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información).
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso
- Compañero de pensamiento para decisiones estratégicas: el modelo está entrenado sobre conversaciones con fundadores y atletas, por lo que encaja en sesiones de exploración de decisiones donde se busca franqueza y no respuestas diplomáticas; su ventana de contexto y el protocolo de turnos permiten diálogos multi-turno con historial.
- Generación de datos de entrenamiento de etapa 2: el autor lo presenta explícitamente como base de trabajo para producir datos más limpios a partir de uso real, aprovechando que no arrastra priors instruct de RLHF.
- Escritura estratégica y editorial: útil para borradores de documentos internos, notas de estrategia o ensayos donde el estilo corporativo por defecto es indeseable, gracias al paso de "gentle unlearn" que reduce el estilo IA.
- Investigación sobre alineación y estilos de respuesta: el checkpoint incluye una pila de deltas documentada (LoRA, OFTv2, DPO) con métricas por etapa, lo que permite estudiar el efecto de cada fase sobre perplejidad y separación de estilo.
- Evaluación de protocolos de chat personalizados: el uso de tokens `<unused>` como delimitadores de turno sirve como caso de estudio para quien diseñe plantillas de chat que no activen plantillas instruct preexistentes.
- Despliegue local en GPU de consumo con cuantización Q4_K_M: el GGUF de 18,39 GiB con imatrix permite ejecución híbrida GPU/RAM en equipos con 16 GB de VRAM mediante el script `tune_local.py`, adecuado para prototipado y pruebas de conversación en local.
- Fine-tuning posterior sobre dominio específico: al estar bajo Apache 2.0 y publicarse los deltas en safetensors, es viable continuar el ajuste sobre tareas propias partiendo del backbone de texto.

## Benchmarks y rendimiento

| Etapa | Human Val PPL (↓) | AI-Slop Val PPL (↑) | Hard Reason | Zero-Shot AI FP (↓) |
|---|---:|---:|---:|---:|
| 0. Base (gemma-4-31B) | 8,02 | 6,07 | 6/15 | n/a |
| 1. + Mid-train (LoRA) | 7,76 | 6,70 | 9/15 | 0,12 |
| 2. + Gentle Unlearn | 7,83 | 65,74 | n/a | 0,00 |
| 3. + Dialogue SFT | 7,78 | 30,79 | 7/15 | 0,30 |
| 4. + On-Policy DPO (v1) | 7,98 | 39,96 | 7/15 | 0,00 |

Las métricas se midieron sobre splits retenidos idénticos (`stage1_val` de prosa humana, `deai_val` de prosa corporativa IA, un conjunto de 15 ítems de QA de razonamiento difícil y sondas zero-shot con tokens personalizados). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 18,39 GiB en disco (5,14 BPW); con `-ctk f16 -ctv f16` a 8K de contexto, la caché KV sin pérdida consume ~1,1 GiB, ya que 50 de 60 capas usan ventanas deslizantes de 1024 tokens y las 10 capas globales comparten K/V.
- Distribución de tensores del GGUF: `token_embd` (con `lm_head` atado) en Q6_K ocupa 1,08 GiB; los 60 bloques de atención más normas en Q5_K/Q6_K suman 5,57 GiB (6,65 GiB no-FFN en total); el FFN exterior (L0–14 y L45–59) en Q6_K/Q4_K ocupa 6,28 GiB (214,5 MiB/capa); el FFN intermedio (L15–44) en Q4_K ocupa 5,45 GiB (186,0 MiB/capa).
- GPU recomendadas: no se especifican modelos concretos en la información; el perfil de colocación sugiere VRAM prioritaria para embeddings, atención y FFN exterior, con posible derrame a CPU del FFN intermedio en configuraciones híbridas.
- Cabe en GPU de consumo: sí, en modo híbrido GPU/RAM con 16 GB de VRAM usando `tune_local.py` para calcular el reparto exacto de `-ot` sin derrame y el número de hilos de núcleos P.
- Opciones de despliegue: `llama.cpp` versión b13468 o superior con flags `-ctk f16 -ctv f16 -np 1 --flash-attn on -fit off`; proxy `openai_server.py` para API compatible con OpenAI; script `chat.py` para conversación directa.
- Latencia y throughput estimados: el autor reporta ~680 tok/s de prompt con KV en `f16` frente a <1 tok/s con `-ctk q8_0` en `llama.cpp b13468`, porque `q8_0` desactiva CUDA Flash Attention en las 10 capas globales con `head_dim = 512`. No se indica throughput de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abayb/afield-31b-v1 | 30,7B (backbone de texto) | no disponible (KV f16 descrita a 8K) | Ajuste sobre Gemma 4 31B sin RLHF instruct, con deltas LoRA/OFTv2/DPO y protocolo de turnos propio | Apache 2.0 | GGUF Q4_K_M y deltas safetensors en Hugging Face |
| google/gemma-4-31B | 31B (con torre de visión en el base) | no disponible | Modelo base multimodal de Google | Apache 2.0 (según la ficha) | Hugging Face |
| Modelos instruct de 30B de la misma familia | no disponible | no disponible | Post-entrenamiento instruct con RLHF/DPO estándar | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la información proporcionada no incluye otros modelos de referencia con datos verificables.

## Limitaciones y advertencias
- El autor declara explícitamente que el modelo no está pensado para sustituir a modelos frontera en tareas rutinarias de código o ingeniería; recomienda emparejarlo con uno para esos usos.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La torre de visión fue eliminada, por lo que no hay capacidades multimodales.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación en la información disponible.
- El protocolo de turnos personalizado con tokens `<unused>` no es compatible con clientes OpenAI que apunten directamente a `/v1/chat/completions` de `llama-server`, que recurre a ChatML o parte `<unused1000>` en texto literal; es obligatorio usar `openai_server.py` o `chat.py`.
- En `llama.cpp b13468`, usar `-ctk q8_0` degrada gravemente el rendimiento de prompt (<1 tok/s) en las capas globales con `head_dim = 512`; debe usarse `f16`.
- La métrica "AI-Slop Val PPL" sube mucho tras el paso de "gentle unlearn" (de 6,70 a 65,74) y baja parcialmente tras SFT y DPO (30,79 y 39,96); es una métrica propia del autor, no un benchmark estándar, y su interpretación depende de la definición del split `deai_val`.
- El "Hard Reason" cae de 9/15 tras el mid-training a 7/15 tras SFT y DPO, lo que sugiere una posible pérdida de rendimiento en razonamiento difícil frente a la etapa intermedia.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-31B` del que deriva.
- El checkpoint es una "Stage-1" experimental con 0 likes y 1.156 descargas en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/abayb/afield-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
