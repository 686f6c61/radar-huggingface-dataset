# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` es la distribucion en formato GGUF de un ajuste "decensored" del modelo multimodal Gemma 4 E4B de Google, publicado por el usuario `ggufvault` a partir del checkpoint `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`. El modelo conserva la arquitectura `Gemma4ForConditionalGeneration` (texto + vision, pipeline `image-text-to-text`) y el peso total de ~8.000 millones de parametros declarados en metadatos del Hub (7.518.069.290 tensores contados), pero con la capa de rechazo de contenido reducida mediante tecnicas de *abliteration* o "heretic" que el autor documenta como 3 rechazos de cada 100 frente a los 99 de 100 del original.

El motivo de interes practico es la combinacion de capacidades: mantiene puntuaciones de la familia Gemma 4 E4B (MMLU Pro 69,4 %, LiveCodeBench v6 52,0 %, MMMU Pro 52,6 %, MATH-Vision 59,5 %, MRCR v2 8 needles a 128k 25,4 %) y a la vez elimina las negativas por politica de contenido, algo que resulta relevante para investigacion de seguridad, generacion de datos sinteticos y aplicaciones donde el filtrado del modelo base interfiere. La cuantizacion estatica K-Quants (Q6\_K, Q5\_K\_M, Q4\_K\_M, Q8\_0) permite ejecutarlo en GPU de consumo con llama.cpp, Ollama y LM Studio.

La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo original de Google (Gemma Terms of Use) al tratarse de un derivado. Los idiomas soportados no estan declarados en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal, texto + vision) |
| Parametros totales | 8,00B declarados en la model card; 7.518.069.290 segun metadatos del Hub |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible explicitamente; los benchmarks evaluan hasta 128k tokens (MRCR v2 8 needles a 128k) |
| Tipos de cuantizacion | Estatica K-Quants: Q8\_0, Q6\_K, Q5\_K\_M, Q4\_K\_M; variantes iMatrix (IQ4\_NL, IQ4\_XS, IQ3\_M, etc.) en repo separado `-i1-GGUF` |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; MMMLU 76,6 % sugiere cobertura multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para la proyeccion visual; libreria declarada `transformers` |

Otros datos tecnicos: chat template "Gemma 4 Turn Format" (16.804 caracteres, compatible con `--jinja`); tokens de parada `<turn|>` y `<eos>`; valores de muestreo por defecto `temperature=1.0`, `top_p=0.95`, `top_k=64`; tamano del repositorio 20,4 GB; descargas del Hub 1.801; creado el 2026-12-20 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

La arquitectura corresponde a `Gemma4ForConditionalGeneration`, la clase multimodal de la familia Gemma 4 de Google: un *backbone* de lenguaje transformer combinado con un codificador visual y una proyeccion `mmproj` que permite pasar imagenes junto con texto (pipeline `image-text-to-text`). El autor no publica detalles del numero de capas, dimensiones ocultas ni mecanismo de atencion; los metadatos de la model card si dejan ver que la familia Gemma 4 incorpora un modo de razonamiento ("think", referido a etiquetas think) y capacidades de audio y contexto largo, dado que las tablas comparativas incluyen filas de CoVoST, FLEURS y MRCR a 128k.

El entrenamiento tiene dos fases documentadas. Primero, el ajuste "ultra-uncensored-heretic" sobre Gemma 4 E4B, que reduce la tasa de rechazos de 99/100 a 3/100 con una divergencia KL de 0,0076 respecto al modelo original, es decir, una alteracion muy contenida de la distribucion de probabilidad. Segundo, la cuantizacion estatica K-Quants realizada por `ggufvault` con llama.cpp, calibrada sobre un corpus llamado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se documentan en detalle tecnicas de abliteration adicionales (ARA, direcciones de ortogonalizacion) ni datos de post-entrenamiento con RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia (Gemma 4 Turn Format) y soporte `--jinja`.
- Comprension de imagenes: el repositorio incluye fichero `mmproj` y el pipeline es `image-text-to-text`.
- Razonamiento con modo "think" (etiquetas think segun la familia Gemma 4); la tabla de comparacion incluye puntuaciones "no tools" y "with search".
- Generacion de codigo: LiveCodeBench v6 de 52,0 % y Codeforces ELO 940 en el modelo base E4B.
- Matematicas y razonamiento formal: AIME 2026 sin herramientas 42,5 %, MATH-Vision 59,5 %.
- Tool calling / function calling: la plantilla Jinja incluye macros de `format_parameters` para esquemas de funciones, y la calibracion se hizo sobre un corpus con tool calling.
- Capacidades de agente: Tau2 media de 42,2 % en el modelo base, lo que indica funcionamiento con herramientas aunque limitado frente a los modelos grandes.
- Contexto largo: evaluado en MRCR v2 con 8 needles a 128k (25,4 % en E4B).
- Multilingue: MMMLU de 76,6 % en E4B; no se detalla la lista de idiomas.
- Respuesta sin filtros de politica: tasa de rechazo de 3/100 segun la model card del ajuste.
- Audio: la tabla de la familia incluye CoVoST (35,54) y FLEURS (0,08) para E4B, aunque no se confirma en este repositorio que el GGUF conserve la torre de audio.

