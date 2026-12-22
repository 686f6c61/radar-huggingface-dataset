# ggufvault/DASD-4B-Thinking-GGUF

## Resumen

DASD-4B-Thinking-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 4.022 millones de parametros orientado al razonamiento (modo thinking) y disenado para ejecutarse en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantizacion emplea el metodo estatico K-Quant de llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con un corpus de calibracion hibrido que combina chat multi-turno, tool calling, codigo y chain-of-thought.

El modelo base pertenece a la familia Qwen3 (arquitectura Qwen3ForCausalLM) y soporta una ventana de contexto de hasta 262.144 tokens. Su relevancia radica en que ofrece capacidades de razonamiento de nivel competitivo con modelos mucho mayores —segun los datos publicados por el autor del modelo base, supera a Qwen3-32B, DeepSeek-R1-0528-Qwen3-8B y NVIDIA-Nemotron-Ultra-253B en AIME24, AIME25 y LiveCodeBench— mientras cabe en hardware de consumo gracias a sus 4B de parametros y a las cuantizaciones de 4 y 5 bits.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 5,6 GB e incluye plantilla de chat ChatML compatible con modo thinking y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Alibaba-Apsara/DASD-4B-Thinking emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atencion causal estandar y soporte de contexto largo de hasta 262.144 tokens. Los datos de entrenamiento del modelo base provienen de los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob, orientados a SFT de razonamiento; no se ha detallado en la informacion disponible el numero exacto de tokens, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

La cuantizacion GGUF se realizo con llama.cpp mediante K-Quants estaticos. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de equilibrar chat multi-turno, function calling, matematicas con chain-of-thought y fragmentos de codigo. La plantilla de chat ChatML (Qwen / Thinking-Ready) esta embebida en el GGUF y es compatible con `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito en modo thinking, con etiquetas think en la plantilla.
- Razonamiento matematico competitivo (AIME24, AIME25) y resolucion de problemas cientificos (GPQA-D).
- Generacion y comprension de codigo, evaluada en LiveCodeBench v5 y v6.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Compatibilidad con flujos agente y razonamiento multi-paso derivados del modo thinking.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion y demostraciones paso a paso gracias a su modo thinking y a los resultados en AIME24/AIME25, util en herramientas educativas o de tutoria.
- Generacion de codigo en local: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten ejecutarse sin conexion a la nube, con cuantizaciones Q4_K_M o Q5_K_M para caber en GPU de consumo.
- Agentes autonomos de un solo equipo: su ventana de 262.144 tokens permite mantener el historial completo de una tarea agente con muchas iteraciones y llamadas a herramientas sin truncar el contexto.
- Analisis de documentos extensos: contratos, informes o articulos cientificos de decenas de miles de tokens pueden procesarse en una sola pasada gracias al contexto largo y al modo thinking para extraer conclusiones razonadas.
- Asistente de investigacion cientifica: los resultados en GPQA-D (68,4) lo hacen adecuado para preguntas de nivel posgrado en fisica, quimica y biologia, con la ventaja de ejecutarse en local para datos sensibles.
- Chatbot de atencion al cliente con herramientas: la plantilla ChatML con soporte de `<tool_call>` permite conectar el modelo a APIs de consulta de pedidos, tickets o bases de conocimiento internas.
- Prototipado rapido en Ollama o LM Studio: al estar disponible en GGUF con Q4_K_M y Q5_K_M, se puede desplegar en portatiles o estaciones de trabajo sin GPU dedicada para pruebas de concepto de razonamiento.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece tanto K-Quants estaticos como iQuants en un repo hermano, lo que facilita medir el impacto de la cuantizacion en tareas de razonamiento.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base sin cuantizar, copiados por el autor del repositorio GGUF desde la model card de Alibaba-Apsara/DASD-4B-Thinking. No se han publicado resultados especificos de las versiones cuantizadas.

| Modelo | Datos | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | No | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | No | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | No | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | No | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | No | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | No | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | No | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | No | - | 78,7 | 61,6 | - | 66,8 |
| AM-thinking-v1 | Si | 85,3 | 74,4 | 70,3 | - | - |
| POLARIS-4B-Preview | Si | 81,2 | 79,4 | - | - | - |
| OpenThoughts3-7B | Si | 69,0 | 53,3 | 51,7 | - | 53,7 |
| Pai-DistillQwen-ThoughtY-4B | Si | 76,7 | - | - | - | 56,1 |
| Pai-DistillQwen-ThoughtY-8B | Si | 76,7 | - | - | - | 62,1 |
| NVIDIA-OpenReasoning-Nemotron-7B | Si | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | Si | 80,8 | 72,5 | 68,1 | - | 76,0 |
| DASD-4B-Thinking (modelo base) | Si | 88,5 | 83,3 | 69,3 | 67,5 | 68,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB con Q4_K_M, 3-3,5 GB con Q5_K_M, 3,5-4 GB con Q6_K y 4,5-5 GB con Q8_0, incluyendo overhead de contexto KV (que crece con la longitud de contexto utilizada).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M con contexto moderado. Para contexto cercano a los 262.144 tokens se necesita una GPU profesional (A100, H100, L40S) o configuraciones multi-GPU por el coste del KV cache.
- Cabe en consumer GPU: si, en RTX 3060 6 GB o superiores con cuantizaciones de 4 y 5 bits. Tambien puede ejecutarse en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI mediante llama.cpp server. No se menciona soporte de vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME25 | GPQA-D | Licencia | Formato GGUF |
|---|---|---|---|---|---|---|
| DASD-4B-Thinking (base) | 4,02B | 262.144 | 83,3 | 68,4 | Apache 2.0 | Si (este repo) |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | 81,3 | 65,8 | Apache 2.0 | Si (comunidad) |
| DeepSeek-R1-0528-Qwen3-8B | 8B | no disponible | 76,3 | 61,1 | MIT (segun fuente original) | Si (comunidad) |
| GLM-Z1-9B-0414 | 9B | no disponible | 56,6 | 58,5 | no disponible | Si (comunidad) |
| POLARIS-4B-Preview | 4B | no disponible | 79,4 | no disponible | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card del modelo base; no se dispone de informacion sobre contextos o licencias de todos los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al derivar de Qwen3 y de datasets SFT de razonamiento, es esperable heredar sesgos de esos corpus.
- Riesgo de alucinacion: como todo modelo de 4B en modo thinking, puede generar cadenas de razonamiento plausibles pero incorrectas; conviene validar en dominios criticos.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero el rendimiento practico con cuantizaciones de 4 bits y contextos muy largos puede degradarse; no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones adicionales conocidas.
- Caveats para produccion: los benchmarks publicados son del modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar el rendimiento en tareas de razonamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa. La plantilla de chat incluye etiquetas think, por lo que el pipeline debe gestionarlas correctamente si se quiere ocultar el razonamiento al usuario final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Repositorio iQuants (repo hermano): https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de SFT: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset de SFT con logprob: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
