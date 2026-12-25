# ggufvault/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B It GGUF es una conversión cuantizada a formato GGUF del modelo google/gemma-4-12B-it, publicada por ggufvault el 21 de diciembre de 2026. Se trata de un modelo multimodal "any-to-any" de 11.907.350.576 parámetros (aproximadamente 11,96B), construido sobre la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), que procesa entradas de texto, imagen y audio, y está orientado a ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El problema que resuelve es doble: por un lado, ofrece una alternativa cuantizada (Q8_0, Q6_K, Q5_K_M, Q4_K_M) de un modelo de clase 12B que en su versión original ocupa bastante más espacio; por otro, incluye el archivo `mmproj` necesario para conservar las capacidades de visión en el ecosistema GGUF, algo que no siempre está disponible en todas las conversiones comunitarias. La conversión mantiene la plantilla de chat canónica de Gemma 4 (compatible con `--jinja`) y emplea una calibración denominada `bartowski_v6`, que mezcla chat multiturno, tool calling, matemáticas de razonamiento (GSM8K) y código (OpenHermes-2.5 y python_code_instructions_18k_alpaca).

Su relevancia actual reside en que permite desplegar un modelo multimodal de ~12B en GPUs de consumo, con licencia Apache 2.0 y con cifras de referencia publicadas para el modelo base en tareas de razonamiento, código, visión y audio, lo que facilita la comparación directa con modelos de la misma categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), familia Transformer multimodal |
| Parametros totales | 11.907.350.576 (aproximadamente 11,96B) |
| Parametros activos | No disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base publica resultados de MRCR v2 a 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para visión) y plantilla Jinja2 embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `Gemma4UnifiedForConditionalGeneration`, identificada como `gemma4_unified` en el tag del repositorio. Es un modelo multimodal unificado (etiquetado `any-to-any`) que integra texto, imagen y audio en un único pipeline de generación, con el pipeline de Hub `image-text-to-text`. Los pesos servidos corresponden al checkpoint instruct (`google/gemma-4-12B-it`), que deriva del modelo base `google/gemma-4-12B`. No se detallan en la información proporcionada el número de cabezas, capas, dimensiones ocultas ni si la atención es estándar o de tipo híbrido.