## Casos de uso

- Investigacion de seguridad y *red teaming*: el modelo permite evaluar respuestas a prompts sensibles sin el filtrado del modelo base, util para estudiar jailbreaks, sesgos y mecanismos de rechazo con un checkpoint que conserva puntuaciones de referencia (KL de 0,0076 frente al original).
- Generacion de datos sinteticos sin filtrado previo: para crear datasets de entrenamiento o evaluacion que incluyan dominios que Gemma 4 E4B rechazaria, con cuantizacion Q4\_K\_M que cabe en GPU de 8-12 GB.
- Analisis de documentos e imagenes en local: el soporte `image-text-to-text` con `mmproj` permite extraer contenido de capturas, formularios o diagramas (OmniDocBench 1.5 de 0,181 en E4B) sin enviar datos a la nube.
- Asistente de codigo offline en portatil: con Q4\_K\_M o Q5\_K\_M en Ollama o LM Studio, se usa para autocompletar, explicar codigo y resolver problemas de LiveCodeBench con 52,0 % de acierto, aceptable para tareas de apoyo.
- Pipelines de extraccion multimodal en research: combinacion de OCR visual y razonamiento en un solo modelo de 8B para clasificar imagenes de experimentos, tablas matematizadas (MATH-Vision 59,5 %) o informes medicos anonimizados.
- Prototipado de agentes con herramientas: la plantilla de chat incluye esquemas JSON para function calling, y Tau2 42,2 % permite construir agentes multi-paso ligeros en local, sin coste de API, aunque con fiabilidad inferior a modelos de 30B o superiores.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8\_0, Q6\_K, Q5\_K\_M y Q4\_K\_M sobre el mismo modelo, lo que sirve para medir perdida de calidad por cuantizacion en un caso multilingue y multimodal concreto.

## Benchmarks y rendimiento

Datos copiados por el autor desde la model card del modelo base (`llmfan46/...`) y de las tablas de la familia Gemma 4. La columna "Este modelo" corresponde a las cifras declaradas para el ajuste decensored; las dos columnas finales comparan con la familia.

| Metrica | Este modelo (ajuste) | Gemma 4 E4B | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| KL divergence | 0,0076 | 0 (por definicion) | - | - | - | - |
| Refusals (de 100) | 3/100 | 99/100 | - | - | - | - |
| MMLU Pro | - | 69,4 % | 85,2 % | 82,6 % | 60,0 % | 67,6 % |
| AIME 2026 sin herramientas | - | 42,5 % | 89,2 % | 88,3 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | - | 52,0 % | 80,0 % | 77,1 % | 44,0 % | 29,1 % |
| Codeforces ELO | - | 940 | 2150 | 1718 | 633 | 110 |
| GPQA Diamond | - | 58,6 % | 84,3 % | 82,3 % | 43,4 % | 42,4 % |
| Tau2 (media 3) | - | 42,2 % | 76,9 % | 68,2 % | 24,5 % | 16,2 % |
| HLE sin herramientas | - | no disponible | 19,5 % | 8,7 % | no disponible | no disponible |
| HLE con busqueda | - | no disponible | 26,5 % | 17,2 % | no disponible | no disponible |
| BigBench Extra Hard | - | 33,1 % | 74,4 % | 64,8 % | 21,9 % | 19,3 % |
| MMMLU | - | 76,6 % | 88,4 % | 86,3 % | 67,4 % | 70,7 % |
| MMMU Pro (vision) | - | 52,6 % | 76,9 % | 73,8 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | - | 0,181 | 0,131 | 0,149 | 0,290 | 0,365 |
| MATH-Vision | - | 59,5 % | 85,6 % | 82,4 % | 52,4 % | 46,0 % |
| MedXPertQA MM | - | 28,7 % | 61,3 % | 58,1 % | 23,5 % | no disponible |
| CoVoST (audio) | - | 35,54 | no disponible | no disponible | 33,47 | no disponible |
| FLEURS (audio, menor es mejor) | - | 0,08 | no disponible | no disponible | 0,09 | no disponible |
| MRCR v2 8 needles 128k (media) | - | 25,4 % | 66,4 % | 44,1 % | 19,1 % | 13,5 % |

