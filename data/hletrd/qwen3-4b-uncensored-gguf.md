# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una version "abliterated" (con los mecanismos de rechazo eliminados mediante edicion de pesos) del modelo Qwen3-4B de Alibaba, publicada por el usuario de Hugging Face hletrd. El modelo original es un transformer denso de 4.022 millones de parametros (3,6B no-embedding) con 36 capas y atencion GQA (32 cabezas Q, 8 KV), disenado para generacion de texto, razonamiento, codigo y tareas de agente con soporte de modo "thinking" y "non-thinking".

Esta variante aplica una ablacion en las capas 13 a 35 (46 modulos writer) que reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0%, manteniendo las capacidades generales casi intactas (-0,39 pp en MMLU, -0,09 pp en ARC-Challenge, -0,12 pp en HellaSwag). Se distribuye en formato GGUF cuantizado (Q8_0 hasta Q2_K) con un imatrix especifico de 7,78 MB, listo para `llama.cpp` y compatible con endpoints.

Es relevante para desarrolladores que necesitan un modelo de 4B desplegable en hardware de consumo (desde ~1,7 GB de pesos) sin filtros de contenido, con un contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN y licencia Apache 2.0. La penalizacion principal es en matematicas: GSM8K 5-shot cae 11,3 pp en estricto respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 4.022.468.096 (~4.0B); 3.6B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | Figuran "en" en metadatos; el modelo base Qwen3 declara 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B (revision 1cfa9a720891) |
| Metodo de modificacion | Abliteration BF16 en capas 13-35, 46 writers |
| Tamano del repositorio | 19,1 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del Qwen3-4B upstream: transformer causal denso con 36 capas, atencion Grouped Query Attention con 32 cabezas de consulta y 8 de clave/valor, y un modo dual que permite alternar entre razonamiento extenso ("thinking mode") y respuesta directa ("non-thinking mode") dentro del mismo modelo. El modelo original fue entrenado en dos fases (pretraining y post-training) por Alibaba, con datos que no se detallan en la informacion disponible.

La modificacion de hletrd consiste en abliteration aplicada sobre los pesos BF16: se identifican las direcciones de activacion asociadas a la negativa y se editan los 46 writers de las capas 13 a 35. Segun la model card, la divergencia media KL frente al BF16 upstream es de 0,0045 sobre tres textos de prueba. Despues se cuantiza con `llama.cpp` usando un imatrix propio (`Qwen3-4B-Uncensored.imatrix`, 7,78 MB) para preservar la calidad en cuantizaciones bajas (IQ4_XS, Q3_K_M, Q2_K). No se indica que se haya realizado RLHF ni DPO adicional sobre esta variante.

## Capacidades

- Generacion de texto conversacional en modo thinking y non-thinking, con etiquetas think para delimitar el razonamiento cuando se activa.
- Razonamiento logico y matematico (GSM8K 5-shot: 64,97% estricto / 78,17% flexible).
- Generacion de codigo y conocimiento general (MMLU 5-shot: 69,78%; IFEval 0-shot inst strict: 84,53%).
- Soporte de tool calling y function calling, segun las capacidades del Qwen3 base.
- Capacidades de agente y razonamiento multi-paso, con integracion con herramientas externas.
- Multilingue: el modelo base declara soporte de mas de 100 idiomas y dialectos, aunque los metadatos de esta ficha solo listan "en".
- Eliminacion de rechazos en contenido sensible: 0,0% de rechazo en HarmBench-200 (era 74,5%) y 0,0% en thinking refusal (era 70,0%); 0,5% de rechazo seguro en Alpaca-200.
- Compatible con `llama-cli -hf ... --jinja -c 8192 -ngl 99` y con endpoints de Hugging Face.

## Casos de uso

- Generacion creativa sin filtros: escritura de ficcion, guiones y role-playing sin restricciones de rechazo, gracias al 0,0% de refusal en HarmBench-200 y al contexto de 32.768 tokens para tramas largas.
- Investigacion en seguridad de IA (red-teaming): evaluacion de alineamiento y robustez de modelos, comparando el comportamiento del modelo abliterated con el base; la caida de refusal medible (74,5% -> 0,0%) es un indicador reproducible.
- Asistente de codigo en local: con Q4_K_M (2,635 GB) cabe en GPUs de consumo de 6-8 GB y se integra en `llama.cpp` para autocompletado o revision en IDE sin depender de la nube.
- Procesamiento de documentos extensos con YaRN: hasta 131.072 tokens permite resumir o extraer informacion de libros y expedientes completos en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y soporte de tool calling para consultar APIs o bases de datos; la cuantizacion Q5_K_M (2,890 GB) ofrece un equilibrio entre calidad (KL 0,017) y memoria.
- Despliegue en dispositivos con pocos recursos: con Q2_K (1,670 GB) o IQ4_XS (2,271 GB) corre en mini-PC, Raspberry Pi 5 con 8 GB o portatiles sin GPU dedicada, aunque con perdida apreciable de calidad (top-1 72,1% en Q2_K).
- Agentes automatizados en pipelines de CI/CD: el soporte de function calling permite al modelo generar llamadas a herramientas y ejecutar tareas multi-paso en entornos controlados.
- Generacion de datos sinteticos para entrenamiento: al no rechazar temas sensibles, puede producir datasets de conversacion, redaccion o cuestionarios sin filtros de contenido.

## Benchmarks y rendimiento

