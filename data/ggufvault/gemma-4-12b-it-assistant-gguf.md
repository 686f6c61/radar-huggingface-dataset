# ggufvault/gemma-4-12B-it-assistant-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo base `google/gemma-4-12B-it-assistant`, publicadas por el usuario ggufvault. A pesar del nombre comercial "12B", los metadatos del Hub y la model card indican 422.857.220 parámetros (423M) y una arquitectura `Gemma4UnifiedAssistantForCausalLM` (`gemma4_unified_assistant`), por lo que el modelo resultante es muy ligero y cabe en equipos de consumo.

El paquete ofrece cuatro variantes K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp y listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio ocupa 1,7 GB y la variante recomendada, `Q4_K_M`, pesa 0,39 GB.

Su relevancia actual es que permite desplegar localmente un asistente conversacional derivado de la familia Gemma 4 con requisitos de memoria en torno a 1 GB, sin depender de servicios en la nube, y con soporte de formato de turnos Gemma 4 y cuantizaciones compatibles con el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedAssistantForCausalLM (`gemma4_unified_assistant`) |
| Parametros totales | 422.857.220 (423M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); libreria declarada: transformers |
| Tamano del repositorio | 1,7 GB |
| Tamano por archivo | Q8_0: 0,47 GB; Q6_K: 0,43 GB; Q5_K_M: 0,41 GB; Q4_K_M: 0,39 GB |
| RAM/VRAM minima declarada | ~1,1 GB (Q8_0); ~1,0 GB (Q6_K y Q5_K_M) |
| Parametros de generacion por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens de parada | `<turn|>`, `<eos>` |
| Pipeline | text-generation |
| Descargas / likes | 991 / 0 |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 y se identifica con la arquitectura `Gemma4UnifiedAssistantForCausalLM`, etiquetada como `gemma4_unified_assistant` y con el tag `any-to-any`, lo que sugiere un asistente unificado multimodal en el modelo original. No se dispone de detalles sobre número de capas, dimensión de atención, mecanismo de atención (estándar, lineal o híbrido), número de tokens de entrenamiento ni composición del dataset del modelo base.

Este repositorio no entrena el modelo: solo aplica conversión estática K-quant mediante llama.cpp. La calibración de las cuantizaciones usa el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. No se documenta si el modelo base recibió RLHF, DPO u otro ajuste de preferencias.

## Capacidades

- Generación de texto y asistencia conversacional en formato de turnos Gemma 4 (`system`, `user`, `model`).
- Razonamiento matemático, según los benchmarks del modelo base (AIME 2026 sin herramientas: 77,5% en la variante 12B Unified).
- Generación de código, con resultados de LiveCodeBench v6 del 72,0% y Codeforces ELO 1659 en el modelo base 12B Unified.
- Capacidades de visión en el modelo base (MMMU Pro 69,1%, MATH-Vision 79,7%, OmniDocBench 1.5 con distancia de edición 0,164).
- Capacidades de audio en el modelo base (CoVoST 38,5; FLEURS 0,069), coherentes con el tag `any-to-any`.
- Contexto largo en el modelo base: MRCR v2 con 8 agujas a 128k alcanza 43,4% en la variante 12B Unified.
- Soporte de tool calling y agentes: el tag `gemma4_unified_assistant` y los resultados de Tau2 (69,0%) apuntan a uso agéntico en el modelo base.
- Capacidades multilingües: MMMLU del 83,4% en el modelo base 12B Unified; no se detallan los idiomas concretos.
- No se documenta en esta ficha si las cuantizaciones GGUF conservan íntegramente las capacidades de visión y audio del modelo base.

## Casos de uso

