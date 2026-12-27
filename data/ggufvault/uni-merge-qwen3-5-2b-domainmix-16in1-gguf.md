# ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF es la versión cuantizada en formato GGUF del modelo inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, un modelo multimodal de 2,27 B de parámetros derivado de la línea Qwen3.5-2B y construido mediante fusión de dominios («DomainMix-16in1», fusión de 16 especializaciones). El repositorio ha sido publicado por el usuario ggufvault y ofrece cuantizaciones estáticas K-Quant del modelo base, pensadas para ejecución local con llama.cpp, Ollama, LM Studio y herramientas compatibles.

El interés de esta ficha reside en dos factores: por un lado, bajar a 2 B de parámetros un modelo que mantiene capacidades de visión e imagen-a-texto (pipeline `image-text-to-text`, con proyector multimodal `mmproj`), lo que lo sitúa en el rango de ejecución en GPU de consumo y portátiles; por otro, la fusión de dominios reportada por el autor del modelo base, que según las cifras de la model card mejora de forma notable tareas de razonamiento matemático y visión-OCR frente al Qwen3.5-2B original.

La licencia Apache 2.0, el chat template ChatML con soporte de etiquetas think y el formato GGUF con fichero mmproj para visión lo convierten en una opción práctica para prototipos de agentes visuales y OCR en local. No obstante, la ausencia de datos de contexto máximo y de cuantizaciones IQ en este repositorio (publicadas en otro repo hermano) son limitaciones a tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-a-texto con proyector `mmproj`) |
| Parametros totales | 2,27 B (metadatos Hub: 1.942.653.248 pesos; model card: 2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas con llama.cpp + mmproj); cuantizaciones iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado `ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

Arquitectura multimodal tipo Qwen3.5: un LLM decodificador (clase `Qwen3_5ForConditionalGeneration`) acompañado de un codificador visual y un proyector multimodal exportado como `mmproj`, lo que permite entrada de imagen y texto. El chat template es ChatML («Qwen / Thinking-Ready»), de 7.755 caracteres, embebido en la clave `tokenizer.chat_template` del GGUF, con tokens de parada `<|im_end|>` y `<|im_start|>`. El soporte de etiquetas think indica un modo de razonamiento explícito por etapas.

El modelo base no es un entrenamiento desde cero: procede de la línea Qwen3.5-2B y ha sido generado por inclusiónAI mediante fusión de modelos de dominio («DomainMix-16in1»). La model card del cuantizador no detalla número de tokens de entrenamiento ni composición del dataset original; sí describe la composición del corpus de calibración usado por ggufvault: `vlm_multimodal`, formado por sondas VLM de OCR, GUI y gráficos, junto con Bartowski v5 y teknium/OpenHermes-2.5. El propósito declarado del calibrado es alinear las cuantizaciones para prompts de layout OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. No consta información sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada estándar Qwen.
- Comprensión imagen-texto (pipeline `image-text-to-text`): análisis de imágenes, gráficos y capturas de pantalla.
- OCR y análisis de layout documental (calibración específica sobre sondas OCR/GUI/Chart).
- Grounding de coordenadas y análisis de interfaces GUI (orientado a agentes de escritorio/navegador).
- Modo de razonamiento con etiquetas think («Thinking-Ready»), según el chat template.
- Tool calling / function calling: el template incluye bloque `<tools>` con JSON y formato `<tool_call>` para emisión de llamadas a herramientas.
- Capacidades multilingües: inglés y chino como idiomas principales, además de etiqueta «multilingual»; entre los benchmarks del autor aparecen OCR en tailandés (ThaiOCRBench) y turco (TurkishOCR-Bench), lo que sugiere cobertura adicional en visión.
- Razonamiento matemático y de código, si bien en el rango limitado esperable para un modelo de 2 B con razón/entrenamiento de fusión.

## Casos de uso

- Procesamiento local de documentos: el modelo puede recibir páginas escaneadas y devolver texto estructurado, aprovechando la calibración OCR y el soporte `mmproj` en llama.cpp sin depender de servicios externos.
- Agentes visuales de escritorio: con grounding de coordenadas y formato de tool calling, se puede construir un bucle que observe una captura y emita acciones sobre la interfaz (ScreenSpot-Pro como referencia, aunque los números son bajos, ~24,6).
- Asistencia en análisis de gráficos y paneles: interpretación de tablas, ejes y series para informes automáticos en pipelines de BI, con la ventaja de ejecutarse en GPU de consumo.
- Atención al cliente multimodal: chat multi-turno en inglés o chino que admite texto e imagen (por ejemplo, capturas del error del usuario) para triaje de incidencias.
- Asistente de estudio en razonamiento matemático: el modo think y la mejora reportada en MATH-500 (+45,8 puntos frente al base) lo hacen útil para explicaciones paso a paso, aunque no para matemáticas avanzadas.
- Extracción de información en dominios verticales médicos: VQA-RAD y PathVQA muestran mejoras moderadas, lo que permite prototipos de búsqueda sobre radiografías o patologías en lamport的开发, siempre con supervisión humana.
- Prototipado de agentes de código asistido con tool calling: para tareas cortas de edición, llamadas a funciones y consultas a herramientas, más apropiado para formularios y automatizaciones que para generación de código compleja (LiveCodeBench 13,71).

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base antes de cuantizar, copiados por el autor de la model card de inclusiónAI. No hay mediciones específicas de las cuantizaciones GGUF en la información disponible.

| Categoría | Benchmark | Base | UniMerge | Δ |
|---|---|---:|---:|---:|
| General multimodal | MMMU | 36,00 | 43,44 | +7,44 |
| Razonamiento | BBH | 37,78 | 42,67 | +4,89 |
| Chino | C-Eval | 54,09 | 57,73 | +3,64 |
| Multimodal EN | MMBench-EN | 82,30 | 84,90 | +2,60 |
| Multimodal | MMStar | 59,73 | 62,27 | +2,54 |
| Razonamiento | ARC-Challenge | 80,46 | 81,14 | +0,68 |
| Alucinación visual | HallusionBench | 68,03 | 68,66 | +0,63 |
| LLM general | GSM8K | 20,70 | 80,97 | +60,27 |
| LLM general | MMLU | 33,47 | 65,33 | +31,86 |
| Llama medical | MedMCQA | 47,80 | 51,50 | +3,70 |
| MLLM general | ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| MLLM general | olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| MLLM general | TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| MLLM general | ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| MLLM vertical | VQA-RAD | 49,67 | 56,32 | +6,65 |
| MLLM vertical | PathVQA | 32,50 | 39,00 | +6,50 |
| MLLM vertical | Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| MLLM vertical | EmbSpatial | 64,70 | 68,50 | +3,80 |
| Thinking 16K | MATH-500 | 12,00 | 57,80 | +45,80 |
| Thinking 16K | GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| Thinking 16K | LiveCodeBench | 1,71 | 13,71 | +12,00 |

Medias reportadas: Common-8 improved avg (7 benchmarks) 59,77 → 62,97 (+3,20); Specialist improved avg (14 benchmarks) 36,83 → 51,83 (+15,00). Cabe notar que los valores absolutos de GPQA-Diamond, LiveCodeBench y MATH-500 siguen siendo bajos en términos absolutos para razonamiento avanzado, reflejo del tamaño de 2 B.

## Requisitos de hardware

- VRAM estimada para inferencia (2,27 B de parámetros): ~2,4 GB en Q4_K_M; ~3 GB en Q5_K_M; ~3,5 GB en Q6_K; ~4,5 GB en Q8_0. Hay que añadir la memoria del codificador visual (mmproj) y el KV cache, que dependerá del contexto elegido (no disponible).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para holgura y contextos largos; A10G/L4 24 GB y A100/H100 para servidores, todas ellas sobredimensionadas para un modelo de 2,27 B.
- GPU de consumo: cabe sin problema en GPU de 8 GB, incluso en Q8_0; también es viable en portátiles con 6 GB, con cuantizaciones Q4_K_M.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según el autor; también es posible vLLM/TGI con el modelo base en safetensors, aunque el repo ofrecido es solo GGUF. Para visión es necesario cargar el fichero `mmproj`.
- Latencia y throughput: no disponible en la información proporcionada. A título orientativo no confirmado, un modelo de 2 B en Q4_K_M con RTX 4090 suele superar las decenas de tokens por segundo, pero no hay mediciones oficiales en este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Competencias clave |
|---|---:|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (GGUF) | 2,27 B | no disponible | Sí (mmproj) | Apache 2.0 | MMMU 43,44; GSM8K 80,97; OCR multilingüe |
| Qwen/Qwen3.5-2B (upstream) | ~2 B | no disponible | Sí | Apache 2.0 (según upstream) | Mismo linaje; puntuaciones más bajas reportadas en la tabla (MMLU 33,47, MATH-500 12,00) |
| ggufvault i1-GGUF (IQ4_NL/IQ4_XS/IQ3_M) | 2,27 B | no disponible | Sí | Apache 2.0 | Misma familia cuantizada con iMatrix, para menor VRAM |

Alternativas de tamaño similar y visión (no incluidas en la información proporcionada, por lo que no se aportan cifras): otros GGUF Qwen2.5-VL-3B y modelos tipo Gemma 3 4B; no hay datos comparativos disponibles en el material recibido.

## Limitaciones y advertencias

- Tamaño de 2 B: rendimiento absoluto bajo en tareas de razonamiento profundo (GPQA-Diamond 21,21, LiveCodeBench 13,71), no apto como sustituto de modelos grandes en matemáticas avanzadas o programación compleja.
- Riesgo de alucinación en contenido visual: HallusionBench 68,66 indica que queda margen; debe validarse en dominios críticos (médico, legal, financiero).
- Idiomas: el conjunto declarado se reduce a en, zh y «multilingual» sin detalle; los benchmarks de OCR turco y tailandés sugieren cobertura parcial, pero no hay garantías para español u otros idiomas.
- Longitud de contexto no documentada en el repositorio: no es posible planificar ventanas de 32K/128K sin confirmar en la model card del base (no incluida aquí).
- Calibración orientada a OCR/GUI: en tareas muy alejadas de visión documental o chat, la calidad puede degradarse de forma desigual.
- Licencia Apache 2.0: uso comercial permitido en principio, aunque conviene verificar las obligaciones del modelo base de Qwen y de inclusiónAI (procedencia de datos de fusión) antes de producción.
- No hay métricas de cuantización publicadas: las cifras de la model card corresponden al base, no a Q4_K_M ni a otras cuantizaciones; el impacto de la cuantización no está medido.
- Repositorio con 0 descargas y 0 likes: no hay verificación comunitaria ni casos de uso reportados.
- El chat template contiene bloques de sistema con herramientas; el uso indebido de llamadas a herramientas puede derivar en ejecuciones no deseadas si no se restringe el parser en llama.cpp/Ollama.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-GGUF
- Modelo base (inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Línea upstream (Qwen/Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio hermano con cuantizaciones iMatrix iQuants: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
