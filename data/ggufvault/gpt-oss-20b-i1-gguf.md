# ggufvault/gpt-oss-20b-i1-GGUF

## Resumen

`ggufvault/gpt-oss-20b-i1-GGUF` es un repositorio de cuantizaciones GGUF de tipo iMatrix generado por ggufvault a partir del modelo `openai/gpt-oss-20b` de OpenAI, con 20,91 mil millones de parametros y una ventana de contexto maxima de 131.072 tokens. El objetivo es ofrecer variantes comprimidas de baja precision (IQ4_NL, IQ4_XS, IQ3_M, IQ2_M) ejecutables en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, manteniendo la plantilla de chat original de OpenAI (formato Harmony).

El modelo base pertenece a la arquitectura `GptOssForCausalLM` (`gpt_oss`), disenada originalmente para ejecucion local con pesos en 8 bits y MXFP4. Esta edicion i1 aplica cuantizacion no lineal con proteccion de tensores de salida y embeddings en Q8_0, calibrada con un corpus hibrido de chat, herramientas, codigo y cadena de razonamiento.

Es relevante ahora porque permite desplegar un modelo de 20,9B con contexto de 128K en hardware de consumo, a cambio de una perdida de precision cuantificable segun el nivel elegido. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base procede de OpenAI y las variantes cuantizadas dependen de las herramientas de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GptOssForCausalLM` (`gpt_oss`), transformer de autoatencion causal |
| Parametros totales | 20.914.757.184 (20,91B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M, IQ2_M (edicion i1 con matrices de importancia); las K-quants estandar se publican en otro repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tokenizer y plantilla de chat embebidos); repo en formato transformers |
| Tamano del repositorio | 49,9 GB (todas las variantes) |
| Metodo de cuantizacion | IQ no lineal con proteccion Q8_0 en tensores de salida y embeddings (`kaggle_27b_q8`) |
| Calibracion | Corpus `bartowski_v6` (OpenHermes-2.5, gsm8k, python_code_instructions_18k_alpaca, calibration_datav5) |
| Plantilla de chat | Harmony (OpenAI / GPT-OSS), 16.714 caracteres, lista para `--jinja` |
| Tokens de parada / EOS | `<\|return\|>`, `<\|end\|>` (segun la model card) |

## Arquitectura y entrenamiento

El modelo base `gpt_oss` es un transformer de autoatencion causal de 20,91B parametros con ventana de 131.072 tokens y pesos nativos en 8 bits con mxfp4, orientado a ejecucion local. La plantilla Harmony define roles, canales (`final`, ademas de los canales de razonamiento) y llamadas a herramientas con tipos estilo TypeScript, e incluye parametros `reasoning_effort`, `builtin_tools` (browser, python) y `model_identity`. Los detalles de datos de entrenamiento del base (tokens, composicion, RLHF/DPO) no se detallan en la informacion disponible de esta ficha.

Esta edicion i1-GGUF no reentrena: cuantiza los pesos originales con matrices de importancia (imatrix) calculadas sobre un corpus de calibracion hibrido. Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (matematicas razonadas) y `iamtarun/python_code_instructions_18k_alpaca` (codigo), de modo que la asignacion de bits por tensor se optimiza para conversacion, tool calling, codigo y cadena de razonamiento. La proteccion de tensores de salida y embeddings en Q8_0 reduce el impacto de la cuantizacion en la capa de proyeccion y en el vocabulario, un punto critico en modelos de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno y construccion de prompts mediante la plantilla Harmony.
- Cadena de razonamiento configurable con `reasoning_effort` (por defecto medium) y canales separados de razonamiento y respuesta final.
- Llamada a funciones y herramientas (`tools`) con esquemas tipados, incluidos tipos anidados y uniones.
- Soporte de herramientas integradas de navegador y Python mediante los argumentos `builtin_tools`.
- Ejecucion de agentes multi-paso y razonamiento estructurado en un unico prompt.
- Capacidades multilingues: no certificadas en la informacion disponible.
- Vision y audio: no disponibles.
- Cuantizacion para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien etiquetado para vLLM.
- Modo thinking: el modelo base usa canales de razonamiento; las etiquetas concretas de ese modo no se detallan en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE local: con 128K de contexto el modelo puede cargar varios archivos y el historial de conversacion, usar tool calling para invocar comandos o editar archivos y mantener la traza de razonamiento separada de la respuesta final. Las variantes IQ4_XS o IQ4_NL caben en GPU de 16-24 GB.
- Chat de atencion al cliente autoalojado: la ventana de 131K permite mantener sesiones largas y adjuntar base de conocimiento; el formato Harmony separa claramente la respuesta final (`final`) de los canales internos, lo que simplifica el filtrado hacia el usuario.
- Automatizacion de analisis numerico con Python: `builtin_tools` con `python` y `browser` habilita agentes que calculan, verifican y citan fuentes sin salir del formato de chat.
- Extraccion estructurada de datos: los esquemas TypeScript de `tools` permiten definir salidas JSON tipadas y forzar tool calling en pipelines de ingestion documental.
- Investigacion academica con hardware modesto: la variante IQ3_M o IQ2_M reduce el requisito de memoria a 8-12 GB, lo que permite experimentar con 20B en portatiles con RTX 4070 o Mac de memoria unificada.
- Despliegue en infraestructura propia con licencia permisiva: al ser Apache 2.0, encaja en productos comerciales con requisitos de soberania de datos (sector sanitario, legal o administrativo) sin llamadas a API externa.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye etiqueta `eval-results` y cuatro perfiles IQ, lo que permite medir la curva calidad/memoria en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card menciona la etiqueta `eval-results` y el corpus de calibracion, pero no presenta cifras.

## Requisitos de hardware

- VRAM estimada (aproximada, depende del runtime y de la cuantizacion del cache KV): IQ2_M ~7-9 GB, IQ3_M ~10-12 GB, IQ4_XS ~12-14 GB, IQ4_NL ~13-15 GB; con la plantilla completa y lote alto sumar varios GB de cache KV.
- GPU recomendadas: para IQ4_NL/IQ4_XS, RTX 4090 (24 GB), RTX 3090 (24 GB) o A5000/A6000; para IQ3_M/IQ2_M, RTX 4070 Ti Super (16 GB) o RTX 4060 Ti (16 GB).
- Cabe en GPU de consumo desde 12 GB en adelante con las variantes mas agresivas; en 8 GB solo con salida muy corta o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (`--jinja` con la plantilla embebida), Ollama, LM Studio, Jan, Open WebUI y, con soporte GGUF, vLLM.
- Tamano del repo completo: 49,9 GB; conviene descargar solo el fichero GGUF de la cuantizacion deseada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `ggufvault/gpt-oss-20b-i1-GGUF` | 20,91B | 131.072 | GGUF iMatrix (IQ2/IQ3/IQ4) | apache-2.0 | Edicion i1 calibrada para chat, tool y codigo |
| `ggufvault/gpt-oss-20b-GGUF` | 20,91B | 131.072 | GGUF K-quants (Q8_0 a Q4_K_M) | apache-2.0 | Mismo base, cuantizacion estandar descrita en la model card |
| `openai/gpt-oss-20b` | 20,91B | 131.072 | Safetensors, pesos 8-bit mxfp4 | apache-2.0 | Modelo original de OpenAI, referencia de calidad |
| Modelos de ~20B con contexto 128K (p. ej. series llama o qwen de ese tamano) | ~20-32B | no disponible en esta fuente | GGUF/safetensors | apache-2.0 o licencias propias | Datos comparativos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Las variantes IQ2_M e IQ3_M introducen perdidas notables de calidad en razonamiento y tool calling; para produccion se recomienda IQ4_XS o IQ4_NL.
- El modelo base trabaja en 8 bits con mxfp4; cuantizar a 2-4 bits acumula dos niveles de compresion y puede degradar la coherencia de los canales de razonamiento.
- Riesgo de alucinacion en consultas factuales y en esquemas de herramientas poco habituales; conviene validar las salidas estructuradas.
- Idioma: no se certifica el rendimiento en castellano ni en otros idiomas distintos del ingles; el corpus de calibracion es mayoritariamente anglosajon.
- La plantilla Harmony es de 16.714 caracteres: los runtimes deben soportar Jinja (`--jinja`) o el formato de tool calling puede interpretarse mal.
- Los tokens EOS declarados en la model card son `<\|return\|>` y `<\|end\|>`; configurarlos correctamente en el servidor de inferencia para evitar respuestas truncadas.
- Licencia Apache 2.0 para los pesos cuantizados, pero el uso de llama.cpp y las herramientas de terceros se rige por sus propias licencias.
- No se ofrecen cifras de latencia ni de calidad tras la cuantizacion; es imprescindible evaluar en el propio entorno antes de produccion.
- El modelo es solo de texto: no admite vision ni audio.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
