# ggufvault/gemma-4-12B-it-assistant-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo `google/gemma-4-12B-it-assistant`, publicadas por el usuario ggufvault bajo la edición i1-GGUF (cuantización con matrices de importancia, imatrix). Los ficheros están generados con llama.cpp y pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La cuantización reduce el peso a entre 0,38 y 0,39 GB por fichero, lo que permite ejecutar el modelo en equipos con alrededor de 1 GB de RAM/VRAM.

El modelo base pertenece a la familia Gemma 4 de Google y se distribuye con arquitectura `Gemma4UnifiedAssistantForCausalLM` (identificador `gemma4_unified_assistant`), orientada a tareas de asistente con soporte multimodal (etiqueta `any-to-any`). Los metadatos del Hub indican 422.857.220 parámetros para los pesos del repositorio, aunque el nombre del modelo base sugiere una variante de 12B; esta discrepancia no está aclarada en la información disponible.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas no lineales (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, calibradas con un corpus híbrido de chat, herramientas, código y razonamiento, lo que facilita evaluar el modelo en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedAssistantForCausalLM (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 (según metadatos del Hub); el nombre del modelo base indica 12B, discrepancia no aclarada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks del modelo base incluyen MRCR v2 a 128k) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también compatible con transformers según la librería declarada) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4UnifiedAssistantForCausalLM`, una variante unificada de asistente de la familia Gemma 4 con capacidad multimodal (etiqueta `any-to-any`). No se dispone de detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea mezcla de expertos. El modelo base es `google/gemma-4-12B-it-assistant`, afinado para instrucciones.

El proceso de cuantización utiliza matrices de importancia (imatrix) con el perfil de protección de tensores `sota_protect` y el corpus de referencia `bartowski_v6`. La composición del dataset de calibración es: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio de chat multiturno, llamadas a funciones/herramientas, razonamiento matemático y fragmentos de código. Los valores por defecto de muestreo del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto y conversación multiturno con formato de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`; tokens de parada `<turn|>` y `<eos>`).
- Razonamiento matemático y de cadena de pensamiento, según la composición del corpus de calibración y los benchmarks del modelo base (AIME, GSM8K).
- Generación de código, con soporte declarado en el corpus de calibración (instrucciones de Python).
- Llamada a herramientas y funciones (tool calling), reflejado en la etiqueta `gemma4_unified_assistant` y en el corpus de calibración.
- Capacidades multimodales (etiqueta `any-to-any` y benchmarks de visión y audio del modelo base: MMMU Pro, MATH-Vision, CoVoST, FLEURS).
- Capacidades multilingües reflejadas en el benchmark MMMLU del modelo base (83,4% para Gemma 4 12B Unified), aunque la lista de idiomas soportados no está disponible.
- Contexto largo: los benchmarks del modelo base incluyen MRCR v2 8 needle 128k.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multiturno con el formato de turnos Gemma 4 en equipos con alrededor de 1 GB de RAM/VRAM, gracias a las cuantizaciones IQ4_XS e IQ4_NL.
- Generación de código en entornos sin GPU dedicada: la cuantización IQ4_NL (~4,50 bpw) mantiene un equilibrio de calidad y tamaño adecuado para autocompletado y generación de fragmentos de Python.
- Integración en pipelines de agentes con tool calling: la etiqueta `gemma4_unified_assistant` y el corpus de calibración con llamadas a herramientas permiten usar el modelo en flujos de razonamiento multi-paso.
- Despliegue en Ollama, LM Studio, Jan o Open WebUI: los ficheros GGUF están listos para estos runtimes, lo que facilita prototipado rápido y pruebas de concepto.
- Razonamiento matemático asistido: el corpus de calibración incluye GSM8K y los benchmarks del modelo base muestran resultados en AIME y MATH-Vision, adecuado para tutoría o resolución de problemas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ4_NL, IQ4_XS, IQ3_M) para medir el impacto de la cuantización en calidad y velocidad antes de elegir un despliegue en producción.
- Procesamiento multimodal en local: la etiqueta `any-to-any` y los benchmarks de visión y audio del modelo base sugieren uso en tareas de descripción de imágenes o transcripción, siempre que el runtime GGUF soporte las entradas multimodales correspondientes.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base `google/gemma-4-12B-it-assistant` antes de la cuantización, copiados de su model card. No se han publicado resultados de benchmarks específicos para las versiones cuantizadas en la información disponible.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (visión) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5* | - | - | - |
| FLEURS (menor es mejor) | 0,069* | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

\* Valores marcados con asterisco en la model card original; no se especifica la condición del asterisco en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~1,0 GB para IQ4_NL e IQ4_XS según la tabla del repositorio; IQ3_M no indica cifra exacta, pero al ser menor que IQ4_XS se espera un requisito inferior o igual.
- Tamaño de fichero: 0,39 GB (IQ4_NL) y 0,38 GB (IQ4_XS); IQ3_M no disponible.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada. Por el tamaño (menos de 1 GB), cabe en cualquier GPU de consumo con al menos 1 GB de VRAM libre, incluidas RTX 3060, RTX 4060, RTX 4090, así como en CPU con RAM suficiente.
- Cabe en GPU de consumo: sí, con requisitos muy bajos (~1 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con transformers según la librería declarada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-assistant i1-GGUF (este repo) | 422.857.220 (metadatos Hub) / 12B según nombre | no disponible (benchmarks a 128k) | apache-2.0 | GGUF | Hugging Face (ggufvault) |
| google/gemma-4-12B-it-assistant (base) | 12B (según nombre) | no disponible | apache-2.0 | safetensors | Hugging Face (google) |
| ggufvault/gemma-4-12B-it-assistant-GGUF (K-Quants estándar) | 12B (según nombre) | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |
| Gemma 4 26B A4B | 26B (MoE, A4B activos) | no disponible | no disponible | no disponible | según model card del base |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible | según model card del base |

La comparativa de rendimiento entre variantes de Gemma 4 se recoge en la tabla de benchmarks del modelo base. No se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: los metadatos del Hub indican 422.857.220 parámetros, mientras que el nombre del modelo base sugiere 12B; no se aclara en la información disponible si se trata de un error de metadatos o de un modelo reducido.
- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo de la familia Gemma, se recomienda evaluar sesgos antes de uso en producción.
- Riesgo de alucinación: no se cuantifica en la información disponible; los benchmarks del modelo base (HLE no tools 5,2%) indican limitaciones en tareas de conocimiento avanzado.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en este repositorio; los benchmarks del modelo base muestran un rendimiento de 43,4% en MRCR v2 a 128k, lo que sugiere degradación en contextos muy largos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-12B-it-assistant`, que puede tener términos adicionales no reflejados en este repositorio.
- Caveat de cuantización: las cuantizaciones IQ3_M e IQ4_XS pueden degradar la calidad respecto al modelo base; no se han publicado benchmarks específicos de las versiones cuantizadas.
- Compatibilidad multimodal: aunque el modelo base tiene capacidades de visión y audio, no se especifica si los runtimes GGUF (llama.cpp, Ollama) soportan estas entradas en esta cuantización concreta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de K-Quants estándar: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/resolve/main/gemma-4-12B-it-assistant.i1-IQ4_NL.gguf
- Fichero IQ3_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF/blob/main/gemma-4-12B-it-assistant.i1-IQ3_M.gguf
