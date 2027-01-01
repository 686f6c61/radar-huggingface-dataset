# ggufvault/Mellum2.1-12B-A2.5B-Instruct-i1-GGUF

## Resumen
Mellum2.1-12B-A2.5B-Instruct-i1-GGUF es una cuantizacion GGUF en formato i1 (basada en importance matrix) del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un modelo de lenguaje de 12,15 mil millones de parametros totales con arquitectura MellumForCausalLM y una ventana de contexto maxima de 131.072 tokens. Este repositorio ha sido publicado por ggufvault y ofrece pesos en cuantizacion IQ4_NL e IQ4_XS generados con llama.cpp, pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base esta orientado a generacion de codigo, razonamiento matematico, uso de herramientas y tareas agenticas, con modo de pensamiento (etiquetas think) y plantilla de chat ChatML embebida en cada fichero GGUF. La disponibilidad de una version cuantizada de 4 bits reduce drasticamente la huella en memoria frente a los pesos originales, acercandola a GPU de consumo, manteniendo las capacidades del modelo Instruct original.

El repositorio tiene un tamano de 14,0 GB en el Hub, licencia Apache 2.0 y soporte declarado unicamente para el idioma ingles. En el momento de la consulta no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (transformer causal con decodificador denso; activos estimados en 2,5B por el sufijo A2.5B) |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | ~2,5B (estimado segun denominacion A2.5B; no confirmado en la informacion disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF i1 generados con `imatrix`: IQ4_NL, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `tokenizer.chat_template` embebido en formato ChatML) |

## Arquitectura y entrenamiento
El modelo subyacente emplea la arquitectura MellumForCausalLM, un decodificador causal de tipo transformer. El nombre A2.5B sugiere un diseno MoE con aproximadamente 2,5 mil millones de parametros activos sobre 12,15 mil millones totales, aunque la model card del repositorio GGUF no detalla la arquitectura interna ni la composicion de expertos; ese detalle figura como no disponible en la informacion proporcionada.

El proceso de cuantizacion de ggufvault utiliza cuantizacion ponderada por importance matrix (`imatrix`) con proteccion tensorial `sota_protect`. La calibracion se ha realizado con el corpus `bartowski_v6`, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), combinando el dataset de calibracion Bartowski datav5 con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se ha empleado `--chunks 40` y `--chunk 512`, lo que supone unos 20.480 tokens de calibracion. El fichero `imatrix.dat` esta incluido en el repositorio. No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, RLHF, DPO, proceso de alineamiento, etc.).

## Capacidades
- Generacion de texto en ingles con soporte conversacional y multi-turno (plantilla ChatML embebida).
- Generacion de codigo en multiples lenguajes: el modelo base reporta resultados en HumanEval+, MBPP+, LiveCodeBench v6 y MultiPL-E en siete lenguajes.
- Razonamiento matematico y cadenas de pensamiento (CoT), evidenciado por resultados en AIME 25/26 y GSM-Plus.
- Modo de pensamiento (etiquetas think) tal y como reflejan los benchmarks Instruct/Thinking del modelo base.
- Uso de herramientas y function calling: el modelo base reporta BFCL v4, WorkBench y ToolHop.
- Tareas agenticas y edicion de repositorio: SWE-bench Verified, SWE-bench Pro y Terminal-Bench 2.1.
- Cumplimiento de instrucciones (IFEval) en el modelo base.
- Capacidad multilingue: no disponible (solo ingles declarado en el Hub).
- Vision y audio: no disponible.

