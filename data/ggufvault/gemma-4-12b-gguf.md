# ggufvault/gemma-4-12B-GGUF

## Resumen
`ggufvault/gemma-4-12B-GGUF` es la conversión cuantizada en formato GGUF (Q6_K) del modelo multimodal `google/gemma-4-12B`, realizada por el usuario ggufvault con llama.cpp. Empaqueta 11.907.350.576 parámetros (11,96B) en un único archivo de 10,03 GB, junto con el proyector multimodal `mmproj-gemma-4-12B-Q8_0.gguf` de 0,16 GB, lo que permite ejecutar el modelo con entrada de imagen y texto (image-text-to-text) en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite desplegar en local un modelo de la familia Gemma 4 con capacidades de visión, razonamiento y audio (etiquetas `any-to-any` en la model card) sin necesidad de GPU de datacenter, manteniendo según el autor una retención de calidad "casi perfecta" en razonamiento y generación de código frente a los pesos originales. El repo fue creado el 22 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 603 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), multimodal transformer |
| Parámetros totales | 11.907.350.576 (11,96B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el benchmark del modelo base evalúa 128k con MRCR v2) |
| Tipos de cuantización | Q6_K (este repo); el autor indica además IQ4_NL, IQ4_XS, IQ3_M en el repo hermano `ggufvault/gemma-4-12B-i1-GGUF`; la model card menciona conversión estática K-Quant Q8_0 / Q6_K / Q5_K_M / Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF separado (`mmproj`) |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal de tipo "unified" (clase `Gemma4UnifiedForConditionalGeneration`), con 11,96B de parámetros en los pesos base. La model card etiqueta la capacidad como `any-to-any`, `multimodal` y `vision`, y el pipeline es `image-text-to-text`, por lo que el modelo acepta imágenes y texto y genera texto; los benchmarks del modelo base incluyen también métricas de audio (CoVoST, FLEURS). Para el funcionamiento visual en GGUF se requiere el archivo `mmproj-gemma-4-12B-Q8_0.gguf` (0,16 GB).

Esta ficha corresponde a una cuantización estática K-Quant generada con llama.cpp a partir de `google/gemma-4-12B`. El corpus de calibración utilizado por el cuantizador es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card cita los valores por defecto de muestreo de `generation_config.json`: temperature=1.0, top_p=0.95, top_k=64.

## Capacidades
- Generación de texto y razonamiento, con benchmarks del modelo base en MMLU Pro, GPQA Diamond, AIME 2026 y HLE.
- Generación de código (LiveCodeBench v6, Codeforces ELO) y matemáticas (AIME 2026, MATH-Vision).
- Visión: entrada de imagen y texto (MMMU Pro, OmniDocBench 1.5, MedXPertQA MM).
- Audio: el modelo base reporta CoVoST y FLEURS; en el repo GGUF no se detalla el soporte de audio (etiqueta `any-to-any` en la model card).
- Soporte de tool calling: indicado en las etiquetas (`eval-results`, calibración con datos de tool calling) y en el benchmark Tau2 (69,0% en el modelo 12B).
- Razonamiento multi-paso y agentes: Tau2 promedio de 3 (69,0%) en el modelo base.
- Capacidades multilingües: MMMLU (83,4% en el modelo base); lista de idiomas no disponible.
- Formato de prompt Gemma 4 Turn con tokens de parada `<turn|>` y `<eos>`; etiquetas de razonamiento tipo "think" mencionadas en la model card del ecosistema.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas, facturas) gracias al soporte multimodal y al pipeline image-text-to-text; puede desplegarse en Ollama con `ollama run hf.co/ggufvault/gemma-4-12B-GGUF:Q6_K`.
- Asistente de código local: con 72,0% en LiveCodeBench v6 y 1659 ELO en Codeforces (modelo base), es adecuado para autocompletado y revisión de código en entornos sin conexión mediante llama.cpp o LM Studio.
- Extracción de información de documentos: OmniDocBench 1.5 con distancia de edición media 0,164 en el modelo base; útil para convertir PDFs y formularios escaneados a texto estructurado con el proyector `mmproj`.
- Agentes con tool calling: Tau2 de 69,0% en el modelo base permite construir agentes que invocan funciones y APIs en flujos multi-paso, integrables en un servidor OpenAI-compatible de llama.cpp.
- Despliegue en escritorio para investigación: con 10,03 GB de peso Q6_K y ~12,2 GB de VRAM/RAM mínimos, cabe en GPU consumer de 16 GB o en una estación con 24 GB, permitiendo reproducir experimentos de razonamiento matemático (AIME 2026 77,5%).
- Análisis de imágenes médicas o técnicas: MedXPertQA MM de 48,7% y MMMU Pro de 69,1% en el modelo base indican utilidad para preclasificación de imágenes especializadas en prototipos, no para diagnóstico clínico.
- Evaluación de calidad de cuantizaciones: el repo incluye calibración y datos de referencia del modelo base, útil para comparar el degradado de Q6_K frente a IQ4 en el repo hermano i1-GGUF.