El proceso de cuantización se realizó con llama.cpp mediante conversión K-Quant estática. La calibración usó el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, combinando chat multiturno, tool calling, razonamiento matemático y código. No se indica en la ficha si el modelo base empleó RLHF, DPO u otra técnica de alineación, ni el número de tokens de entrenamiento. La plantilla de chat es la "Gemma 4 Turn Format" oficial, con tokens de parada `<turn|>` y `<eos>`, y los valores por defecto de muestreo del `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto conversacional en formato de turnos Gemma 4, con soporte de modo de razonamiento (etiquetas think) según la plantilla canónica.
- Procesamiento de imagen: entrada image-text-to-text con archivo `mmproj` incluido en el repositorio.
- Procesamiento de audio: el modelo base publica resultados en CoVoST y FLEURS.
- Razonamiento matemático y de competición (resultados publicados en AIME 2026 y MATH-Vision para el modelo base).
- Generación de código y programación competitiva (LiveCodeBench v6, Codeforces ELO).
- Tool calling y function calling: la plantilla Jinja2 canónica incluye macros para formatear parámetros de herramientas y bucles de llamadas a funciones.
- Razonamiento multi-paso y uso de agentes (Tau2).
- Comprensión de documentos y OCR a partir de imágenes (OmniDocBench 1.5).
- Capacidades multilingües: el modelo base reporta MMMLU, aunque la ficha indica "idiomas: no disponibles".

## Casos de uso

- **Asistente local multimodal en escritorio**: ejecutable con LM Studio, Ollama o Jan, el modelo procesa una captura de pantalla o una foto junto con una pregunta en texto. Es adecuado porque el repositorio incluye los archivos `mmproj` y las cuantizaciones Q4_K_M/Q5_K_M caben en GPUs de consumo.
- **OCR y extracción estructurada de documentos**: el modelo base obtiene 0,164 de distancia de edición media en OmniDocBench 1.5; se puede usar para convertir facturas o informes escaneados en JSON aplicando la plantilla de chat canónica con el prompt de sistema adecuado.
- **Agente con tool calling en local**: la plantilla Jinja2 gestiona el formateo de parámetros y los bucles de herramientas; el modelo base marca 69,0% en Tau2 (media sobre 3), lo que lo hace apto para flujos de agentes con funciones internas.
- **Asistente de programación sin conexión**: con 72,0% en LiveCodeBench v6 y 1659 de ELO en Codeforces para la variante 12B Unified, puede integrarse en editores con backend llama.cpp para autocompletado y explicación de código.
- **Tutoría matemática con razonamiento visible**: los 77,5% en AIME 2026 sin herramientas del modelo base permiten usarlo en aplicaciones educativas que muestran el razonamiento antes de la respuesta final.
- **Transcripción y traducción de audio**: el modelo base reporta 38,5 en CoVoST y 0,069 en FLEURS, por lo que puede emplearse en pipelines de subtitulado o análisis de llamadas desde una máquina local.
- **Análisis de imágenes técnicas**: con 79,7% en MATH-Vision y 69,1% en MMMU Pro, es viable para resolver diagramas y gráficos en un entorno sin envío de datos a la nube.

## Benchmarks y rendimiento

Cifras del modelo base `google/gemma-4-12B-it` copiadas en la model card (referencia previa a la cuantización, no medidas sobre los GGUF):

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
| MMMU Pro | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

No se publican mediciones específicas de los GGUF cuantizados (perplejidad o degradación tras la cuantización) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con 11,96B de parámetros, Q8_0 ronda los 12-13 GB de pesos, Q6_K en torno a 9,5-10 GB, Q5_K_M cerca de 8,5 GB y Q4_K_M alrededor de 7-7,5 GB. Hay que sumar el `mmproj` (varios cientos de MB, no especificado en la ficha) y el KV cache, que depende del contexto.
- **GPU de centro de datos**: A100 40GB, H100 o L40S permiten Q8_0 con contexto amplio y varios usuarios concurrentes.
- **GPU de consumo**: RTX 4090 (24 GB) ejecuta Q8_0 con margen; RTX 4080/4070 Ti Super (16 GB) cubre Q6_K o Q5_K_M con contexto moderado; RTX 3060 12GB admite Q4_K_M o Q5_K_M con contexto reducido; GPUs de 8 GB deberían recurrir al repo i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M) o a Q4_K_M con offload parcial en CPU.
- **Despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos mencionados en la ficha). El repositorio está marcado como `endpoints_compatible`.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU Pro | Codeforces ELO | Licencia |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este) | 11,96B | No dispon. (128k en MRCR del base) | 77,2% | 1659 | Apache 2.0 |
| Gemma 4 26B A4B | 26B totales (MoE) | No dispon. | 82,6% | 1718 | No disponible en la ficha |
| Gemma 4 31B | 31B | No dispon. | 85,2% | 2150 | No disponible en la ficha |
| Gemma 3 27B (no think) | 27B | No dispon. | 67,6% | 110 | No disponible en la ficha |

Entre las alternativas del mismo repositorio, la variante i1-GGUF (`ggufvault/gemma-4-12B-it-i1-GGUF`) ofrece cuantizaciones IQ más agresivas (IQ4_NL, IQ4_XS, IQ3_M) pensadas para GPUs con menos VRAM. No se han proporcionado datos de modelos comparables de otros fabricantes (Qwen, Llama, Mistral) en la información disponible.

## Limitaciones y advertencias

- **Alucinación**: no se documenta ninguna medida específica; el rendimiento en HLE sin herramientas es bajo (5,2%), lo que indica limitaciones en conocimiento de nicho y razonamiento de frontera.
- **Contexto**: la ficha no declara la longitud de contexto soportada por esta conversión; el modelo base rinde peor a 128k (43,4% en MRCR v2) frente a sus variantes mayores, por lo que contextos muy largos degradan la recuperación de información.
- **Idiomas**: no se especifica la lista de idiomas soportados en la ficha; aunque el modelo base reporta MMMLU, la cobertura real por idioma debe validarse.
- **Cuantización**: las pérdidas de calidad respecto al checkpoint FP/BF16 no están documentadas; se recomienda evaluar en la tarea concreta y usar Q8_0 o Q6_K si hay VRAM.
- **Multimodalidad**: requiere el archivo `mmproj` correspondiente y un runtime llama.cpp reciente; no todas las interfaces (Ollama, LM Studio) cargan proyecciones multimodales de forma equivalente.
- **Plantilla de chat**: el repositorio advierte de que el formato de turnos y los tokens `<turn|>`/`<eos>` son obligatorios; usar plantillas genéricas produce respuestas degradadas. Es necesario `--jinja` para el formateo de herramientas.
- **Licencia**: Apache 2.0 en la ficha del cuantizador; conviene verificar la licencia del modelo base `google/gemma-4-12B-it` antes de un uso comercial, ya que los modelos Gemma han usado históricamente condiciones propias.
- **Trazabilidad**: el repositorio tiene 0 likes y 1876 descargas en la fecha de consulta; es una conversión comunitaria, no oficial de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Repositorio i1-GGUF (cuantizaciones IQ): https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo pre-entrenado: https://huggingface.co/google/gemma-4-12B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
