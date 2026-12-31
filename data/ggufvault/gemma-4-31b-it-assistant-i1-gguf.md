# ggufvault/gemma-4-31B-it-assistant-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo `google/gemma-4-31B-it-assistant`, publicadas por ggufvault bajo la edicion i1-GGUF con calibracion iMatrix. Los ficheros permiten ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones no lineales IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores de salida y embeddings en Q8_0.

La model card declara 470M parametros (metadatos del Hub: 469.518.852 parametros de pesos completos) y la arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`). Aunque el nombre del modelo base indica "31B", el repo cuantizado declara un tamano efectivo de 470M y un repo de 1,2 GB, por lo que conviene tratar la cifra "31B" como etiqueta del modelo base y no como recuento de parametros del artefacto publicado.

Es relevante para desarrolladores que necesitan un asistente multimodal (tag `any-to-any`) ejecutable en GPU de consumo: los ficheros IQ4 ocupan 0,41 GB y requieren aproximadamente 1,0 GB de RAM/VRAM, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (`gemma4_assistant`) |
| Parametros totales | 470M (metadatos Hub: 469.518.852) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la tabla comparativa del modelo base reporta resultados en MRCR v2 con 128k |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M; los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); la libreria declarada en el Hub es transformers |

## Arquitectura y entrenamiento
El artefacto es una cuantizacion GGUF de `google/gemma-4-31B-it-assistant` generada con llama.cpp. La cuantizacion usa el perfil `sota_protect` con proteccion en Q8_0 de los tensores de salida y de embeddings, y corpus de calibracion `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)".

