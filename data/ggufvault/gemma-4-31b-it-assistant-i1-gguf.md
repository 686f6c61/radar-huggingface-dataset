# ggufvault/gemma-4-31B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del modelo base `google/gemma-4-31B-it-assistant`, publicado por el usuario ggufvault el 15 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Se trata de una edición "i1-GGUF" orientada a despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con protección `Q8_0` de tensores de salida y embeddings.

El dato más relevante y a la vez llamativo es la discrepancia de tamaño: el nombre del repositorio indica "31B" pero los metadatos del Hub y la model card reportan 469.518.852 parámetros (unos 470M), y los ficheros cuantizados pesan apenas 0,41 GB. Esto sugiere que el repositorio contiene una variante auxiliar o "assistant" de pequeño tamaño del modelo Gemma 4 31B, no el modelo completo de 31B. La arquitectura declarada es `Gemma4AssistantForCausalLM`.

La cuantización se ha calibrado con el corpus híbrido `bartowski_v6` (chat multi-turno, tool calling, código y chain-of-thought matemático), lo que la hace adecuada para entornos con menos de 1 GB de VRAM libre. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (~470M) segun metadatos del Hub; el nombre del repo indica 31B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del repositorio (el modelo base Gemma 4 31B reporta benchmarks a 128k) |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL, IQ4_XS, IQ3_M (con proteccion Q8_0 en output/embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Tamano del repositorio | 1,2 GB |
| Descargas / likes | 2.962 descargas, 0 likes |
| Creado / actualizado | 2026-12-15 / 2026-12-24 |

Ficheros disponibles:

| Cuantizacion | Tamano | RAM/VRAM minima | Notas |
|---|---|---|---|
| IQ4_NL | 0,41 GB | ~1,0 GB | ~4,50 bpw, iMatrix no lineal; supera a Q4_K_S en tamano similar; recomendado |
| IQ4_XS | 0,41 GB | ~1,0 GB | ~4,25 bpw, iMatrix compacto; buen equilibrio calidad/tamano; recomendado |
| IQ3_M | no disponible (la tabla queda truncada) | no disponible | iMatrix 3-bit |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es `Gemma4AssistantForCausalLM`, bajo el identificador `gemma4_assistant`. El repositorio es una cuantizacion de `google/gemma-4-31B-it-assistant` realizada con llama.cpp, no un entrenamiento propio. La cuantizacion usa cuantizacion no lineal del tipo `IQ*` con proteccion Q8_0 en tensores de salida y embeddings, generada con el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid, compuesto por chat multi-turno, tool calling, CoT y codigo).

La composicion exacta del dataset de calibracion es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Tampoco se declara ningun metodo de decodificacion especulativa, atencion lineal u otra innovacion tecnica especifica para esta variante.

## Capacidades

