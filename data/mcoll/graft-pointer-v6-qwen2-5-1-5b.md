# mcoll/graft-pointer-v6-qwen2.5-1.5b

## Resumen

`graft-pointer-v6-qwen2.5-1.5b` es un adaptador de memoria externa con citacion por punteros desarrollado por mcoll, montado sobre el modelo base congelado `Qwen/Qwen2.5-1.5B-Instruct`. No es un modelo de lenguaje completo, sino un modulo de 124 MB que anade un encoder de slots, seis capas de cross-attention con compuertas (gating) y una cabeza de punteros bilineal para localizar y citar fragmentos de documentos recuperados. Resuelve el problema de la QA con fundamento (grounded QA): dado un conjunto de fragmentos recuperados, el modelo identifica la evidencia exacta y detecta conflictos entre documentos.

La arquitectura se apoya en las primeras 10 capas congeladas de Qwen2.5-1.5B para codificar hasta K=8 fragmentos de 128 tokens, y en seis capas de cross-attention insertadas en las posiciones 10, 13, 16, 19, 22 y 25 del transformer. Incluye una etapa 2 que desactiva el adaptador y usa el modelo base congelado sin modificar para leer literalmente los spans candidatos y ejecutar un juez de conflictos entre documentos en una sola pasada.

Es relevante por su eficiencia: funciona nativamente en Apple Silicon via MLX en cuantizacion 4-bit con aproximadamente 1,1 GB de RAM, y ofrece resultados de extraccion de campos estructurados y deteccion de conflictos con latencias de menos de un segundo por pagina. La licencia es MIT y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador pointer-network sobre transformer Qwen2.5-1.5B congelado; encoder de slots (10 capas), 6 capas de cross-attention con compuertas y cabeza de punteros bilineal |
| Parametros totales | No disponible (adaptador de 124,17 MB; el modelo base Qwen2.5-1.5B tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; procesa hasta K=8 fragmentos de 128 tokens cada uno (1.024 tokens de evidencia) |
| Tipos de cuantizacion | MLX 4-bit (modelo base `mlx-community/Qwen2.5-1.5B-Instruct-4bit`); adaptador en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`qwen_pointer_v6_1_5b_s10_adapter.safetensors`) |

## Arquitectura y entrenamiento

El adaptador congela por completo el modelo base Qwen2.5-1.5B-Instruct y anade tres componentes: un encoder de slots que procesa hasta 8 fragmentos recuperados de 128 tokens a traves de las primeras 10 capas congeladas de Qwen; seis capas de cross-attention con compuertas en las posiciones 10, 13, 16, 19, 22 y 25 (dejando las capas 26-27 despues de la compuerta final); y una cabeza de punteros bilineal que calcula `cite_q · slot_keys` para seleccionar el span exacto. Se anade tambien un LoRA de rango 8 sobre las capas 10 a 27. La etapa 2 desactiva el LoRA y la cross-attention y usa el Qwen base congelado sin modificar para leer los spans candidatos de forma literal y ejecutar un juez de conflictos entre documentos calibrado en una sola pasada.

El entrenamiento consistio en 800 pasos sobre una NVIDIA L4 con base congelada en bf16 y adaptador en fp32, batch_size=2, grad_accum=16, learning rate de 3e-4 y un multiplicador de learning rate para las compuertas de 30. La perdida final fue de 1,0813. El conjunto de datos mezcla seis fuentes: SQuAD v2, HotpotQA, MS MARCO, CodeSearchNet, Dolly y SciQ, ademas de ejemplos de abtencion cross-domain (el modelo aprende a no citar cuando la evidencia no esta presente).

## Capacidades