La composicion del corpus de calibracion declarada es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, llamada a funciones, matematicas con razonamiento encadenado y fragmentos de codigo. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO, innovaciones de atencion) no se detallan en la informacion proporcionada. Los valores de muestreo por defecto de `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades
- Generacion de texto con el formato de turnos de Gemma 4 (bloques `system`, `user` y `model`, con tokens de parada `<turn|>` y `<eos>`).
- Razonamiento y matematicas: el modelo base reporta 89,2 % en AIME 2026 sin herramientas y 84,3 % en GPQA Diamond.
- Generacion y comprension de codigo: 80,0 % en LiveCodeBench v6 y 2150 de ELO en Codeforces para el modelo base de 31B.
- Llamada a herramientas y agentes: 76,9 % en Tau2 (media de 3) en el modelo base; el corpus de calibracion incluye datos de tool calling.
- Capacidades visuales: el bloque de vision del modelo base reporta 76,9 % en MMMU Pro, 85,6 % en MATH-Vision y 0,131 de distancia de edicion en OmniDocBench 1.5.
- Capacidades de audio en la familia: CoVoST y FLEURS se reportan para las variantes 12B Unified, E4B y E2B, no para el 31B.
- Contexto largo: 66,4 % en MRCR v2 con 8 agujas a 128k para el modelo base de 31B.
- Multilingue: 88,4 % en MMMLU para el modelo base de 31B; la lista de idiomas soportados no se publica.
- Modo de razonamiento: la tabla comparativa incluye la columna "Gemma 3 27B (no think)", lo que implica soporte de etiquetas think en el modelo base.

## Casos de uso
- Asistente local de chat en estacion de trabajo: con 0,41 GB por fichero IQ4 e ~1,0 GB de RAM/VRAM, el modelo se ejecuta en cualquier portatil moderno via llama.cpp u Ollama, adecuado para prototipado de conversaciones multi-turno sin coste de API.
- Enrutamiento y clasificacion previa en pipelines de agentes: el perfil de calibracion incluye tool calling y chat, de modo que el modelo puede usarse como primera etapa para decidir que herramienta invocar antes de escalar a un modelo mayor.
- Autocompletado y asistencia de codigo en ide: los datos de calibracion incluyen instrucciones de Python y CoT matematico, por lo que el artefacto mantiene generacion de fragmentos de codigo con baja huella de memoria.
- Despliegue en LM Studio, Jan u Open WebUI: el formato GGUF y los tags `ollama`, `lmstudio` y `endpoints_compatible` permiten cargar el modelo sin conversion adicional para demos internas.
- Evaluacion comparativa de cuantizaciones: al ofrecer IQ4_NL, IQ4_XS e IQ3_M del mismo modelo base, sirve para medir la perdida de calidad frente a los K-quants del repo hermano en tareas de chat y codigo.
- Ejecucion en entornos con GPU limitada o CPU: con ~1,0 GB de RAM/VRAM minima, es viable en contenedores pequenos o nodos sin GPU dedicada, aunque el rendimiento real no esta documentado.

## Benchmarks y rendimiento
Las cifras siguientes estan copiadas por el autor del repo desde la model card de `google/gemma-4-31B-it-assistant` y corresponden al modelo base antes de la cuantizacion; no se han publicado mediciones del artefacto GGUF concreto.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2 % | 82,6 % | 77,2 % | 69,4 % | 60,0 % | 67,6 % |
| AIME 2026 no tools | 89,2 % | 88,3 % | 77,5 % | 42,5 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % | 72,0 % | 52,0 % | 44,0 % | 29,1 % |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3 % | 82,3 % | 78,8 % | 58,6 % | 43,4 % | 42,4 % |
| Tau2 (media de 3) | 76,9 % | 68,2 % | 69,0 % | 42,2 % | 24,5 % | 16,2 % |
| HLE no tools | 19,5 % | 8,7 % | 5,2 % | - | - | - |
| HLE with search | 26,5 % | 17,2 % | - | - | - | - |
| BigBench Extra Hard | 74,4 % | 64,8 % | 53,0 % | 33,1 % | 21,9 % | 19,3 % |
| MMMLU | 88,4 % | 86,3 % | 83,4 % | 76,6 % | 67,4 % | 70,7 % |
| MMMU Pro | 76,9 % | 73,8 % | 69,1 % | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6 % | 82,4 % | 79,7 % | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM | 61,3 % | 58,1 % | 48,7 % | 28,7 % | 23,5 % | - |
| CoVoST | - | - | 38,5 | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069 | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4 % | 44,1 % | 43,4 % | 25,4 % | 19,1 % | 13,5 % |

## Requisitos de hardware
- VRAM/RAM minima estimada por el autor: aproximadamente 1,0 GB para IQ4_NL, IQ4_XS e IQ3_M; los ficheros IQ4 ocupan 0,41 GB. El tamano de IQ3_M no aparece completo en la informacion disponible.
- GPU recomendadas: no disponibles; dado el perfil de 470M parametros y ~1,0 GB de memoria, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050 y superiores.
- Cabe en GPU de consumo: si, con amplio margen; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repo se marca como `endpoints_compatible`. Para los K-quants estaticos hay un repositorio separado.
- Latencia y throughput: no disponibles; no se publican mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF (este repo) | 470M (etiqueta base 31B) | no disponible (base evaluada a 128k) | apache-2.0 | GGUF, IQ4_NL / IQ4_XS / IQ3_M |
| ggufvault/gemma-4-31B-it-assistant-GGUF | no disponible | no disponible | apache-2.0 | GGUF, Q8_0 / Q6_K / Q5_K_M / Q4_K_M |
| google/gemma-4-31B-it-assistant | 31B segun la nomenclatura del modelo | no disponible | no disponible en la informacion | Pesos originales en el Hub |
| Gemma 4 12B Unified (referencia comparativa) | 12B segun nomenclatura | no disponible | no disponible en la informacion | Cifras de benchmark reportadas |

La comparativa se limita a variantes de la misma familia y al repo hermano de K-quants, porque no se han proporcionado datos de modelos de terceros con el mismo perfil.

## Limitaciones y advertencias
- La discrepancia entre la etiqueta "31B" del modelo base y los 470M parametros declarados del artefacto puede indicar un modelo destilado o una ficha incompleta; conviene verificarlo antes de usarlo en produccion.
- No hay mediciones de calidad posteriores a la cuantizacion: los benchmarks mostrados son del modelo base sin cuantizar y no garantizan el rendimiento de IQ4_NL, IQ4_XS o IQ3_M.
- Riesgo de alucinacion inherente a modelos de lenguaje; con 470M parametros efectivos el riesgo es mayor que en el modelo base de la familia.
- La lista de idiomas soportados no se publica, por lo que el soporte multilingue no se puede confirmar.
- La longitud de contexto del artefacto GGUF no se declara; las cifras de 128k corresponden al modelo base.
- Licencia Apache 2.0 declarada en el repo; el autor de la cuantizacion no publica terminos adicionales, pero el uso comercial debe contrastarse con la licencia del modelo base de Google.
- Las etiquetas `any-to-any` y las capacidades de vision o audio del modelo base pueden no estar operativas en el fichero GGUF o en el runtime utilizado; no se documenta soporte multimodal en llama.cpp para esta arquitectura.
- Los valores de muestreo recomendados (`temperature=1.0`, `top_p=0.95`, `top_k=64`) estan optimizados para el modelo sin cuantizar; pueden requerir ajuste en cuantizaciones de 3 y 4 bits.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio hermano de K-quants: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/blob/main/gemma-4-31B-it-assistant.i1-IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/blob/main/gemma-4-31B-it-assistant.i1-IQ4_XS.gguf
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Calibracion `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Calibracion `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
