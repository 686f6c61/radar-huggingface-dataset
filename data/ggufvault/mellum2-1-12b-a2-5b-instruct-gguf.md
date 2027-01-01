# ggufvault/Mellum2.1-12B-A2.5B-Instruct-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 12.150 millones de parametros totales y aproximadamente 2.500 millones de parametros activos, disenado para generacion de texto conversacional, codigo y razonamiento en un unico modelo de proposito general.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 12B con contexto de 128K en hardware local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter. El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido orientado a chat, tool calling, codigo y chain-of-thought.

Al estar basado en un modelo con licencia Apache 2.0, el uso comercial esta permitido sin restricciones significativas, lo que lo convierte en una opcion practica para despliegues en produccion con requisitos de privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MellumForCausalLM (MoE, inferido por el patron de parametros A2.5B) |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | 2,5B (segun nomenclatura A2.5B del modelo base) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors via JetBrains) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MellumForCausalLM, una implementacion de tipo Mixture of Experts con 12,15B parametros totales y 2,5B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El contexto maximo es de 131.072 tokens y utiliza plantilla de chat ChatML compatible con el flag `--jinja` de llama.cpp. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Las cuantizaciones de este repositorio se generaron con llama.cpp mediante conversion estatica K-Quant y calibracion con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), que combina Bartowski `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, tool calling, razonamiento matematico y codigo. Existe ademas un repositorio hermano con cuantizaciones ponderadas iMatrix (`ggufvault/Mellum2.1-12B-A2.5B-Instruct-i1-GGUF`).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Generacion y comprension de codigo en multiples lenguajes (MultiPL-E evaluado en 7 lenguajes).
- Razonamiento matematico y resolucion de problemas (AIME, GSM-Plus).
- Razonamiento agente multi-paso y resolucion de tareas de ingenieria de software (SWE-bench Verified, Terminal-Bench).
- Soporte de tool calling y function calling, con formato de herramientas definido en el prompt del sistema.
- Modo de razonamiento extendido (thinking): el modelo base reporta puntuaciones separadas para modo Instruct y modo Thinking.
- Cumplimiento de instrucciones (IFEval) y capacidades de conocimiento general (MMLU-Redux, GPQA Diamond).
- Capacidades de seguridad y rechazo evaluadas con XSTest.

## Casos de uso

- Asistente de programacion local: gracias a sus 128K tokens de contexto y a los resultados en HumanEval+ (89,1) y MBPP+ (74,3), puede gestionar conversaciones largas sobre bases de codigo completas sin salir de la maquina del desarrollador.
- Generacion de codigo en pipelines CI/CD: el soporte de tool calling y la plantilla ChatML permiten integrarlo en flujos automatizados de revision o generacion de parches mediante llama.cpp o un servidor compatible con la API de OpenAI.
- Atencion al cliente automatizada: la ventana de 128K y las puntuaciones en IFEval (87,2 en modo Instruct) lo hacen adecuado para conversaciones multi-turno con historial extenso.
- Agentes que ejecutan tareas sobre repositorios: con SWE-bench Verified en 40,4 (Instruct) y 47,0 (Thinking), puede emplearse en agentes de resolucion de issues o tareas de refactorizacion asistida.
- Procesamiento de documentos largos en local: la combinacion de contexto de 128K y cuantizacion Q4_K_M permite analizar informes extensos en portatiles o estaciones de trabajo sin GPU de datacenter.
- Automatizacion de tareas con herramientas externas: el soporte de function calling y los resultados en BFCL v4 (46,5) y ToolHop (51,4) permiten construir agentes que invocan APIs o bases de datos.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local via Ollama o LM Studio, es apto para sectores con datos sensibles que no pueden enviarse a servicios en la nube.

## Benchmarks y rendimiento

Los resultados provienen del modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct (referencia previa a la cuantizacion). Las cuantizaciones GGUF pueden presentar pequenas degradaciones no medidas en este repositorio.

| Benchmark | Mellum2.1 Instruct / Thinking | Mellum2 Instruct / Thinking | Qwen3.5 9B non-thinking / thinking | Gemma 4 E4B non-thinking / thinking |
|---|---|---|---|---|
| LiveCodeBench v6 (pass@1) | 53,7 / 82,0 | 40,4 / 70,5 | 65,2 / 74,8 | 64,8 / 69,7 |
| HumanEval+ (pass@1) | 89,1 / 91,5 | 84,8 / 89,1 | 84,8 / 89,0 | 85,4 / 89,6 |
| MBPP+ (pass@1) | 74,3 / 79,4 | 72,2 / 74,6 | 63,8 / 69,0 | 65,6 / 69,5 |
| MultiPL-E (7 lenguajes, chat) | 73,7 / 81,5 | 68,7 / 75,1 | 66,4 / 75,9 | 67,7 / 79,6 |
| AIME 25/26 (avg@8) | 61,1 / 83,3 | 32,3 / 56,7 | 69,2 / 79,8 | 36,7 / 44,6 |
| GSM-Plus | 86,7 / 88,3 | 80,4 / 86,8 | 89,4 / 90,8 | 85,3 / 87,4 |
| SWE-bench Verified | 40,4 / 47,0 | 20,2 / 3,8 | 49,8 / 55,6 | 6,4 / 16,8 |
| Terminal-Bench 2.1 | 8,2 / 17,4 | 6,7 / 1,9 | 17,6 / 18,5 | 1,9 / 3,7 |
| SWE-bench Pro | 20,0 / 28,0 | 12,0 / 0,0 | 12,7 / 33,0 | 4,7 / 7,3 |
| BFCL v4 | 46,5 / 62,3 | 46,2 / 50,5 | 61,2 / 60,0 | 42,7 / 52,5 |
| WorkBench | 38,0 / 44,6 | 22,2 / 45,7 | 41,3 / 41,3 | 32,2 / 45,5 |
| ToolHop | 51,4 / 49,1 | 47,2 / 46,4 | 51,6 / 52,2 | 39,0 / 39,3 |
| IFEval | 87,2 / 90,6 | 80,8 / 82,0 | 87,1 / 92,2 | 89,1 / 90,8 |
| GPQA Diamond | 48,6 / 64,6 | 40,0 / 53,0 | 81,3 / 81,8 | 52,1 / 56,5 |
| MMLU-Redux | 82,8 / 87,8 | 77,6 / 86,0 | 90,7 / 89,9 | 84,0 / 85,7 |
| MixEval-Hard | 31,7 / 46,4 | 28,9 / 43,8 | 35,9 / 51,0 | 28,9 / 39,8 |
| XSTest | 72,3 / 88,8 | 82,0 / 90,0 | 91,2 / 96,4 | 86,8 / 94,8 |

## Requisitos de hardware

- VRAM estimada para inferencia (12,15B totales, 2,5B activos): aproximadamente 13 GB en Q8_0, 10 GB en Q6_K, 8,5 GB en Q5_K_M y 7,3 GB en Q4_K_M, mas el overhead de contexto KV; con 128K de contexto el coste de la cache KV puede anadir varios GB adicionales.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y multiples usuarios; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090 (24 GB) es tambien suficiente para Q8_0.
- Compatibilidad con GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y 12 GB o mas para Q6_K; en equipos sin GPU puede ejecutarse en CPU, aunque con throughput reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI. No se mencionan vLLM ni TGI para la version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo tiene 2,5B parametros activos, por lo que se espera un throughput elevado en relacion con su tamano total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | MMLU-Redux | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct (GGUF) | 12,15B (2,5B activos) | 128K | 40,4 / 47,0 | 82,8 / 87,8 | Apache 2.0 | GGUF en ggufvault, base en JetBrains |
| Qwen3.5 9B | 9B (no confirmado si MoE) | no disponible | 49,8 / 55,6 | 90,7 / 89,9 | no disponible | no disponible |
| Gemma 4 E4B | no disponible | no disponible | 6,4 / 16,8 | 84,0 / 85,7 | no disponible | no disponible |
| Mellum2-12B-A2.5B-Instruct | 12,15B (2,5B activos) | no disponible | 20,2 / 3,8 | 77,6 / 86,0 | Apache 2.0 | Hugging Face JetBrains |

Mellum2.1 supera claramente a su predecesor Mellum2 en practicamente todas las categorias, especialmente en tareas agenticas y de codigo. Frente a Qwen3.5 9B, Mellum2.1 es competitivo en codigo y matematicas, pero queda por detras en conocimiento general (GPQA Diamond, MMLU-Redux) y en tareas agenticas complejas (SWE-bench Verified, Terminal-Bench).

## Limitaciones y advertencias

- Solo soporta ingles de forma oficial; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Los benchmarks publicados corresponden al modelo base antes de la cuantizacion; no hay mediciones especificas para las versiones Q8_0, Q6_K, Q5_K_M ni Q4_K_M de este repositorio.
- El contexto de 128K puede degradar la calidad en tareas de recuperacion de informacion en posiciones intermedias; no se aportan datos especificos de pruebas tipo needle-in-a-haystack.
- Riesgo de alucinacion inherente a modelos de lenguaje; en tareas de tool calling (BFCL v4: 46,5) el porcentaje de error es notable y requiere validacion en produccion.
- Puntuaciones bajas en Terminal-Bench 2.1 (8,2 en modo Instruct) indican poca fiabilidad en tareas de terminal automatizadas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base puede estar sujeto a condiciones adicionales de JetBrains que no se detallan en esta ficha.
- El repositorio GGUF tiene 0 descargas y 0 likes en la fecha de creacion, por lo que no existe validacion de la comunidad sobre la calidad de las cuantizaciones.
- La ficha no confirma explicitamente que la arquitectura sea MoE; la inferencia se basa en la nomenclatura A2.5B del nombre del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Modelo base predecesor: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Repositorio i1-GGUF con cuantizaciones iMatrix: https://huggingface.co/ggufvault/Mellum2.1-12B-A2.5B-Instruct-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