- Generacion de texto en formato conversacional con plantilla de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`), con tokens de parada `<turn|>` y `<eos>`.
- Razonamiento, matematicas y cadena de pensamiento (si atendemos al perfil de calibracion y a las cifras del modelo base Gemma 4 31B).
- Generacion de codigo (calibracion incluida en `iamtarun/python_code_instructions_18k_alpaca`).
- Tool calling / function calling (perfil de calibracion incluye tool calling; la model card del base reporta resultados en Tau2).
- Capacidades any-to-any declaradas en los tags del repositorio, aunque la variante concreta es un modelo de generacion de texto.
- Capacidades multilingues y multimodales (vision, audio) atribuidas al modelo base Gemma 4 31B en la tabla de benchmarks copiada; no se confirma que la variante de ~470M las herede.
- Modo "think" mediante etiquetas think heredado del base "it-assistant" (mencionado en la model card del base; no disponible para esta variante).

## Casos de uso

- Asistente conversacional ligero en local: el modelo ocupa ~0,41 GB en GGUF IQ4, cabe en portatiles modestos y permite conversaciones multi-turno con el formato de turnos Gemma 4 en Ollama o LM Studio.
- Autocompletado y generacion de codigo asistida en IDE: la calibracion incluye codigo y tool calling, lo que permite integrarlo en flujos de edicion como asistente de bajo consumo ejecutado en CPU.
- Clasificacion y enrutado de peticiones en pipelines de agentes: su pequeno tamano lo hace util como modelo "router" o "refiner" que decide a que modelo mayor delegar, con invocacion local en menos de 1 GB de RAM.
- Generacion de respuestas en entornos aislados o sin GPU: al ser GGUF compatible con llama.cpp, se puede ejecutar en CPU con llama.cpp en servidores ligeros o Raspberry Pi con 1-2 GB libres.
- Motor de razonamiento corto para tareas matemáticas tipo GSM8K: el corpus de calibracion incluye `gsm8k`, lo que refuerza la calidad en problemas matemáticos basicos.
- Prototipado de function calling en desarrollo: util como sanitizador/prueba antes de cambiar a un modelo mayor; permite validar la plantilla de turnos y las herramientas con un coste muy bajo.
- Embebido en asistentes offline para aplicaciones de escritorio (LM Studio, Jan): la licencia Apache 2.0 facilita su redistribucion dentro de productos descargables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante cuantizada de ~470M.

La model card copia las cifras del modelo base Gemma 4 31B, que se reproducen como referencia solo a efectos comparativos (no corresponden a la variante de 470M):

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (avg 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

## Requisitos de hardware

- VRAM/RAM minima estimada: ~1,0 GB para los ficheros IQ4_NL e IQ4_XS (~0,41 GB cada uno); para IQ3_M el dato no esta disponible porque la tabla de ficheros aparece truncada.
- GPU recomendadas: cualquier GPU consumer con >=2 GB libres; tambien CPU con 2-4 GB de RAM (probado conceptualmente con llama.cpp/Ollama).
- Cabe en GPU consumer: si, en todas las tarjetas modernas (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4060, RTX 4090, Apple Silicon M1/M2/M3 con >=4 GB unificados). Tambien en Raspberry Pi 4/5 con 4-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se menciona soporte para vLLM ni TGI (no disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF | ~470M (segun metadatos) | no disponible | Apache 2.0 | GGUF en HF | Cuantizacion iMatrix (IQ4/IQ3) |
| ggufvault/gemma-4-31B-it-assistant-GGUF | no disponible | no disponible | Apache 2.0 (heredada) | GGUF en HF | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M estaticos |
| google/gemma-4-31B-it-assistant | no disponible (nombre indica 31B) | 128k (segun benchmarks MRCR) | Apache 2.0 (según repo base, confirmar en el repo original) | Peso completo en HF | Modelo base multimodal (vision, audio, text) |

No se dispone de cifras de rendimiento de esta variante cuantizada que permitan una comparacion numerica con alternativas.

## Limitaciones y advertencias

- Discrepancia critica de tamano: el nombre del repositorio indica 31B pero los metadatos reportan ~470M y los ficheros IQ4 pesan 0,41 GB. Verificar antes de asumir capacidades del modelo 31B completo.
- Los benchmarks mostrados en la model card pertenecen al modelo base Gemma 4 31B y no a esta variante; no extrapolar.
- La tabla de ficheros disponibles en la model card aparece truncada, por lo que el tamano y requisitos de IQ3_M no estan confirmados.
- El modelo base es multimodal (vision, audio, any-to-any), pero la cuantizacion GGUF declarada se anuncia como `text-generation`; las capacidades multimodales pueden no estar disponibles en runtime.
- La licencia Apache 2.0 declarada en el repo cuantizado debe contrastarse con la licencia original de `google/gemma-4-31B-it-assistant`; los modelos Gemma suelen tener licencias propias con clausulas adicionales.
- El autor de la cuantizacion no tiene likes registrados (0) y se trata de un tercero no oficial; revisar la integridad de los pesos antes de uso en produccion.
- Riesgo de alucinacion y sesgos no cuantificado: no hay evidencia de evaluaciones de seguridad, sesgo o red teaming en la informacion proporcionada.
- El formato de cuantizacion iMatrix (IQ4_NL/IQ4_XS) puede no estar soportado por todas las versiones de llama.cpp u Ollama; verificar compatibilidad de versiones.
- Idiomas soportados no documentados; no se garantiza el rendimiento multilingue fuera del ingles y del castellano.

## Enlaces

- Repositorio HF: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio con cuantizaciones K estaticas: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/resolve/main/gemma-4-31B-it-assistant.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/resolve/main/gemma-4-31B-it-assistant.i1-IQ4_XS.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion referencia: tecnium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
