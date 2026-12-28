# ggufvault/gemma-4-31B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `google/gemma-4-31B-it-assistant`, publicado por el usuario ggufvault el 15 de diciembre de 2026. Se trata de un modelo de generación de texto de la familia Gemma 4 orientado a uso conversacional ("assistant"), en la variante de 31B, y estas cuantizaciones están pensadas para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante formatos compactos no lineales de la familia `IQ` (IQ4_NL, IQ4_XS, IQ3_M) construidos con imatrix.

Los metadatos del Hub indican 469.518.852 parámetros de pesos (aproximadamente 470M), no 31.000M, y el repo ocupa 1,2 GB en total con ficheros cuantizados de ~0,41 GB, lo que es coherente con un modelo de ~470M y conflicto con la denominación "31B" del nombre. Los tags incluyen `any-to-any`, `gemma4_assistant` y la arquitectura `Gemma4AssistantForCausalLM`. La licencia declarada es Apache 2.0. No hay información sobre longitud de contexto en la model card de esta cuantización, aunque la tabla de benchmarks del modelo base incluye una fila para 128k needles (MRCR v2).

Es relevante ahora porque permite ejecutar el modelo base en GPU de consumo muy modestas (~1,0 GB de RAM/VRAM mínima según el autor), con opciones de cuantización 4-bit y 3-bit calibradas con imatrix sobre un corpus mixto de chat, tool calling, código y razonamiento, lo que facilita prototipado local y entornos sin acceso a GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4AssistantForCausalLM` (`gemma4_assistant`); el detalle interno (transformer, MoE, híbrido) no está disponible en la información proporcionada |
| Parametros totales | 469.518.852 según metadatos del Hub (~470M); la denominación del nombre del repo es "31B" pero no coincide con los metadatos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card de la cuantización; los benchmarks del base incluyen MRCR v2 a 128k |
| Tipos de cuantizacion | GGUF iMatrix: IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M; tensores de salida/embedding protegidos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers/llama.cpp); también existen K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado `ggufvault/gemma-4-31B-it-assistant-GGUF` |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura como `Gemma4AssistantForCausalLM` (tag `gemma4_assistant`) y clasifica el modelo como `any-to-any`, lo que sugiere capacidades multimodales en el base original. No se detallan mecanismos internos (atención, capas, tipo de bloque) ni datos de entrenamiento del modelo base en la información proporcionada. Los parámetros de generación por defecto del base son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

El proceso de cuantización sí está descrito: se aplica un perfil tensor-protected (`sota_protect`) con corpus de referencia `bartowski_v6`, denominado "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composición del dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando cubrir chat multi-turno, function/tool calling, matemáticas con cadena de razonamiento y fragmentos de código. El formato de prompt indicado es Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional en formato de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Capacidades multimodal "any-to-any" heredadas del base según los tags, aunque la model card de la cuantización solo declara pipeline `text-generation`.
- Razonamiento matemático y con cadena de pensamiento (el corpus de calibración incluye GSM8K; los benchmarks del base incluyen AIME 2026, GPQA Diamond y HLE).
- Generación y comprensión de código (LiveCodeBench v6, Codeforces ELO en benchmarks del base; corpus de calibración con instrucciones de código Python).
- Soporte de tool calling / function calling según la composición del corpus de calibración y la métrica Tau2 de los benchmarks del base.
- Vision y audio aparecen en la tabla de benchmarks del base (MMMU Pro, MATH-Vision, OmniDocBench, CoVoST, FLEURS), por lo que el base es multimodal; no se confirma en la cuantización.
- Contexto largo según el base (fila MRCR v2 8 needle 128k), sin confirmación explícita para esta cuantización.
- Ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada: con ~1,0 GB de RAM/VRAM mínima y ficheros IQ4 de 0,41 GB, se puede desplegar en un portátil para chat multi-turno mediante Ollama sin depender de la nube.
- Prototipado de agentes con tool calling antes de pasar a producción: el corpus de calibración cubre function calling y el base reporta Tau2 76,9%, por lo que sirve para validar bucles de razonamiento con herramientas en local.
- Generación y revisión de código en editores integrados (LM Studio, Jan, Open WebUI): el modelo ha sido calibrado con `python_code_instructions_18k_alpaca` y el base reporta LiveCodeBench v6 80,0%, adecuado para autocompletado y explicación de fragmentos.
- Chat de atención al cliente en entornos con requisitos de privacidad: al ejecutarse 100% en local con Apache 2.0, los datos no salen del perimetral; adecuado para prototipos de asistencia interna.
- Evaluación de cuantizaciones para pipelines de inferencia: el repositorio ofrece IQ4_NL, IQ4_XS e IQ3_M con imatrix, útil para medir el compromiso tamaño/calidad antes de elegir una cuantización definitiva.
- Despliegue en contenedores ligeros y dispositivos perimetrales (edge): con 0,41 GB por fichero y licencia permisiva, es viable empaquetar el modelo en imágenes Docker con llama.cpp para demos o entornos de desarrollo sin GPU.
- Razonamiento matemático asistido en herramientas educativas: el base obtiene 89,2% en AIME 2026 sin herramientas y la calibración incluye GSM8K, lo que permite integrarlo en tutores locales.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card corresponden al modelo base `google/gemma-4-31B-it-assistant` antes de cuantizar. Se reproducen a continuación tal como aparecen; no hay cifras específicas para las versiones IQ4_NL, IQ4_XS e IQ3_M.

| Metrica | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 sin herramientas | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE sin herramientas | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE con búsqueda | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST (audio) | - | - | 38,5 | 35,54 | 33,47 | - |
| FLEURS (menor mejor) | - | - | 0,069 | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

No se han publicado resultados de benchmarks específicos de las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima según el autor: ~1,0 GB para IQ4_NL e IQ4_XS (0,41 GB por fichero), y no disponible para IQ3_M en la información proporcionada; esa cifra cubre la carga del modelo, no el espacio para el contexto KV.
- Cabe en GPU de consumo actuales y antiguas con al menos 2 GB de VRAM, y también en CPU (inferencia en RAM); no se indica una GPU recomendada concreta.
- No hay datos del autor sobre latencia, throughput ni número de tokens por segundo para ninguna de las cuantizaciones.
- Opciones de despliegue compatibles declaradas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. No se mencionan vLLM ni TGI.
- El autor indica que IQ4_XS (0,41 GB, ~4,25 bpw) es la "Recommended Quick Download" por equilibrio calidad/velocidad/memoria; IQ4_NL (~4,50 bpw) se describe como mejor que Q4_K_S a tamaño similar.
- Existe una variante con K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en `ggufvault/gemma-4-31B-it-assistant-GGUF` para quien priorice compatibilidad máxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF (esta cuantización) | ~470M según metadatos (nombre indica 31B) | no disponible en la cuantización; 128k en benchmarks del base | Benchmarks del base: MMLU Pro 85,2%, LiveCodeBench v6 80,0% | apache-2.0 | Hugging Face; GGUF para llama.cpp/Ollama/LM Studio |
| google/gemma-4-31B-it-assistant (base) | ~470M según metadatos del repo; nombre "31B" | 128k según fila MRCR v2 | Ver tabla de benchmarks anterior | apache-2.0 (según esta cuantización) | Hugging Face (transformers) |
| ggufvault/gemma-4-31B-it-assistant-GGUF (K-quants) | mismos del base | no disponible | Sin benchmarks propios | apache-2.0 | Hugging Face; GGUF con Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Gemma 4 12B Unified (según benchmark del base) | no disponible | no disponible | MMLU Pro 77,2%, LiveCodeBench v6 72,0% | no disponible | Referenciado en la model card del base |
| Gemma 3 27B (no think) (según benchmark del base) | no disponible | no disponible | MMLU Pro 67,6%, LiveCodeBench v6 29,1% | no disponible | Referenciado en la model card del base |

No hay datos de modelos comparables de la misma clase cuantizados por terceros en la información proporcionada. La discrepancia entre "31B" del nombre y ~470M de metadatos y tamaño de fichero (0,41 GB IQ4) debe verificarse antes de usar la comparativa de benchmarks del base como referencia de esta cuantización.

## Limitaciones y advertencias

- Inconsistencia de tamaño: el nombre del repositorio indica "31B" pero los metadatos del Hub (469.518.852 parámetros) y el tamaño de los ficheros (0,41 GB en IQ4) corresponden a un modelo de ~470M; tomar los benchmarks del base "Gemma 4 31B" como propios de esta cuantización puede inducir a error.
- Los benchmarks publicados son del modelo base y no de las cuantizaciones; no hay evaluación de la pérdida de calidad introducida por IQ4_NL, IQ4_XS o IQ3_M.
- No se informa de idiomas soportados en esta model card; los tags no incluyen la lista de idiomas, por lo que no se puede asegurar calidad multilingüe concreta en castellano.
- La model card declara `pipeline_tag: text-generation` aunque los tags incluyen `any-to-any`; no se confirma en la información disponible que las capacidades de visión y audio del base sobrevivan a la cuantización GGUF en este repo.
- La licencia se declara como Apache 2.0 en esta cuantización y en sus metadatos, pero no se incluye la licencia original del modelo `google/gemma-4-31B-it-assistant`; conviene verificarla antes de un uso comercial, dado que las familias Gemma han usado históricamente términos propios.
- El repositorio tiene 0 likes y 4.520 descargas; es una cuantización de tercero, no oficial de Google, por lo que la trazabilidad del proceso de calibración depende del autor.
- Si el modelo base recurre a etiquetas think para razonamiento, la model card de esta cuantización no describe su manejo en el formato de prompt; conviene revisar las etiquetas think del base antes de desplegar razonamiento agéntico en producción.
- Riesgo de alucinación no evaluado en la información proporcionada; con ~470M de parámetros efectivos según metadatos, el riesgo es mayor que en el 31B al que alude el nombre.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Fichero IQ4_XS recomendado: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/resolve/main/gemma-4-31B-it-assistant.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF/blob/main/gemma-4-31B-it-assistant.i1-IQ4_NL.gguf
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
