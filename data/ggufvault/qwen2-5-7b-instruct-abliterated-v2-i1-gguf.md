# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen

`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, una variante "abliterated" (sin las direcciones de rechazo del modelo original) de Qwen2.5-7B-Instruct de Alibaba Cloud. El autor de la cuantización es ggufvault, que distribuye versiones `IQ4_NL` e `IQ4_XS` generadas con llama.cpp y calibradas con el corpus `bartowski_v6` (mezcla de chat, tool calling, código y razonamiento). Resuelve la necesidad de ejecutar localmente un modelo conversacional de 7.6B parámetros con ventana de 32K tokens en CPU o GPU de consumo, sin pasar por APIs en la nube.

La arquitectura es `Qwen2ForCausalLM` (transformer decoder-only denso) con 7.615.616.512 parámetros según los metadatos del Hub, contexto máximo de 32.768 tokens y plantilla ChatML embebida en el GGUF (`tokenizer.chat_template`, lista para `--jinja`). La licencia es Apache 2.0 y cubre ocho idiomas: chino, inglés, francés, español, portugués, alemán, italiano y ruso.

Su relevancia actual radica en la combinación de tres factores: cuantizaciones IQ compactas con protección de tensores de salida/embeddings en `Q8_0`, compatibilidad directa con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, y una variante sin censura (abliterated) que reduce los rechazos en tareas creativas o de análisis sensible. El repositorio acumula 2.481 descargas en pocos días desde su publicación (15 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (`Qwen2ForCausalLM`) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (modelo no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (esta variante i1); `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en el repo Gemma complementario |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix, proteccion `sota_protect` en tensores de salida/embeddings) |
| Metodo de cuantizacion | Imatrix con corpus `bartowski_v6` (40 chunks × 512 tokens ≈ 20.480 tokens) |
| Plantilla de chat | ChatML (copiada del modelo base, 2.508 caracteres, lista para `--jinja`) |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo (source) | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05 |

## Arquitectura y entrenamiento

El modelo es un `Qwen2ForCausalLM` estándar, es decir, un transformer decoder-only denso de 7,62B parámetros con normalización RMSNorm, atención completa con GQA (grouped-query attention en Qwen2) y contexto máximo de 32.768 tokens. El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba Cloud sobre un corpus de más de 18 billones de tokens que combina datos web, código, matemáticas y multilingüe, con etapas posteriores de post-entrenamiento supervisado y preferencia (RLHF/DPO) en el original. Sobre este se aplicó la técnica de "abliteration" de huihui-ai, que localiza las direcciones de activación responsables de los rechazos y las suprime mediante proyección ortogonal en los pesos, sin reentrenamiento completo.

Esta variante i1-GGUF no es un modelo nuevo, sino una cuantización con la herramienta llama.cpp. La calibración usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid, compuesto de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`) para construir la matriz de importancia (imatrix), lo que permite bajar a 4 bits con pérdidas de calidad menores que las cuantizaciones uniformes. Los tensores de salida y embeddings se mantienen en `Q8_0` (`sota_protect`) para preservar la fidelidad de la cabeza de salida. El repo aloja un único tamaño de archivo por cuantización (repo total de 9,5 GB).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento paso a paso y preguntas tipo CoT.
- Programación y generación de código (el corpus de calibración incluye `python_code_instructions_18k_alpaca`).
- Matemáticas (el corpus de calibración incluye `openai/gsm8k`).
- Tool calling / function calling nativo mediante etiquetas XML `<tool_call>` con JSON conforme a la plantilla Jinja embebida.
- Soporte de agentes y razonamiento multi-paso (la plantilla acepta lista `tools` en la petición).
- Multilingüe en 8 idiomas (zho, eng, fra, spa, por, deu, ita, rus).
- Modo "sin censura" (abliterated): reduce rechazos en prompts creativos, análisis sensible o redacción corporativa sin filtros.
- No se mencionan capacidades de visión, audio ni modo thinking reforzado en la información disponible (no disponible).

## Casos de uso

- **Asistente local en escritorio**: ejecutable en Ollama o LM Studio sobre un portátil con 8-12 GB de RAM/VRAM, con ventana de 32K tokens para conversaciones largas con historial extenso y documentos pegados.
- **Redacción sin fricción de contenidos**: la variante abliterated evita los rechazos sistemáticos del modelo original en generación creativa (ficción, guiones, escenarios adversarios, análisis de contenido sensible), útil para autores y guionistas.
- **Automatización de agentes autónomos**: la plantilla Jinja con sección `# Tools` y `tool_call` en XML permite encadenar funciones en Open WebUI, Jan o un servidor llama.cpp propio, con razonamiento multi-paso y JSON estructurado.
- **Generación y revisión de código en pipelines internos**: el corpus de calibración incluye instrucciones Python; sirve como asistente de programación privado (sin envío de código a la nube) con `--jinja` para autocompletado y explicación de fragmentos.
- **Procesamiento de documentos largos en español, inglés u otros idiomas europeos**: gracias a 32.768 tokens de contexto y soporte de spa, por, fra, deu, ita, ruso, se puede usar para resumen, Q&A y extracción de entidades sobre informes o actas extensas.
- **Chat de atención al cliente sin API externa**: la licencia Apache 2.0 permite uso comercial; desplegando en Ollama o vLLM se obtiene un chat multi-turno privado con presupuesto de cómputo controlado por el operador.
- **Evaluación de seguridad y red teaming**: el modelo abliterated es un buen candidato para estudiar qué direcciones de activación codifican los rechazos (comparando con Qwen2.5-7B-Instruct original) y diseñar mitigaciones.
- **Prototipado académico y pruebas de tesis**: pesos Apache 2.0, cuantizados, sin necesidad de A100 para hacer fine-tuning ligero con LoRA sobre la versión fp16 de la base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (la model card no reporta MMLU, HumanEval, GSM8K ni comparativas numéricas para esta cuantización concreta).

