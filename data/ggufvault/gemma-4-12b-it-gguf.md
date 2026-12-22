# ggufvault/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B IT en formato GGUF es una cuantización estática (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo google/gemma-4-12B-it, publicada por ggufvault y generada con llama.cpp. El modelo base es un modelo multimodal de 11.960 millones de parámetros con arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified), capaz de procesar entradas de imagen y texto y de generar respuestas conversacionales, con capacidades declaradas de audio en el modelo original.

Su relevancia radica en que permite desplegar localmente un modelo de 12B con visión y contexto largo en hardware de consumo, usando runtimes estándar como llama.cpp, Ollama, LM Studio, Jan u Open WebUI. La cuantización K-Quant estática reduce el peso del modelo manteniendo una fidelidad razonable respecto al original, y el repositorio incluye la plantilla de chat oficial de Gemma 4 (formato de turnos) lista para usar con `--jinja`.

La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales. El repositorio acumula 1274 descargas y ocupa 33,0 GB, coherente con la publicación de múltiples variantes de cuantización y del proyector multimodal (mmproj) necesario para las capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), transformer multimodal |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el benchmark MRCR v2 usa 128k tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estática); variantes IQ4_NL, IQ4_XS, IQ3_M en ggufvault/gemma-4-12B-it-i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `gemma4_unified` (clase `Gemma4UnifiedForConditionalGeneration`), un transformer multimodal que acepta texto e imagen como entrada y produce texto como salida. El pipeline declarado es `image-text-to-text` y los tags incluyen `any-to-any`, `multimodal` y `vision`, con un proyector `mmproj` que habilita el procesamiento de imágenes dentro de llama.cpp. El modelo base es `google/gemma-4-12B-it`, y la cuantización se realizó con llama.cpp mediante conversión K-Quant estática.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original. La model card de la cuantización sí documenta el corpus de calibración utilizado: `bartowski_v6`, un mix híbrido de chat, herramientas, código y cadena de pensamiento compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de muestreo por defecto del modelo original son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generación de texto conversacional con plantilla de chat oficial de Gemma 4 (formato de turnos, tokens de parada `<turn|>` y `<eos>`).
- Procesamiento de imágenes (image-text-to-text) mediante el proyector mmproj incluido en el repositorio.
- Razonamiento matemático y de código: los benchmarks del modelo base incluyen AIME 2026, LiveCodeBench v6, Codeforces ELO y GPQA Diamond.
- Tool calling y function calling: la plantilla Jinja2 embebida soporta bucles de llamadas a herramientas y formateo de parámetros; el tag `eval-results` y el benchmark Tau2 confirman capacidades de agente.
- Razonamiento multi-paso y modo de pensamiento (thinking): la model card menciona contenido de "thinking" en la plantilla; el modelo base tiene variantes "no think" en la comparativa.
- Capacidades multilingües: el benchmark MMMLU del modelo base sugiere soporte multilingüe, aunque el listado de idiomas no está disponible.
- Capacidades de audio declaradas en el modelo base (CoVoST, FLEURS en la tabla de benchmarks), aunque la cuantización GGUF no documenta soporte de audio explícito.
- Contexto largo: el benchmark MRCR v2 con 8 agujas a 128k indica manejo de ventanas extensas.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno e interpretar capturas o imágenes enviadas por el usuario (por ejemplo, capturas de error o recibos) gracias al proyector mmproj y a la ventana de contexto extensa.
- Asistente de código en local: con LiveCodeBench v6 del 72,0% en el modelo base, es adecuado para autocompletado, revisión de código y generación de scripts integrados en editores mediante Ollama o LM Studio.
- Agentes con tool calling: la plantilla oficial soporta function calling y el benchmark Tau2 (69,0%) indica capacidad para tareas de agente; se puede usar en pipelines que consulten APIs o bases de datos.
- Análisis de documentos e imágenes: con MMMU Pro del 69,1% y OmniDocBench 1.5 de 0,164 en el base, sirve para extracción de información de documentos escaneados, tablas y figuras.
- Razonamiento matemático asistido: AIME 2026 del 77,5% y MATH-Vision del 79,7% lo hacen útil para tutoría o resolución de problemas con apoyo visual.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser GGUF con cuantizaciones Q4_K_M y Q5_K_M, cabe en GPU de consumo y permite prototipado offline de asistentes multimodales.
- Resumen y búsqueda sobre contexto largo: el rendimiento en MRCR v2 a 128k (43,4% en el base) permite tareas de recuperación de información en documentos extensos, aunque con limitaciones frente a modelos mayores.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base google/gemma-4-12B-it antes de la cuantización, copiados de su model card. No hay benchmarks específicos de las versiones GGUF publicadas.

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

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB en Q8_0 (11,96B parámetros a ~8 bits), 9-10 GB en Q6_K, 8-9 GB en Q5_K_M y 7-8 GB en Q4_K_M, más el proyector mmproj para visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090 o RTX 4080 para Q6_K/Q5_K_M; A100/H100 solo si se necesita throughput alto o contexto muy extenso.
- GPU de consumo: cabe en RTX 4070 Ti (12 GB) con Q4_K_M o Q5_K_M; en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) solo con Q4_K_M y contexto reducido, o mediante descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag `endpoints_compatible`). No se documenta soporte de vLLM o TGI para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 12B IT (GGUF, este repo) | 11,96B | hasta 128k (según benchmark) | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 26B A4B | no disponible (MoE, 4B activos según nombre) | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 31B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Gemma 3 27B (no think) | 27B | no disponible | Apache 2.0 | Hugging Face |

Frente a Gemma 4 31B y 26B A4B, el 12B Unified pierde entre 5 y 8 puntos en MMLU Pro y GPQA Diamond, pero ofrece un tamaño mucho menor y un rendimiento en Tau2 (69,0%) prácticamente igual al del 26B A4B (68,2%). Frente a Gemma 3 27B, el 12B Unified mejora de forma sustancial en todos los benchmarks (por ejemplo, LiveCodeBench v6 72,0% frente a 29,1%, y MMLU Pro 77,2% frente a 67,6%) con menos de la mitad de parámetros.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos conocidos en la documentación disponible; al tratarse de un modelo entrenado con datos web, es esperable un sesgo similar al de otros modelos de la familia Gemma.
- Alucinación: el rendimiento en HLE no tools (5,2%) y HLE with search no disponible para este tamaño indica limitaciones en razonamiento de alta dificultad; en producción conviene validar salidas factuales.
- Contexto e idioma: la longitud máxima de contexto no está documentada de forma explícita; aunque el benchmark MRCR llega a 128k, el rendimiento a esa longitud es modesto (43,4%). El listado de idiomas soportados no está disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-12B-it por si añade términos adicionales.
- Cuantización: las versiones Q4_K_M y Q5_K_M introducen pérdida de calidad respecto al modelo original; los benchmarks de la tabla corresponden al modelo sin cuantizar y no representan el rendimiento de los GGUF.
- Visión: el soporte de imagen depende de cargar el proyector mmproj; sin él, el modelo opera solo con texto.
- Audio: aunque el modelo base declara capacidades de audio, la cuantización GGUF no documenta soporte de audio.
- Producción: no hay benchmarks de latencia ni de throughput publicados para estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo upstream: https://huggingface.co/google/gemma-4-12B
- Variantes IQ: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
