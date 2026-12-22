# ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning`, un ajuste fino de 8,03 mil millones de parámetros derivado de la familia Llama 3.3, publicado por el usuario ggufvault. El modelo base combina un proceso de abliteración ("heretic") que elimina los mecanismos de rechazo del modelo original, un modo de razonamiento con etiquetas think y un ajuste sobre el dataset `TeichAI/claude-4.5-opus-high-reasoning-250x`, orientado a generar trazas de razonamiento de alta calidad.

La arquitectura es `LlamaForCausalLM` con una ventana de contexto declarada de 131.072 tokens, licencia Apache 2.0 y soporte para ocho idiomas (inglés, francés, alemán, español, italiano, portugués, chino y japonés). El propósito de este repositorio concreto es facilitar el despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de convertir los pesos originales.

Su relevancia radica en que ofrece un modelo de razonamiento de 8B ejecutable en hardware de consumo, con cuantizaciones que van desde Q8_0 (máxima fidelidad) hasta Q4_K_M (menor huella de memoria), calibradas con un corpus híbrido de chat, tool calling, código y chain-of-thought. Conviene señalar que no es un modelo oficial de Meta ni de Anthropic: es un derivado de la comunidad, con las implicaciones de fiabilidad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers/safetensors) |

Datos adicionales: plantilla de chat Llama 3 (4.713 caracteres, compatible con `--jinja`), tokens de parada `<|eot_id|>` y `<|eom_id|>`, valores por defecto de muestreo `temperature=0.6` y `top_p=0.9`, tamaño total del repositorio 26,9 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama con 8,03B de parámetros y atención estándar (no se documenta atención lineal ni arquitectura híbrida SSM). El linaje declarado es `allura-forge/Llama-3.3-8B-Instruct` como origen, sobre el que DavidAU aplicó un proceso de abliteración ("heretic") para suprimir la dirección de rechazo, seguido de un ajuste fino con datos de razonamiento extraídos de Claude 4.5 Opus (`TeichAI/claude-4.5-opus-high-reasoning-250x`). El resultado incorpora un modo de razonamiento que emite etiquetas think antes de la respuesta final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO; la model card no los detalla. La calibración de las cuantizaciones GGUF se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function calling, matemáticas con chain-of-thought y fragmentos de código.

## Capacidades

- Generación de texto conversacional con plantilla de chat Llama 3 y soporte de system prompt.
- Modo de razonamiento explícito mediante etiquetas think, que separa la traza de pensamiento de la respuesta final.
- Razonamiento matemático y de sentido común, reforzado por el ajuste con datos de chain-of-thought de Claude 4.5 Opus.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Tool calling / function calling, con formato JSON en el turno del asistente y soporte de `Environment: ipython` en la plantilla.
- Capacidad multilingüe declarada en ocho idiomas (en, fr, de, es, it, pt, zh, ja), aunque no se documenta el nivel de competencia por idioma.
- Comportamiento "uncensored" / abliterated: el modelo no aplica los filtros de rechazo típicos del modelo original.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente local de razonamiento en estación de trabajo: con 8,03B y cuantización Q4_K_M el modelo cabe en GPUs de consumo de 8-12 GB de VRAM, lo que permite ejecutar tareas de análisis y resolución de problemas sin conexión a servicios externos.
- Generación de código en entornos de desarrollo: la calibración con `python_code_instructions_18k_alpaca` y el soporte de tool calling lo hacen adecuado para autocompletado, refactorización y generación de scripts dentro de flujos con llama.cpp o LM Studio.
- Automatización de agentes con múltiples pasos: el modo de razonamiento con etiquetas think y el formato de function calling permiten encadenar llamadas a herramientas en pipelines locales, por ejemplo para consultar APIs internas y sintetizar resultados.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada, siempre que la VRAM disponible soporte el contexto completo.
- Atención al cliente y chat multi-turno: la plantilla Llama 3 con tokens de parada bien definidos y el ajuste sobre OpenHermes-2.5 facilitan conversaciones con historial largo en aplicaciones de soporte interno.
- Generación creativa sin restricciones de contenido: el proceso de abliteración elimina los rechazos, lo que resulta útil en escritura creativa, guiones o juegos de rol donde los filtros estándar resultan limitantes, con la advertencia de que también elimina salvaguardas de seguridad.
- Investigación sobre abliteración y alineación: el modelo sirve como objeto de estudio para medir el impacto de eliminar la dirección de rechazo en el rendimiento y la seguridad de modelos Llama de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF remite a las cifras del modelo base (`DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning`), pero únicamente incluye una imagen animada sin valores numéricos tabulados. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación cuantitativa verificable.

