# ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, publicado por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de 1.942.653.248 parametros en pesos completos (2,27B segun la model card) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje ascendente desde Qwen/Qwen3.5-2B.

El modelo base es un "merge" de dominio que combina 16 especializaciones sobre el checkpoint de Qwen3.5-2B, pensado para tareas de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. ggufvault publica cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) acompanadas de proyector multimodal (mmproj) para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de 2B con mejoras notables frente a su base en benchmarks de OCR, razonamiento matematico y vision medica, con licencia Apache 2.0 y un repositorio de 7,2 GB que cabe en equipos de consumo. La model card reporta mejoras de hasta +60,27 puntos en GSM8K y +45,80 en MATH-500 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-lenguaje) |
| Parametros totales | 1.942.653.248 (2,27B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, que integra un decodificador de lenguaje con un codificador visual para procesar entradas de imagen y texto. La variante Uni-Merge-DomainMix-16in1 se obtiene mediante tecnicas de model merging que fusionan 16 especializaciones de dominio sobre el checkpoint Qwen/Qwen3.5-2B, de modo que el modelo resultante conserva las capacidades generales del base mientras refuerza tareas verticales (OCR multilingue, vision medica, razonamiento matematico, grounding espacial y codigo).

Los detalles concretos del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion GGUF se ha generado con llama.cpp usando cuantizacion estatica (no iMatrix) y un corpus de calibracion especifico denominado vlm_multimodal, compuesto por sondas VLM de OCR/GUI/graficos, Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. El chat template empleado es ChatML (compatible con modo thinking) copiado del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el chat template es "Thinking-Ready").
- Procesamiento de imagen y texto (image-text-to-text) con proyector multimodal mmproj.
- OCR multilingue y analisis de layout, con soporte especialmente reforzado para ingles, chino, tailandes y turco.
- Analisis de graficos y grounding de coordenadas (ScreenSpot-Pro).
- Razonamiento matematico y cientifico (MATH-500, GSM8K, GPQA-Diamond).
- Generacion y razonamiento sobre codigo (LiveCodeBench).
- Tool calling / function calling mediante el formato `<tool_call>` del template ChatML.
- Dialogo conversacional multi-turno con plantilla ChatML.
- Capacidades multilingues (en, zh y multilingual).
- Vision medica especializada (VQA-RAD, PathVQA) y QA de comercio electronico en chino (Chinese-EcomQA).

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: el modelo puede extraer texto de imagenes y documentos en ingles, chino, tailandes y turco, aprovechando las mejoras reportadas en ThaiOCRBench (+14,13) y olmOCR-Bench (+2,60).
- Analisis de graficos e informes visuales: con el corpus de calibracion orientado a chart probes, es adecuado para interpretar graficos y responder preguntas sobre datos visuales en dashboards o informes.
- Automatizacion de interfaces graficas (GUI agents): el soporte de grounding de coordenadas (ScreenSpot-Pro) permite localizar elementos de interfaz a partir de capturas de pantalla.
- Asistente de comercio electronico en chino: el refuerzo en Chinese-EcomQA (+4,05) lo hace util para atencion al cliente y consultas de producto en mercados de habla china.
- Apoyo a diagnostico asistido por imagen: las mejoras en VQA-RAD (+6,65) y PathVQA (+6,50) permiten prototipar sistemas de pregunta-respuesta sobre imagenes medicas como apoyo, nunca como sustituto de criterio clinico.
- Tutoria matematica y resolucion de problemas paso a paso: con modo thinking y mejoras de +45,80 en MATH-500 y +60,27 en GSM8K, puede generar explicaciones detalladas de problemas de nivel escolar y universitario.
- Despliegue local en portatil o equipo de sobremesa: gracias a las cuantizaciones Q4_K_M y Q5_K_M con mmproj, puede ejecutarse en llama.cpp, Ollama o LM Studio sin GPU de datacenter.
- Agentes con tool calling: el template ChatML incluye formato de llamada a herramientas, lo que permite integrarlo en flujos de automatizacion que consultan APIs o ejecutan acciones.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden a cifras del modelo base **antes** de la cuantizacion (referencia pre-cuantizacion). No se reportan benchmarks de las versiones GGUF cuantizadas.

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| Media Common-8 (7 benchmarks) | 59,77 | 62,97 | +3,20 |
| GSM8K | 20,70 | 80,97 | +60,27 |
| MMLU | 33,47 | 65,33 | +31,86 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |
| MATH-500 | 12,00 | 57,80 | +45,80 |
| GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| LiveCodeBench | 1,71 | 13,71 | +12,00 |
| Media Specialist (14 benchmarks) | 36,83 | 51,83 | +15,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~2B en Q4_K_M suele ocupar del orden de 1,5-2 GB de pesos mas el proyector visual mmproj; Q8_0 se acerca a 2,5-3 GB. Son estimaciones orientativas, no cifras publicadas en la model card.
- GPU consumer: cabe previsiblemente en cualquier GPU con 6-8 GB de VRAM o superior (RTX 3060, RTX 4060, RTX 4070, RTX 4090). En CPU es viable con cuantizaciones Q4_K_M o Q5_K_M.
- GPU de datacenter: aunque no es necesario, puede ejecutarse en A100, H100 o L40S para servir multiples instancias.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card). El template ChatML embebido es compatible con `--jinja`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (GGUF) | ~2,27B | no disponible | apache-2.0 | Hugging Face (ggufvault) |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | ~2,27B | no disponible | apache-2.0 | Hugging Face (original) |
| Qwen/Qwen3.5-2B | ~2B (2,27B en la model card) | no disponible | no disponible en la informacion | Hugging Face |
| Versiones IQ (ggufvault i1-GGUF) | ~2,27B | no disponible | apache-2.0 | Hugging Face (repositorio paralelo) |

No se dispone en la informacion proporcionada de datos de benchmarks ni de contexto de otros modelos comparables de 2B multimodales, por lo que la comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo base sin cuantizar; las versiones Q4_K_M o Q5_K_M pueden degradar parcialmente tareas sensibles a precision como OCR, grounding o razonamiento matematico.
- La cuantizacion estatica puede introducir divergencias respecto al modelo original en prompts largos o con multiples imagenes.
- Los resultados de benchmarks verticales (medicion medica, OCR de idiomas concretos) son cifras de referencia; conviene validar en el dominio real antes de produccion.
- El soporte de idiomas declarado es en, zh y multilingual; no se certifica calidad en espanol ni en otras lenguas europeas.
- La longitud de contexto no esta disponible en la informacion proporcionada, por lo que no debe asumirse una ventana larga.
- El modelo base es un merge de dominios; los merges pueden degradar tareas generales no presentes en el conjunto de fusion.
- Requiere el archivo proyector mmproj para el procesamiento de imagen; usarlo sin mmproj desactiva las capacidades visuales.
- La licencia Apache 2.0 permite uso comercial, pero no se verifica aqui la trazabilidad legal de los datasets y merges originales del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Repositorio IQ (cuantizaciones iMatrix): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Modelo ascendente: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