- Asistente conversacional local en equipos modestos: con 0,39 GB en Q4_K_M y ~1 GB de RAM/VRAM, puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp u Ollama para responder consultas de chat multi-turno.
- Prototipado rápido de aplicaciones con formato Gemma 4: el prompt de turnos (`<|turn>system`, `<|turn>user`, `<|turn>model`) permite integrar el modelo en pipelines de desarrollo sin infraestructura de servidor.
- Automatización de tareas de código en local: la calibración incluye instrucciones de código Python y el modelo base obtiene 72,0% en LiveCodeBench v6, lo que lo hace adecuado para autocompletado y generación de fragmentos en entornos sin conexión.
- Soporte de function calling en asistentes personales: el corpus de calibración incluye tool calling y el modelo base puntúa 69,0% en Tau2, por lo que puede gestionar invocaciones de herramientas en flujos sencillos.
- Evaluación y comparación de cuantizaciones: disponer de Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo permite medir la degradación de calidad frente al peso BF16 en tareas de chat y matemáticas.
- Despliegue en LM Studio, Jan u Open WebUI para uso personal: los archivos GGUF son directamente importables en estas interfaces, lo que facilita pruebas de usuario final sin escribir código.
- Razonamiento matemático asistido sin conexión: los datos de calibración incluyen GSM8K y el modelo base alcanza 77,5% en AIME 2026 sin herramientas, útil para resolver problemas paso a paso en entornos aislados.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base `google/gemma-4-12B-it-assistant` antes de la cuantización, según la model card del repositorio. No se han publicado resultados específicos de las versiones GGUF.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (audio, menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM/RAM estimada: ~1,1 GB para Q8_0; ~1,0 GB para Q6_K y Q5_K_M; Q4_K_M es la opción más ligera con 0,39 GB de archivo.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada. Por el tamaño (423M), cualquier GPU de consumo reciente (por ejemplo, RTX 3060 o superior) puede alojarlo con holgura; también funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según los tags y la model card.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens por segundo.
- Variantes iQuant adicionales (IQ4_NL, IQ4_XS, IQ3_M, etc.) disponibles en el repositorio `ggufvault/gemma-4-12B-it-assistant-i1-GGUF` para reducir aún más el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-assistant-GGUF (Q4_K_M) | 423M | no disponible | apache-2.0 | GGUF, llama.cpp, Ollama, LM Studio |
| google/gemma-4-12B-it-assistant (base) | no disponible en esta ficha | no disponible | apache-2.0 | Peso original en el Hub |
| ggufvault/gemma-4-12B-it-assistant-i1-GGUF | 423M | no disponible | apache-2.0 | GGUF con cuantizaciones iQuant |
| Gemma 4 E4B | no disponible | no disponible | no disponible | Familia Gemma 4 |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría de tamaño y tarea. La comparativa más directa es con el propio modelo base y con las variantes iQuant del mismo autor.

## Limitaciones y advertencias

- La discrepancia entre el nombre "12B" y los 423M de parámetros reales puede inducir a error al estimar capacidad y requisitos; conviene verificar el tamaño efectivo antes de integrarlo.
- Las cuantizaciones K-quant introducen pérdida de precisión frente al BF16; la model card no publica métricas de degradación específicas para estas variantes.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no se cuantifica; los modelos de 423M suelen presentar mayor propensión a errores factuales que modelos de mayor tamaño.
- El modelo base muestra un rendimiento bajo en HLE sin herramientas (5,2%), lo que indica limitaciones en tareas de conocimiento avanzado.
- No se especifican los idiomas soportados ni el grado de cobertura multilingüe de las cuantizaciones.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que el modelo base `google/gemma-4-12B-it-assistant` comparta esa licencia, ya que la model card no detalla términos adicionales del autor original.
- No se confirma que las capacidades de visión y audio del modelo base se conserven en las versiones GGUF de este repositorio; el tag `any-to-any` aparece, pero no se documenta el soporte multimodal en llama.cpp para esta arquitectura.
- El repositorio tiene 0 likes y 991 descargas, con fecha de actualización reciente; no hay evidencia comunitaria de validación de calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio iQuant: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo Q4_K_M recomendado: https://huggingface.co/ggufvault/gemma-4-12B-it-assistant-GGUF/resolve/main/gemma-4-12B-it-assistant-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
