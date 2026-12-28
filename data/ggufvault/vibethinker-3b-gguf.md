# ggufvault/VibeThinker-3B-GGUF

## Resumen
VibeThinker-3B-GGUF es la distribucion cuantizada en formato GGUF de VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parametros (3,09 B) desarrollado originalmente por WeiboAI y derivado de la familia Qwen2.5-Coder-3B de Alibaba. ggufvault publica esta variante el 15 de diciembre de 2026 con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas mediante llama.cpp, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo esta orientado a razonamiento matematico, generacion de codigo e instrucciones conversacionales en ingles, con una ventana de contexto declarada de 131.072 tokens (128K), lo que lo situa por encima de la mayoria de modelos de su tamano. Su relevancia actual radica en que permite ejecutar capacidades de razonamiento y codigo en hardware de consumo, con una licencia MIT permisiva y plantilla ChatML compatible con tool calling mediante etiquetas XML.

El repositorio acumula 3.288 descargas y un tamano total de 10,2 GB, lo que refleja el conjunto de archivos cuantizados disponibles. La ficha cubre tanto las especificaciones del artefacto GGUF como las del modelo base subyacente, indicando explicitamente los datos no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML embebida en tokenizer.chat_template |
| Modelo base | WeiboAI/VibeThinker-3B (linaje upstream: Qwen/Qwen2.5-Coder-3B) |
| Tamano del repositorio | 10,2 GB |
| Tokens de parada (EOS) | `<|im_end|>`, `<|im_start|>` |
| Calibracion | Corpus bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT); 40 chunks x 512 tokens (~20.480 tokens) |
| Libreria | transformers |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen2ForCausalLM, un transformer decoder-only denso de 3,09 B de parametros. El modelo original VibeThinker-3B procede de WeiboAI y su linaje upstream es Qwen2.5-Coder-3B, lo que explica su especializacion en codigo, matematicas y seguimiento de instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El artefacto publicado por ggufvault no reentrena el modelo, sino que aplica cuantizacion K-Quant estatica con llama.cpp usando un corpus de calibracion hibrido (bartowski_v6) que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). La plantilla Jinja2 de ChatML se copia del modelo base (2.426 caracteres) y queda embebida en el GGUF para su uso con `--jinja`.

## Capacidades
- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento matematico, incluyendo problemas tipo GSM8K, gracias a su linaje Qwen2.5-Coder y al ajuste orientado a CoT.
- Generacion de codigo en multiples lenguajes, con especial enfasis en Python (el dataset de calibracion incluye instrucciones de codigo Python).
- Razonamiento de proposito general y respuesta a preguntas de tipo GPQA (segun los tags del repositorio).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`, con respuestas `<tool_response>`, segun la plantilla ChatML incluida.
- Seguimiento de instrucciones y conversaciones multi-turno.
- Capacidad de contexto largo de hasta 131.072 tokens, adecuada para documentos extensos y repositorios de codigo.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso
- Asistente de programacion local: el modelo puede integrarse en editores o IDE mediante llama.cpp u Ollama para autocompletar y explicar codigo Python y otros lenguajes, aprovechando su linaje Qwen2.5-Coder y su soporte de tool calling.
- Razonamiento matematico asistido: resolucion de problemas paso a paso con cadena de pensamiento, util en herramientas educativas o de analisis cuantitativo que requieran ejecucion local sin dependencia de la nube.
- Agentes locales con function calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite construir agentes que invocan APIs o funciones externas en entornos controlados, por ejemplo automatizacion de tareas de escritorio o scripts.
- Analisis de repositorios y documentos largos: con 128K tokens de contexto, el modelo puede resumir, responder preguntas o extraer informacion de bases de codigo y documentacion extensa en una sola pasada.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con contexto largo y seguimiento de instrucciones, desplegable en Ollama o LM Studio para prototipos y entornos con requisitos de privacidad.
- Generacion de scripts y automatizacion en pipelines: el modelo puede producir fragmentos de codigo y comandos para integrarse en flujos de CI/CD o tareas de procesamiento de datos, con validacion posterior.
- Prototipado de investigación en IA: al ser un modelo pequeno (3B) con licencia MIT, sirve como banco de pruebas para experimentos de cuantizacion, evaluacion de razonamiento o ajuste fino en hardware de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tags que sugieren evaluacion en GPQA, matematicas y codigo, pero no se proporcionan cifras numericas de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia (aproximada segun tamano y cuantizacion; no confirmada en la informacion):
  - Q8_0: ~3,3-3,5 GB de pesos, ~4-5 GB con overhead de contexto.
  - Q6_K: ~2,6-2,8 GB de pesos, ~3,5-4 GB con overhead.
  - Q5_K_M: ~2,3-2,5 GB de pesos, ~3-3,5 GB con overhead.
  - Q4_K_M: ~1,9-2,1 GB de pesos, ~2,5-3 GB con overhead.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M a Q8_0; para contexto completo de 128K se recomienda 8-12 GB o mas de VRAM o uso con offload a CPU.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere al menos 6-8 GB para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la libreria declarada es transformers, pero el formato GGUF esta orientado a los runtimes anteriores. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-GGUF | 3,09 B | 131.072 tokens | MIT | GGUF (Q8_0 a Q4_K_M) | Derivado de Qwen2.5-Coder-3B; orientado a matematicas, codigo y tool calling |
| Qwen2.5-Coder-3B (upstream) | ~3 B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 (segun documentacion publica de Qwen) | safetensors, GGUF | Modelo base del linaje; especializado en codigo |
| WeiboAI/VibeThinker-3B | 3,09 B | no disponible en la informacion | MIT | safetensors (presumible) | Modelo base original sin cuantizar |

Nota: los datos de Qwen2.5-Coder-3B y WeiboAI/VibeThinker-3B se incluyen como referencia de linaje; la informacion proporcionada no detalla sus especificaciones completas ni resultados de benchmarks, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias
- Idioma: el modelo declara soporte unicamente de ingles (en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se dispone de informacion sobre sesgos en el modelo base ni en la cuantizacion; al derivar de Qwen2.5-Coder hereda potencialmente los sesgos de ese linaje.
- Riesgo de alucinacion: como todo modelo de 3B, puede generar codigo o razonamientos plausibles pero incorrectos; se recomienda validacion humana y pruebas en produccion.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; sin embargo, el modelo base original de Qwen2.5-Coder tiene licencia Apache 2.0, por lo que conviene revisar las condiciones de atribucion del linaje.
- La cuantizacion introduce perdida de precision respecto al modelo en precision completa; los resultados en tareas de razonamiento y matematicas pueden degradarse en cuantizaciones Q4_K_M frente a Q8_0.
- El contexto maximo de 128K puede no ser efectivo en toda su longitud; no hay datos publicados sobre rendimiento en contextos muy largos.
- La plantilla ChatML y el soporte de tool calling dependen de que el runtime respete la plantilla Jinja2 embebida (`--jinja` en llama.cpp); sin ella, el formato de herramientas puede fallar.
- No se han publicado benchmarks que permitan verificar el rendimiento real de esta cuantizacion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Repositorio de cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
