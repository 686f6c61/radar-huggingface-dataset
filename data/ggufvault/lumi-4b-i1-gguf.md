# ggufvault/lumi-4b-i1-GGUF

## Resumen
lumi-4b es un modelo de lenguaje de 3.970 millones de parametros (3,97 B) especializado en portugues, desarrollado por ceia-research y derivado de la linea NVIDIA Nemotron-3-Nano-4B-BF16. Este repositorio concreto es la cuantizacion GGUF realizada por ggufvault bajo su perfil i1 (iMatrix, formato IQ4_XS), preparada para su despliegue local en llama.cpp, Ollama, LM Studio y Jan.

El modelo emplea la arquitectura `NemotronHForCausalLM` (`nemotron_h`) con una ventana de contexto maxima de 262.144 tokens y una plantilla de chat ChatML compatible con modo razonamiento (etiquetas think) y tool calling. Su proposito es ofrecer capacidades conversacionales y de generacion en portugues con calidad cercana a modelos propietarios en un tamano manejable en GPU de consumo.

La relevancia actual radica en la combinacion de contexto extremadamente largo (256 K), soporte estructurado de funciones y una distribucion cuantizada de solo 2,7 GB en el repositorio, lo que facilita la inferencia en hardware modesto sin renunciar a un contexto tan amplio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (`nemotron_h`) |
| Parametros totales | 3.973.556.832 (3,97 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix) con proteccion de tensores de salida/embedding en Q8_0; Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo `ggufvault/lumi-4b-GGUF` |
| Idiomas soportados | pt (portugues) |
| Licencia | other |
| Formato de pesos | GGUF (repo de 2,7 GB); modelo base en safetensors en `ceia-research/lumi-4b` |

## Arquitectura y entrenamiento
El modelo base `ceia-research/lumi-4b` se apoya en la arquitectura NemotronH (`NemotronHForCausalLM`), derivada de NVIDIA Nemotron-3-Nano-4B-BF16, y esta orientado a generacion de texto conversacional en portugues. La model card del repositorio cuantizado indica que en su entrenamiento se emplearon los datasets `HuggingFaceFW/finepdfs-edu`, `HuggingFaceFW/fineweb-2`, `Polygl0t/gigaverbo-v2`, `nvidia/Nemotron-CC-v2.1`, `nvidia/Nemotron-Pretraining-Specialized-v1.1` y `nvidia/Nemotron-Pretraining-SFT-v1`, y etiqueta el proceso como «continual-pretraining» y «knowledge-distillation». No se especifica el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

La cuantizacion de este repositorio emplea el perfil iMatrix `kaggle_27b_q8` con corpus de calibracion `bartowski_v6` (mezcla de chat multi-turno, tool calling, razonamiento matematico y codigo, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). La plantilla de chat embebida en el GGUF es ChatML (estilo Qwen), con soporte de modo razonamiento mediante etiquetas think y Jinja2 completo (`--jinja` listo para usar). Los valores por defecto de muestreo del `generation_config.json` original son `temperature=1.0` y `top_p=1.0`, y los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generacion de texto conversacional en portugues con plantilla ChatML.
- Modo razonamiento (thinking) mediante etiquetas think, habilitado por defecto en la plantilla Jinja2.
- Tool calling / function calling con bloque `<tool_call>` y JSON de herramientas en el prompt del sistema.
- Contexto de 262.144 tokens, adecuado para conversaciones muy largas y documentos extensos.
- Capacidades derivadas de un modelo con distillation y continual pretraining sobre datos educativos y web de alta calidad (finepdfs-edu, fineweb-2, gigaverbo-v2).
- Soporte de agentes y razonamiento multi-paso asumible por el formato de tool calling y thinking, aunque no se documenta explicitamente en la informacion disponible.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Atencion al cliente en portugues: el modelo puede mantener conversaciones multi-turno con hasta 262 K tokens de contexto, lo que permite cargar historiales largos y politicas de empresa sin truncar.
- Procesamiento de documentos extensos: con una ventana de 256 K tokens es viable resumir o responder preguntas sobre informes, contratos o manuales en portugues de forma local.
- Asistentes con tool calling: las plantillas de funcion permiten conectar el modelo a APIs en pipelines de automatizacion mediante el formato `<tool_call>`.
- Despliegue en portatil o mini-PC: al ocupar 2,7 GB en GGUF IQ4_XS, puede ejecutarse en Ollama o LM Studio en equipos sin GPU dedicada o con GPU de consumo.
- Generacion de codigo asistida con razonamiento: el modo thinking permite trazas previas antes de responder; util en entornos de desarrollo locales con datos sensibles que no deben salir a la nube.
- Investigacion sobre cuantizacion iMatrix: el repositorio sirve de referencia para comparar IQ4_XS con Q4_K_M y Q5_K_M en un mismo modelo de ~4 B orientado a portugues.
- Evaluacion de modelos en idioma portugues: util como punto de comparacion dentro de pipelines de benchmarking locales en un unico idioma.

## Benchmarks y rendimiento
La model card referencia graficas de rendimiento en portugues e ingles publicadas en el repositorio base (`pt_benchmarks.svg` y `en_benchmarks.svg`) pero no incluye cifras numericas en texto. No se han publicado resultados de benchmarks con valores explicitos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en IQ4_XS: aproximadamente 2,5-3 GB de pesos, mas overhead de contexto KV; para ventanas muy grandes el consumo de memoria del KV cache aumenta de forma proporcional.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660 Ti) es suficiente para contexto corto; para aprovechar ventanas largas se recomiendan 8-12 GB (RTX 3070, RTX 4070).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB en IQ4_XS; en Q8_0 conviene disponer de 6 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas por el autor); tambien compatible con `transformers` mediante `custom_code`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|---|
| lumi-4b (este repo, IQ4_XS) | 3,97 B | 262.144 | pt | other | GGUF | Cuantizacion iMatrix, orientada a local |
| ceia-research/lumi-4b (base) | 3,97 B | 262.144 | pt | other | safetensors | Referencia sin cuantizar |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4 B | no disponible | mayoritariamente ingles y multilingue | no disponible en la informacion | safetensors BF16 | Linea progenitora |
| ggufvault/lumi-4b-GGUF (K-Quants) | 3,97 B | 262.144 | pt | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo, cuantizaciones estaticas |

No se dispone en la informacion proporcionada de benchmarks numericos ni de contexto exacto del modelo progenitor NVIDIA, por lo que la comparativa de rendimiento queda limitada a parametros y contexto.

## Limitaciones y advertencias
- Modelo entrenado principalmente en portugues: el rendimiento en castellano u otros idiomas no esta garantizado.
- La licencia figura como «other» sin detallar los terminos en la informacion disponible; antes de un uso comercial conviene revisar el archivo de licencia del modelo base `ceia-research/lumi-4b`.
- Riesgo de alucinacion inherente a modelos de 4 B, especialmente en tareas de conocimiento factual o razonamiento complejo.
- El modo razonamiento (etiquetas think) puede aumentar la longitud de las respuestas y el consumo de tokens; la plantilla permite truncar el razonamiento en el historial.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo en BF16; para tareas sensibles conviene validar con Q8_0 o con el modelo base.
- La arquitectura `nemotron_h` combina capas hibridas cuyo comportamiento en llama.cpp puede variar entre versiones; conviene usar versiones recientes.
- No se documentan evaluaciones formales de seguridad ni mitigaciones de sesgos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Modelo progenitor NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
