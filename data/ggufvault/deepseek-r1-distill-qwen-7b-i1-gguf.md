# ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-i1-GGUF es una reedición cuantizada en formato GGUF del modelo destilado DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario ggufvault. El modelo base es una destilación de DeepSeek-R1 sobre la arquitectura Qwen2 (Qwen2ForCausalLM) de DeepSeek AI, con 7.615.616.512 parametros y una ventana de contexto maxima de 131.072 tokens. Esta version i1-GGUF emplea cuantizaciones no lineales IQ4_NL e IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, pensadas para reducir el espacio en disco manteniendo calidad suficiente para uso local.

El problema que resuelve es la ejecucion de un modelo de razonamiento de 7.6B en hardware de consumo: los pesos originales en safetensors no caben comodamente en GPU de gama media-alta, mientras que estas cuantizaciones IQ permiten ejecutarlo con llama.cpp, Ollama, LM Studio, Jan o Open WebUI, tanto en CPU como en GPU. El repositorio, con 9.6 GB de tamano, se publico el 21 de diciembre de 2026 y ha registrado 3.193 descargas.

Es relevante porque combina la cadena de razonamiento de R1 (etiquetas think dentro del ChatML heredado del base) con un modelo de 7.6B ejecutable en local, licencia MIT y una plantilla de chat lista para usar con `--jinja`. La calibracion de las matrices de cuantizacion se ha realizado con el corpus bartowski_v6 hybrid, compuesto por chat multi-turno, tool calling, CoT matematica y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformers, transformer decoder-only con RoPE) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con proteccion de embedding y output en Q8_0); los K-quants estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | no disponibles (el modelo base es multilingue; DeepSeek reporta chino e ingles en sus benchmarks, pero la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), copiada del base, 2.090 caracteres, compatible con `--jinja` |
| Metodo de cuantizacion | IQ no lineal con perfil tensor-protected (`sota_protect`, corpus `bartowski_v6`) |
| Defaults de muestreo | temperature=0.6, top_p=0.95 |
| Libreria | transformers (con runtime llama.cpp/Ollama/LM Studio/Jan/Open WebUI) |
| Tamano del repositorio | 9,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un distilled checkpoint: DeepSeek-R1 destilado sobre Qwen2, concretamente la variante de 7,6B bajo `Qwen2ForCausalLM`. La arquitectura es un transformer decoder-only autocausal con RoPE, ventana de contexto extendida hasta 131.072 tokens y una plantilla ChatML preparada para razonamiento con etiquetas think. El repositorio no documenta el volumen exacto de tokens de preentrenamiento del checkpoint destilado ni la composicion del dataset original de destilacion: esa informacion no disponible en la model card.

