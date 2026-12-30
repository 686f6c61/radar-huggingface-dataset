# ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-i1-GGUF es una cuantizacion en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, generada por el usuario ggufvault mediante llama.cpp con cuantizacion ponderada por matriz de importancia (imatrix). El modelo base es un transformer causal de la familia Mellum (arquitectura MellumForCausalLM) con 12,15 mil millones de parametros totales y una ventana de contexto maxima de 131.072 tokens. La nomenclatura A2.5B sugiere 2.500 millones de parametros activos, aunque la model card no detalla explicitamente la configuracion MoE.

El modelo esta orientado a generacion de texto conversacional con modo de razonamiento (thinking), con enfasis en programacion, matematicas y uso de herramientas (tool calling / function calling). Su relevancia practica radica en que permite desplegar localmente un modelo de 12B con contexto de 128K en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con una licencia Apache 2.0 permisiva para uso comercial.

Esta ficha describe la version cuantizada con cuantizaciones de la familia IQ (IQ4_NL, IQ4_XS, IQ2_M), calibradas con un corpus híbrido de chat, herramientas, codigo y cadena de pensamiento (bartowski_v6). El repositorio ocupa 26,1 GB y registra 2.325 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (MellumForCausalLM) |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | 2,5B segun la nomenclatura A2.5B (no detallado en la model card) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ2_M (cuantizacion imatrix i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la arquitectura propietaria MellumForCausalLM, segun los metadatos del repositorio. Los 12,15B de parametros totales y el sufijo A2.5B sugieren una configuracion de mezcla de expertos con aproximadamente 2,5B de parametros activos por token, si bien la model card no explicita la arquitectura MoE ni el numero de expertos. El modelo incorpora una plantilla de chat ChatML (compatible con Qwen y con etiquetas think para razonamiento) y una ventana de contexto maxima de 131.072 tokens.

La cuantizacion i1-GGUF se realizo con llama.cpp empleando una matriz de importancia (imatrix) generada sobre el corpus de calibracion bartowski_v6, una mezcla híbrida de chat multiparques, llamadas a herramientas, codigo y cadena de pensamiento. La composicion declarada del corpus de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El fichero imatrix.dat se incluye en el repositorio. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de modo de razonamiento (etiquetas think), segun la plantilla ChatML del modelo base.
- Generacion de codigo en varios lenguajes: los benchmarks del modelo base reportan 91,5 en HumanEval+ y 79,4 en MBPP+.
- Razonamiento matematico: 83,3 en AIME 25/26 y 88,3 en GSM-Plus segun los datos del modelo base.
- Uso de herramientas y function calling mediante formato XML con etiquetas tool_call y tool_response en la plantilla ChatML; los benchmarks reportan 62,3 en BFCL v4 y 49,1 en ToolHop.
- Comportamiento agente: resolucion de tareas sobre repositorios y terminal con 47,0 en SWE-bench Verified, 28,0 en SWE-bench Pro y 17,4 en Terminal-Bench 2.1.
- Seguimiento de instrucciones: 90,6 en IFEval.
- Conocimiento general: 87,8 en MMLU-Redux, 64,6 en GPQA Diamond y 46,4 en MixEval-Hard.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- No se declara soporte de vision ni audio.

## Casos de uso

- Asistente de programacion en local: el modelo genera codigo sobre un contexto de hasta 128K tokens, lo que permite trabajar con repositorios medianos o multiples ficheros en un mismo prompt. Su rendimiento en HumanEval+ (91,5) y LiveCodeBench v6 (82,0) lo hace adecuado para autocompletado y refactorizacion asistida en IDE.
- Agente de resolucion de incidencias sobre repositorios: con 47,0 en SWE-bench Verified y 28,0 en SWE-bench Pro, puede integrarse en pipelines que reciben un issue, localizan el fallo y proponen un parche. El formato tool_call permite conectar con herramientas de lectura de ficheros y ejecucion de comandos.
- Atencion al cliente y chat multiparques: la ventana de 128K permite retener historicos largos de conversacion; el rendimiento en IFEval (90,6) sugiere buen seguimiento de instrucciones de sistema.
- Automatizacion de tareas en terminal: con 17,4 en Terminal-Bench 2.1 puede actuar como agente que ejecuta comandos y valida resultados, siempre con supervisacion humana dado el rendimiento moderado en este benchmark.
- Generacion y verificacion de razonamiento matematico: los resultados en AIME 25/26 (83,3) y GSM-Plus (88,3) lo hacen util para tutoria matematica o resolucion de problemas paso a paso con modo thinking.
- Despliegue offline en estaciones de trabajo sin GPU de datacenter: al estar en formato GGUF con cuantizaciones IQ, se ejecuta en llama.cpp, Ollama o LM Studio sobre CPU o GPU consumer, lo que cubre escenarios con requisitos de privacidad de datos.
- Evaluacion rapida y prototipado: el repositorio incluye imatrix.dat y cuantizaciones de distintos niveles (IQ2_M a IQ4_NL), lo que permite comparar calidad frente a tamano en un mismo entorno local.

## Benchmarks y rendimiento

Los datos siguientes proceden del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking antes de la cuantizacion, copiados en la model card del repositorio.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ | 79,4 | 75,4 | 70,9 | 69,8 |
| AIME 25/26 | 83,3 | 60,1 | 45,0 | 86,7 |
| GSM-Plus | 88,3 | 87,1 | 87,4 | 91,4 |
| SWE-bench Verified | 47,0 | 2,0 | 23,0 | 50,0 |
| Terminal-Bench 2.1 | 17,4 | 0,6 | 3,4 | 21,7 |
| SWE-bench Pro | 28,0 | 0,0 | 4,0 | 38,0 |
| BFCL v4 | 62,3 | 49,6 | 52,5 | 58,5 |
| WorkBench | 44,6 | 45,1 | 46,1 | 39,7 |
| ToolHop | 49,1 | 46,7 | 39,9 | 52,0 |
| IFEval | 90,6 | 79,5 | 90,8 | 92,4 |
| GPQA Diamond | 64,6 | 51,0 | 53,1 | 77,8 |
| MMLU-Redux | 87,8 | 86,0 | 84,9 | 89,5 |
| MixEval-Hard | 46,4 | 41,6 | 41,4 | 50,3 |
| XSTest | 88,8 | 91,2 | 95,2 | 95,6 |
| HarmBench (↓) | 8,5 | 21,5 | 38,1 | 6,6 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas IQ4_NL, IQ4_XS o IQ2_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia, un modelo de 12,15B en GGUF IQ4 consume aproximadamente 6-8 GB de memoria, e IQ2_M en torno a 4-5 GB, pero la model card no publica cifras exactas por fichero.
- GPU recomendadas: no disponibles en la informacion proporcionada. El repositorio orienta el despliegue a llama.cpp, Ollama, LM Studio, Jan y Open WebUI, runtimes compatibles con GPU consumer y CPU.
- Cabe en GPU consumer: si, el uso de cuantizaciones IQ2_M, IQ4_XS e IQ4_NL y el soporte de llama.cpp permiten ejecutarlo en GPU consumer con memoria suficiente; la model card no detalla que modelos concretos.
- Opciones de despliegue: llama.cpp (runtime de origen), Ollama, LM Studio, Jan y Open WebUI. El repositorio declara compatibilidad con transformers y con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa debe hacerse frente al modelo base sin cuantizar y frente a modelos de la misma categoria segun los benchmarks publicados por JetBrains.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF (este) | 12,15B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ2_M) | Cuantizacion imatrix, despliegue local |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B | 131.072 | Apache 2.0 | safetensors | Modelo base de referencia, benchmarks citados |
| ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF | 12,15B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos, sin imatrix declarada |
| Qwen3.5 (9B) | no disponible | no disponible | no disponible | no disponible | Comparativa de rendimiento en la model card del base |
| Gemma 4 (E4B) | no disponible | no disponible | no disponible | no disponible | Comparativa de rendimiento en la model card del base |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y podria ser degradado.
- Las cuantizaciones IQ2_M e IQ4_XS introducen perdida de precision frente al modelo base, especialmente en tareas de razonamiento matematico y codigo; los benchmarks publicados corresponden al modelo sin cuantizar, no a los ficheros GGUF.
- Riesgo de alucinacion estandar en modelos de 12B: en tareas abiertas de conocimiento (MixEval-Hard 46,4, GPQA Diamond 64,6) el rendimiento es inferior al de modelos de mayor tamano como Qwen3.5 (9B) en esos mismos benchmarks.
- El rendimiento en tareas agente y de terminal es moderado (Terminal-Bench 2.1: 17,4; SWE-bench Pro: 28,0), por lo que conviene supervisar la ejecucion de comandos y cambios en repositorios.
- La model card reporta HarmBench de 8,5 (cuanto menor, mejor, segun el sentido de la flecha del benchmark), pero no detalla politicas de seguridad ni filtros; el modelo puede reproducir sesgos presentes en los datos de entrenamiento.
- La plantilla de chat ChatML debe utilizarse con la opcion --jinja en llama.cpp para que el formato de las etiquetas think y de llamadas a herramientas funcione correctamente; los tokens de parada son `<|im_end|>` y `<|im_start|>`.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero requiere mantener los avisos de licencia y no concede garantias.
- El repositorio no publica cifras de VRAM, latencia ni calidad tras cuantizacion, por lo que el despliegue productivo deberia validarse con evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Linea de modelo upstream: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Cuantizaciones K-quants separadas: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/resolve/main/mellum21_summary.png
