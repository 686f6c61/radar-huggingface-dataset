# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen
`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, una variante desafinada (abliterated) del `Qwen/Qwen2.5-7B-Instruct` de Alibaba Cloud. Lo publica el usuario `ggufvault` con cuantizaciones no lineales del tipo `IQ4_NL` e `IQ4_XS` generadas mediante llama.cpp con calibración iMatrix (`bartowski_v6`), pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es un transformer causal `Qwen2ForCausalLM` de 7,62 mil millones de parámetros con una ventana de contexto de 32.768 tokens, plantilla ChatML y soporte de tool calling mediante etiquetas XML `<tool_call>`. La versión "abliterated" elimina la dirección de rechazo en las capas internas, de modo que el modelo responde a peticiones que el Instruct original rechazaría.

Es relevante ahora porque permite desplegar un asistente conversacional multilingüe (chino, inglés, francés, español, portugués, alemán, italiano y ruso) en hardware de consumo, con pesos de ~4-5 GB en cuantización de 4 bits, sin depender de APIs externas ni de censura previa en la salida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal, decoder-only) |
| Parámetros totales | 7.615.616.512 (7,62B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | chino (zho), inglés (eng), francés (fra), español (spa), portugués (por), alemán (deu), italiano (ita), ruso (rus) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |
| Tamaño del repositorio | 9,5 GB |
| Plantilla de chat | ChatML (2.508 caracteres, compatible con `--jinja`) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de generación | temperature=0,7, top_p=0,8, top_k=20, repetition_penalty=1,05 |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención completa y RoPE, entrenado por Alibaba Cloud sobre un corpus multilingüe masivo (el detalle exacto de tokens y composición del dataset no está disponible en la información proporcionada). Sobre esa base, el autor `huihui-ai` aplica la técnica de abliteration, que consiste en identificar la dirección de activación asociada al rechazo en las capas residuales y proyectarla fuera de los pesos, obteniendo un modelo que conserva las capacidades del Instruct pero sin el sesgo de negativa aprendido en el ajuste.

La cuantización de este repositorio concreto la realiza `ggufvault` con llama.cpp usando un perfil iMatrix (`sota_protect`, corpus de referencia `bartowski_v6`). El corpus de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (~20.480 tokens de calibración). Se protegen los tensores de salida y de embedding en Q8_0, lo que reduce la degradación típica de las cuantizaciones de 4 bits en modelos pequeños. El objetivo declarado del mix es cubrir chat multi-turno, function calling, razonamiento matemático y código.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML y contexto de hasta 32.768 tokens.
- Razonamiento y matemáticas de nivel medio, apoyado en el ajuste Instruct original de Qwen2.5.
- Generación de código en varios lenguajes, con especial cobertura de Python por la composición del corpus de calibración.
- Tool calling / function calling mediante etiquetas `<tool_call>` con JSON, con la plantilla Jinja2 embebida en el GGUF.
- Capacidad de agentes y razonamiento multi-paso, siempre que el orquestador gestione el bucle de llamadas a herramientas.
- Multilingüismo en ocho idiomas: zho, eng, fra, spa, por, deu, ita y rus.
- Comportamiento "uncensored": responde a peticiones que el Instruct original rechazaría, por efecto de la abliteration.
- No incluye visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso
- Asistente conversacional local sin filtros: el modelo responde en español, inglés o chino con contexto de 32K, adecuado para uso personal en escritorio o en un servidor doméstico con GPU de gama media.
- Atención al cliente con guiones propios: se puede integrar en un pipeline de chat multi-turno donde el operador define el system prompt y las restricciones de dominio, ya que el abliterated no impone rechazos automáticos que interrumpan el flujo.
- Generación de código en local: con cuantización IQ4_XS (~4,5 GB) cabe en una RTX 3060 de 12 GB y sirve para autocompletado y refactorización dentro de un IDE mediante llama.cpp o Ollama.
- Automatización de agentes con herramientas: la plantilla ChatML con `<tool_call>` permite conectar el modelo a APIs internas (búsqueda, cálculo, bases de datos) usando un orquestador que parsee las llamadas JSON.
- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir cómo la abliteration afecta a la tasa de rechazo, la calidad de respuesta y la tendencia a la alucinación frente al Instruct original.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp o Ollama en local, los datos no salen de la máquina, lo que encaja en escenarios sanitarios, jurídicos o industriales donde no se permite enviar prompts a la nube.
- Traducción y resumen multilingüe: cubre los ocho idiomas declarados, útil para resumir documentación técnica o correos en español, francés, alemán o ruso con un único modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la configuración de calibración (`bartowski_v6`, ~20.480 tokens, `--chunks 40 --chunk 512`) y los parámetros de muestreo por defecto, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas con el modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: ~4,5 GB en IQ4_XS, ~5 GB en IQ4_NL, ~9-10 GB en Q8_0 (cifras aproximadas según el tamaño de los ficheros del repo, que suma 9,5 GB para todas las variantes).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para escritorio; A10G, L4, A100 o H100 para servidores.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 6 GB o más usando IQ4_XS; con 8 GB se puede ampliar el contexto por encima de 8K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también transformers con el modelo base en safetensors si se prefiere precisión completa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la GPU, del backend y de la longitud de contexto. Como referencia cualitativa, un 7B en IQ4_XS en una RTX 4090 suele superar las decenas de tokens por segundo, pero no hay medición publicada para este repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Este modelo; cuantización iMatrix con protección Q8_0 |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo base, cuantización K-quant estática |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62B | 32.768 | Apache 2.0 | safetensors | Modelo base sin cuantizar, referencia de calidad |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 | Apache 2.0 | safetensors, GGUF | Original con alineación de seguridad intacta |

## Limitaciones y advertencias
- La abliteration elimina los rechazos aprendidos, por lo que el modelo puede producir contenido dañino, sesgado o ilegal si se le solicita; no es apto para productos orientados al público sin una capa de moderación externa.
- Riesgo de alucinación presente, como en cualquier modelo de 7B; la cuantización a 4 bits puede incrementarlo ligeramente frente al safetensors original.
- La ventana de 32.768 tokens es nominal; en la práctica la calidad decae con contextos muy largos y en tareas de recuperación de información en medio del prompt.
- El multilingüismo está declarado para ocho idiomas, pero el rendimiento en ruso, italiano o portugués es inferior al de inglés y chino, y no hay evaluación publicada por idioma.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base de Qwen.
- El repositorio mezcla varias cuantizaciones (9,5 GB en total); al descargar hay que elegir un único fichero para no duplicar espacio en disco.
- La model card está truncada en la información proporcionada, por lo que pueden faltar notas del autor sobre uso responsable o limitaciones específicas de esta edición i1.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
