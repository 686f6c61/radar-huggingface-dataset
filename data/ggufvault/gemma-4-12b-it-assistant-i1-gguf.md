# ggufvault/gemma-4-12B-it-assistant-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (edición i1) del modelo `google/gemma-4-12B-it-assistant`, generadas con llama.cpp por el usuario ggufvault. El propósito del repositorio no es entrenar un modelo nuevo, sino ofrecer pesos comprimidos de forma no lineal (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 de Google bajo arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`) y está etiquetado como *any-to-any*, es decir, con capacidad multimodal (texto, visión y audio). La variante "12B Unified" ocupa una posición intermedia en la familia, por debajo de Gemma 4 31B y 26B A4B y por encima de las variantes eficientes E4B y E2B.

Un dato relevante y a la vez contradictorio: los metadatos del Hub y la model card declaran 422.857.220 parámetros (≈423M) y el repo pesa 1,1 GB, mientras que el nombre del modelo indica "12B". Esta discrepancia se documenta tal cual aparece en la información disponible y debe verificarse antes de usar el modelo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`), transformer multimodal any-to-any |
| Parámetros totales | 422.857.220 según metadatos del Hub (el nombre del modelo indica 12B; discrepancia sin resolver) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el benchmark MRCR v2 se evalúa a 128k tokens en el modelo base |
| Tipos de cuantización | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M; Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | google/gemma-4-12B-it-assistant |
| Tamaño de archivos | IQ4_NL: 0,39 GB; IQ4_XS: 0,38 GB; IQ3_M: no disponible |
| RAM/VRAM mínima declarada | ~1,0 GB para IQ4_NL e IQ4_XS |
| Formato de prompt | Gemma 4 Turn Format; tokens de parada `<turn|>` y `<eos>` |
| Defaults de generación | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4UnifiedAssistantForCausalLM`, una variante unificada de la familia Gemma 4 orientada a entrada y salida multimodales (etiqueta *any-to-any*), con soporte de visión y audio además de texto. Los benchmarks del modelo base incluyen evaluaciones de visión (MMMU Pro, MATH-Vision, OmniDocBench 1.5, MedXPertQA MM) y de audio (CoVoST, FLEURS), lo que confirma el carácter multimodal de la familia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO. La cuantización sí documenta su proceso: se generó con llama.cpp mediante cuantización no lineal IQ* con protección de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`), calibrada con el corpus `bartowski_v6`, una mezcla estratificada de chat multi-turno, tool calling, matemáticas con razonamiento (gsm8k) y código Python (python_code_instructions_18k_alpaca), junto con `teknium/OpenHermes-2.5`.

## Capacidades

- Generación de texto y razonamiento, con benchmarks del modelo base en MMLU Pro (77,2%), GPQA Diamond (78,8%) y BigBench Extra Hard (53,0%).
- Razonamiento matemático: AIME 2026 sin herramientas (77,5%) y MATH-Vision (79,7%).
- Generación de código: LiveCodeBench v6 (72,0%) y Codeforces ELO 1659.
- Capacidades de visión: MMMU Pro (69,1%), OmniDocBench 1.5 (0,164 de distancia de edición media) y MedXPertQA MM (48,7%).
- Capacidades de audio: CoVoST (38,5) y FLEURS (0,069, menor es mejor).
- Soporte de tool calling y agentes: Tau2 con media de 69,0% sobre tres evaluaciones.
- Contexto largo: MRCR v2 con 8 agujas a 128k tokens, 43,4% de media en el modelo base.
- Multilingüe: MMMLU con 83,4% en el modelo base; la lista concreta de idiomas no está disponible.
- Formato de conversación con roles system/user/model mediante etiquetas de turno propietarias de Gemma 4.
- No se documenta explícitamente un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional local: el formato de turnos de Gemma 4 y los defaults de muestreo (temperature 1.0, top_p 0.95, top_k 64) permiten desplegar un chatbot multi-turno en Ollama o LM Studio con menos de 1 GB de VRAM en IQ4_XS, adecuado para equipos sin GPU dedicada.
- Agentes con tool calling en entornos de escritorio: el modelo base obtiene 69,0% en Tau2, por lo que puede integrarse en flujos de llamada a funciones gestionados por el runtime (llama.cpp server, Open WebUI) para automatizar tareas locales.
- Generación y revisión de código en IDE: con 72,0% en LiveCodeBench v6 en el modelo base, es viable como autocompletado o asistente de refactorización en extensiones que consuman un endpoint GGUF local.
- Procesamiento de documentos con OCR y visión: OmniDocBench 1.5 (0,164) y MMMU Pro (69,1%) lo hacen apto para extracción de información de facturas, formularios e informes escaneados en pipelines locales, siempre que el runtime soporte la entrada multimodal.
- Análisis de audio y transcripción: las métricas CoVoST y FLEURS del modelo base indican soporte de tareas de voz; útil para transcripción o respuesta a consultas de audio en aplicaciones de accesibilidad.
- Razonamiento matemático asistido: AIME 2026 (77,5%) y MATH-Vision (79,7%) permiten usarlo como tutor o verificador de ejercicios con imágenes de problemas.
- Evaluación de modelos en investigación: al ser una cuantización iMatrix con corpus de calibración documentado, sirve para medir la degradación de calidad frente al modelo base en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base `google/gemma-4-12B-it-assistant` antes de cuantizar, copiados de su model card. No se han publicado resultados de benchmarks de las cuantizaciones IQ* de este repositorio.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 69,4% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 42,5% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 52,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 58,6% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 42,2% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | no disponible | no disponible |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 33,1% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 76,6% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 52,6% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,181 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 59,5% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | 28,7% | no disponible |
| CoVoST | 38,5 | no disponible | no disponible | 35,54 | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | no disponible | 0,08 | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 25,4% | 13,5% |

## Requisitos de hardware

- VRAM/RAM mínima declarada: ~1,0 GB para IQ4_NL e IQ4_XS según la model card.
- Tamaño en disco: 0,39 GB (IQ4_NL) y 0,38 GB (IQ4_XS); IQ3_M no tiene tamaño publicado en el fragmento disponible.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, dado el reducido tamaño de los archivos cuantizados.
- Si se confirma que el modelo real tiene 12B parámetros (como sugiere el nombre), las cuantizaciones de 4 bits ocuparían del orden de 6-7 GB y requerirían GPU con 8 GB o más; esta estimación no está confirmada por la documentación.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-assistant-i1-GGUF | 423M declarados (nombre: 12B) | no disponible (base evalúa a 128k) | apache-2.0 | GGUF en HF | Cuantización iMatrix de Gemma 4 12B Unified |
| ggufvault/gemma-4-12B-it-assistant-GGUF | ídem | no disponible | apache-2.0 | GGUF en HF | K-quants estáticos Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| google/gemma-4-12B-it-assistant | 12B (según nombre) | 128k evaluado | apache-2.0 | Pesos originales en HF | Modelo base multimodal any-to-any |
| Gemma 4 E4B | no disponible | no disponible | apache-2.0 | HF | Variante eficiente; MMLU Pro 69,4% |

## Limitaciones y advertencias

- Discrepancia crítica de tamaño: los metadatos indican 423M parámetros y archivos de ~0,38 GB, pero el nombre del modelo y el modelo base apuntan a 12B. Verificar la integridad antes de usar en producción.
- La cuantización IQ3_M puede degradar notablemente la calidad frente a IQ4_NL o IQ4_XS; la model card recomienda las variantes de 4 bits.
- Los benchmarks publicados corresponden al modelo base sin cuantizar; no hay medición del impacto real de la cuantización iMatrix.
- Riesgo de alucinación inherente a modelos generativos; en tareas de código y matemáticas conviene validar las salidas.
- El modelo base obtiene solo 5,2% en HLE sin herramientas, lo que indica limitaciones en razonamiento de conocimiento avanzado.
- La lista de idiomas soportados no está disponible; aunque MMMLU sugiere multilingüismo, no se garantiza cobertura de español en todas las tareas.
- Licencia apache-2.0 declarada en el repo de cuantización; conviene revisar los términos del modelo base de Google antes de uso comercial.
- La model card está truncada en el fragmento disponible: faltan detalles de IQ3_M y de la sección de ejecución.
- No se documenta el comportamiento del modo de razonamiento ni el formato exacto de las etiquetas think en esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de K-quants estáticos: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
