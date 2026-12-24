# ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-i1-GGUF es una cuantizacion GGUF en formato IQ4_NL e IQ4_XS del modelo de razonamiento JetBrains/Mellum2.1-12B-A2.5B-Thinking, elaborada por ggufvault con llama.cpp y ponderacion por matriz de importancia (imatrix). El modelo base es un modelo de lenguaje causal de JetBrains con 12.149.923.072 parametros totales, entrenado especificamente para tareas de codigo, matematicas y uso de herramientas (tool calling), y con un modo de razonamiento explicito en la plantilla de chat.

La relevancia de esta version cuantizada es que acerca el modelo a entornos locales: el repositorio ocupa 14,0 GB e incluye el `imatrix.dat` de calibracion, la plantilla de chat `tokenizer.chat_template` embebida (formato ChatML) y archivos listos para Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El contexto maximo es de 131.072 tokens y la licencia Apache 2.0 permite uso comercial.

La ficha se centra en los datos disponibles en la informacion del repositorio, que es escasa en aspectos como arquitectura interna detallada o datos de entrenamiento, y completa con los benchmarks reportados por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer causal; detalles internos no disponibles) |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | No disponible (no se ha confirmado en la informacion disponible que sea un modelo MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix, i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); base original en safetensors, no disponible en el repositorio |

## Arquitectura y entrenamiento

