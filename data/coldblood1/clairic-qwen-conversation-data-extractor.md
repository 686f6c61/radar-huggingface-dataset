# coldblood1/Clairic-Qwen-Conversation-Data-Extractor

## Resumen

Clairic-Qwen-Conversation-Data-Extractor es un modelo derivado de Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3B activos por token, ajustado mediante LoRA por el autor coldblood1 para extraer datos estructurados de conversaciones de contact center y call center en inglés, hindi, hinglish y español. El modelo aplica la filosofía "System One" de Cloudflare Clairic: cero prosa conversacional, cero razonamiento encadenado y decodificación paralela de slots con salidas tipadas restringidas por gramática GBNF.

El objetivo es transformar transcripciones ruidosas (incluidas las procedentes de ASR) en campos estructurados: intención primaria y subintención jerárquica, motivos de retención y escalado anclados a turnos (`@Txx`), estado de resolución, resumen conciso en inglés, idioma detectado y trayectoria de sentimiento del cliente. Además, incorpora telemetría calibrada de `p_null` y `confidence` para distinguir eventos reales de muletillas conversacionales.

Su relevancia radica en que demuestra una arquitectura de despliegue eficiente: el modelo base incluye una tabla N-gram "Engram" de 20B parámetros que puede descargarse a RAM de host mediante `mmap`, permitiendo ejecutar el backbone MoE de 35B en GPUs de 16 GB (T4) o 24 GB (L4, RTX 4090). El repositorio ocupa 2,6 GB y se distribuye en formato GGUF para llama.cpp, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 40 capas; 30 de ellas usan Gated DeltaNet (recurrente lineal) intercalado 3:1 con Qwen Sparse Attention; incluye tabla N-gram Engram de 20B parámetros |
| Parametros totales | 35B en el backbone MoE más 20B en la tabla N-gram Engram (per_layer_token_embd) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido de 256 expertos enrutados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_S (3-bit), Q4_K_M (4-bit), Q8_0 (8-bit), LoRA en F16; Shard 2 en IQ4_NL o Q8_0 |
| Idiomas soportados | Inglés (en), hindi en devanagari (hi), hinglish (hi_latn), español (es) y conversaciones bilingües code-switched (mixed) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 para el MoE y 00002-of-00002 para la tabla Engram); adaptador LoRA en F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas donde 30 emplean Gated DeltaNet (estado recurrente lineal) intercaladas en proporción 3:1 con capas de Qwen Sparse Attention. El backbone contiene 256 expertos enrutados, de los cuales se activan 8 más 1 compartido por token, resultando en unos 3B parámetros activos. Adicionalmente, el modelo base incluye una tabla de búsqueda N-gram por capa de 20B parámetros (`per_layer_token_embd.weight`) almacenada en el segundo shard GGUF, que puede mantenerse en RAM de host o NVMe mediante `mmap` con la opción `-ot "per_layer_token_embd=CPU"` de llama-server.

El ajuste se realizó mediante LoRA de época completa, fusionada directamente en el shard 1 de cada cuantización (eliminando la sobrecarga de `--lora` en tiempo de ejecución, con una mejora reportada de 1,92x frente a LoRA sin fusionar). Los datos de entrenamiento provienen de seis datasets públicos de conversaciones de soporte al cliente: NebulaByte/E-Commerce_Customer_Support_Conversations, strova-ai/customer_support_conversations_dataset, Faramir/Bitext-customer-support-llm-chatbot-training-dataset-spanish, datadhara/call-centre-transcripts-sample, ankitdhiman/colloquial-hinglish-conversations y FreedomIntelligence/alpaca-gpt4-hindi. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

Las innovaciones técnicas destacadas incluyen: supresión del bloque de razonamiento mediante etiquetas think precerradas en el tokenizador; decodificación paralela de slots en dos fases compatible con estados recurrentes Gated DeltaNet (se calienta el prefijo compartido una vez y se despliegan 5 slots concurrentes con `--parallel 6`); compuerta binaria `NULL`/`VAL` en el token 0 restringida por GBNF con calibración de temperatura para obtener probabilidades `p_null` exactas; y anclaje de eventos a turnos `[T01]..[TNN]` en lugar de offsets de caracteres, resistente a transcripciones ASR ruidosas.

## Capacidades

- Extracción estructurada de intención primaria y subintención jerárquica mediante árbol GBNF acoplado (28 pares finos que evitan inconsistencias entre ramas de taxonomía).
- Extracción multi-etiqueta de motivos de escalado anclados a turnos (`@Txx`), distinguiendo transferencias reales de amenazas desescaladas.
- Extracción de motivos de retención (hold reasons) anclados a turnos, filtrando muletillas conversacionales como "ek second bhai", "dame un segundito" o "give me a sec".
- Determinación de estado de resolución y generación de resúmenes concisos en inglés.
- Detección de idioma y trayectoria de sentimiento del cliente.
- Telemetría calibrada de `p_null` y `confidence` mediante Temperature Scaling post-entrenamiento.
- Soporte multilingüe con code-switching: inglés, hindi devanagari, hinglish y español.
- Ejecución sin razonamiento encadenado (modo System One) para maximizar el cómputo dedicado a valores tipados.
- Decodificación paralela de 6 slots con reutilización de caché (`--cache-reuse 64`).
- No se menciona soporte explícito de tool calling, function calling ni capacidades de visión o audio.

## Casos de uso

