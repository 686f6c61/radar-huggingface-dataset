# inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 4.000 millones de parametros publicado por inclusionAI el 23 de diciembre de 2026. No se entrena desde cero: fusiona 16 especialistas de codigo abierto (10 generalistas y 6 verticales), todos ellos ajustados a partir del mismo checkpoint base Qwen/Qwen3.5-4B, en un unico modelo en bfloat16 mediante la tecnica CADS-Flow, sin reentrenamiento ni sobrecoste de inferencia.

El objetivo es consolidar en un solo checkpoint capacidades que normalmente obligan a desplegar varios modelos: OCR y parsing de documentos, codigo y razonamiento matematico, salida estructurada, razonamiento espacial, medicina, comercio electronico y multilingue (con foco en africano y portugues/brasileno). Es relevante ahora porque las mejoras publicadas frente a la base son sustanciales en tareas de razonamiento y conocimiento (MATH-500 +28,6 puntos, MMLU +26,0, GSM8K +18,7, MMMU +15,9) manteniendo el coste de un modelo de 4B y con cuantizaciones GGUF oficiales listas para usar.

La arquitectura subyacente es la de Qwen3.5-4B, descrita en la model card unicamente por su identificador de familia (qwen3_5); el detalle interno de atencion y capas no se explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, image-text-to-text); detalle interno no disponible |
| Parametros totales | 4B (4.000 millones, segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se evaluan ventanas de 16K en modo thinking y benchmarks de 4K) |
| Tipos de cuantizacion | BF16 (pesos completos en la raiz), GGUF Q8_0, GGUF Q4_K_M, mmproj-F16.gguf (proyector de vision sin perdida) |
| Idiomas soportados | en, zh, multilingual (etiquetas de la model card); especialistas adicionales en lenguas africanas y portugues/brasileno |
| Licencia | other (no se detallan los terminos en la informacion disponible) |
| Formato de pesos | safetensors (BF16) y GGUF (con imatrix) |

Tamano del repositorio: 17,6 GB. Descargas registradas: 2010. Likes: 12.

## Arquitectura y entrenamiento

El modelo no se entrena: es el resultado de un model merge. Bajo la etiqueta UniMerge y el metodo CADS-Flow, inclusionAI fusiona 16 especialistas derivados del mismo checkpoint base Qwen/Qwen3.5-4B en un unico modelo en `bfloat16`, con cero reentrenamiento y cero sobrecoste de inferencia. Los especialistas cubren dos bloques:

- **Generalistas LLM (5):** Qwen3.5-4B-3D-Coder (codigo 3D y razonamiento), Qwen3.8-4B-Distill (matematicas y razonamiento), h2o-lightning-4b (salida estructurada), NeoHorse-1-4B (tool use y codigo), OCC-4B (codigo).
- **Generalistas MLLM (5):** OCRia-1 y LightOnOCR-3-4B (OCR de documentos) y, segun los enlaces de la model card, los experimentos multimodales correspondientes.
- **Verticales (6):** ZoomGain-4B, crs-4b, AfriqueQwen3.5-4B-50Langs-Instruct-v1 (50 lenguas, foco africano), S5-nano, MedChain-R1-4B (medicina) y CaPtain-4B; ademas de especialistas de comercio electronico (WeMM-Ecom-4B) y de modelo de bolsillo (WePocketModel1.0-4B).

La innovacion tecnica destacable es el propio algoritmo de fusion CADS-Flow, documentado en el paper arXiv:2612.38977. Los benchmarks se evaluan tanto en modo estandar como en un modo "16K thinking" (razonamiento extendido con etiquetas think) para MATH-500 y LiveCodeBench. La model card incluye un proyector multimodal en formato `mmproj-F16.gguf`, lo que indica que el modelo mantiene la torre de vision del Qwen3.5-4B base tras la fusion.

## Capacidades

- Generacion de texto, razonamiento general, matematicas y codigo (especialistas de math, 3D-coder y OCC).
- Comprension de imagenes y texto: pipeline `image-text-to-text`, tambien etiquetado como VLM/MLLM.
- OCR y parsing de documentos (OCRia-1, LightOnOCR-3-4B), evaluado en olmOCR-Bench.
- Razonamiento espacial y visual (vstar, HR-Bench-4K, ZoomBench, EmbSpatial).
- Razonamiento medico/sanitario (MedChain-R1, VQA-RAD, MedMCQA).
- Dominio de comercio electronico (WeMM-Ecom, Chinese-EcomQA).
- Tool calling / function calling (especialista NeoHorse-1-4B) y salida estructurada / decisiones JSON (h2o-lightning-4b, Jev-Decisions).
- Capacidades multilingues: ingles y chino ademas de un especialista de 50 lenguas (AfriqueQwen3.5) y portugues/brasileno (maritaca-ai/S5-nano, BLUEX).
- Modo thinking con contexto extendido a 16K para tareas de razonamiento (MATH-500, LiveCodeBench).
- Soporte de inferencia vialog Llama.cpp, Ollama o LM Studio gracias al GGUF oficial.