Lo especifico de esta reedicion es la cuantizacion. ggufvault ha generado los ficheros mediante llama.cpp partiendo del checkpoint original, aplicando cuantizacion entropica no lineal IQ4_NL e IQ4_XS con matrices de importancia (imatrix) calibradas sobre un corpus sintetico mixto: `bartowski_v6` combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5` (chat), `openai/gsm8k` (matematicas CoT) y `iamtarun/python_code_instructions_18k_alpaca` (codigo). Ademas se protegen las capas de embedding y la capa de salida con Q8_0, un detalle habitual en cuantizaciones modernas para preservar la fidelidad de la distribucion de tokens, y se aplica un perfil `sota_protect` sobre las copias residuales. No se documentan etapas de RLHF, DPO o SFT adicionales propias de esta reedicion; el entrenamiento corresponde integramente al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento en cadena de pensamiento (chain-of-thought) mediante etiquetas think: el modelo expone su traza de razonamiento antes de la respuesta final.
- Resolucion de problemas matematicos y de competicion, con el heredado del modelo base destilado de R1.
- Generacion y comprension de codigo (Python, C++, entre otros), con soporte para tareas tipo LiveCodeBench y Codeforces.
- Cumplimiento de instrucciones y formato de salida, segun los datos de IF-Eval del modelo base.
- Soporte de tool calling y function calling gracias a la calibracion con datos de herramientas y a la plantilla ChatML del base.
- Capacidad de agentes y razonamiento multi-paso, al mantener trazas de pensamiento internas.
- Capacidad multilingue heredada del base (ingles y chino documentados en los benchmarks de DeepSeek R1), aunque la model card de esta cuantizacion no enumera idiomas.
- Compatible con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de razonamiento en portatil o workstation con GPU de consumo: ejecutando la cuantizacion IQ4_XS via Ollama o LM Studio, el modelo puede usar toda la ventana de 131.072 tokens para conversaciones muy largas con documentos extensos sin salir del ordenador.
- Generacion asistida de codigo en un editor o CLI: el modelo destilado de R1 rinde especialmente bien en tareas de programacion competitiva y refactorizacion guiada, y su ChatML con tool calling permite integrarlo en flujos de tipo copiloto.
- Atencion al cliente automatizada en sectores con informacion sensible: al ejecutarse 100% en local y bajo licencia MIT, evita enviar conversaciones a APIs de terceros y cumple requisitos de soberania de datos.
- Tutor de matematicas: el formato think permite mostrar el razonamiento paso a paso al estudiante, y las cifras del modelo base destilado en AIME y MATH-500 son competitivas para un 7,6B.
- Pipeline de evaluacion offline y generacion de datasets sinteticos: con llama.cpp en un servidor con CPU potente o una unica GPU, se pueden generar miles de respuestas CoT para destilar modelos menores o construir conjuntos de entrenamiento.
- Agente de herramientas en automatizacion personal o de pyme: la combinacion de function calling y razonamiento multi-paso permite encadenar consultas a APIs (calendario, correo, bases de datos) en un entorno sin dependencia de nube.
- Analisis de documentos largos (informes tecnicos, expedientes): la ventana de 128K es suficiente para cargar manuales enteros y pedir resumenes o extraccion estructurada.

## Benchmarks y rendimiento

La model card recoge, copiadas del modelo base, las cifras de DeepSeek R1 completo (no de este checkpoint destilado ni de la cuantizacion). No se han publicado resultados de benchmarks especificos del modelo destilado de 7,6B ni de las cuantizaciones IQ4_NL/IQ4_XS en la informacion disponible; se reproduce la tabla de referencia del autor del modelo base para dar contexto de la familia.

| Categoria | Benchmark | DeepSeek R1 | GPT-4o 0513 | Claude 3.5 Sonnet | o1-mini |
|---|---|---|---|---|---|
| Ingles | MMLU (Pass@1) | 90,8 | 87,2 | 88,3 | 85,2 |
| Ingles | MMLU-Redux (EM) | 92,9 | 88,0 | 88,9 | 86,7 |
| Ingles | MMLU-Pro (EM) | 84,0 | 72,6 | 78,0 | 80,3 |
| Ingles | DROP (3-shot F1) | 92,2 | 83,7 | 88,3 | 83,9 |
| Ingles | IF-Eval (Prompt Strict) | 83,3 | 84,3 | 86,5 | 84,8 |
| Ingles | GPQA-Diamond (Pass@1) | 71,5 | 49,9 | 65,0 | 60,0 |
| Ingles | FRAMES (Acc.) | 82,5 | 80,5 | 72,5 | 76,9 |
| Codigo | LiveCodeBench (Pass@1-CoT) | 65,9 | 34,2 | 33,8 | 53,8 |
| Codigo | Codeforces (percentil) | 96,3 | 23,6 | 20,3 | 93,4 |
| Codigo | Codeforces (rating) | 2029 | 759 | 717 | 1820 |
| Codigo | SWE Verified (resueltos) | 49,2 | 38,8 | 50,8 | 41,6 |
| Codigo | Aider-Polyglot (Acc.) | 53,3 | 16,0 | 45,3 | 32,9 |
| Matematicas | AIME 2024 (Pass@1) | 79,8 | 9,3 | 16,0 | 63,6 |
| Matematicas | MATH-500 (Pass@1) | 97,3 | 74,6 | 78,3 | 90,0 |
| Matematicas | CNMO 2024 (Pass@1) | 78,8 | 10,8 | 13,1 | 67,6 |
| Chino | CLUEWSC (EM) | 92,8 | 87,9 | 85,4 | 89,9 |
| Chino | C-Eval (EM) | 91,8 | 76,0 | 76,7 | 68,9 |
| Chino | C-SimpleQA (Correct) | 63,7 | 58,7 | 55,4 | 40,3 |

Advertencia: estas cifras corresponden a DeepSeek R1 completo (671B, MoE) y no deben extrapolarse al destilado Qwen-7B ni a esta cuantizacion IQ4. La model card cita ademas una tabla parcial del modelo destilado (AIME 2024, MATH-500, GPQA Diamond, LiveCodeBench, Codeforces) que esta truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_XS e IQ4_NL: aproximadamente 4,5-5,5 GB para el modelo en si (7,6B a ~4,5-5 bits efectivos con embeddings Q8_0), mas 1-2 GB para el contexto KV segun longitud; con 8.192 tokens de contexto cabe en tarjetas de 8 GB.
- Contexto muy largo (128K): la cache KV en fp16 requiere del orden de 16-32 GB adicionales segun configuracion; con cuantizacion de KV (`--cache-type-k q8_0 --cache-type-v q8_0`) baja sustancialmente, pero conviene disponer de GPU de 24 GB o mas para ventanas muy grandes.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 (mas que suficiente) para IQ4; en servidor, A10G/L4/A100/H100 para despliegues concurridos. Tambien es viable en Apple Silicon con 16 GB unificados o superiores.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y equivalentes; en tarjetas de 6-8 GB conviene reducir contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas listadas en la model card); tambien puede desplegarse con servidores compatibles con GGUF como llama-cpp-server. vLLM o TGI no soportan GGUF de forma general; para esos runners hay que usar el safetensors original.
- Latencia y throughput: no disponibles en la informacion proporcionada. A modo orientativo, un 7,6B IQ4 en RTX 4090 suele alcanzar decenas de tokens por segundo, pero al ser un modelo con razonamiento CoT las respuestas pueden ser muy largas debido a la traza think.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-i1-GGUF (este) | 7,62B | 131.072 | GGUF, IQ4_NL/IQ4_XS | MIT | Hub (ggufvault) |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7,62B | 131.072 | safetensors, bf16/fp16 | MIT | Hub (deepseek-ai) |
| ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF | 7,62B | 131.072 | GGUF, K-quants Q4_K_M..Q8_0 | MIT | Hub (ggufvault) |
| DeepSeek-R1-Distill-Llama-8B | ~8,0B | 131.072 | safetensors + GGUF de terceros | MIT (Llama license para el base) | Hub (deepseek-ai) |

El modelo destilado Qwen-7B presenta como principal alternativa su propia version sin cuantizar (necesita mucha mas VRAM, ~15 GB en bf16) y su hermana cuantizada con K-quants estandar, mas rapida de desplegar pero con menos compresion. Frente al destilado sobre Llama-8B, el Qwen-7B tiende a un mejor rendimiento multilingue y en codigo, aunque no hay resultados directos publicados en la informacion disponible para comparar cabeza a cabeza.

## Limitaciones y advertencias

- No se han publicado benchmarks del checkpoint destilado de 7,6B ni de la cuantizacion IQ4 en la model card; las cifras de la tabla de la card son del R1 completo y no son representativas de este fichero.
- La cuantizacion IQ4 introduce ruido en los pesos; en modelos con razonamiento CoT largos el efecto puede acumularse en cadenas de pensamiento muy extensas, y la calidad efectiva puede degradarse respecto a bf16.
- La model card no declara lista de idiomas soportados; el modelo base esta orientado a ingles y chino, y su rendimiento en castellano no esta documentado.
- El modelo base renuncia a un system prompt en el estilo habitual de pensamiento: la forma recomendada de induccirlo es con la plantilla ChatML del base (etiquetas think). Un uso incorrecto de la plantilla produce respuestas normales o incoherentes.
- Riesgo de alucinacion en tareas factuales (el modelo base es conocido por ello): se recomienda verificar salidas en dominios de alta precision.
- Aunque la licencia del repositorio es MIT, la licencia efectiva del checkpoint base es tambien MIT segun la model card; verifica siempre la licencia del base y de los datasets de destilacion antes de uso comercial.
- La biblioteca declarada es `transformers`, pero los ficheros son GGUF; para utilizarlos hay que hacerlo con llama.cpp, Ollama, LM Studio o runtimes compatibles, no con `transformers` puro.
- El repositorio tiene tamano 9,6 GB; descargarlo requiere espacio en disco y ancho de banda considerables.
- No incluye vision, audio ni capacidades multimodales: es un modelo exclusivamente de texto.

## Enlaces

- Repositorio en Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio con K-quants estandar del mismo autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de DeepSeek V2/V3 (figuras citadas en la model card): https://github.com/deepseek-ai/DeepSeek-V2
