# ggufvault/gemma-4-12B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-assistant-GGUF` es un repositorio de cuantizaciones GGUF estáticas (K-Quants) generadas con `llama.cpp` a partir del modelo base `google/gemma-4-12B-it-assistant`. Lo publica el usuario ggufvault con el objetivo de facilitar el despliegue local del modelo en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura de servidor.

Aunque el nombre del repositorio indica "12B", los metadatos del Hub y la propia model card declaran 422.857.220 parámetros (423M) y una arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`). El repositorio ocupa 1,7 GB y ofrece cuatro variantes de cuantización: Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamaños de fichero entre 0,39 GB y 0,47 GB.

Su relevancia práctica radica en que permite ejecutar el modelo en hardware muy modesto (aproximadamente 1 GB de RAM/VRAM para las variantes superiores) manteniendo, según el autor, una calidad cercana a BF16 en Q8_0. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 (423M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card de la cuantizacion (el benchmark MRCR v2 8 needle 128k del modelo base sugiere ventana de 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: convierte a GGUF el modelo base `google/gemma-4-12B-it-assistant` mediante cuantización estática K-Quant con `llama.cpp`. La arquitectura declarada es `Gemma4UnifiedAssistantForCausalLM`, etiquetada también como `gemma4_unified_assistant` y `any-to-any`, lo que sugiere un modelo unificado con capacidades multimodales (texto, visión y audio según los benchmarks del modelo base).

El proceso de calibración emplea el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada multidominio que cubre chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. Los valores por defecto de muestreo del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`. No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en formato de turnos Gemma 4 (`<|turn>system`, `<|turn>user`, `<|turn>model`, con tokens de parada `<turn|>` y `<eos>`).
- Razonamiento matemático y de sentido común, con modo de pensamiento (etiquetas think) según los benchmarks del modelo base (AIME 2026, GPQA Diamond, BigBench Extra Hard).
- Generación y comprensión de código (LiveCodeBench v6, Codeforces ELO en el modelo base).
- Capacidades multimodales de visión y audio en el modelo base (MMMU Pro, MATH-Vision, OmniDocBench, CoVoST, FLEURS), aunque la cuantización se publica con pipeline `text-generation`.
- Soporte de tool calling y function calling, respaldado por la inclusión de `Tau2` en los benchmarks del modelo base y por la composición del corpus de calibración.
- Razonamiento multi-paso y uso en agentes, con resultados de Tau2 del 69,0 % en el modelo base.
- Capacidades multilingües (MMMLU del 83,4 % en el modelo base), aunque la lista de idiomas no está declarada en el repositorio.
- Contexto largo: el modelo base reporta 43,4 % en MRCR v2 8 needle 128k.

## Casos de uso

- Asistente conversacional local en portátil o equipo de escritorio: con Q4_K_M (0,39 GB) o Q5_K_M (0,41 GB) y aproximadamente 1 GB de RAM/VRAM, se puede ejecutar un asistente multi-turno en Ollama o LM Studio sin GPU dedicada, usando el formato de turnos Gemma 4 documentado.
- Automatización de agentes con tool calling: el modelo base obtiene 69,0 % en Tau2 y la cuantización se calibró con datos de function calling, por lo que es adecuado para prototipos de agentes que invocan herramientas locales en entornos de desarrollo.
- Generación asistida de código en IDE: con Q6_K (0,43 GB) se mantiene, según el autor, "near-perfect reasoning & coding retention", suficiente para autocompletado y explicación de fragmentos en editores con integración llama.cpp.
- Razonamiento matemático en entornos educativos o de análisis: el modelo base alcanza 77,5 % en AIME 2026 sin herramientas y 78,8 % en GPQA Diamond, lo que permite usarlo como tutor o verificador de pasos intermedios en local.
- Procesamiento de documentos con contexto largo: el modelo base reporta 43,4 % en MRCR v2 8 needle 128k, por lo que puede emplearse para resumen y preguntas sobre documentos extensos en aplicaciones de escritorio.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ser un GGUF Apache 2.0 ejecutable con llama.cpp, encaja en escenarios on-premise donde no se permite enviar datos a APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) con tamaños y requisitos de memoria documentados, útil para medir la degradación de calidad frente a BF16 en tareas concretas.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base `google/gemma-4-12B-it-assistant` (cifras previas a la cuantización) y se comparan con otros modelos de la familia Gemma 4 y con Gemma 3 27B. No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF en la información disponible.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|---:|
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
| MMMU Pro (visión) | 76,9 % | 73,8 % | 69,1 % | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6 % | 82,4 % | 79,7 % | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM | 61,3 % | 58,1 % | 48,7 % | 28,7 % | 23,5 % | - |
| CoVoST (audio) | - | - | 38,5* | 35,54 | 33,47 | - |
| FLEURS (menor es mejor, audio) | - | - | 0,069* | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k (media) | 66,4 % | 44,1 % | 43,4 % | 25,4 % | 19,1 % | 13,5 % |