## Casos de uso

- **Extraccion y parsing de documentos en produccion:** el modelo hereda OCRia-1 y LightOnOCR-3-4B y alcanza 47,89 en olmOCR-Bench frente a 44,51 de la base. Se usaria como pipeline unico para digitalizar facturas, contratos y PDFs, evitando mantener dos modelos separados de OCR y LLM.
- **Atencion al cliente multilingue:** combina zh, en y un especialista de 50 lenguas; puede atender conversaciones multilingues con una sola instancia de 4B y salida estructurada (JSON) para encaminar tickets automaticamente.
- **Generacion de codigo asistida en CI/CD:** con soporte de tool calling y un especialista de codigo, puede integrarse en pipelines que generen parches, tests o revisiones automaticas, usando Q4_K_M para ahorrar VRAM en runners.
- **Analisis de imagenes medicas de apoyo (no diagnostico):** los benchmarks en VQA-RAD (56,32) y MedMCQA (66,20) lo hacen util para consultas informativas o clasificacion preliminar en, por ejemplo, un sistema de triaje que aun requiera validacion humana.
- **Razonamiento matematico y tutorizacion:** con +18,65 puntos en GSM8K y +28,6 en MATH-500, sirve para aplicaciones de resolucion de problemas con explicaciones en modo thinking a 16K de contexto.
- **Comercio electronico:** el especialista WeMM-Ecom y Chinese-EcomQA (79,19) permiten catalogar imagenes de producto, generar descripciones y responder preguntas sobre artefactos.
- **Asistente con vision en el borde de la red:** el GGUF Q4_K_M y mmproj-F16 permiten desplegarlo en portatil o maquina con GPU consumer para tareas de OCR y VQA offline.
- **Razonamiento espacial para robots o interfaces:** EmbSpatial (79,60, +11 sobre base) y vstar habilitan tareas de comprension de escenas y GUI en prototipos de agentes.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-4B) | UniMerge | Delta |
| :--- | ---: | ---: | ---: |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| MATH-500 (16K thinking) | 50,40 | 79,00 | +28,60 |
| LiveCodeBench (16K) | 28,00 | 30,86 | +2,86 |
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |

Agregados publicados por el autor: Common-8 con promedio mejorado de 67,04 a 73,92 (+6,88) y 15 benchmarks de especialista con promedio de 58,53 a 67,03 (+8,50). No se han publicado comparaciones directas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de tamaños de fichero, los pesos BF16 en la raiz suman 17,6 GB de repositorio (incluye GGUF adicionales); el Q8_0 y Q4_K_M reducen ese footprint, pero no se detalla el tamano concreto de cada fichero.
- GPU recomendadas: no se indican en la informacion disponible.
- Cabe en consumer GPU: la existencia de GGUF Q4_K_M y mmproj-F16 sugiere que si es desplegable en GPU consumer, pero no se especifica modelo ni vram minima.
- Opciones de despliegue: transformers (via Hugging Face), llama.cpp, Ollama y LM Studio, todos ellos soportados por los GGUF oficiales del directorio `gguf/`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | other | Publico en HF, diciembre 2026 |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Publico en HF |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | other | Variante del mismo autor |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | other | Variante del mismo autor |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8B | no disponible | other | Variante del mismo autor |

Los unicos comparables directos disponibles en la informacion son la base Qwen3.5-4B y las variantes de la familia Uni-Merge (0,8B, 4B, 9B) y el modelo Uni-Merge-Qwen3.5-4B-General-10in1. No se proporcionan datos que permitan comparar con modelos de terceros.

## Limitaciones y advertencias

- Licencia "other": los terminos no se detallan en la informacion proporcionada; es imprescindible revisar las condiciones del autor antes de uso comercial.
- Los benchmarks se reportan en modo 16K thinking para MATH-500 y LiveCodeBench; los resultados no son directamente comparables con inferencias sin razonamiento extendido.
- El modelo base se declara bajo etiquetas generales (en, zh, multilingual); el soporte real de las 50 lenguas del especialista africano no esta cuantificado mas alla de AfriMMLU.
- Los datos de VRAM, latencia y throughput no estan disponibles; los requisitos deben validarse empiricamente antes de fijar infraestructura.
- Riesgo de alucinacion no cuantificado por el autor; las mejoras en MMLU, MMMU y HallusionBench (+8,20) indican menor alucinacion visual, pero no eliminada.
- Los resultados medicos (MedMCQA +0,30, VQA-RAD +1,55) son marginales: no es un modelo apto para uso clinico.
- El merging de 16 especialistas puede introducir interferencias entre dominios; no se reportan evaluaciones de regresion por tarea individual.
- Modelo de 4B: en tareas de codigo el margen es pequeno (LiveCodeBench +2,86 frente a base) y no supera a modelos mayores del mismo ambito.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1/tree/main/gguf
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Contacto: yanhong.sjtu@gmail.com
