# ggufvault/gemma-4-31B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `google/gemma-4-31B-it-assistant`, publicada por el usuario ggufvault el 15 de diciembre de 2026. El objetivo del repositorio es facilitar el despliegue local del modelo base mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ofreciendo variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp a partir del checkpoint original de Google.

Aunque el identificador del modelo sugiere 31B de parametros, los metadatos del Hub y la propia model card declaran 469.518.852 parametros (~470M) y la arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`). Esta discrepancia entre el nombre comercial y el numero real de parametros es relevante a la hora de estimar requisitos de memoria y rendimiento. El repositorio ocupa 1.8 GB, y el archivo recomendado (Q4_K_M) pesa 0.42 GB.

La relevancia actual del modelo reside en que permite ejecutar un modelo de la familia Gemma 4 con capacidades de razonamiento, codigo y tool calling en hardware muy modesto, al haber sido reducido a cuantizaciones de menos de 1 GB. La model card incluye, no obstante, cifras de benchmarks del modelo base de 31B, que no deben atribuirse directamente a esta version cuantizada de 470M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (~470M segun metadatos; el nombre indica 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4AssistantForCausalLM`, bajo el identificador `gemma4_assistant`, propia de la familia Gemma 4. No se detallan en la informacion disponible la composicion de capas, el tipo de atencion ni si emplea mecanismos hibridos o Mixture of Experts. El modelo base es `google/gemma-4-31B-it-assistant`, y esta publicacion es una cuantizacion (`base_model_relation: quantized`) realizada por ggufvault mediante conversion K-Quant estatica con llama.cpp.

La calibracion de las cuantizaciones utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada combina chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se informa del numero de tokens de entrenamiento del modelo base ni del uso de RLHF o DPO.

## Capacidades

- Generacion de texto en formato conversacional con plantilla de turnos Gemma 4 (`<bos><|turn>system`, `<|turn>user`, `<|turn>model`) y tokens de parada `<turn|>` y `<eos>`.
- Razonamiento y matematicas: la calibracion incluye GSM8K y la model card reporta resultados de AIME y GPQA para el modelo base.
- Generacion de codigo: los datos de calibracion incluyen instrucciones de codigo Python y la model card referencia LiveCodeBench y Codeforces del base.
- Soporte de tool calling y function calling, segun la composicion del corpus de calibracion y la metrica Tau2 reportada para el base.
- Capacidades multilingues y multimodalidad ("any-to-any") aparecen en los tags del repositorio, pero no se detallan en la informacion disponible para esta version cuantizada.
- Compatibilidad con endpoints y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama para conversaciones multi-turno, usando la plantilla de turnos Gemma 4 y cuantizaciones de 0.4-0.5 GB que caben en RAM convencional.
- Prototipado de agentes con tool calling: la calibracion incluye datos de function calling, lo que permite probar flujos de varios pasos con herramientas en entornos de desarrollo antes de escalar a modelos mayores.
- Generacion de codigo asistida en el editor: integrable via LM Studio o servidor local compatible con la API de OpenAI para autocompletado y explicacion de fragmentos de codigo Python.
- Razonamiento matematico en entornos educativos: entrenado/calibrado con GSM8K, puede resolver problemas aritmeticos paso a paso mediante prompting con cadena de pensamiento.
- Despliegue en dispositivos con recursos limitados: al pesar menos de 1 GB en Q4_K_M, es adecuado para Raspberry Pi, portatiles sin GPU dedicada o contenedores con poca memoria.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir la perdida de calidad entre Q8_0 y Q4_K_M en tareas de chat, codigo y matematicas con el corpus de calibracion bartowski_v6.
- Servidor de inferencia ligero en Open WebUI: puede exponerse como backend local para interfaces web de chat sin coste de API.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base `google/gemma-4-31B-it-assistant` antes de la cuantizacion, segun indica el propio documento, y no al modelo de 470M de este repositorio. Se reproducen como referencia:

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85.2% | 82.6% | 77.2% | 69.4% | 60.0% | 67.6% |
| AIME 2026 no tools | 89.2% | 88.3% | 77.5% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 80.0% | 77.1% | 72.0% | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84.3% | 82.3% | 78.8% | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 76.9% | 68.2% | 69.0% | 42.2% | 24.5% | 16.2% |
| HLE no tools | 19.5% | 8.7% | 5.2% | - | - | - |
| HLE with search | 26.5% | 17.2% | - | - | - | - |
| BigBench Extra Hard | 74.4% | 64.8% | 53.0% | 33.1% | 21.9% | 19.3% |
| MMMLU | 88.4% | 86.3% | 83.4% | 76.6% | 67.4% | 70.7% |
| MMMU Pro (vision) | 76.9% | 73.8% | 69.1% | 52.6% | 44.2% | 49.7% |
| MATH-Vision | 85.6% | 82.4% | 79.7% | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 61.3% | 58.1% | 48.7% | 28.7% | 23.5% | - |
| MRCR v2 8 needle 128k | 66.4% | 44.1% | 43.4% | 25.4% | 19.1% | 13.5% |

