# ggufvault/Huihui-gemma-4-E2B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-E2B-it-abliterated-GGUF es una redistribucion cuantizada en formato GGUF del modelo huihui-ai/Huihui-gemma-4-E2B-it-abliterated, que a su vez deriva de google/gemma-4-E2B-it. El modelo original es un modelo multimodal de tipo image-text-to-text (etiquetado tambien como any-to-any) de la familia Gemma 4, con arquitectura Gemma4ForConditionalGeneration y un total declarado de 5.12B parametros en la model card (los metadatos del Hub indican 4.647.450.147 parametros). El paquete GGUF lo publica el usuario ggufvault bajo licencia Apache 2.0.

La variante "abliterated" es una modificacion del modelo instruct original que elimina los mecanismos de rechazo, lo que produce un modelo sin censura (uncensored). La cuantizacion GGUF esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio y herramientas compatibles, e incluye fichero mmproj para las capacidades de vision.

El modelo resulta relevante para quienes necesitan un modelo multimodal pequeno, ejecutable en equipos de consumo, sin las restricciones de rechazo del modelo original. Las cuantizaciones disponibles son Q8_0, Q6_K, Q5_K_M y Q4_K_M, todas de tipo K-quant estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, image-text-to-text / any-to-any) |
| Parametros totales | 5.12B segun model card; 4.647.450.147 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de la model card incluyen MRCR v2 a 128k, sin especificar la ventana oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para vision |
| Chat template | Gemma 4 Turn Format (Jinja2, 12.188 caracteres, compatible con --jinja) |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Parametros de muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |
| Tamano del repositorio | 18.4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Gemma4ForConditionalGeneration, que en la familia Gemma 4 combina un modelo de lenguaje con un codificador visual (y, segun los benchmarks de la model card, capacidades de audio en algunas variantes de la familia). El paquete GGUF incluye un fichero mmproj necesario para la inferencia multimodal con llama.cpp.