## Requisitos de hardware

- VRAM estimada para inferencia (8,03B parámetros, más overhead de contexto KV):
  - Q8_0: aproximadamente 8,5-9 GB de pesos; unos 10-12 GB con contexto moderado.
  - Q6_K: aproximadamente 6,6-7 GB de pesos; unos 8-10 GB con contexto moderado.
  - Q5_K_M: aproximadamente 5,7-6 GB de pesos; unos 7-9 GB con contexto moderado.
  - Q4_K_M: aproximadamente 4,9-5,2 GB de pesos; unos 6-8 GB con contexto moderado.
  - El contexto completo de 131.072 tokens incrementa sustancialmente el consumo de KV cache y puede requerir 20 GB o más según la cuantización.
- GPU recomendadas: para Q4_K_M y Q5_K_M, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores; para Q8_0, RTX 4080/4090 o GPUs de datacenter como A100 y H100 si se necesita contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M o Q5_K_M; en 6 GB solo con cuantizaciones más agresivas no incluidas en este repositorio (las iQuant IQ3_M están en el repo i1-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible cargar el modelo base en transformers con safetensors.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (ggufvault, GGUF) | 8,03B | 131.072 | apache-2.0 | GGUF (Q8_0 a Q4_K_M) | Derivado abliterated con modo thinking; sin benchmarks publicados |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial de Meta, con filtros de seguridad y evaluaciones publicadas |
| Qwen2.5 7B Instruct | 7,6B | 131.072 | Apache 2.0 | safetensors, GGUF | Alternativa de código abierto con benchmarks publicados y buen rendimiento en código y matemáticas |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto menor; sin modo de razonamiento explícito |

No se dispone de datos de rendimiento comparativo del modelo evaluado, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El proceso de abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sesgado sin advertencia; no es adecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- No hay benchmarks publicados que respalden las afirmaciones de calidad del ajuste con datos de Claude 4.5 Opus; el nombre del modelo no implica rendimiento equivalente a Claude.
- Riesgo de alucinación propio de un modelo de 8B: la ventana de 131.072 tokens no garantiza que el modelo utilice toda la información del contexto de forma fiable.
- El soporte multilingüe está declarado en ocho idiomas, pero no se documenta la calidad por idioma; el ajuste se realizó principalmente con datos en inglés.
- La licencia Apache 2.0 se aplica al repositorio de cuantizaciones, pero el linaje incluye pesos de Llama 3.3, sujetos a la Llama 3.3 Community License de Meta; conviene revisar las condiciones de uso comercial antes de desplegar en producción.
- El modelo base es un derivado de la comunidad sin auditoría externa; la fecha de creación del repositorio (diciembre de 2026) y la ausencia de likes y de documentación de evaluación recomiendan precaución en entornos productivos.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo base; para tareas sensibles a la exactitud conviene usar Q8_0 o el modelo original en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-GGUF
- Modelo base: https://huggingface.co/DavidAU/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning
- Linaje upstream: https://huggingface.co/allura-forge/Llama-3.3-8B-Instruct
- Variantes iQuant: https://huggingface.co/ggufvault/Llama3.3-8B-Instruct-Thinking-Heretic-Uncensored-Claude-4.5-Opus-High-Reasoning-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/TeichAI/claude-4.5-opus-high-reasoning-250x
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