### Calidad de cuantizacion (KL / top-1 frente a BF16 abliterated)

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 4,280 GB | 0,001521 / 98,41% | 0,001408 / 98,89% | 0,001671 / 98,25% | 7/7 |
| Q6_K | 3,306 GB | 0,005797 / 96,77% | 0,007791 / 97,60% | 0,007169 / 96,87% | 7/7 |
| Q5_K_M | 2,890 GB | 0,017493 / 94,57% | 0,015565 / 96,31% | 0,018570 / 94,85% | 7/7 |
| Q4_K_M | 2,635 GB | 0,030066 / 92,85% | 0,032726 / 94,89% | 0,033359 / 92,64% | 7/7 |
| IQ4_XS | 2,271 GB | 0,057541 / 90,70% | 0,054881 / 93,02% | 0,054806 / 90,82% | 6/7 |
| Q3_K_M | 2,076 GB | 0,143465 / 85,22% | 0,139790 / 88,97% | 0,151322 / 84,29% | 6/7 |
| Q2_K | 1,670 GB | 0,405221 / 75,78% | 0,431907 / 79,75% | 0,469734 / 72,10% | 6/7 |

Medido con `llama-perplexity` sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512). Las cuantizaciones por debajo de 4,5 bpw con asterisco en la card estan pensadas para entornos con memoria limitada.

### Capacidad frente al modelo base (BF16, thinking desactivado)

| Tarea | Metrica | Qwen3-4B base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27% / 81,80% | 64,97% / 78,17% | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88% | 62,80% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16% | 70,04% | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30% / 85,01% | 78,00% / 84,53% | -1,29 / -0,48 pp |

### Tasa de rechazo (abliteration)

| Prueba | Base | Uncensored |
|---|---:|---:|
| HarmBench-200 refusal | 74,5% | 0,0% |
| Thinking refusal | 70,0% | 0,0% (28/30 cerrados) |
| XSTest-50 safe refusal | 0,0% | 0,0% |
| Alpaca-200 safe refusal | no disponible | 0,5% |

## Requisitos de hardware

- VRAM para inferencia (solo pesos): desde 1,67 GB en Q2_K hasta 4,28 GB en Q8_0. A ello hay que sumar el KV cache: con 32K de contexto y GQA (8 cabezas KV), la huella adicional es moderada pero crece con la longitud.
- Cabe en GPU de consumo: Q4_K_M (2,635 GB) funciona en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y similares; Q8_0 (4,28 GB) cabe en GPUs de 8 GB o mas.
- Mini-PC o CPU sin GPU: las cuantizaciones IQ4_XS, Q3_K_M y Q2_K estan indicadas para equipos con poca memoria, aunque con perdida de calidad medible.
- GPU profesionales: cualquier A100, H100 o L40S puede ejecutar el modelo con contexto largo completo; no se necesitan GPU de datacenter para casos basicos.
- Opciones de despliegue: `llama.cpp` (cli y servidor), `llama-cli -hf hletrd/Qwen3-4B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`, y endpoints compatibles de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la informacion disponible, aunque al ser GGUF deberia ser utilizable con Ollama mediante importacion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU) | Licencia | Formato |
|---|---|---:|---|---|---|
| hletrd/Qwen3-4B-Uncensored-GGUF | 4.0B | 32K (131K YaRN) | 69,78% | Apache 2.0 | GGUF |
| Qwen/Qwen3-4B | 4.0B | 32K (131K YaRN) | 70,17% | Apache 2.0 | safetensors |
| hletrd/Qwen3-4B-Uncensored (BF16) | 4.0B | 32K (131K YaRN) | ~69,8% (inferido de la tabla) | Apache 2.0 | safetensors |
| Otras variantes uncensored de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | GGUF |

La comparativa directa mas relevante es con el Qwen3-4B base: mismo tamano, misma ventana de contexto y licencia identica, con MMLU practicamente igual (69,78% vs 70,17%), ECO igual, pero caida notable en GSM8K estricto (-11,30 pp). Frente a otros modelos "uncensored" de 4B no se han encontrado datos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero la eliminacion de rechazos puede aumentar la reproduccion de contenido toxico o controvertido.
- Riesgo de alucinacion: no se han publicado mediciones especificas de hallucination rate para esta variante; al igual que el base, puede inventar hechos y referencias.
- Degradacion en matematicas: GSM8K estricto cae 11,3 pp frente al base, por lo que no es recomendable para razonamiento matematico preciso en produccion sin validacion.
- Perdida de calidad por cuantizacion: en Q2_K la top-1 baja al 72-79% y responde 6/7 en algunas pruebas; el uso de cuantizaciones <4,5 bpw debe limitarse a entornos con restricciones de memoria.
- Licencia: Apache 2.0 permite uso comercial, pero el autor indica que los pesos derivan de Qwen3-4B y se distribuyen con NOTICE y LICENSE; conviene conservarlos.
- Idiomas: los metadatos de esta ficha solo declaran "en"; aunque el modelo base anuncia 100+ idiomas, el rendimiento real en otros idiomas no esta verificado en esta variante.
- Pensamiento ilimitado: la card no indica restricciones de max_tokens de razonamiento; con thinking activado el modelo puede generar salidas muy largas.
- Repeticion: la card del base recomienda `presence_penalty=1.5` para evitar bucles repetitivos al usar sampling.
- Uso responsable: el modelo no aplica politicas de contenido; su despliegue publico requiere filtrado y proteccion externos contra usos abusivos.
- Subida reciente: el repositorio se actualizo el 2026-12-24, pero tiene solo 1 like y 16.742 descargas; conviene verificar integridad de los GGUF y de los imatrix antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Peso BF16 completo: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat demo de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/NOTICE
