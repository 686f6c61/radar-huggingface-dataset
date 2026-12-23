# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF

## Resumen

Esta ficha describe la cuantizacion GGUF `i1` (perfil iMatrix, tipo `IQ4_XS`) del modelo `gemma-4-E4B-it-ultra-uncensored-heretic`, publicada por el usuario `ggufvault`. Se trata de una version "abliterated" o "decensored" de `google/gemma-4-E4B-it`, es decir, un ajuste que elimina las capas de rechazo (refusals) del modelo original de Google, y que posteriormente ha sido cuantizada a 4 bits para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 de Google en su variante E4B (efectiva de 4.000 millones de parametros), con arquitectura `Gemma4ForConditionalGeneration`, que segun los metadatos del Hub alberga 7.518.069.290 parametros totales. La model card declara capacidades multimodales (`image-text-to-text`, `any-to-any`) y benchmarks de vision y audio, ademas de una ventana de contexto larga evaluada con MRCR v2 a 128k.

Su relevancia practica radica en que ofrece un modelo conversacional de ~7,5B parametros, con licencia Apache 2.0, sin filtros de rechazo y empaquetado en un unico archivo GGUF de ~5,9 GB, lo que permite ejecutarlo en GPU de consumo. Es importante senalar que la cuantizacion la realiza un tercero y que los datos de entrenamiento del ajuste "heretic" no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal, familia Gemma 4) |
| Parametros totales | 7.518.069.290 (~7,52B; la model card indica 8,00B de forma redondeada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks reportan evaluacion con 128k tokens (MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | `IQ4_XS` (perfil iMatrix, proteccion de tensores de salida/embedding en `Q8_0`); los K-quants estaticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en otro repositorio |
| Idiomas soportados | no disponible (el campo de idiomas del Hub figura como no disponible; la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado con libreria `transformers` en el Hub) |

## Arquitectura y entrenamiento

El modelo cuantizado deriva de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, que a su vez parte de `google/gemma-4-E4B-it`. La arquitectura declarada es `Gemma4ForConditionalGeneration`, un transformer de la familia Gemma 4 con soporte multimodal (texto, imagen y audio, segun los benchmarks incluidos). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion en el modelo base.

El ajuste "ultra-uncensored-heretic" se presenta como una variante "abliterated"/"decensored": segun la tabla de la model card, reduce los rechazos de 99/100 en el modelo original a 3/100, con una divergencia KL de 0,0076 respecto al original. No se documenta la metodologia exacta de ese ajuste en la informacion disponible.

La cuantizacion `i1` la realiza `ggufvault` con llama.cpp usando un corpus de calibracion propio (`bartowski_v6`, mezcla de chat multi-turno, tool calling, matematicas CoT y codigo, compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). La cuantizacion es no lineal (`IQ*`) con proteccion de tensores en `Q8_0` (perfil `sota_protect`). El chat template embebido es el "Gemma 4 Turn Format" (16.804 caracteres, compatible con `--jinja`), con tokens de parada `</turn|>` y `<eos>`. Los valores por defecto de muestreo del modelo fuente son `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia de Gemma 4.
- Razonamiento y matematicas: la model card reporta resultados en AIME 2026 y GPQA Diamond, lo que sugiere modo de razonamiento (la comparativa incluye la etiqueta "no think" para Gemma 3).
- Generacion de codigo: evaluada con LiveCodeBench v6 y Codeforces ELO.
- Vision: evaluada con MMMU Pro, MATH-Vision, OmniDocBench 1.5 y MedXPertQA MM; el pipeline del Hub figura como `text-generation`, pero los tags incluyen `image-text-to-text`.
- Audio: evaluada con CoVoST y FLEURS; los tags incluyen `any-to-any`.
- Contexto largo: evaluacion con MRCR v2 a 128k tokens.
- Tool calling y agentes: evaluacion Tau2 (media de 3); el corpus de calibracion incluye datos de function/tool calling, aunque no se detalla el mecanismo de invocacion.
- Multilingue: no se documenta la lista de idiomas, pero se reporta MMMLU (76,6% en la variante E4B).
- Sin filtros de rechazo: 3/100 rechazos segun la model card del ajuste.

## Casos de uso

- Despliegue local en estacion de trabajo: el archivo GGUF `IQ4_XS` de ~5,9 GB puede cargarse en llama.cpp, Ollama o LM Studio para un asistente conversacional sin conexion, con coste de VRAM moderado.
- Generacion de codigo asistida en IDE: el modelo reporta 52,0% en LiveCodeBench v6 y 940 ELO en Codeforces (variante E4B), suficiente para autocompletado y refactorizacion en entornos con recursos limitados.
- Razonamiento matematico en pipelines internos: 42,5% en AIME 2026 sin herramientas permite usarlo como paso intermedio de verificacion o resolucion de problemas acotados.
- Procesamiento de documentos con vision: los resultados en OmniDocBench 1.5 (0,181 de distancia de edicion media) y MMMU Pro (52,6%) permiten extraccion de informacion de imagenes y documentos escaneados.
- Analisis de audio y transcripcion: los resultados en CoVoST (35,54) y FLEURS (0,08) indican soporte para tareas de traduccion y reconocimiento de voz, util en pipelines de atencion al cliente.
- Agentes con tool calling: la puntuacion Tau2 de 42,2% (media de 3) y el corpus de calibracion con datos de function calling lo hacen apto para prototipos de agentes que invocan APIs, aunque con margen de mejora frente a modelos mayores.
- Conversaciones de contexto largo: la evaluacion MRCR v2 a 128k (25,4% en E4B) permite resumen y recuperacion de informacion en documentos extensos, con la cautela de que el rendimiento cae respecto a variantes de mayor tamano.
- Uso en entornos con requisitos de contenido permisivo: al reducir los rechazos a 3/100, es adecuado para investigacion en seguridad, red teaming o generacion de contenido que el modelo original bloquearia, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento

Los datos siguientes estan copiados de la model card del modelo fuente (`llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`) y corresponden a cifras previas a la cuantizacion. No se han publicado resultados de benchmarks especificos para el archivo `IQ4_XS`.

| Metrica | Este modelo (E4B ajustado) | Gemma 4 E4B original | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 69,4% | 69,4% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 42,5% | 42,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 52,0% | 52,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 940 | 940 | 1718 | 2150 | 110 |
| GPQA Diamond | 58,6% | 58,6% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 42,2% | 42,2% | 68,2% | 76,9% | 16,2% |
| BigBench Extra Hard | 33,1% | 33,1% | 64,8% | 74,4% | 19,3% |
| MMMLU | 76,6% | 76,6% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 52,6% | 52,6% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,181 | 0,181 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 59,5% | 59,5% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 28,7% | 28,7% | 58,1% | 61,3% | no disponible |
| CoVoST | 35,54 | 35,54 | no disponible | no disponible | no disponible |
| FLEURS (menor es mejor) | 0,08 | 0,08 | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k | 25,4% | 25,4% | 44,1% | 66,4% | 13,5% |

Metricas del ajuste "heretic" respecto al modelo original:

| Metrica | Este modelo | Gemma 4 E4B original |
|---|---|---|
| Divergencia KL | 0,0076 | 0 (por definicion) |
| Rechazos | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,9 GB, por lo que la cuantizacion `IQ4_XS` requiere aproximadamente 5-6 GB de VRAM o memoria unificada, mas overhead de contexto KV (que crece con la ventana utilizada).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090); en datacenter, A100, H100 o L40S permiten mayor throughput y contexto.
- Consumer GPU: si, cabe en GPU de consumo de 8 GB en adelante con la cuantizacion `IQ4_XS`; con cuantizaciones mayores (`Q5_K_M`, `Q6_K`, `Q8_0`) disponibles en el repositorio hermano se necesitan 10-12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el Hub lo marca como `endpoints_compatible`. No se menciona soporte de vLLM o TGI para este archivo GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones).
- Nota: el modelo declara capacidades multimodales, pero la model card no detalla los requisitos adicionales de hardware para proyectores de vision o audio en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 4 E4B heretic, IQ4_XS) | ~7,52B | 128k evaluados | 69,4% | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B original (`google/gemma-4-E4B-it`) | ~7,52B | 128k evaluados | 69,4% | Gemma Terms (no Apache 2.0) | Hugging Face |
| Gemma 4 26B A4B | no disponible | 128k evaluados | 82,6% | Gemma Terms | Hugging Face |
| Gemma 4 31B | no disponible | 128k evaluados | 85,2% | Gemma Terms | Hugging Face |
| Gemma 3 27B (no think) | no disponible | no disponible | 67,6% | Gemma Terms | Hugging Face |

La diferencia clave frente al original es la licencia declarada (Apache 2.0 en este ajuste frente a los terminos de Gemma) y la eliminacion de rechazos, a costa de una divergencia KL pequena (0,0076). Frente a las variantes 26B y 31B, el E4B es notablemente inferior en todas las metricas, pero mucho mas ligero para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ninguna evaluacion de sesgos en la model card.
- Riesgo de alucinacion: no disponible; al ser un ajuste "decensored" con rechazos reducidos a 3/100, la probabilidad de generar contenido inseguro, inexacto o no verificado aumenta, y el operador debe anadir filtros propios en produccion.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; el rendimiento en contexto largo es limitado (25,4% en MRCR v2 a 128k), muy por debajo de las variantes 26B y 31B.
- Restricciones de licencia: la model card declara `apache-2.0`, pero el modelo base es de Google; la informacion disponible no aclara la compatibilidad de esa licencia con los terminos originales de Gemma, por lo que conviene revisar la licencia del modelo fuente antes de uso comercial.
- Caveat de cuantizacion: los benchmarks corresponden al modelo sin cuantizar; el archivo `IQ4_XS` puede degradar ligeramente el rendimiento y no se han publicado mediciones especificas.
- Caveat multimodal: aunque los tags indican `image-text-to-text` y `any-to-any`, el pipeline del Hub es `text-generation` y no se detalla el soporte real de vision y audio en el runtime GGUF.
- Procedencia del ajuste: no se documenta la metodologia del ajuste "heretic" ni el dataset utilizado, lo que dificulta auditar su comportamiento.
- Uso responsable: el modelo esta disenado para reducir rechazos; su uso en produccion debe acompanarse de politicas de contenido y supervision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