No se han publicado resultados de benchmarks medidos directamente sobre los ficheros GGUF cuantizados; las cifras son pre-cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (8B, solo texto):
  - Q8\_0: ~8,5-9 GB
  - Q6\_K: ~6,5-7 GB
  - Q5\_K\_M: ~5,5-6 GB
  - Q4\_K\_M: ~4,5-5 GB
  - Con vision (`mmproj`) y contexto largo hay que sumar cache KV y las activaciones de imagen, por lo que en practica se recomienda un margen de 2-4 GB adicional segun contexto.
- GPU recomendadas: RTX 4090 de 24 GB o A100/H100 para contexto largo con Q6\_K/Q8\_0 y procesamiento de imagenes en lote; en el extremo bajo, RTX 3060 de 12 GB ya carga Q5\_K\_M con contexto corto.
- GPU de consumo: si cabe en cualquier tarjeta con 8 GB o mas usando Q4\_K\_M o Q5\_K\_M; con 6 GB solo es viable Q4\_K\_M con contexto reducido.
- Opciones de despliegue: llama.cpp (binario directo o `llama-server`), Ollama, LM Studio, Jan, Open WebUI. Los ficheros estan etiquetados `endpoints_compatible`. Existen variantes IQ (iMatrix) en otro repositorio para reducir aun mas el peso con familias IQ4\_NL/IQ4\_XS/IQ3\_M.
- Latencia y throughput: no disponibles. El autor no publica medidas de tokens por segundo ni latencias; con 8B en Q4\_K\_M cabe esperar throughput alto en GPUs de consumo, pero no se aportan cifras verificables.
- Nota: el repositorio ocupa 20,4 GB porque agrupa todas las cuantizaciones; al descargar se debe elegir un unico fichero GGUF mas el `mmproj` correspondiente si se usa vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` (este) | 8,00B | no declarado; evaluado a 128k | MMLU Pro 69,4 % (base), rechazos 3/100 | apache-2.0 | GGUF en HF; llama.cpp/Ollama/LM Studio |
| `google/gemma-4-E4B-it` (original) | E4B | no declarado; evaluado a 128k | MMLU Pro 69,4 %, MMMU Pro 52,6 %, rechazos 99/100 | Gemma Terms of Use | HF, pesos abiertos |
| `google/gemma-4-E2B` | E2B | no declarado | MMLU Pro 60,0 %, MMMU Pro 44,2 %, Tau2 24,5 % | Gemma Terms of Use | HF |
| `google/gemma-4-26B A4B` | 26B (A4B, MoE declarado) | no declarado | MMLU Pro 82,6 %, MMMU Pro 73,8 %, MRCR 128k 44,1 % | Gemma Terms of Use | HF |

Los modelos comparables de otros linajes (Llama, Qwen, Mistral con capacidad multimodal en el rango 7-9B) no aparecen en la informacion proporcionada: **no disponible**.

## Limitaciones y advertencias

- El ajuste "heretic/abliterated" elimina deliberadamente mecanismos de rechazo: el modelo respondera a peticiones que el original bloquea. En produccion con usuarios finales implica riesgo legal y reputacional, y exigiria moderacion externa.
- Riesgo de alucinacion no cuantificado; el ajuste de abliteration puede degradar la calibracion en dominios sensibles. La KL de 0,0076 es baja, pero no garantiza ausencia de regresiones cualitativas.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo deriva de `google/gemma-4-E4B-it`, sujeto a los Gemma Terms of Use; conviene revisar si la relicenciacion es valida antes de uso comercial.
- No hay datos sobre idiomas soportados ni sobre contexto maximo declarado: el dato de MRCR a 128k es una evaluacion del modelo base, no una garantia para eco GGUF.
- Las puntuaciones de benchmarks son pre-cuantizacion; el autor no publica medidas de calidad tras Q4\_K\_M o Q5\_K\_M.
- La plantilla de chat es extensa (16.804 caracteres de Jinja) e impone formato Gemma 4 Turn con tokens de parada especificos; usarla mal degrada drasticamente la calidad de las respuestas.
- El repositorio agrupa multiples cuantizaciones y el `mmproj`, con 20,4 GB totales; descargar el archivo equivocado o sin el `mmproj` rompe la capacidad de vision.
- El ajuste procede de un autor de la comunidad (`llmfan46`) con Popularidad baja (0 likes al momento de la ficha), lo que reduce la verificacion externa de seguridad y de comportamiento.
- No se documentan sesgos especificos ni pruebas de toxicos; la ausencia de filtros aumenta la probabilidad de contenido ofensivo o inexacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Variantes iMatrix iQuants (IQ4\_NL, IQ4\_XS, IQ3\_M, etc.): https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5 y https://huggingface.co/datasets/openai/gsm8k