El modelo base se identifica con la arquitectura `MellumForCausalLM` en los metadatos del Hub. La cuantizacion aplicada es iMatrix (ponderacion por matriz de importancia) con proteccion selectiva de tensores (`sota_protect`), realizada con llama.cpp. El corpus de calibracion es `bartowski_v6`, una mezcla hibrida de chat multi-turno, function/tool calling, chain-of-thought matematico y codigo, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset, ni si se utilizaron tecnicas de RLHF o DPO. El linaje del modelo base es `JetBrains/Mellum2-12B-A2.5B-Base` segun la model card. La plantilla de chat embebida es ChatML, compatible con modo de razonamiento (etiquetas think no descritas literalmente en la informacion disponible), y tokens de parada `<|im_end|>` e `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de hasta 131.072 tokens.
- Razonamiento explicito por pasos (modo thinking) segun la plantilla de chat.
- Generacion de codigo de alta calidad: el modelo base reporta resultados destacados en LiveCodeBench v6 y HumanEval+.
- Matematicas y razonamiento simbolico: entrenado/ajustado con datos de math (GSM8K, AIME).
- Tool calling / function calling: la model card incluye un formato explicito de herramientas con `<tool_call>` y JSON.
- Uso de agentes y razonamiento multi-paso: resultados reportados en SWE-bench Verified, Terminal-Bench 2.1, BFCL v4, WorkBench y ToolHop.
- Instrucciones precisas y seguimiento de formato: IFEval informado.
- Idiomas: solo ingles.
- Capacidades especiales: modo thinking, plantilla ChatML, uso en herramientas de inferencia local (Ollama, llama.cpp, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistencia a programadores en entornos locales: con 12,15B parametros y cuantizacion IQ4, el modelo puede ejecutarse en una GPU de consumo y responder a preguntas de codigo; los resultados de HumanEval+ y LiveCodeBench v6 del base indican un rendimiento fuerte en generacion y reparacion de codigo.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y salida estructurada en formato ChatML permite integrar el modelo en flujos automaticos de revision de codigo, siempre que el entorno acepte el formato Qwen/ChatML.
- Agentes de automatizacion de tareas: los resultados en BFCL v4, WorkBench y ToolHop del modelo base sugieren viabilidad para agentes que llaman a herramientas; el contexto de 128K permite mantener historiales extensos de herramientas y resultados.
- Resolucion de problemas matematicos y razonamiento tecnico: el modo thinking y los resultados en AIME y GSM-Plus del base lo hacen util para tutoria matematica y explicacion paso a paso.
- Atencion al cliente automatizada y conversacion multi-turno: la ventana de 131.072 tokens permite mantener conversaciones largas con contexto de sistema y herramientas; solo en ingles.
- Prototipado en cuadernos y estaciones de trabajo sin conexion: la disponibilidad en GGUF con imatrix permite desplegar el modelo en LM Studio u Ollama para experimentacion e investigacion sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: al incluirse el `imatrix.dat` y la calibracion detallada, el repositorio facilita reproducir y comparar cuantizaciones IQ4 de modelos de la misma familia.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base sin cuantizar, copiados de JetBrains/Mellum2.1-12B-A2.5B-Thinking. No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4 en la informacion disponible.

| Benchmark | Mellum2.1 Thinking | Mellum2 Thinking | Gemma 4 (E4B) | Qwen3.5 (9B) |
|---|---:|---:|---:|---:|
| LiveCodeBench v6 (pass@1) | 82,0 | 69,4 | 69,4 | 75,4 |
| HumanEval+ (pass@1) | 91,5 | 90,9 | 89,1 | 89,6 |
| MBPP+ (pass@1) | 79,4 | 75,4 | 70,9 | 69,8 |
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

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS de 12,15B parametros, el peso de los pesos ocupa del orden de 7-8 GB; conviene reservar 10-12 GB de VRAM incluyendo la cache KV, que crece con el contexto (hasta 131.072 tokens). No se proporcionan cifras exactas en el repositorio.
- GPU recomendadas: modelos de 16 GB de VRAM como RTX 4060 Ti 16 GB, RTX 4080 o RTX 4090 (24 GB) pueden ejecutar IQ4 con margen; para contexto largo o produccion con concurrencia, A100 o H100.
- Cabe en GPU de consumo: si, con cuantizacion IQ4 y 16 GB o mas de VRAM; con configuraciones demeno memoria puede requerir descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun las etiquetas del repo. vLLM y TGI no se mencionan como soportados por este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad relevantes |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking (i1-GGUF) | 12,15B | 131.072 | Apache 2.0 | GGUF local (llama.cpp, Ollama, LM Studio) |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B | 131.072 | Apache 2.0 | safetensors base (no cuantizado) |
| Qwen3.5 (9B) | 9B | no disponible | no disponible | no disponible en esta ficha |
| Gemma 4 (E4B) | no disponible (E4B) | no disponible | no disponible | no disponible en esta ficha |

Los resultados de la tabla de benchmarks permiten comparar con Qwen3.5 (9B) y Gemma 4 (E4B) en calidad; en tamano y arquitectura no se dispone de datos de contexto ni licencia para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card del base reporta resultados en XSTest y HarmBench, pero no se documentan sesgos especificos; el modelo se limita a ingles.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion; conviene validar salidas especialmente en uso de herramientas y en datos de conocimiento (GPQA, MMLU).
- Limitaciones de contexto e idioma: aunque la ventana es de 131.072 tokens, no se garantiza rendimiento robusto a longitudes extremas; el modelo solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificaciones y redistribucion con atribucion; conviene revisar las obligaciones de la licencia en la estancia de produccion.
- Caveats de cuantizacion: IQ4_NL e IQ4_XS introducen cuantizacion con perdida; no hay benchmarks especificos de esta GGUF en la informacion disponible, por lo que el rendimiento real puede diferir del base. La calibracion se realizo con un corpus hibrido (chat/tool/code/CoT) que puede favorecer estos dominios sobre otros.
- Dato no confirmado: no se especifica si el modelo es MoE (la nomenclatura A2.5B sugiere parametros activos, pero la informacion disponible no lo confirma).
- Repositorio con 0 descargas y 0 likes en el momento de los datos; no indica madurez de comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Base original (lineage): https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Calibracion imatrix.dat: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Thinking-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Diagrama de benchmarks: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/resolve/main/mellum21_summary.png
