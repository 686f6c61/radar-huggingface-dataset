# ggufvault/gemma-4-12B-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-i1-GGUF` es una cuantización GGUF en formato IQ4_XS del modelo `google/gemma-4-12B`, publicada por el usuario ggufvault. Se trata de una conversión pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, no de un modelo entrenado desde cero. La cuantización emplea una matriz de importancia (imatrix) calibrada con un corpus híbrido de chat, tool calling, código y razonamiento, lo que permite comprimir los 11,96 mil millones de parámetros del modelo base hasta un archivo de 6,88 GB (aproximadamente 4,25 bits por peso).

El modelo base, Gemma 4 12B Unified, es un modelo multimodal de Google con arquitectura `Gemma4UnifiedForConditionalGeneration` que acepta entradas de texto, imagen y audio (etiquetas `image-text-to-text` y `any-to-any`), e incluye modo de razonamiento (thinking). Su relevancia actual radica en que ofrece capacidades de visión, audio y contexto largo (evaluado hasta 128k tokens en MRCR v2) en un tamaño que cabe en GPU de consumo con cuantización de 4 bits.

Esta ficha describe la cuantización IQ4_XS publicada, pero los datos de arquitectura, entrenamiento y benchmarks proceden de las cifras de referencia del modelo base que el autor copia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base reporta evaluaciones MRCR v2 a 128k tokens |
| Tipos de cuantizacion | IQ4_XS (imatrix, ~4,25 bpw); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en otro repo |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base reporta MMMLU) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del archivo IQ4_XS: 6,88 GB |
| Tamano del repo | 6,9 GB |
| Runtime recomendado | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Calibracion imatrix | `imatrix.dat`, corpus `bartowski_v6` (Chat + Tool + Code + CoT) |
| Defaults de generacion | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens de parada | `<turn|>`, `<eos>` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Gemma 4 de Google, identificado en la model card como `Gemma4UnifiedForConditionalGeneration` con el identificador de arquitectura `gemma4_unified`. Acepta entradas de texto, imagen y audio, y dispone de un modo de razonamiento (thinking) que el modelo base emplea en las evaluaciones de matemáticas y razonamiento. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card de esta cuantización no los incluye.

La contribución específica de este repositorio es la cuantización. Se ha generado con llama.cpp usando cuantización ponderada por matriz de importancia (imatrix), con un tensor de calibración bloqueado (`kaggle_27b_q8`) y un corpus de calibración denominado `bartowski_v6`, descrito como mezcla híbrida de chat multi-turno, function/tool calling, razonamiento matemático (gsm8k) y código Python (python_code_instructions_18k_alpaca), además del `calibration_datav5.txt` de Bartowski. El resultado es un único archivo IQ4_XS de 6,88 GB que requiere aproximadamente 8,4 GB de RAM o VRAM mínimos según la propia tabla del autor.

## Capacidades

- Generación de texto y razonamiento con modo thinking (el modelo base reporta resultados en AIME 2026, GPQA Diamond y HLE).
- Comprensión de imagen (image-text-to-text): MMMU Pro, MATH-Vision y OmniDocBench en las cifras del modelo base.
- Procesamiento de audio (any-to-any): el modelo base reporta CoVoST y FLEURS.
- Generación de código y matemáticas: LiveCodeBench v6, Codeforces ELO y AIME en las cifras del modelo base.
- Soporte de tool calling / function calling: el modelo base se evalúa en Tau2 y el corpus de calibración incluye ejemplos de tool calling.
- Razonamiento multi-paso y uso como agente: Tau2 (promedio de 3) en las cifras del modelo base.
- Capacidades multilingües: el modelo base reporta MMMLU; la lista concreta de idiomas no está disponible en esta ficha.
- Contexto largo: el modelo base reporta MRCR v2 con 8 agujas a 128k tokens.
- Formato de prompt Gemma 4 Turn (`<bos><|turn>system ... <turn|>`), con tokens de parada `<turn|>` y `<eos>`.

## Casos de uso