## Requisitos de hardware

- **VRAM estimada para inferencia** (GGUF cuantizado a 4 bits, más overhead de KV cache con 32K tokens):
  - `IQ4_XS` / `IQ4_NL`: alrededor de 4,5-5,5 GB de VRAM para el peso; con 32K de contexto y GQA, el KV cache añade 1,5-3 GB según batch y cuantización del KV (`q8_0` o `q4_0`).
  - En RAM para CPU: ~5 GB de memoria del sistema más KV cache.
- **GPU recomendadas**:
  - NVIDIA RTX 4060 Ti 8 GB, RTX 4070 / 4070 Super 12 GB: caben con contexto medio (8K-16K).
  - RTX 4080 / 4090 16-24 GB: caben con contexto completo 32K y batch moderado.
  - A100 40/80 GB y H100: sobredimensionadas para esta cuantización, permiten batch grande y throughput alto.
- **Consumer GPU**: sí, cabe en cualquier GPU moderna con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RX 7600 8 GB, Apple Silicon M-series con 16 GB unificados).
- **Opciones de despliegue**: llama.cpp (nativo), Ollama, LM Studio, Jan, Open WebUI; también TGI o vLLM pueden aceptar GGUF (este último tiene soporte experimental de GGUF, no oficialmente recomendado).
- **Latencia y throughput**: no disponibles (no hay cifras publicadas para esta cuantización). A modo de referencia cualitativa, los modelos 7B en IQ4 corren en GPUs de consumo a decenas de tokens por segundo, pero no se ha publicado la medición para esta build concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| **ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF** | 7,62B | 32.768 | Apache 2.0 | GGUF (IQ4) | Variante abliterated, cuantizada imatrix, 8 idiomas |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | Apache 2.0 | safetensors, GGUF comunitario | Modelo oficial con alineamiento seguro; throughput y contexto idénticos; rechazos más frecuentes |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | Apache 2.0 | safetensors | Base de este repositorio, en fp16/bf16; requiere GPU de 16 GB o más para cargar sin cuantizar |
| Huihui-Qwen2.5-7B-Instruct-abliterated (v1) | 7,62B | 32.768 | Apache 2.0 | safetensors | Versión anterior de la misma familia; menor calidad en tool calling según reportes de la comunidad (no medido oficialmente) |
| Dolphin-2.5-Mistral-7B (similar sin censura) | 7B | 32.768 (ampliado) | Apache 2.0 | GGUF comunitario | Alternativa abliterated de Mistral; inglesa en su mayoría, sin chino nativo ni plantilla ChatML con tool calling |

No se dispone de comparativas cuantitativas de benchmarks para esta cuantización concreta frente a sus pares.

## Limitaciones y advertencias

- **Abliteration reduce los rechazos pero también puede degradar el alineamiento general**: el modelo puede generar contenido inapropiado, ofensivo o inseguro en producción si no hay guardrails adicionales. No es adecuado para aplicaciones expuestas a usuarios finales sin moderación.
- **Riesgo de alucinación**: como todo modelo 7B entrenado a partir de Qwen2.5, puede inventar hechos, citas y APIs; en cuantización de 4 bits (IQ4) la pérdida es pequeña pero no nula.
- **Contexto 32K real**: aunque la ventana es 32.768 tokens, la atención del modelo puede degradarse en los últimos tokens; se recomienda validar en tareas que requieran el contexto completo.
- **Licencia Apache 2.0**: permite uso comercial, modificación y redistribución con aviso de copyright y licencia; no requiere compartir derivados. Conviene conservar la atribución a Qwen (Alibaba Cloud) y a huihui-ai.
- **Idiomas**: la cobertura es de 8 idiomas, con inglés y chino como los más robustos; el español es bueno pero inferior al inglés en instrucciones complejas.
- **Tool calling**: aunque la plantilla soporta `tool_call` en XML, este formato propio exige parsers compatibles en el cliente (Ollama, LM Studio, Open WebUI lo manejan; otras integraciones exigen adaptador específico).
- **No es un modelo multimodal**: no procesa imágenes, audio ni vídeo.
- **Cuantización IQ4**: requiere una versión de llama.cpp reciente (con soporte `iq4_nl` e `iq4_xs`); ollama debe actualizarse si la versión antigua no reconoce el formato.
- **Repositorio sin likes ni documentación extensa**: cero likes en el momento de consulta; conviene verificar la integridad del GGUF con `sha256` y contrastar con la build de referencia antes de producción.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Repo de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base (abliterated-v2): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
