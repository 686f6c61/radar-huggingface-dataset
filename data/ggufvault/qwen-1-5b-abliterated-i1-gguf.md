# ggufvault/qwen-1.5b-abliterated-i1-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" (sin mecanismos de rechazo) de `Qwen/Qwen2.5-1.5B-Instruct`. Lo publica el usuario `ggufvault` y su propósito es facilitar el despliegue local del modelo en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones compactas no lineales (`IQ4_NL`, `IQ4_XS`).

El modelo subyacente tiene 1.543.714.304 parámetros (1,54 B), arquitectura `Qwen2ForCausalLM` y una ventana de contexto de 32.768 tokens. La cuantización se ha realizado con llama.cpp usando una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matemático y código). El resultado son ficheros de pequeño tamaño (repo de 2,0 GB) aptos para ejecución en CPU o GPU de gama media-baja.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo conversacional de 1,5 B con contexto de 32K en hardware modesto; por otro, la variante abliterated está orientada a investigación de seguridad y mecanística interpretativa, ya que elimina la dirección de rechazo del modelo original (tasa de rechazo reportada de 0,0 frente a una línea base de 1,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con imatrix); Q8_0 en tensores de salida/embedding |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo base es `Qwen2ForCausalLM`, un transformer decoder-only de la familia Qwen2.5 con 1,54 B de parámetros y ventana de contexto de 32.768 tokens. La variante `ai-anytime/qwen-1.5b-abliterated` aplica ablación direccional (directional ablation, "abliteration") sobre `Qwen/Qwen2.5-1.5B-Instruct` para suprimir la dirección de activación asociada al rechazo, lo que según la model card reduce la tasa de rechazo de 1,0 (línea base) a 0,0.

La cuantización de este repositorio se ha generado con llama.cpp mediante cuantizaciones no lineales `IQ*` con protección de tensores (`sota_protect`, perfil de referencia `bartowski_v6`). La calibración usa el corpus `GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de datos sobre el número de tokens de preentrenamiento ni sobre el proceso de RLHF/DPO del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (`<|im_start|>`, `<|im_end|>`).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con argumentos en JSON, según la plantilla Jinja2 embebida.
- Razonamiento multi-turno y chain-of-thought (el corpus de calibración incluye CoT matemático y GSM8K).
- Generación de código (corpus de calibración con instrucciones de Python).
- Contexto largo de hasta 32.768 tokens.
- Variante abliterated: comportamiento sin rechazo, orientada a investigación de seguridad y mecanística interpretativa.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).

## Casos de uso

- Investigación de seguridad y mecanística interpretativa: el modelo permite estudiar cómo la ablación direccional afecta a las representaciones internas y a la tasa de rechazo, comparando directamente con `Qwen2.5-1.5B-Instruct` como línea base.
- Asistentes conversacionales locales en equipos sin GPU dedicada: con 1,54 B de parámetros y cuantización IQ4, el modelo cabe en memoria RAM de un portátil y ofrece 32K de contexto para conversaciones multi-turno.
- Pipelines de tool calling en local: la plantilla ChatML con `<tool_call>` permite integrar el modelo en agentes que invocan funciones (APIs, consultas a bases de datos) sin depender de servicios en la nube.
- Generación de código asistida en entornos aislados: el corpus de calibración incluye instrucciones de Python, por lo que es adecuado para autocompletado o explicación de fragmentos en IDE locales con LM Studio o Ollama.
- Evaluación de cuantizaciones: al ser una edición i1-GGUF, sirve para comparar la pérdida de calidad de IQ4_NL e IQ4_XS frente a los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) publicados en el repositorio hermano.
- Prototipado de agentes multi-paso: con 32K de contexto y soporte de tool calling, puede encadenar varias llamadas a herramientas en un mismo bucle de razonamiento.
- Despliegue en Open WebUI o Jan como backend local para pruebas de chat con temperatura 0,7, top_p 0,8, top_k 20 y repetition_penalty 1,1 (valores por defecto de `generation_config.json`).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de la variante abliterated (copiadas de `ai-anytime/qwen-1.5b-abliterated`, previas a la cuantización):

| Metrica | Valor |
|---|---|
| asr | 0,487 |
| refusal_rate | 0,0 |
| baseline_refusal | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con IQ4_NL o IQ4_XS (el repo completo ocupa 2,0 GB, pero cada fichero cuantizado es menor); en torno a 1,7 GB en Q8_0.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en servidor, A100, H100 o L4 sobran para este tamaño, aunque el modelo está pensado para hardware modesto.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB de VRAM; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card); la librería declarada en el Hub es `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/qwen-1.5b-abliterated-i1-GGUF (este) | 1,54 B | 32.768 | apache-2.0 | GGUF IQ4_NL / IQ4_XS con imatrix; variante abliterated |
| ggufvault/qwen-1.5b-abliterated-GGUF | 1,54 B | 32.768 | apache-2.0 | Mismo modelo base; K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| ai-anytime/qwen-1.5b-abliterated | 1,54 B | 32.768 | apache-2.0 | Pesos originales en safetensors; refusal_rate 0,0, asr 0,487 |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | apache-2.0 | Modelo original con mecanismos de rechazo (baseline_refusal 1,0) |

## Limitaciones y advertencias

- La ablación direccional elimina el rechazo (refusal_rate 0,0), lo que implica que el modelo puede generar contenido dañino o inapropiado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- El valor de ASR (0,487) indica una tasa de éxito de ataque elevada en las métricas reportadas; debe tratarse como un modelo de investigación, no como un asistente de producción sin salvaguardas.
- La cuantización IQ4 introduce pérdida de precisión respecto a los pesos originales; la model card no publica métricas de degradación tras cuantizar.
- Los idiomas soportados no están declarados; no se puede garantizar un rendimiento multilingüe fiable.
- El tamaño de 1,54 B limita la calidad en razonamiento complejo, matemáticas avanzadas y código extenso frente a modelos de mayor escala.
- Riesgo de alucinación inherente a modelos de este tamaño; no hay datos de evaluación específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el comportamiento sin rechazo puede incumplir políticas de uso de plataformas o normativas sectoriales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Repositorio hermano con K-quants estándar: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