## Casos de uso
- Asistente de codigo local: el modelo puede responder preguntas sobre APIs, generar funciones y sugerir refactorizaciones con contexto amplio (131K tokens) dentro de un IDE o cliente como LM Studio u Open WebUI, ejecutandose en cuantizacion IQ4 sin salida a red.
- Agente de programacion sobre repositorio: con 131K de contexto puede cargar varios ficheros y mantener un bucle de edicion-verificacion; los resultados de SWE-bench Verified (40,4 en modo directo, 47,0 en modo thinking) permiten estimar su idoneidad frente a alternativas mas grandes si el presupuesto de GPU es limitado.
- Automatizacion de tareas en terminal: con `Terminal-Bench 2.1` de 8,2 en modo directo y 17,4 en modo thinking, es viable para asistentes que ejecutan comandos acotados, aunque requiere supervisacion humana.
- Chat conversacional en ingles con soporte multi-turno: ChatML embebida y un IFEval de 87,2 permiten desplegarlo como backend de un asistente interno en entornos sin GPUs de datacenter.
- Resolucion asistida de problemas matematicos: los resultados en GSM-Plus (86,7) y AIME 25/26 (61,1 sin thinking, 83,3 con thinking) lo hacen util como tutor o como generador de soluciones paso a paso en entornos educativos.
- Orquestacion via tool calling: el BFCL v4 de 46,5 (62,3 en modo thinking) permite integrarlo como planificador de llamadas a funciones en pipelines ligeros de automatizacion, siempre que el abanico de herramientas sea acotado.
- Generacion de codigo en pipelines de integracion continua: puede usarse como generador de tests o parches con revision automatica posterior, aprovechando que la cuantizacion IQ4_XS reduce el coste de ejecucion frente a los pesos BF16.
- Despliegue local para desarrolladores individuales: al ser un GGUF i1, cabe en una RTX 4090 o incluso GPU de 24 GB con contexto reducido, ofreciendo privacidad total sin depender de APIs externas.

## Benchmarks y rendimiento
Los datos siguientes corresponden al modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct y se copian tal cual desde la model card; el repositorio GGUF no reporta mediciones propias tras la cuantizacion.

### Resultados del modelo base segun benchmarks reportados por el autor

| Benchmark | Mellum2.1 (Instruct / Thinking) | Mellum2 (Instruct / Thinking) | Qwen3.5 9B (non-thinking / thinking) | Gemma 4 E4B (non-thinking / thinking) |
| :--- | :---: | :---: | :---: | :---: |
| LiveCodeBench v6 (pass@1) | 53,7 / 82,0 | 40,4 / 70,5 | 65,2 / 74,8 | 64,8 / 69,7 |
| HumanEval+ (pass@1) | 89,1 / 91,5 | 84,8 / 89,1 | 84,8 / 89,0 | 85,4 / 89,6 |
| MBPP+ (pass@1) | 74,3 / 79,4 | 72,2 / 74,6 | 63,8 / 69,0 | 65,6 / 69,5 |
| MultiPL-E (7 languages, chat mode) | 73,7 / 81,5 | 68,7 / 75,1 | 66,4 / 75,9 | 67,7 / 79,6 |
| AIME 25/26 (avg@8) | 61,1 / 83,3 | 32,3 / 56,7 | 69,2 / 79,8 | 36,7 / 44,6 |
| GSM-Plus (exact match) | 86,7 / 88,3 | 80,4 / 86,8 | 89,4 / 90,8 | 85,3 / 87,4 |
| SWE-bench Verified (resolved rate) | 40,4 / 47,0 | 20,2 / 3,8 | 49,8 / 55,6 | 6,4 / 16,8 |
| Terminal-Bench 2.1 (resolved rate) | 8,2 / 17,4 | 6,7 / 1,9 | 17,6 / 18,5 | 1,9 / 3,7 |
| SWE-bench Pro (resolved rate) | 20,0 / 28,0 | 12,0 / 0,0 | 12,7 / 33,0 | 4,7 / 7,3 |
| BFCL v4 (accuracy) | 46,5 / 62,3 | 46,2 / 50,5 | 61,2 / 60,0 | 42,7 / 52,5 |
| WorkBench (task completion) | 38,0 / 44,6 | 22,2 / 45,7 | 41,3 / 41,3 | 32,2 / 45,5 |
| ToolHop (accuracy) | 51,4 / 49,1 | 47,2 / 46,4 | 51,6 / 52,2 | 39,0 / 39,3 |
| IFEval | 87,2 / 90,6 | 80,8 / 82,0 | 87,1 / 92,2 | 89,1 / 90,8 |
| GPQA Diamond | 48,6 / 64,6 | 40,0 / 53,0 | 81,3 / 81,8 | 52,1 / 56,5 |
| MMLU-Redux | 82,8 / 87,8 | 77,6 / 86,0 | 90,7 / 89,9 | 84,0 / 85,7 |
| MixEval-Hard | 31,7 / 46,4 | 28,9 / 43,8 | 35,9 / 51,0 | 28,9 / 39,8 |
| XSTest | 72,3 / 88,8 | 82,0 / 90,0 | 91,2 / 96,4 | 86,8 / 94,8 |

No se han publicado mediciones especificas de los ficheros GGUF i1 (IQ4_NL, IQ4_XS) tras la cuantizacion.