- Análisis de calidad en contact centers: procesar transcripciones de llamadas y chats para extraer automáticamente intención, motivos de escalado y estado de resolución, permitiendo auditar miles de interacciones sin revisión manual.
- Enrutamiento inteligente de tickets: usar `intent_hierarchy` para clasificar cada conversación en una taxonomía de 28 pares intención/subintención y dirigirla al equipo adecuado.
- Detección de escalados reales frente a amenazas verbales: la compuerta `NULL`/`VAL` con `p_null` calibrado permite distinguir transferencias efectivas de expresiones de frustración sin acción posterior.
- Monitorización de sentimiento del cliente: seguir la trayectoria de sentimiento a lo largo de la conversación para identificar puntos de deterioro y activar alertas en tiempo real.
- Procesamiento de transcripciones ASR ruidosas: el anclaje por turnos `[T01]..[TNN]` evita la fragilidad de offsets de caracteres cuando el texto proviene de reconocimiento automático de voz.
- Soporte multilingüe en mercados hispanohablantes y de la India: extraer datos estructurados de conversaciones en español, hindi, hinglish o bilingües code-switched con un único modelo.
- Generación de resúmenes de resolución en inglés: producir resúmenes concisos y consistentes para informes operativos independientemente del idioma original de la conversación.
- Despliegue en infraestructura modesta: ejecutar el modelo en GPUs T4 (16 GB) o L4 (24 GB) descargando la tabla Engram a RAM de host, adecuado para entornos de producción con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (shard 1 MoE en GPU; shard 2 Engram en RAM de host):
  - Q3_K_S (3-bit): 14,76 GB en GPU, 10,73 GB en RAM de host (IQ4_NL); uso aproximado de 15,8 GiB de VRAM.
  - Q4_K_M (4-bit): aproximadamente 21,5 GB en GPU, 10,73 GB en RAM de host (IQ4_NL).
  - Q8_0 (8-bit): aproximadamente 35,6 GB en GPU, 20,27 GB en RAM de host (Q8_0).
  - LoRA standalone (F16): 2,36 GB de adaptador, se adjunta con `--lora` a cualquier cuantización base de unsloth/Qwen4-35B-A3B-GGUF.
- GPU recomendadas por variante:
  - Q3_K_S: NVIDIA T4 (16 GB), L4 (24 GB).
  - Q4_K_M: NVIDIA L4 (24 GB), RTX 3090/4090 (24 GB), A10G.
  - Q8_0: A100 (40 GB/80 GB), L40S (48 GB), RTX PRO 6000 G4 (96 GB), H100.
- Cabe en GPU de consumo: sí, con Q3_K_S o Q4_K_M en RTX 3090/4090 (24 GB), siempre que se descargue la tabla Engram a RAM de host.
- Opciones de despliegue: llama.cpp / llama-server (con `-ot "per_layer_token_embd=CPU" --load-mode mmap --lazy-mode on`, `--cache-reuse 64`, `--parallel 6`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; se indica que la fusión del LoRA elimina la sobrecarga de `--lora` en tiempo de ejecución y es 1,92x más rápida que el LoRA sin fusionar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clairic-Qwen-Conversation-Data-Extractor | 35B MoE (aprox. 3B activos) + 20B Engram | No disponible | Apache 2.0 | GGUF | Especializado en extracción estructurada de conversaciones de contact center |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (aprox. 3B activos) + 20B Engram | No disponible | No disponible en la información | No disponible | Modelo base sin ajuste para extracción estructurada |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (aprox. 3B activos) | No disponible | No disponible en la información | GGUF | Cuantizaciones base sobre las que se puede aplicar el LoRA standalone |

No se dispone de datos de benchmarks ni de otros modelos comparables especializados en extracción estructurada de conversaciones de contact center en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en extracción estructurada de conversaciones de contact center; no está diseñado para generación de texto abierta ni para tareas generales.
- La supresión del razonamiento encadenado (modo System One) puede degradar el rendimiento en casos que requieran inferencia compleja o multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria ni informes independientes de calidad.
- No se han publicado benchmarks que respalden las afirmaciones de rendimiento del autor.
- La longitud de contexto no está especificada, lo que dificulta planificar conversaciones muy largas.
- El despliegue requiere configuración específica de llama-server (`-ot "per_layer_token_embd=CPU"`, descarga de ambos shards, `--cache-reuse 64`, `--parallel 6`); una configuración incorrecta puede cargar la tabla Engram en GPU y agotar la VRAM.
- La decodificación paralela de slots está condicionada por la arquitectura Gated DeltaNet; no es trasladable a otros modelos sin adaptación.
- El soporte multilingüe se limita a inglés, hindi, hinglish y español; no se garantiza cobertura de otros idiomas.
- Riesgo de alucinación en campos extraídos cuando las transcripciones son muy ruidosas o ambiguas, aunque la telemetría `p_null` y `confidence` mitiga parcialmente este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Los datos de entrenamiento provienen de datasets públicos de conversaciones de soporte; pueden existir sesgos heredados de dichos datasets no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/coldblood1/Clairic-Qwen-Conversation-Data-Extractor
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset NebulaByte/E-Commerce_Customer_Support_Conversations: https://huggingface.co/datasets/NebulaByte/E-Commerce_Customer_Support_Conversations
- Dataset strova-ai/customer_support_conversations_dataset: https://huggingface.co/datasets/strova-ai/customer_support_conversations_dataset
- Dataset Faramir/Bitext-customer-support-llm-chatbot-training-dataset-spanish: https://huggingface.co/datasets/Faramir/Bitext-customer-support-llm-chatbot-training-dataset-spanish
- Dataset datadhara/call-centre-transcripts-sample: https://huggingface.co/datasets/datadhara/call-centre-transcripts-sample
- Dataset ankitdhiman/colloquial-hinglish-conversations: https://huggingface.co/datasets/ankitdhiman/colloquial-hinglish-conversations
- Dataset FreedomIntelligence/alpaca-gpt4-hindi: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-hindi