No se han publicado resultados de benchmarks especificos para esta version cuantizada de 470M en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun la model card: ~1.1 GB para Q8_0 y Q6_K, ~1.0 GB para Q5_K_M y aproximadamente 0.9 GB para Q4_K_M (archivo de 0.42 GB mas overhead de contexto).
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU sin GPU dedicada, dado el tamano inferior a 1 GB.
- Despliegue compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers.
- Latencia y throughput estimados: no disponible.
- Recomendaciones de GPU especificas (A100, H100): no disponibles para este tamano de modelo; no son necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-GGUF (este) | 470M segun Hub; nombre indica 31B | no disponible | apache-2.0 | Hugging Face, GGUF (Q8_0 a Q4_K_M) | Cuantizacion de google/gemma-4-31B-it-assistant |
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF | no disponible | no disponible | apache-2.0 | Hugging Face | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) |
| google/gemma-4-31B-it-assistant (base) | 31B segun nombre; no verificado | no disponible | apache-2.0 | Hugging Face | Checkpoint original sin cuantizar |
| Gemma 4 E2B (referencia de la model card) | no disponible | no disponible | apache-2.0 | Hugging Face | MMLU Pro 60.0%, AIME 37.5% en la tabla del base |

Los modelos comparables de otros fabricantes no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el nombre indica 31B, pero los metadatos y la model card declaran 470M. El rendimiento real de esta cuantizacion no puede extrapolarse de los benchmarks del base de 31B.
- Los benchmarks publicados proceden del modelo base de 31B; usar esas cifras para evaluar esta version de 470M seria incorrecto.
- La cuantizacion K-Quant introduce perdida de precision frente a BF16, especialmente en Q4_K_M; no se informan mediciones de degradacion para esta publicacion.
- Riesgo de alucinacion no cuantificado; como todo modelo de lenguaje pequeno, puede inventar hechos, codigo o referencias.
- La longitud de contexto maxima no se especifica en la informacion disponible, por lo que no se garantiza comportamiento fiable en contextos largos.
- Los idiomas soportados no se detallan; el tag "any-to-any" y las referencias a CoVoST y FLEURS de la model card del base no garantizan cobertura multilingue o multimodal en esta version cuantizada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar los terminos de la licencia del modelo base `google/gemma-4-31B-it-assistant` y del corpus de calibracion bartowski_v6 antes de desplegar en produccion.
- El repositorio tiene 0 likes y 861 descargas, con actualizacion el 24 de diciembre de 2026; el mantenimiento y la validacion externa del autor no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Variante iQuant ponderada: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo recomendado Q4_K_M: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF/resolve/main/gemma-4-31B-it-assistant-Q4_K_M.gguf