La model card no documenta el entrenamiento del modelo original ni el proceso de abliteration aplicado por huihui-ai; no se dispone de datos sobre numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion. La cuantizacion se realizo con llama.cpp mediante K-quants estaticos, calibrada sobre el corpus "bartowski_v6" (GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (Gemma 4 Turn Format).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el fichero mmproj.
- Etiquetado any-to-any, lo que sugiere soporte multimodal amplio, aunque no se detallan los modos concretos.
- Razonamiento matematico y resolucion de problemas, segun los benchmarks de la familia Gemma 4 E2B.
- Generacion de codigo, con resultados de LiveCodeBench v6 y Codeforces ELO en la referencia de la familia.
- Soporte de tool calling / function calling, deducible del chat template Jinja2 que formatea parametros de funciones y del corpus de calibracion.
- Modo de razonamiento (etiquetas think) implicito en la familia Gemma 4, con benchmarks "no tools" y "with search".
- Capacidad sin censura (abliterated): el modelo no aplica los mecanismos de rechazo del original.
- Capacidades multilingues: MMMLU de la familia en el 67.4% para E2B, pero sin lista de idiomas soportados.

## Casos de uso

- Asistente local multimodal sin censura: ejecucion en portatil o estacion de trabajo con Ollama o LM Studio para conversaciones sobre imagenes y texto sin restricciones de rechazo, usando Q4_K_M o Q5_K_M en GPU de consumo.
- Analisis de documentos e imagenes en local: el modelo procesa imagenes mediante mmproj y puede extraer texto o describir contenido en pipelines de digitalizacion que requieren privacidad de datos.
- Generacion de codigo en editor local: integracion en flujos con llama.cpp o Open WebUI para autocompletado y explicacion de codigo, aprovechando los resultados de LiveCodeBench v6 de la familia (44.0% en E2B).
- Prototipado de agentes con tool calling en entornos sin conexion: el chat template soporta formateo de funciones, lo que permite construir agentes multi-paso en investigacion local.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, sirve para estudiar comportamientos sin filtros de rechazo y comparar con el modelo original en tareas de alineacion.
- Educacion e investigacion academica: modelo pequeno (5.12B) y licencia Apache 2.0, adecuado para experimentos de cuantizacion, comparacion de K-quants frente a iQuants y analisis de degradacion por cuantizacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten inferencia en GPU consumer de 8-16 GB de VRAM para tareas de chat y vision basicas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la familia Gemma 4 originales (copiados de google/gemma-4-E2B-it), no a esta cuantizacion concreta ni a la variante abliterated. No se han publicado resultados de benchmarks especificos para esta cuantizacion.

| Benchmark | Gemma 4 E2B | Gemma 4 E4B | Gemma 4 12B Unified | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 60.0% | 69.4% | 77.2% | 67.6% |
| AIME 2026 (sin herramientas) | 37.5% | 42.5% | 77.5% | 20.8% |
| LiveCodeBench v6 | 44.0% | 52.0% | 72.0% | 29.1% |
| Codeforces ELO | 633 | 940 | 1659 | 110 |
| GPQA Diamond | 43.4% | 58.6% | 78.8% | 42.4% |
| Tau2 (media de 3) | 24.5% | 42.2% | 69.0% | 16.2% |
| BigBench Extra Hard | 21.9% | 33.1% | 53.0% | 19.3% |
| MMMLU | 67.4% | 76.6% | 83.4% | 70.7% |
| MMMU Pro (vision) | 44.2% | 52.6% | 69.1% | 49.7% |
| OmniDocBench 1.5 (menor es mejor) | 0.290 | 0.181 | 0.164 | 0.365 |
| MATH-Vision | 52.4% | 59.5% | 79.7% | 46.0% |
| MedXPertQA MM | 23.5% | 28.7% | 48.7% | no disponible |
| CoVoST (audio) | 33.47 | 35.54 | 38.5 | no disponible |
| FLEURS (menor es mejor) | 0.09 | 0.08 | 0.069 | no disponible |
| MRCR v2 8 needle 128k | 19.1% | 25.4% | 43.4% | 13.5% |

Cabe advertir que el proceso de abliteration puede degradar el rendimiento en tareas que dependen de la alineacion original, y la cuantizacion introduce perdida adicional, por lo que estos numeros son cotas superiores de referencia.

## Requisitos de hardware

- VRAM estimada: no confirmada en la documentacion; como referencia, un modelo de ~5B en Q4_K_M suele requerir alrededor de 3-4 GB, en Q5_K_M unos 3.5-4.5 GB, Q6_K unos 4-5 GB y Q8_0 unos 5.5-6.5 GB, mas el fichero mmproj para vision. El tamano total del repositorio (18.4 GB) sugiere margen para varios ficheros y mmproj.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput; el modelo cabe en la mayoria de GPU consumer actuales con 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas de 8 GB (Q4_K_M) y 12-16 GB con mas holgura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponible; depende de la cuantizacion y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-E2B-it-abliterated-GGUF (este) | 5.12B | no disponible | MMLU Pro 60.0% (familia E2B) | Apache 2.0 | GGUF, llama.cpp/Ollama |
| google/gemma-4-E2B-it | ~5B | no disponible | MMLU Pro 60.0% | Gemma Terms | HF |
| Gemma 4 E4B | mayor que E2B | no disponible | MMLU Pro 69.4% | Gemma Terms | HF |
| Gemma 3 27B (no think) | 27B | no disponible | MMLU Pro 67.6% | Gemma Terms | HF |

La ventaja de este paquete frente al original es la ejecucion local en formato GGUF con cuantizaciones moderadas y la ausencia de censura; la desventaja es la posible perdida de calidad por abliteration y cuantizacion y la incertidumbre sobre la ventana de contexto efectiva.

## Limitaciones y advertencias

- El modelo es abliterated: elimina los mecanismos de rechazo y puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion tipico de modelos de este tamano; los benchmarks de razonamiento (AIME 37.5%, GPQA 43.4%) indican capacidad limitada en tareas complejas.
- La cuantizacion K-quant introduce perdida adicional de precision, especialmente en Q4_K_M; la calidad respecto al original no esta medida.
- Ventana de contexto no documentada: no se debe asumir 128k aunque los benchmarks de la familia incluyan MRCR v2 a 128k.
- Idiomas soportados no disponibles en la model card.
- La licencia declarada es Apache 2.0, pero el modelo base google/gemma-4-E2B-it puede estar sujeto a los terminos de Gemma; conviene verificar antes de uso comercial.
- No se han publicado resultados de benchmarks de esta cuantizacion ni de la variante abliterated.
- El anterior repo tiene 0 descargas y 0 likes y fue creado el 2026-12-30, por lo que su validacion comunitaria es nula.
- Uso en produccion: requiere implementar filtros y evaluacion propia de seguridad y calidad.

## Enlaces

- https://huggingface.co/ggufvault/Huihui-gemma-4-E2B-it-abliterated-GGUF
- https://huggingface.co/huihui-ai/Huihui-gemma-4-E2B-it-abliterated
- https://huggingface.co/google/gemma-4-E2B-it
- https://huggingface.co/ggufvault/Huihui-gemma-4-E2B-it-abliterated-i1-GGUF
- https://github.com/ggml-org/llama.cpp
