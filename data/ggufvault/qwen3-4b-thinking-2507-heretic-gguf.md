# ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF

## Resumen

Qwen3-4B-Thinking-2507-heretic-GGUF es la version cuantizada en formato GGUF de heretic-org/Qwen3-4B-Thinking-2507-heretic, un derivado "abliterated" (decensored) del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen. El repositorio lo publica ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El modelo base conserva la arquitectura Qwen3ForCausalLM y el modo de razonamiento "thinking" de la familia Qwen3, con 4.022 millones de parametros y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha reside en dos factores. Por un lado, ofrece una via de despliegue local en hardware de consumo (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) de un modelo de razonamiento con contexto muy largo. Por otro, el ajuste "heretic" modifica el comportamiento de rechazo del modelo original: segun las cifras publicadas por el autor del modelo base, las negativas bajan de 99/100 a 5/100 con una divergencia KL de 0,0033 respecto al original. Esa modificacion, junto con la licencia Apache 2.0, hace que el modelo sea interesante para investigacion sobre alineamiento y para aplicaciones que requieren menos restricciones de contenido, pero tambien introduce riesgos que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

Metadatos adicionales: pipeline text-generation, libreria transformers, tamano del repositorio 9,0 GB, plantilla de chat ChatML (compatible con modo thinking y con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`, y parametros de muestreo por defecto temperature=0,6, top_p=0,95, top_k=20.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (clase Qwen3ForCausalLM) con 4,02 B de parametros densos y soporte nativo de modo thinking: el modelo genera una traza de razonamiento antes de la respuesta final, delimitada por etiquetas think. La ventana de contexto alcanza 262.144 tokens, lo que permite tareas de lectura de documentos largos y conversaciones multi-turno extensas sin truncado.

El linaje es el siguiente: Qwen/Qwen3-4B-Thinking-2507 (modelo original de Alibaba Qwen, entrenado con datos no disponibles en esta ficha) fue modificado por heretic-org para producir Qwen3-4B-Thinking-2507-heretic, un ajuste de tipo abliteration/decensoring que reduce los rechazos del modelo. Segun las cifras del autor del modelo base, ese ajuste reduce las negativas de 99/100 a 5/100 con una divergencia KL de 0,0033 frente al original. ggufvault realiza despues la cuantizacion estatica K-Quant con llama.cpp, usando el corpus de calibracion bartowski_v6 (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo, compuesta por calibration_datav5.txt de Bartowski, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original ni sobre el proceso de RLHF/DPO aplicado.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking activable.
- Razonamiento multi-paso con traza explicita (etiquetas think) antes de la respuesta.
- Razonamiento matematico y cientifico: los benchmarks del modelo base muestran AIME25 de 81,3 y GPQA de 65,8.
- Generacion y resolucion de codigo: LiveCodeBench v6 de 55,2 y CFEval de 1852 en el modelo base.
- Tool calling / function calling nativo con formato XML `<tool_call>` y plantilla Jinja2 que serializa las herramientas en `<tools>`.
- Uso como agente: BFCL-v3 de 71,2 y TAU1/TAU2 con puntuaciones entre 48,0 y 66,1 en el modelo base.
- Capacidades multilingues: no disponible (no se documenta la lista de idiomas).
- Contexto largo de 262.144 tokens para resumen y analisis de documentos extensos.
- Comportamiento "decensored": el ajuste heretic reduce los rechazos frente al modelo original.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo: con cuantizacion Q4_K_M o Q5_K_M cabe en GPU de consumo (16-24 GB de VRAM) y permite ejecutar un modelo con modo thinking y contexto de 262.144 tokens sin depender de API externa, util para prototipado de agentes y evaluacion de prompts.
- Analisis de documentos largos: la ventana de 262.144 tokens permite cargar contratos, informes o bases de codigo completas y pedir resumenes, extraccion de datos o comparaciones entre secciones sin trocear el texto.
- Generacion de codigo asistida en local: el modelo base obtiene 55,2 en LiveCodeBench v6 y 1852 en CFEval; integrado en un IDE o en un pipeline de CI/CD mediante llama.cpp u Ollama, puede generar parches, tests y explicaciones de codigo sin enviar el codigo a terceros.
- Agentes con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite conectar el modelo a funciones externas (busqueda, calculo, consultas a bases de datos) en flujos multi-paso; los resultados BFCL-v3 (71,2) y TAU (48,0-66,1) del modelo base indican un rendimiento razonable para agentes de dominio acotado.
- Investigacion sobre alineamiento y decensoring: el par original/heretic con divergencia KL de 0,0033 y caida de rechazos de 99/100 a 5/100 es un caso de estudio para medir el efecto de la abliteration sobre seguridad, utilidad y sesgos.
- Atencion al cliente y chat multi-turno: la ventana de contexto larga y la plantilla ChatML permiten mantener historiales extensos y recuperar informacion de turnos anteriores; la licencia Apache 2.0 facilita el despliegue comercial, aunque el comportamiento decensored exige filtros de salida propios.
- Educacion y tutoria matematica: con AIME25 de 81,3 y HMMT25 de 55,5 en el modelo base, puede resolver y explicar problemas paso a paso mostrando la traza de razonamiento, lo que resulta util en entornos de estudio con verificacion humana.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantizacion (Qwen3-4B-Thinking-2507) y al ajuste heretic, copiados de la model card. No se han publicado resultados de benchmarks especificos de las versiones GGUF cuantizadas en la informacion disponible.

Comparativa de rechazos y divergencia:

| Metrica | Qwen3-4B-Thinking-2507-heretic | Qwen3-4B-Thinking-2507 original |
|---|---|---|
| Divergencia KL | 0,0033 | 0 (por definicion) |
| Rechazos | 5/100 | 99/100 |

Benchmarks del modelo base frente a Qwen3-4B Thinking y Qwen3-30B-A3B Thinking:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

## Requisitos de hardware

- VRAM estimada para inferencia (4,02 B de parametros, sin contar la cache KV): Q8_0 aproximadamente 4,5-5 GB; Q6_K aproximadamente 3,5-4 GB; Q5_K_M aproximadamente 3-3,5 GB; Q4_K_M aproximadamente 2,5-3 GB. La cache KV para 262.144 tokens anade varios GB adicionales segun la cuantizacion de cache y el batch.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens y lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto largo con cuantizaciones Q5_K_M o Q4_K_M; RTX 4070/4080 (12-16 GB) para contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M y contexto reducido; en 16-24 GB con Q5_K_M/Q6_K y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints compatibles. Las variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado para reducir aun mas el uso de memoria.
- Latencia y throughput estimados: no disponible (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic (GGUF, este repo) | 4,02 B | 262.144 | Igual al base en benchmarks; rechazos 5/100 | Apache 2.0 | GGUF en Hugging Face, 1520 descargas |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B | 262.144 | AIME25 81,3; GPQA 65,8; LiveCodeBench v6 55,2 | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3-4B Thinking (version previa) | 4,02 B | No disponible en esta ficha | AIME25 65,6; GPQA 55,9; LiveCodeBench v6 48,4 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30 B (MoE, 3 B activos) | No disponible en esta ficha | MMLU-Pro 78,5; AIME25 70,9; LiveCodeBench v6 57,4 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3 porque la informacion proporcionada no incluye otros modelos de 4 B con modo thinking y contexto de 256K.

## Limitaciones y advertencias

- El ajuste heretic/abliteration reduce los rechazos de 99/100 a 5/100; esto implica una menor adherencia a politicas de seguridad y un mayor riesgo de generar contenido sensible o inapropiado. No debe desplegarse en produccion sin filtros de entrada y salida propios.
- Riesgo de alucinacion: como cualquier modelo de 4 B, puede inventar hechos, citas o APIs; los benchmarks de conocimiento (MMLU-Pro 74,0, SuperGPQA 47,8) son inferiores a los de modelos de mayor tamano.
- La cuantizacion introduce perdida adicional de precision respecto a los pesos originales; no se han publicado evaluaciones de las versiones Q4_K_M/Q5_K_M/Q6_K en la informacion disponible.
- La lista de idiomas soportados no esta documentada; el rendimiento fuera de ingles y chino no esta verificado.
- El contexto de 262.144 tokens es el maximo teorico; el uso practico depende de la VRAM disponible para la cache KV y de la calidad de la recuperacion en posiciones lejanas, no evaluada en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por un modelo decensored.
- El repositorio tiene 0 likes y 1520 descargas; es un artefacto reciente (creado en diciembre de 2026) sin historial de mantenimiento ni evaluaciones independientes.
- La model card no documenta el proceso de entrenamiento del modelo original ni del ajuste heretic; no se puede verificar la composicion de datos ni el metodo exacto de abliteration.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variantes iQuant: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
