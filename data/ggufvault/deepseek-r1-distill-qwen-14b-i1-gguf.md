# ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF

## Resumen

`ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B`, publicado por el usuario ggufvault. Se trata de una destilación de DeepSeek-R1 sobre la base Qwen2 de 14.770 millones de parámetros, orientada a razonamiento de cadena de pensamiento (CoT) intensivo en tokens, matematicas y codigo. El repositorio no contiene entrenamiento nuevo: su valor es la cuantizacion con metodo iMatrix (`IQ4_NL`, `IQ4_XS`) lista para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha es practica: permite ejecutar un modelo de razonamiento de ~14.800 millones de parametros en una unica GPU de consumo con calidad cercana a cuantizaciones de 4 bits, gracias a la proteccion de tensores de salida y embedding en `Q8_0` y a una calibracion hibrida que combina chat, tool calling, codigo y CoT. La ventana de contexto declarada por el autor es de 131.072 tokens, con plantilla ChatML heredada del modelo base.

El modelo razona mediante etiquetas think, es decir, genera un bloque interno de deliberacion antes de responder. Esto implica respuestas mas largas y mayor consumo de tokens por peticion, pero mejora notablemente el rendimiento en problemas matematicos y de programacion competitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder causal denso) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) declarados por el autor |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (metodo iMatrix, con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del base model en el repo original) |
| Tamano del repositorio | 18,2 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con `--jinja` |
| Parametros de muestreo por defecto | temperature=0.6, top_p=0.95 |
| Corpus de calibracion | bartowski_v6 (chat + tools + codigo + CoT) |
| Runtime soportado | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo base `DeepSeek-R1-Distill-Qwen-14B` es un transformer causal denso de la familia Qwen2, con 14,77B de parametros, fine-tuneado por DeepSeek a partir de Qwen2.5-14B mediante destilacion de trazas de razonamiento producidas por el modelo de la familia DeepSeek-R1. La model card del repo cuantizado no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset de destilacion; indica unicamente que se trata de una destilacion del R1 sobre Qwen2.

La cuantizacion aplicada aqui es de tipo iMatrix (importancia de tensores derivada de una matriz de calibracion) con perfil `sota_protect`, que mantiene los tensores de salida y embedding en `Q8_0` para reducir perdida de calidad. El corpus de calibracion es `bartowski_v6`, una mezcla estratificada que incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los dos niveles publicados son `IQ4_NL` y `IQ4_XS`; para cuantizaciones K-quant estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) el autor remite a un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento de cadena de pensamiento explicito mediante etiquetas think, con respuestas que separan deliberacion interna y salida final.
- Razonamiento matematico y aritmetico (GSM8K, MATH-500, AIME).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench, Codeforces).
- Soporte de tool calling / function calling segun la model card (plantilla `--jinja`, calibracion con datos de herramientas).
- Capacidades de agente y razonamiento multi-paso habilitadas por el modo thinking.
- Ajuste a instrucciones y prompts estrictos, segun los datos del modelo base.
- No hay capacidades de vision, audio ni multimodal en la informacion disponible.

## Casos de uso

- **Tutoria matematica paso a paso**: el modelo separa deliberacion y respuesta final con etiquetas think, lo que permite mostrar el procedimiento al estudiante o solo el resultado. Adecuado para problemas de nivel olimpiada y calculo.
- **Asistente de codigo en IDE local**: integrado en llama.cpp o Ollama, resuelve preguntas de programacion y depuracion sin enviar codigo a la nube, gracias a la licencia MIT y a los pesos GGUF ejecutables en GPU de consumo.
- **Generacion de tests unitarios y refactorizacion**: el modelo puede generar codigo en multiples lenguajes y razonar sobre contratos de funciones. Uso realista en pipelines de revision previa de PRs.
- **Agentes con tool calling en flujos de automatizacion**: con la plantilla ChatML lista para `--jinja` y la calibracion con datos de herramientas, puede invocar funciones definidas por el desarrollador en asistentes tipo Open WebUI.
- **Resolucion de problemas de programacion competitiva offline**: para estudiantes o entrenadores que necesitan un modelo de razonamiento sin dependencia de API.
- **Analisis de documentos largos**: la ventana declarada de 131K tokens permite cargar contratos, informes o bases de codigo medianas en una sola peticion, aunque la latencia crece con la longitud.
- **Soporte tecnico con razonamiento**: el modelo justifica sus respuestas antes de emitir el texto final, util en respuestas a tickets tecnicos donde se requiere verificar el razonamiento.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden a la tabla comparativa del modelo base DeepSeek-R1 y modelos de frontera, no al conjunto directo de benchmarks del distill 14B. Los valores del modelo destilado de 14B no figuran de forma integra en la informacion disponible. La model card reproduce la tabla de DeepSeek-R1 para contexto:

