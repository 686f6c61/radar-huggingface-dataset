# ggufvault/DASD-4B-Thinking-i1-GGUF

## Resumen

DASD-4B-Thinking-i1-GGUF es la version cuantizada en formato GGUF del modelo Alibaba-Apsara/DASD-4B-Thinking, un modelo de lenguaje de 4.022 millones de parametros orientado a razonamiento y generacion de codigo. La cuantizacion la publica ggufvault bajo el perfil i1-GGUF con tecnicas de iMatrix y cuantizacion IQ4_XS, disenada para ejecucion local en llama.cpp y sus derivados.

El modelo resuelve el problema de desplegar un modelo de razonamiento de solo 4B de parametros con rendimiento competitivo en tareas de matematica y programacion frente a modelos mas grandes. Su relevancia actual radica en que comprime un modelo de 4.022 millones de parametros en un repositorio de 2,4 GB, permitiendo su ejecucion en GPU de consumo.

Soporta una ventana de contexto de 262.144 tokens y utiliza la arquitectura Qwen3ForCausalLM, lo que facilita su integracion con las herramientas maduras del ecosistema Qwen3, incluyendo plantilla ChatML con soporte de tool calling y modo thinking mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF, iMatrix); variantes estandar K-Quants disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base DASD-4B-Thinking emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con 4.022 millones de parametros. El repositorio GGUF preserva la plantilla de chat ChatML de Qwen con soporte de modo thinking, y la plantilla Jinja2 embebida incluye manejo de tools (function calling mediante bloques tool_call). Los tensores de salida y embedding se protegen en Q8_0 dentro de la cuantizacion.

La cuantizacion i1-GGUF de ggufvault se ha calibrado con el corpus bartowski_v6, un conjunto híbrido de chat multi-turno, tool calling, chain-of-thought matematico y codigo (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). El modelo base se entrena con los datasets Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob. Los detalles sobre tecnicas de RLHF, DPO, decodificacion especulativa o atencion lineal no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional multi-turno con plantilla ChatML.
- Razonamiento paso a paso con modo thinking (etiquetas think).
- Resolucion de problemas matematicos de alta dificultad (AIME24, AIME25).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench).
- Razonamiento cientifico de nivel postgrado (GPQA-Diamond).
- Tool calling / function calling mediante plantilla integrada con bloques tools.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de 262.144 tokens.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico local: el modelo obtiene 88,5 en AIME24 y 83,3 en AIME25, por lo que es adecuado para asistencia en problemas matematicos avanzados ejecutandose integramente en una GPU de consumo mediante IQ4_XS.
- Generacion de codigo asistida en entornos sin conexion: con 69,3 en LiveCodeBench v5 y 67,5 en v6, puede integrarse en editores locales (LM Studio, Jan) para autocompletado y resolucion de problemas de programacion sin enviar codigo a la nube.
- Agentes locales con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones muy largas o procesos multi-paso con tool calling, util para automatizacion de flujos en un unico proceso.
- Asistencia en investigacion cientifica: su 68,4 en GPQA-Diamond lo hace util para experimentacion local con preguntas de nivel postgrado en dominios cientificos.
- Prototipado rapido de pipelines de razonamiento: al caber en 2,4 GB en disco, permite iterar rapido en entornos de desarrollo sin depender de infraestructura de servidor.
- Evaluacion y benchmarking local: el modelo es util para comparar estrategias de cuantizacion (IQ4_XS frente a K-Quants) en tareas de razonamiento, dado que el autor mantiene un repositorio paralelo con Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- Inferencia en dispositivos con GPU de 8 GB: el tamano de pesos comprimido permite desplegar un modelo de razonamiento de 256K de contexto en tarjetas de gama media.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantizacion):

| Modelo | Data | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | no | - | 81,3 | - | 55,2 | 65,8 |
| Qwen3-14B | no | 79,3 | 70,4 | 63,5 | - | 64,0 |
| Qwen3-32B | no | 81,4 | 72,9 | 65,7 | - | 68,4 |
| DeepSeek-R1-0528-Qwen3-8B | no | 86,0 | 76,3 | 60,5 | - | 61,1 |
| GLM-Z1-32B-0414 | no | 80,8 | 63,6 | 59,1 | - | 66,1 |
| GLM-Z1-9B-0414 | no | 76,4 | 56,6 | 51,8 | - | 58,5 |
| Mistral3-3B | no | - | 72,1 | 54,8 | - | 53,4 |
| Mistral3-8B | no | - | 78,7 | 61,6 | - | 66,8 |
| NVIDIA-OpenReasoning-Nemotron-7B | si | 84,7 | 78,2 | 63,9 | - | 61,4 |
| NVIDIA-Nemotron-Ultra-253B | si | 80,8 | 72,5 | 68,1 | - | 76,0 |
| **DASD-4B-Thinking** | si | **88,5** | **83,3** | **69,3** | **67,5** | **68,4** |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB de disco para los pesos IQ4_XS; en VRAM se debe contar con overhead de KV cache, que escala con la longitud de contexto. Para contextos de 256K completa la KV cache puede superar con holgura la decena de GB, aunque con cuantizacion de KV cache se reduce.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti (12-16 GB), RTX 3090 (24 GB), y gamas profesionales A100/H100 para contextos largos o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060/4060 y superiores) para contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y compatible con endpoints de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME25 | LCB v5 | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|---|
| DASD-4B-Thinking (este modelo cuantizado) | 4,02B | 256K | 83,3 | 69,3 | Apache 2.0 | Si (i1-GGUF y K-Quants) |
| Qwen3-4B-Thinking-2507 | ~4B | no disponible | 81,3 | - | Apache 2.0 (Qwen) | Si |
| DeepSeek-R1-0528-Qwen3-8B | ~8B | no disponible | 76,3 | 60,5 | MIT (cubo R1) | Si |
| GLM-Z1-9B-0414 | ~9B | no disponible | 56,6 | 51,8 | no disponible | Si |
| NVIDIA-OpenReasoning-Nemotron-7B | ~7B | no disponible | 78,2 | 63,9 | no disponible | Si |

DASD-4B-Thinking lidera AIME25 y LiveCodeBench v5 pese a ser el de menor tamano del grupo, con ventaja de 2,0 puntos sobre Qwen3-4B-Thinking-2507 en AIME25 y de 5,4 sobre NVIDIA-OpenReasoning-Nemotron-7B en la misma prueba.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 4B, especialmente en dominios fuera del entrenamiento (matematicas, codigo); se recomienda verificacion humana en produccion.
- Limitaciones de contexto o idioma: idiomas soportados no documentados; el rendimiento fuera del ingles y del chino (idioma habitual de Qwen3) es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base declara dependencias de datasets (Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b) cuyas condiciones de licencia no se detallan en la ficha; se recomienda revisarlas antes de un uso comercial amplio.
- La cuantizacion IQ4_XS introduce perdida de precision; para tareas sensibles se recomienda probar las variantes Q6_K o Q8_0 del repositorio hermano ggufvault/DASD-4B-Thinking-GGUF.
- El modo thinking incrementa el consumo de tokens; con ventana de 262K conviene limitar la longitud generada para controlar latencia y coste de KV cache.
- Plantilla ChatML: si no se usa `--jinja` en llama.cpp o la plantilla embebida en Ollama, los bloques de tool calling pueden interpretarse de forma incorrecta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DASD-4B-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Variantes K-Quants: https://huggingface.co/ggufvault/DASD-4B-Thinking-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Llama-Penguin: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset Llama-Penguin-Logprob: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