## Benchmarks y rendimiento

Datos copiados por el autor de `google/gemma-4-12B` (referencia pre-cuantización, no medidos sobre el Q6_K):

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE sin herramientas | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (visión) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio, *) | 38,5 | - | - | - |
| FLEURS (menor es mejor, *) | 0,069 | - | - | - |
| MRCR v2 8 agujas 128k | 43,4% | 44,1% | 66,4% | 13,5% |

No se han publicado resultados de benchmarks específicos del archivo GGUF Q6_K en la información disponible.

## Requisitos de hardware
- VRAM/RAM mínima indicada por el autor: ~12,2 GB para `gemma-4-12B-Q6_K.gguf` (10,03 GB) más ~0,8 GB para el proyector `mmproj-gemma-4-12B-Q8_0.gguf` (0,16 GB).
- GPU recomendadas: no disponibles de forma explícita; con 12-14 GB de VRAM se puede cargar en offload completo (`-ngl 99`). Cabe en RTX 4090 (24 GB), RTX 4080/3090 (16-24 GB) y RTX 3080 Ti/4070 Ti Super (16 GB); en GPUs de 12 GB conviene reducir capas en GPU.
- No está confirmado para destinos más pequeños: no se ofrece Q4_K_M o Q5_K_M en este repo, aunque la model card menciona su existencia en la conversión. Para GPUs de 8-10 GB sería necesario acudir al repo i1-GGUF con cuantizaciones menores.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/gemma-4-12B-GGUF:Q6_K --mmproj-auto -ngl 99`), Ollama (`ollama run hf.co/ggufvault/gemma-4-12B-GGUF:Q6_K`), LM Studio, Jan y Open WebUI; compatible con endpoints OpenAI-compatible de llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-GGUF (este repo, Q6_K) | 11,96B | no disponible | 77,2% (base) | apache-2.0 | HF, Ollama, llama.cpp, LM Studio |
| Gemma 4 26B A4B | 26B (A4B) | no disponible | 82,6% | no disponible en esta ficha | no disponible |
| Gemma 4 31B | 31B | no disponible | 85,2% | no disponible en esta ficha | no disponible |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% | no disponible en esta ficha | no disponible |

La ventaja del 12B Q6_K frente a 26B A4B y 31B es el tamaño (10,03 GB frente a modelos que exceden los 14-20 GB en GGUF) con un rendimiento cercano en Tau2 (69,0% vs 68,2% en 26B A4B, donde el 12B incluso supera al 26B).

## Limitaciones y advertencias
- Riesgo de alucinación: HLE sin herramientas de solo 5,2% en el modelo base y BigBench Extra Hard de 53,0% indican que el razonamiento complejo sin apoyo externo es limitado; validar salidas en producción.
- Ventana de contexto: no se documenta en esta ficha; el benchmark MRCR v2 a 128k del modelo base arroja 43,4%, notablemente inferior al 26B A4B (44,1%) y 31B (66,4%), lo que sugiere degradación en contextos muy largos.
- Idiomas no listados: la model card no especifica el conjunto de idiomas soportados; verificar antes de usar en aplicaciones multilingües.
- Cuantización Q6_K: es una cuantización de 6 bits; la model card del autor afirma retención "casi perfecta", pero no hay benchmarks medidos sobre el GGUF en sí, por lo que conviene validar contra los pesos originales en la tarea concreta.
- Licencia apache-2.0 declarada en el repo; el modelo base `google/gemma-4-12B` puede tener términos propios (la familia Gemma suele usar Gemma Terms of Use); revisar la licencia del modelo base antes de uso comercial.
- Modelfile y soporte de audio: el repo es GGUF image-text-to-text; el soporte real de audio en llama.cpp/Ollama no está detallado.
- Formato de prompt obligatorio: el modelo usa el formato de turnos de Gemma 4 (`<|turn>`) y tokenizadores de parada `<turn|>` y `<eos>`; un formato incorrecto degrada la calidad de las respuestas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repo hermano de cuantizaciones IQ (iQuant): https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Archivo Q6_K: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/resolve/main/gemma-4-12B-Q6_K.gguf
- Proyector multimodal: https://huggingface.co/ggufvault/gemma-4-12B-GGUF/blob/main/mmproj-gemma-4-12B-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
