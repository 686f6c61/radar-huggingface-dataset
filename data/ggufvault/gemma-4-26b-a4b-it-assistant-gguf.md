# ggufvault/gemma-4-26B-A4B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-26B-A4B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `google/gemma-4-26B-A4B-it-assistant`, generadas con llama.cpp por el usuario ggufvault. El objetivo es facilitar el despliegue local del modelo base en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin necesidad de GPU de datacenter.

Llama la atención la discrepancia entre el nombre del repositorio (que sugiere un modelo MoE de 26.000 millones de parámetros totales con 4.000 millones activos) y los metadatos reales del Hub: 419.711.492 parámetros de pesos completos, arquitectura `Gemma4AssistantForCausalLM` (`gemma4_assistant`) y un tamaño de repositorio de 1,7 GB. El modelo base se etiqueta como `any-to-any` e incluye, según los benchmarks copiados de la model card original, capacidades de texto, visión y audio.

La relevancia práctica de este repositorio es que ofrece variantes cuantizadas de entre 0,39 GB y 0,46 GB por fichero, con requisitos de VRAM/RAM en torno a 1 GB, lo que permite ejecutar el modelo en hardware muy modesto, incluidas CPU y GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 419.711.492 (metadatos del Hub; el nombre del repo indica 26B-A4B, dato no confirmado en los metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks del modelo base incluyen evaluaciones a 128k, pero la model card no declara la ventana oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (cuantizaciones estáticas K-Quant); variantes iMatrix en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generados desde el modelo base con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `Gemma4AssistantForCausalLM`, con identificador interno `gemma4_assistant`. El repositorio es una cuantización del modelo `google/gemma-4-26B-A4B-it-assistant`, que la model card etiqueta como `any-to-any`, lo que indica soporte multimodal de entrada y salida (texto, visión y audio según los benchmarks). No se proporcionan detalles sobre el tipo de transformer, si se trata de un MoE real, ni sobre la composición del dataset de entrenamiento, el número de tokens o si hubo fases de RLHF o DPO.

La única información sobre el proceso de cuantización es que se empleó conversión estática K-Quant mediante llama.cpp, con cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La model card también muestra los valores por defecto de muestreo del `generation_config.json` del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`. El formato de prompt es el formato de turnos de Gemma 4 (`<bos>`, `\u003cturn|>`, `<|turn>system`, `<|turn>user`, `<|turn>model`), con `<turn|>` y `<eos>` como tokens de parada.

## Capacidades

- Generación de texto conversacional en formato de turnos de Gemma 4, con rol de sistema, usuario y modelo.
- Razonamiento y matemáticas: el modelo base reporta puntuaciones destacadas en AIME 2026 y GPQA Diamond.
- Generación de código: evaluado en LiveCodeBench v6 y Codeforces ELO.
- Capacidades multimodales: el tag `any-to-any` y las métricas de visión (MMMU Pro, MATH-Vision, OmniDocBench, MedXPertQA MM) y audio (CoVoST, FLEURS) indican soporte de imagen y audio en el modelo base.
- Razonamiento multiturno y uso de herramientas: los benchmarks Tau2 (promedio de 3) sugieren soporte para tool calling y agentes.
- Contexto largo: el modelo base reporta resultados en MRCR v2 con 8 agujas a 128k.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Despliegue local en estación de trabajo: descargar el fichero Q4_K_M (0,39 GB) y cargarlo en Ollama o llama.cpp para tener un asistente conversacional sin conexión, con requisitos de memoria en torno a 1 GB.
- Prototipado rápido en CPU: con solo 0,39 GB en Q4_K_M y ~1 GB de RAM/VRAM mínimos, es viable ejecutar el modelo en portátiles sin GPU dedicada para pruebas de prompt engineering.
- Integración en LM Studio o Jan para evaluación comparativa: los cuatro niveles de cuantización permiten medir la degradación de calidad entre Q8_0 y Q4_K_M sobre las mismas tareas.
- Agentes ligeros con tool calling: si el modelo base mantiene el comportamiento de Tau2 tras la cuantización, puede usarse para orquestar llamadas a herramientas en flujos multi-paso en local.
- Procesamiento de documentos con componente visual: el modelo base reporta OmniDocBench 1.5 con un error de edición promedio de 0,149, adecuado para extracción de texto en documentos escaneados si el runtime GGUF soporta la entrada de imagen.
- Evaluación de razonamiento matemático offline: con AIME 2026 en 88,3% en el modelo base sin herramientas, el modelo puede emplearse en entornos sin red para verificación de problemas matemáticos.
- Generación de código asistida en editor local: integración vía servidor compatible con OpenAI de llama.cpp u Ollama para autocompletado y revisión de código, con las precauciones propias de un modelo cuantizado.

## Benchmarks y rendimiento

Los siguientes datos están copiados por el autor del repositorio directamente de la model card de `google/gemma-4-26B-A4B-it-assistant` y corresponden al modelo base antes de la cuantización. No hay mediciones del impacto de la cuantización.

| Benchmark | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|---:|
| MMLU Pro | 82,6% | 85,2% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 88,3% | 89,2% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 77,1% | 80,0% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 1718 | 2150 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 82,3% | 84,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 68,2% | 76,9% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 8,7% | 19,5% | 5,2% | - | - | - |
| HLE with search | 17,2% | 26,5% | - | - | - | - |
| BigBench Extra Hard | 64,8% | 74,4% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 86,3% | 88,4% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (visión) | 73,8% | 76,9% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,149 | 0,131 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 82,4% | 85,6% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 58,1% | 61,3% | 48,7% | 28,7% | 23,5% | - |
| MRCR v2 8 needle 128k | 44,1% | 66,4% | 43,4% | 25,4% | 19,1% | 13,5% |

Los benchmarks de audio del modelo base (CoVoST y FLEURS) solo están disponibles para la variante 12B Unified según la tabla copiada; para 26B A4B aparecen como no disponibles.

## Requisitos de hardware

- VRAM/RAM mínima según la model card: ~1,1 GB para Q8_0, ~1,0 GB para Q6_K y Q5_K_M, y tamaño de fichero de 0,39 GB para Q4_K_M.
- Cabe holgadamente en GPUs de consumo: cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y también en CPU con suficiente RAM del sistema.
- Opciones de despliegue: llama.cpp (cliente CLI o servidor compatible con la API de OpenAI), Ollama, LM Studio, Jan, Open WebUI.
- Cuantizaciones iMatrix adicionales (IQ4_NL, IQ4_XS, IQ3_M y otras) disponibles en el repositorio hermano `ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia (MMLU Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-assistant (GGUF de ggufvault) | 419,7 M según metadatos; nombre indica 26B-A4B | no disponible | 82,6% (modelo base, pre-cuantización) | apache-2.0 | Hugging Face, GGUF |
| Gemma 4 31B | no disponible | no disponible | 85,2% | no disponible | no disponible en esta información |
| Gemma 4 12B Unified | no disponible | no disponible | 77,2% | no disponible | no disponible en esta información |
| Gemma 3 27B (no think) | no disponible | no disponible | 67,6% | no disponible | no disponible en esta información |

La comparativa con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: los metadatos del Hub indican 419.711.492 parámetros, mientras que el nombre del repositorio sugiere un MoE de 26B totales y 4B activos. Es necesario verificar qué configuración corresponde realmente al fichero GGUF antes de planificar el despliegue.
- No se han publicado evaluaciones del impacto de la cuantización sobre los benchmarks del modelo base; los números mostrados corresponden al modelo sin cuantizar.
- La model card no declara la longitud de contexto oficial del modelo, sólo resultados de MRCR a 128k en el modelo base.
- Los idiomas soportados no están disponibles explícitamente; el benchmark MMMLU sugiere capacidad multilingüe, pero no se detalla la lista.
- La model card del modelo base menciona un modo de razonamiento (etiquetas think en la comparativa con Gemma 3); el comportamiento de ese modo tras la cuantización no está verificado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado tasas ni evaluaciones específicas para este repositorio.
- Restricciones de licencia: la licencia declarada es apache-2.0, lo que permite uso comercial según los términos de la propia licencia; no obstante, conviene verificar la licencia del modelo base `google/gemma-4-26B-A4B-it-assistant` en su propia model card, ya que no se incluye aquí.
- Es un repositorio cuantizado por un tercero (ggufvault); la reproducibilidad del proceso de cuantización no está detallada más allá de indicar que se usó llama.cpp con K-Quant estático.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