- Extraccion de campos estructurados desde HTML desordenado: el benchmark de 5 listados HTML con 45 campos tipados alcanza 45/45 (100,0%).
- Deteccion de conflictos entre documentos: juez calibrado en una pasada que identifica contradicciones entre fuentes con 9/10 aciertos en el conjunto adversarial.
- QA con fundamento (grounded QA): localiza el span exacto de evidencia y lo cita mediante punteros, sin generar texto libre.
- Abtencion calibrada: entrenado explicitamente para abstenerse cuando la evidencia no esta en los fragmentos recuperados.
- Extraccion de JSON: etiqueta `json-extraction` en la model card, orientada a salida estructurada.
- Localizacion de punteros en etapa 1: 112,4 ms para una consulta individual y 311,3 ms en lote de 9 consultas.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes multi-paso ni razonamiento encadenado mas alla de las dos etapas descritas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de datos de listados HTML desordenados: el modelo procesa paginas con estructura irregular y extrae 45 campos tipados con precision del 100% en el benchmark interno, a 945 ms por pagina. Adecuado para pipelines de scraping y normalizacion de datos inmobiliarios o de catalogos.
- Deteccion de contradicciones en expedientes legales: dado un conjunto de documentos, el juez de conflictos identifica afirmaciones incompatibles entre fuentes en una sola pasada (370 ms por caso), lo que permite marcar revisiones humanas en flujos de due diligence.
- QA documental con citacion verificable: en lugar de generar una respuesta libre, el modelo devuelve el span literal de la evidencia, lo que facilita la auditoria y reduce el riesgo de alucinacion en asistentes sobre documentacion interna.
- Enriquecimiento de resultados de busqueda: los fragmentos recuperados por un motor de busqueda se pasan al adaptador para localizar la frase exacta que responde a la consulta, con latencias de 112 ms por consulta en Apple Silicon.
- Procesamiento local en portatiles Apple: con aproximadamente 1,1 GB de RAM en MLX 4-bit, se puede ejecutar en un MacBook con M-series sin GPU dedicada, lo que habilita prototipos de extraccion de evidencia en el dispositivo.
- Moderacion de consistencia en bases de conocimiento: el juez de conflictos puede ejecutarse de forma periodica sobre articulos de una wiki o base documental para detectar datos contradictorios entre entradas.
- Extraccion de evidencia en dominios cientificos: el entrenamiento incluye SciQ, por lo que puede localizar pasajes de soporte en articulos o resumenes cientificos para tareas de verificacion de afirmaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple Silicon M4 Pro con MLX 4-bit y sin reranker:

| Benchmark | v5 (`span_layers=2`) | v6 (`span_layers=10`) |
|---|---|---|
| 5 listados HTML desordenados (45 campos tipados) | 43/45 (95,6%) · 1.078 ms/pagina | 45/45 (100,0%) · 945 ms/pagina |
| Conflictos adversariales entre documentos (10 casos) | 8/10 · 376 ms/caso | 9/10 · 370 ms/caso |
| Localizacion de punteros etapa 1 (1 consulta / lote de 9) | 48,8 ms / 211,4 ms | 112,4 ms / 311,3 ms |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,1 GB de RAM en MLX 4-bit sobre Apple Silicon (modelo base cuantizado mas adaptador de 124 MB).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; el entrenamiento se realizo en NVIDIA L4, por lo que la inferencia en GPU CUDA es tecnicamente posible pero no esta documentada en la model card.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; en el ecosistema CUDA cabria en GPUs con 2 GB o mas de VRAM, aunque no hay guia oficial.
- Opciones de despliegue: MLX (libreria `mlx`), con CLI incluida en el repositorio `llm-explorations/graft-pointer`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,4 ms por consulta individual y 311,3 ms en lote de 9 en etapa 1; 945 ms por pagina en extraccion de 45 campos; 370 ms por caso en deteccion de conflictos. Cifras medidas en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `graft-pointer-v6-qwen2.5-1.5b` | 124 MB de adaptador sobre Qwen2.5-1.5B | 8 fragmentos x 128 tokens | Pointer network con citacion y deteccion de conflictos | MIT | Hugging Face + GitHub |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | 32.768 tokens (segun especificacion de Qwen) | LLM generativo generalista | Apache 2.0 | Hugging Face |
| Adaptadores de QA extractiva tipo SQuAD (genericos) | Variable | No disponible | Extraccion de spans sin deteccion de conflictos | Variable | Hugging Face |

La comparativa directa con otros adaptadores de punteros no esta disponible en la informacion proporcionada. Frente al modelo base, el adaptador sacrifica generacion libre a cambio de citacion verificable y deteccion de conflictos, con un coste de memoria adicional minimo.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Limitado a 8 fragmentos de 128 tokens (1.024 tokens de evidencia); no escala a contextos largos sin cambios arquitectonicos.
- El benchmark de conflictos alcanza 9/10, por lo que existe un 10% de casos no detectados en el conjunto adversarial; no es un juez perfecto.
- No es un modelo generativo: no produce respuestas en lenguaje natural, solo punteros a spans; requiere un componente externo para la respuesta final.
- Riesgo de alucinacion reducido por diseno (cita literal), pero la etapa 2 depende del Qwen base congelado, que puede introducir errores en la lectura de spans.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue esta orientado a MLX en Apple Silicon.
- Sin datos publicados en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con otros modelos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0, cuyos terminos deben respetarse igualmente.

## Enlaces

- Hugging Face: https://huggingface.co/mcoll/graft-pointer-v6-qwen2.5-1.5b
- Repositorio GitHub (codigo, CLI y ejemplos): https://github.com/MarceColl/llm-explorations/tree/main/graft-pointer
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version cuantizada del modelo base para MLX: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