- Asistente local en estación de trabajo: con 6,88 GB de pesos IQ4_XS y ~8,4 GB de VRAM mínimos, el modelo cabe en GPU de consumo de 12 GB o más y permite chat multi-turno sin conexión mediante Ollama o LM Studio.
- Análisis de documentos con imágenes: el modelo base soporta image-text-to-text y reporta OmniDocBench 1.5 (0,164 de distancia de edición media), lo que lo hace apto para extracción de texto y estructura de documentos escaneados en local.
- Generación de código asistida en IDE: el modelo base reporta LiveCodeBench v6 de 72,0% y Codeforces ELO 1659, y la cuantización se calibró con código Python, por lo que es adecuado para autocompletado y explicación de código en entornos con privacidad de datos.
- Agentes con tool calling: el modelo base reporta Tau2 de 69,0% (promedio de 3), y el corpus de calibración incluye function calling, lo que permite integrarlo en pipelines de agentes que invocan APIs locales.
- Razonamiento matemático y análisis técnico: el modelo base reporta AIME 2026 de 77,5% sin herramientas y GPQA Diamond de 78,8%, útil para asistencia en cálculo y verificación de pasos en modo thinking.
- Transcripción y comprensión de audio: el modelo base reporta CoVoST 38,5 y FLEURS 0,069, lo que permite tareas de traducción y comprensión de voz en local cuando el runtime soporta la entrada de audio.
- Procesamiento de contexto largo: el modelo base reporta MRCR v2 de 43,4% a 128k tokens, adecuado para resumen y búsqueda sobre documentos extensos, aunque con precisión moderada en esa longitud.
- Despliegue en entornos sin GPU dedicada: el archivo IQ4_XS puede ejecutarse en CPU con llama.cpp si se dispone de ~8,4 GB de RAM, útil para prototipos y pruebas.

## Benchmarks y rendimiento

Las cifras siguientes proceden de la model card del modelo base `google/gemma-4-12B` copiadas por el autor de la cuantización; son cifras de referencia previas a la cuantización y no miden el impacto de IQ4_XS.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (promedio de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | no disponible |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | no disponible |
| CoVoST (audio) | 38,5 | no disponible | no disponible | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

No se han publicado en la información disponible resultados de benchmarks específicos de la cuantización IQ4_XS frente al modelo base en precisión completa.

## Requisitos de hardware

- VRAM/RAM mínima estimada para IQ4_XS: ~8,4 GB según la tabla del autor; el archivo pesa 6,88 GB.
- GPU recomendadas: cualquier GPU con 10-12 GB o más de VRAM para el modelo completo en GPU (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). En GPUs de 8 GB habría que descargar capas a CPU.
- ¿Cabe en GPU de consumo?: sí, en modelos con 12 GB o más de VRAM; en 8 GB es posible con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/gemma-4-12B-i1-GGUF`), Ollama, LM Studio, Jan y Open WebUI. Los K-quants estándar están en `ggufvault/gemma-4-12B-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de descarga: si el peso se divide en shards `00001-of-0000N.gguf`, hay que descargar todos y pasar solo el shard `00001` al runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (esta cuantizacion, IQ4_XS) | 11,96B | 128k evaluados (MRCR v2) | apache-2.0 | GGUF en este repo | Multimodal texto/imagen/audio, modo thinking, ~6,88 GB en IQ4_XS |
| Gemma 4 26B A4B | no disponible (MoE con ~4B activos segun nombre) | 128k evaluados | apache-2.0 | modelo base en Google | Mejor rendimiento en la mayoria de benchmarks, mayor requisito de memoria |
| Gemma 4 31B | no disponible | 128k evaluados | apache-2.0 | modelo base en Google | El mas capaz de la familia, requiere hardware de gama alta |
| Gemma 3 27B (no think) | no disponible | no disponible | apache-2.0 | modelo base en Google | Generacion anterior, sin modo thinking, mucho peor en razonamiento y codigo |

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base en fp16/bf16; no se han publicado evaluaciones del impacto de la cuantización en esta ficha.
- La cuantización solo incluye IQ4_XS; no hay variantes de mayor precisión en este repo (están en `ggufvault/gemma-4-12B-GGUF`).
- Riesgo de alucinación inherente a modelos de 12B: en HLE sin herramientas el modelo base solo alcanza 5,2%, lo que indica debilidad en conocimiento experto de frontera.
- El rendimiento en contexto largo es moderado: MRCR v2 a 128k es 43,4% en el modelo base, muy por debajo del 66,4% del 31B.
- La lista de idiomas soportados no está disponible en la información proporcionada; el modelo base reporta MMMLU (83,4%), pero no se detalla la cobertura.
- El autor de la cuantización es un tercero (ggufvault), no Google; conviene verificar la fidelidad de la conversión frente al modelo base.
- Licencia apache-2.0 declarada en la model card de la cuantización; conviene confirmar los términos de uso del modelo base `google/gemma-4-12B` antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la calidad de la cuantización.
- El modo thinking requiere respetar el formato de prompt Gemma 4 Turn con los tokens de parada `<turn|>` y `<eos>`; un formateo incorrecto degrada la salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/gemma-4-12B.i1-IQ4_XS.gguf
- Archivo imatrix.dat: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/imatrix.dat
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