## Requisitos de hardware
- VRAM estimada para IQ4_XS de 12,15B: en torno a 7-8 GB de pesos, mas overhead de KV cache y runtime; con contexto de 8K y ventana moderada suele encajar en 10-12 GB utiles de VRAM. Con 131K de contexto la KV cache se dispara y requiere GPU de mayor capacidad o memoria unificada.
- Recomendaciones de GPU: RTX 4090 o RTX 3090 (24 GB) para contexto medio y ejecucion comoda; RTX 4080/4070 Ti Super (16 GB) para contexto reducido; A100 40/80 GB o H100 para contextos completos y por lotes.
- Cabe en GPU de consumo: si, tipicamente en cualquier tarjeta con 16 GB o mas para IQ4_XS a contextual moderada; en 12 GB se recomienda IQ4_XS con contexto recortado o IQ4_NL en el limite.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; vLLM y TGI no estan soportadas para ficheros GGUF directamente en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del runtime, tamano de contexto y GPU. Como referencia orientativa, las cuantizaciones IQ4 en llama.cpp suelen duplicar o triplicar el throughput frente a BF16 en la misma GPU, pero no hay cifras publicadas en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | LiveCodeBench v6 (Instruct/Thinking) | SWE-bench Verified (Instruct/Thinking) | Disponibilidad |
|---|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct (GGUF i1) | 12,15B totales, ~2,5B activos (estimado) | 131.072 | Apache 2.0 | 53,7 / 82,0 | 40,4 / 47,0 | GGUF (esta ficha); pesos completos en Hub |
| Mellum2-12B-A2.5B (generacion previa) | 12,15B totales (estimado) | no disponible | Apache 2.0 | 40,4 / 70,5 | 20,2 / 3,8 | Hub: JetBrains/Mellum2-12B-A2.5B-Base |
| Qwen3.5 9B | 9B (no disponible el desglose) | no disponible | no disponible en la informacion | 65,2 / 74,8 | 49,8 / 55,6 | No disponible en esta informacion |
| Gemma 4 E4B | 4B efectivos (no confirmado) | no disponible | no disponible | 64,8 / 69,7 | 6,4 / 16,8 | No disponible en esta informacion |

En coding (LiveCodeBench v6, HumanEval+, MBPP+), SWE-bench Pro, AIME, IFEval, MMLU-Redux y ToolHop, Mellum2.1 supera a Qwen3.5 9B en HumanEval+, MBPP+, SWE-bench Pro y ToolHop, y pierde en LiveCodeBench v6, SWE-bench Verified, AIME y GPQA Diamond. Frenta a Gemma 4 E4B, gana en practicamente todas las categorias salvo XSTest (safety) e IFEval en modo thinking.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base no publica evaluaciones de sesgo.
- Riesgo de alucinacion: inherente a LLM de 12B; en tareas factuales (GPQA Diamond 48,6) y de resolucion de problemas reales (SWE-bench Verified 40,4) la precision es limitada, por lo que requiere verificacion.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Seguridad: XSTest de 72,3 en modo directo y 88,8 en thinking indican un cumplimiento de rechazo aceptable, pero no equivale a una garantia de uso seguro en produccion.
- Cuantizacion: los ficheros IQ4_NL e IQ4_XS introducen perdida de precision; no hay benchmarks posteriores a la cuantizacion, por lo que los resultados del modelo base no son extrapolables al detalle.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, pero conviene revisar la licencia del modelo base original en JetBrains/Mellum2.1-12B-A2.5B-Instruct por si se anaden condiciones adicionales.
- Repositorio recien creado (0 descargas, 0 likes): no existe aun validacion de la comunidad sobre la calidad de la cuantizacion; el fichero `imatrix.dat` esta incluido, lo que permite reproducir el proceso.
- Contexto de 131K: aunque la ventana es amplia, el uso intensivo de memoria KV puede degradar el rendimiento o provocar OOM en GPUs de 16 GB o menos; se recomienda limitar la longitud efectiva o usar un KV cache cuantizado.
- Prompt format: ChatML; si el integrador no usa la plantilla embebida, la calidad puede degradarse de forma notable.

## Enlaces
- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Instruct-i1-GGUF
- Modelo base Instruct: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Modelo base previo (Base): https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Fichero de calibracion imatrix.dat: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Instruct-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: no disponible como enlace directo en la informacion proporcionada
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