| Categoria | Benchmark | DeepSeek-R1 (671B MoE) | OpenAI o1-1217 | Claude-3.5-Sonnet-1022 |
|---|---|---|---|---|
| Ingles | MMLU (Pass@1) | 90,8 | 91,8 | 88,3 |
| Ingles | MMLU-Pro (EM) | 84,0 | no disponible | 78,0 |
| Ingles | DROP (F1) | 92,2 | 90,2 | 88,3 |
| Ingles | GPQA-Diamond (Pass@1) | 71,5 | 75,7 | 65,0 |
| Codigo | LiveCodeBench (Pass@1-CoT) | 65,9 | 63,4 | 33,8 |
| Codigo | Codeforces (percentil) | 96,3 | 96,6 | 20,3 |
| Matematicas | AIME 2024 (Pass@1) | 79,8 | 79,2 | 16,0 |
| Matematicas | MATH-500 (Pass@1) | 97,3 | 96,4 | 78,3 |
| Chino | C-Eval (EM) | 91,8 | no disponible | 76,7 |

No se han publicado resultados de benchmarks del modelo cuantizado `IQ4_NL`/`IQ4_XS` en la informacion disponible. La evaluacion cuantitativa del efecto de la cuantizacion sobre el destilado de 14B no esta disponible; se recomienda validar en propio conjunto de tareas antes de desplegar en produccion.

## Requisitos de hardware

- **VRAM estimada**: para una cuantizacion `IQ4_XS`/`IQ4_NL` de 14,77B, el peso de los pesos ronda los 8-9 GB (el repo agrega 18,2 GB porque incluye multiples archivos). Con KV cache de 8K-32K y overhead de llama.cpp se recomienda al menos 10-12 GB de VRAM.
- **GPU recomendadas**: RTX 4070 Ti / RTX 4080 / RTX 4090 (16-24 GB) para pesos mas KV cache comodos; A10G, L4, A100 40/80GB, H100 para servicios concurrentes y ventanas de contexto largas.
- **Cabe en consumer GPU**: si en GPUs de 12 GB con contexto corto y cuantizacion IQ4_XS, y con holgura en 16 GB o mas. En 8 GB no es recomendable salvo con cuantizaciones adicionales mas agresivas no publicadas aqui.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles GGUF. El repo se declara `endpoints_compatible`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El modo thinking genera tokens adicionales en el bloque interno, por lo que la latencia esperada es notoriamente mayor que la de un modelo instruct estandar del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato cuantizado | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-i1-GGUF (esta ficha) | 14,77B | 131.072 | MIT | GGUF iMatrix IQ4_NL/IQ4_XS | no disponible para el quant; base en tabla de R1 | Hugging Face, llama.cpp/Ollama/LM Studio |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77B | no disponible en esta ficha | MIT | safetensors | tabla del modelo base en model card | Hugging Face |
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF (K-quants) | 14,77B | 131.072 | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | mismo modelo, cuantizacion estandar | Hugging Face |
| DeepSeek-R1 (MoE) | 671B (37B activos) | no disponible | MIT (segun datos del repo) | no disponible | tabla de benchmarks superior a este 14B | Hugging Face |

La comparativa directa con otros destilados de 14B (Llama 3/3.1 14B distill, Qwen2.5-Math, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no se documentan analisis de sesgos en la model card. Hereda sesgos de Qwen2 y de los datos de destilacion de DeepSeek-R1.
- **Alucinacion**: los modelos de razonamiento tipo R1 pueden producir cadenas de pensamiento plausibles pero incorrectas; no se proporcionan tasas medidas para este quant.
- **Idiomas**: no se listan idiomas soportados en la model card. Los datos de R1 sugieren buen rendimiento en ingles y chino; el rendimiento en castellano puede variar y debe evaluarse.
- **Licencia**: MIT, lo que permite uso comercial, modificacion y redistribucion con atribucion. Aun asi, conviene revisar los terminos de la licencia base Qwen2 y cualquier restriccion del autor del modelo destilado.
- **Cuantizacion**: la cuantizacion IQ4_NL/IQ4_XS introduce degradacion respecto al safetensors original; el efecto no esta medido publicamente en este repo.
- **Etiquetas think**: el modelo genera tokens de deliberacion: los clientes deben filtrar o presentar correctamente el bloque interno y contar con presupuesto de tokens extra.
- **Plantilla**: se requiere ChatML y, para tool calling, `--jinja` en llama.cpp; sin estas piezas el comportamiento puede degradarse.
- **Ventana de contexto**: los 131K tokens son declarados por el autor; en cuantizaciones de 4 bits con llama.cpp la memoria KV crece linealmente y el throughput cae en ventanas muy largas.
- **Produccion**: validar sobre tareas propias antes de desplegar; el modelo base no tiene benchmarks publicados especificos para la version destilada de 14B en esta ficha.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Variante con K-quants del mismo autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del base model: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B/resolve/main/figures/benchmark.jpg
- Logo/assets de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