\* Valor marcado con asterisco en la model card original.

## Requisitos de hardware

- VRAM/RAM mínima para inferencia según el autor: Q8_0 ~1,1 GB; Q6_K ~1,0 GB; Q5_K_M ~1,0 GB; Q4_K_M no disponible en el fragmento de la model card, pero su tamaño de fichero es 0,39 GB, por lo que se sitúa por debajo de 1 GB.
- Tamaños de fichero: Q8_0 0,47 GB; Q6_K 0,43 GB; Q5_K_M 0,41 GB; Q4_K_M 0,39 GB.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabe en cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060 o incluso iGPU) y también en CPU.
- Cabe en GPU consumer: sí, con amplio margen en todas las cuantizaciones publicadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio está etiquetado como `endpoints_compatible` y usa la librería `transformers`.
- Latencia y throughput estimados: no disponible.
- Repositorio hermano con iQuants: `ggufvault/gemma-4-12B-it-assistant-i1-GGUF` (IQ4_NL, IQ4_XS, IQ3_M, etc.).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada. La comparación interna con la familia Gemma 4 (31B, 26B A4B, E4B, E2B) y Gemma 3 27B se recoge en la sección de benchmarks.

| Modelo | Parámetros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este modelo base) | 423M según metadatos | 128k (inferido de MRCR v2) | 77,2 % | apache-2.0 | GGUF en este repo |
| Gemma 4 E4B | no disponible | no disponible | 69,4 % | no disponible | no disponible en esta ficha |
| Gemma 4 E2B | no disponible | no disponible | 60,0 % | no disponible | no disponible en esta ficha |
| Gemma 3 27B (no think) | no disponible | no disponible | 67,6 % | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Inconsistencia de nomenclatura: el nombre del repositorio indica "12B" pero los metadatos declaran 423M de parámetros. Conviene verificar el modelo base antes de asumir capacidades de un modelo de 12B.
- Los benchmarks publicados corresponden al modelo base previo a la cuantización; no hay mediciones de degradación para Q4_K_M, Q5_K_M, Q6_K o Q8_0.
- La lista de idiomas soportados no está declarada en el repositorio; el dato de MMMLU del modelo base sugiere multilingüismo, pero no se detalla cobertura.
- La longitud de contexto no se declara explícitamente en la cuantización; el dato de 128k procede de los benchmarks del modelo base y debe confirmarse en la configuración del runtime.
- La cuantización se etiqueta como `text-generation`, aunque el modelo base declara `any-to-any` y benchmarks de visión y audio; no está claro si las capacidades multimodales se conservan tras la conversión a GGUF.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgos en la información disponible.
- Licencia Apache 2.0 declarada en el repositorio; debe verificarse que coincide con la licencia del modelo base `google/gemma-4-12B-it-assistant` antes de uso comercial.
- El repositorio tiene 680 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros, no oficial de Google.
- La model card está truncada en la sección de ficheros disponibles; faltan notas sobre Q4_K_M y sobre el resto de variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Fichero Q4_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q5_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración: https://huggingface.co/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/openai/gsm8k
- Dataset de código: https://huggingface.co/iamtarun/python_code_instructions_18k_alpaca
