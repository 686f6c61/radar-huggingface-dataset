# ggufvault/gemma-4-12B-it-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-12B-it` de Google. La conversión la firma el usuario ggufvault mediante `llama.cpp` con cuantizaciones estaticas del tipo K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es de tipo any-to-any con arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) y 11,96 mil millones de parametros.

Su relevancia actual radica en que permite ejecutar en hardware de consumo un modelo multimodal (texto, imagen y audio) de casi 12B con capacidades de razonamiento, codigo, matemáticas y tool calling, sin depender de una API en la nube. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y conserva la plantilla de chat nativa Gemma 4 Turn Format y el soporte de `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), any-to-any |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; los benchmarks del modelo base reportan pruebas MRCR v2 a 128k |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M...) en repo aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 33,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gemma 4 Unified de Google, orientada a procesamiento any-to-any (texto, imagen y audio), con un modulo de proyeccion multimodal (`mmproj`) propio de los GGUF de vision. El repositorio no detalla componenetes internos como atencion lineal, capas MoE o mecanismos de decodificacion especulativa, por lo que no hay informacion disponible sobre innovaciones tecnicas concretas.

Los datos de entrenamiento del modelo base no se incluyen en la informacion proporcionada. Si se documenta el proceso de cuantizacion: la calibracion se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando un equilibrio entre chat multi-turno, function calling, razonamiento matemático y codigo. Los valores de muestreo por defecto del modelo fuente son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generacion de texto, razonamiento y matemáticas (el modelo base reporta AIME 2026 sin herramientas 77,5% y GPQA Diamond 78,8%).
- Generacion y comprensión de codigo (LiveCodeBench v6 72,0% y Codeforces ELO 1659 en el modelo base).
- Capacidades multimodales de vision (MMMU Pro 69,1%, MATH-Vision 79,7%, OmniDocBench 1,5 con distancia de edicion media de 0,164).
- Capacidades de audio en el modelo base (CoVoST 38,5; FLEURS 0,069).
- Soporte de tool calling y function calling mediante la plantilla Gemma 4 Turn Format (con bucles de herramientas corregidos y `--jinja`).
- Rendimiento en tareas de agentes y multi-step reasoning (Tau2 promedio 69,0%).
- Modo de razonamiento extendido con etiquetas think, segun se deduce de la referencia "no think" en la tabla comparativa del modelo base.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: el modelo base reporta 83,4% en MMMLU, aunque no se enumeran idiomas en la ficha.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling integrado, ejecutando funciones de consulta de pedidos o agendamiento desde un servidor local Ollama o LM Studio.
- Procesamiento de documentos y facturas: su rendimiento en OmniDocBench 1,5 (0,164) y MMMU Pro permite extraer informacion estructurada de imagenes de documentos e integrarla en flujos de backoffice.
- Generacion de codigo en local: instalar Q6_K o Q4_K_M en una estacion de trabajo para asistir en completado y revision de codigo sin enviar datos a servicios externos.
- Analisis de imagen medica o tecnica en entornos regulados: el modelo base reporta 48,7% en MedXPertQA MM, suficiente para exploracion asistida pero no diagnostico, y el despliegue local ayuda a cumplir requisitos de privacidad.
- Agente de investigacion offline: usar el modo con razonamiento (etiquetas think) para descomponer problemas matematicos y tecnicos sin acceso a internet.
- Traduccion y transcripcion multimodal: el modelo base ofrece CoVoST 38,5 y FLEURS 0,069, lo que permite integrarlo en pipelines de voz-a-texto para grabaciones.
- Chatbot sucursal en hardware de consumo: con Q4_K_M puede ejecutarse en portatiles con 16-24 GB de RAM o en una RTX 4090, sustituyendo suscripciones a APIs.

## Benchmarks y rendimiento

Datos copiados del modelo base `google/gemma-4-12B-it` (referencia pre-cuantizacion). No se han reportado resultados especificos para las versiones cuantizadas GGUF en la informacion disponible.

| Metrica | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 E4B | Gemma 3 27B (no think) |
|---|---:|---:|---:|---:|---:|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 69,4% | 67,6% |
| AIME 2026 sin herramientas | 77,5% | 88,3% | 89,2% | 42,5% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 52,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 940 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 58,6% | 42,4% |
| Tau2 (promedio de 3) | 69,0% | 68,2% | 76,9% | 42,2% | 16,2% |
| HLE sin herramientas | 5,2% | 8,7% | 19,5% | no disponible | no disponible |
| MMMLU | 83,4% | 86,3% | 88,4% | 76,6% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 52,6% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,181 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 59,5% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | 28,7% | no disponible |
| CoVoST | 38,5 | no disponible | no disponible | 35,54 | no disponible |
| FLEURS (menor es mejor) | 0,069 | no disponible | no disponible | 0,08 | no disponible |
| MRCR v2 8 needles 128k | 43,4% | 44,1% | 66,4% | 25,4% | 13,5% |

## Requisitos de hardware

- VRAM estimada para inferencia solo-texto (11,96B): Q8_0 ~12,7 GB, Q6_K ~9,8 GB, Q5_K_M ~8,4 GB, Q4_K_M ~7,1 GB. Para multimodal hay que sumar el proyecto `mmproj` (habitualmente 0,5-1,5 GB).
- GPU recomendadas: A100 40 GB u H100 para Q8_0 sin restricciones; RTX 4090 (24 GB) puede ejecutar Q8_0 con margen; RTX 3090 (24 GB) idem; RTX 4080 (16 GB) para Q6_K o Q5_K_M.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas para Q4_K_M y Q5_K_M (RTX 4070 Ti, 3080 Ti, 4070); en CPU con 16-24 GB de RAM es viable a baja velocidad.
- Opciones de despliegue: llama.cpp (cliente CLI y servidor), Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja esta embebida y agrega `--jinja`.
- Latencia y throughput: no disponible; dependera de la cuantizacion, GPU y contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Gemma 4 12B Unified (este) | 11,96B | 128k inferido por MRCR | 77,2% | Apache 2.0 | GGUF en ggufvault |
| Gemma 4 26B A4B | 26B (MoE) | no disponible | 82,6% | Apache 2.0 | GGUF en ggufvault |
| Gemma 4 31B | 31B | no disponible | 85,2% | Apache 2.0 | GGUF en ggufvault |
| Gemma 3 27B (no think) | ~27B | no disponible | 67,6% | Gemma license (no confirmada en esta ficha) | no disponible |

No hay informacion disponible sobre modelos comparables de otros fabricantes (Llama, Qwen, Mistral) en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo base de Google debe evaluarse por sesgos conocidos de su familia.
- Alucinacion: es un riesgo inherente a los LLM; HLE sin herramientas 5,2% y HLE con busqueda vacio en la tabla sugieren baja fiabilidad en tareas de conocimiento de frontera sin apoyo de herramientas o recuperacion externa.
- Contexto: la ficha no declara ventana de contexto oficial; los 128k se deducen del benchmark MRCR v2, no de la especificacion del autor.
- Idiomas: aunque se reporta MMMLU 83,4%, no se enumeran idiomas soportados; el rendimiento en castellano no esta verificado en la ficha.
- Licencia: Apache 2.0, permite uso comercial y modificacion, pero debe respetarse la atribucion correspondiente a Google y al autor de la cuantizacion.
- Cuantizacion: los resultados de benchmarks corresponden al modelo base en precision completa; las versiones Q4_K_M y Q5_K_M pueden degradar especialmente tareas de codigo y matematicas. El autor no publica evaluaciones post-cuantizacion.
- Multimodal: los archivos GGUF de vision requieren cargar el proyecto `mmproj`; si el runtime no lo soporta, las capacidades de imagen y audio quedan desactivadas.
- Prompt format: debe utilizarse la plantilla Gemma 4 Turn Format con `<turn|>` y `<eos>` como tokens de parada; usar plantillas alternativas puede degradar la calidad.
- Entidades con nombre y terminos tecnicos: el idioma del modelo y la fecha (2026) implican posible falta de datos recientes en el conocimiento preentrenado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Linea upstream: https://huggingface.co/google/gemma-4-12B
- Perfil del autor: https://huggingface.co/ggufvault
- Repo de cuantizaciones iMatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Hipervisor llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
