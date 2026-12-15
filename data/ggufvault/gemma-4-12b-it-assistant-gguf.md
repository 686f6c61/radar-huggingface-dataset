# ggufvault/gemma-4-12B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-GGUF` es una colección de pesos cuantizados en formato GGUF del modelo `google/gemma-4-12B-it-assistant`, generada por el usuario ggufvault mediante `llama.cpp`. Aunque el nombre comercial sugiere 12B, los metadatos del Hub y la model card indican 422.857.220 parámetros de pesos totales (aproximadamente 423M), con arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`).

El paquete ofrece cuantizaciones estáticas K-Quant en cuatro variantes (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia declarada es Apache 2.0 y el modelo base está etiquetado como "any-to-any", lo que sugiere capacidades multimodales (texto, visión y audio) heredadas del modelo original.

Su relevancia práctica radica en que permite ejecutar un asistente conversacional multimodal en hardware muy modesto, con ficheros que van de 0,39 GB a 0,47 GB, a costa de una huella de parámetros reducida y de la pérdida de precisión inherente a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 (aproximadamente 423M segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedAssistantForCausalLM`, correspondiente al tipo `gemma4_unified_assistant` de la familia Gemma 4. La model card no detalla el número de capas, dimensión de atención, mecanismo de atención (full, sliding window o lineal) ni si incorpora capas MoE. El modelo base se etiqueta como "any-to-any", lo que indica que el original maneja múltiples modalidades de entrada y salida, aunque esta ficha GGUF declara `pipeline_tag: text-generation`.

No se proporcionan datos sobre el corpus de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones más allá del sufijo `-it-assistant`. Lo que sí se documenta es el corpus de calibración usado para la cuantización: `bartowski_v6`, una mezcla híbrida de chat, tool calling, código y chain-of-thought compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca preservar precisión en conversación multi-turno, llamadas a funciones, matemáticas y fragmentos de código tras la cuantización.

Los valores por defecto de generación del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`. El formato de prompt es el "Gemma 4 Turn Format", con tokens de parada `<turn|>` y `<eos>`, y turnos marcados con `<|turn>system`, `<|turn>user` y `<|turn>model`.

## Capacidades

- Generación de texto conversacional en formato de turnos Gemma 4.
- Soporte declarado de tool calling / function calling, inferido de la etiqueta `gemma4_unified_assistant` y del corpus de calibración que incluye datos de herramientas.
- Capacidades multimodales heredadas del modelo base etiquetado como "any-to-any": visión (MMMU Pro, MATH-Vision, OmniDocBench) y audio (CoVoST, FLEURS) según los benchmarks del modelo base.
- Razonamiento matemático y de código, respaldado por los resultados del modelo base en AIME 2026, LiveCodeBench v6 y Codeforces ELO.
- Capacidades multilingües según MMMLU del modelo base (83,4% en la variante 12B Unified); los idiomas concretos no están listados en esta ficha.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se menciona modo de razonamiento extendido (thinking) ni etiquetas think en esta ficha GGUF.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con ficheros de 0,39 a 0,47 GB y requisitos de 1,0 a 1,1 GB de RAM/VRAM, el modelo puede ejecutarse en CPU o en GPU de gama baja para prototipos de chat multi-turno con el formato de turnos Gemma 4.
- Automatización de tool calling en flujos internos: la calibración incluye datos de function calling, por lo que es adecuado para agentes ligeros que invocan APIs locales en entornos con recursos limitados.
- Generación asistida de código en editores: la mezcla de calibración con `python_code_instructions_18k_alpaca` y `OpenHermes-2.5` favorece la retención de sintaxis y patrones de código tras cuantizar, útil para autocompletado o explicación de fragmentos.
- Resolución de problemas matemáticos de nivel escolar: el corpus de calibración incluye GSM8K, lo que ayuda a preservar el razonamiento aritmético paso a paso en un modelo pequeño.
- Despliegue en entornos sin conexión o con requisitos de privacidad: al ser GGUF y ejecutarse con llama.cpp u Ollama, todo el procesamiento ocurre localmente, sin envío de datos a servicios externos.
- Integración en pipelines de CI/CD para tareas de análisis de texto: el bajo consumo de memoria permite lanzar instancias efímeras en runners con poca RAM para clasificación, resumen o extracción de información.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant del mismo modelo, lo que facilita medir el compromiso entre tamaño (0,39–0,47 GB) y calidad en un entorno controlado.

## Benchmarks y rendimiento

La model card incluye la tabla de benchmarks del modelo base `google/gemma-4-12B-it-assistant` antes de cuantizar. No hay mediciones específicas de las versiones GGUF de este repositorio.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|---:|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST (audio) | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

*Valores marcados con asterisco en la model card original.

## Requisitos de hardware

- VRAM/RAM mínima según la model card: aproximadamente 1,1 GB para Q8_0 y 1,0 GB para Q6_K, Q5_K_M y Q4_K_M.
- Tamaño de fichero: Q8_0 0,47 GB; Q6_K 0,43 GB; Q5_K_M 0,41 GB; Q4_K_M 0,39 GB.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria unificada.
- Ejecutable en CPU sin GPU dedicada, dado el reducido tamaño de pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Recomendación de la model card: Q4_K_M como opción rápida por equilibrio entre precisión, velocidad y memoria; Q6_K como opción recomendada para retención de razonamiento y código; Q8_0 como máximo de calidad GGUF.

## Comparativa con modelos similares

La model card ofrece comparación del modelo base frente a otros miembros de la familia Gemma 4 y frente a Gemma 3 27B. No se proporcionan comparativas con modelos de otros proveedores.

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (base de esta ficha) | 12B (según nombre; 423M en esta ficha GGUF) | no disponible | 77,2% | apache-2.0 | GGUF en este repo; base en google/gemma-4-12B-it-assistant |
| Gemma 4 26B A4B | 26B (A4B sugiere MoE con 4B activos) | no disponible | 82,6% | no disponible | modelo base de la familia |
| Gemma 4 E4B | 4B efectivos | no disponible | 69,4% | no disponible | modelo base de la familia |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% | no disponible | generación anterior |

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre del repositorio indica 12B, pero los metadatos del Hub y la model card declaran 422.857.220 parámetros. Conviene verificar el modelo base antes de asumir capacidades de un 12B real.
- Los benchmarks publicados corresponden al modelo base sin cuantizar; el rendimiento real de las versiones Q4_K_M a Q8_0 puede degradarse, especialmente en tareas de razonamiento y código.
- Riesgo de alucinación propio de modelos pequeños: con 423M de parámetros, la fiabilidad factual es limitada y requiere validación en producción.
- Longitud de contexto no documentada en esta ficha; los resultados MRCR v2 a 128k de la tabla pertenecen al modelo base y no garantizan el comportamiento tras cuantizar.
- Idiomas soportados no listados; aunque el modelo base muestra buen MMMLU, la cobertura concreta por idioma no está verificada en esta ficha.
- Licencia Apache 2.0 declarada en esta ficha, pero conviene confirmar que coincide con los términos del modelo base `google/gemma-4-12B-it-assistant` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de calidad de las cuantizaciones.
- El formato de prompt Gemma 4 Turn Format debe respetarse; usar plantillas incorrectas degrada la calidad de las respuestas.
- Las capacidades multimodales (visión, audio) del modelo base pueden no estar disponibles en el runtime GGUF o en el pipeline `text-generation` declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Variantes iMatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q5_K_M.gguf
