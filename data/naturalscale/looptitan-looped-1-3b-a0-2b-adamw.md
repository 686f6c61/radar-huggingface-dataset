# NaturalScale/LoopTitan-Looped-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-Looped-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mixtura de expertos (MoE) con capas recurrentes ("looped"), desarrollado por NaturalScale dentro del proyecto LoopTitan y publicado como parte de la fase 1 de investigación descrita en el paper "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?". El modelo se entrena desde cero sobre 5.000 millones de tokens del dataset DCLM y emplea el optimizador AdamW. Es un modelo base, no ajustado por instrucciones, pensado como banco de pruebas para estudiar el efecto de reutilizar parámetros (recurrent depth / weight sharing) en arquitecturas MoE.

La arquitectura almacena 12 capas a anchura 1056 con 88 expertos por capa y tamaño oculto de experto 384; las 6 capas centrales se ejecutan dos veces (bucle de extremo de cadena), con un factor residual de 0,5 y pesos compartidos entre visitas. El recuento de parámetros es de 1,31 mil millones sin embeddings, 1,64 mil millones contando embedding de entrada y cabeza de salida (el que muestra Hugging Face) y 0,22 mil millones activos por token, contando cada visita de las capas en bucle.

Su relevancia es fundamentalmente investigadora: cuantifica, con un diseño controlado de 8 variantes y dos optimizadores, cuánto mejora la perplejidad (medida en bits por byte, BPB) al introducir recurrencia en un MoE frente a un MoE estándar. En este caso concreto, el bucle con AdamW aporta −8,99 mBPB en test respecto al MoE estándar, un dato útil para quien evalúe arquitecturas eficientes en parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped MoE), bucle de extremo de cadena |
| Parametros totales | 1.635.096.672 (1,64B con embeddings); 1,31B sin embeddings |
| Parametros activos | 0,22B por token (contando cada visita de las capas en bucle) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,6 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE con 12 capas almacenadas a anchura 1056, 88 expertos por capa y tamaño oculto de experto 384. Las 6 capas centrales se ejecutan dos veces (18 capas efectivas en ejecución sobre 12 almacenadas), con un factor residual de 0,5 en el bucle y pesos compartidos entre todas las visitas. Esta configuración de "recurrent depth" o weight sharing busca aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados.

El entrenamiento se realiza desde cero sobre 5.000 millones de tokens de DCLM (mlfoundations/dclm-baseline-1.0-parquet) con el optimizador AdamW. El modelo forma parte de un estudio comparativo de 8 diseños (MoE estándar, expertos más finos, más profundo y estrecho, cambio de layout de expertos, versión sin bucle, el bucle, una visita más y el doble de expertos), cada uno entrenado con AdamW y con Muon. No se menciona ajuste por RLHF ni DPO; es un modelo base. El paper asociado es arXiv:2611.34821.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y estimación de verosimilitud (métrica BPB sobre DCLM held-out).
- Razonamiento y generación condicionada por prompt, limitada por su naturaleza de modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Investigación en arquitecturas eficientes: servir como referencia reproducible para estudiar el efecto de la recurrencia y el weight sharing en MoE, comparando con las otras 7 variantes del release.
- Experimentos de ablation controlada: al compartir dataset, tokens y receta con las demás variantes, permite aislar el impacto del bucle y del optimizador (AdamW frente a Muon) en la perplejidad.
- Benchmarking de eficiencia de parámetros: evaluar la relación entre parámetros activos (0,22B) y calidad (BPB) frente a MoE estándar de tamaño comparable.
- Fine-tuning como base para tareas de dominio: al ser un modelo base con licencia MIT, puede ajustarse para clasificación, resumen o generación en inglés dentro de pipelines de investigación.
- Estudio de dinámicas de entrenamiento: analizar cómo interactúan AdamW y la recurrencia en la convergencia y en la asignación de expertos.
- Prototipado educativo: ilustrar en cursos y laboratorios el funcionamiento de un MoE con capas recurrentes sobre un modelo pequeño y abierto.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Metrica | Valor |
|---|---|
| Test BPB (DCLM held-out) | 0,990544 |
| Validation BPB (DCLM held-out) | 0,992211 |
| Delta test frente a MoE estándar (AdamW) | −8,99 mBPB |

Comparativa interna del release (delta en mBPB de test frente a MoE estándar, por optimizador):

| Diseño | AdamW | Muon |
|---|---:|---:|
| MoE estándar | +0,0 | +0,0 |
| Expertos más finos | −4,2 | −0,9 |
| Más profundo y estrecho | −6,9 | −4,2 |
| Layout de expertos | −5,9 | −3,4 |
| Sin bucle (unrolled) | −8,9 | −3,3 |
| El bucle (este modelo) | −9,0 | −3,7 |
| Una visita más | −14,8 | −12,2 |
| El doble de expertos | −14,3 | −9,9 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,3 GB solo para pesos (1,64B parámetros); en fp32, unos 6,5 GB.
- En cuantización de 8 bits: alrededor de 1,7 GB; en 4 bits: alrededor de 0,9 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para fp16; A100 o H100 para entrenamiento o fine-tuning a mayor escala.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`); no se documenta soporte explícito en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopTitan-Looped-1.3B-A0.2B-AdamW | 1,64B totales / 0,22B activos | no disponible | Test BPB 0,9905 (DCLM) | MIT | Hugging Face |
| MoE estándar del mismo release (AdamW) | comparable | no disponible | Test BPB +8,99 mBPB peor | MIT | Hugging Face |
| "Una visita más" del mismo release (AdamW) | comparable | no disponible | Test BPB −14,8 mBPB mejor | MIT | Hugging Face |

No se dispone de comparación con modelos externos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable sin fine-tuning previo.
- Entrenado solo con 5.000 millones de tokens, un volumen muy reducido frente a modelos de producción; la calidad general será limitada.
- Solo inglés declarado; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación y de generar contenido incorrecto, especialmente fuera de distribución.
- Sesgos heredados de DCLM; no se documenta mitigación.
- Requiere `trust_remote_code=True` por el código personalizado (`custom_code`), lo que implica ejecutar código del autor.
- Longitud de contexto no documentada; no apta para tareas de contexto largo sin verificación previa.
- Resultados de benchmarks no verificados (declarados por el autor).
- Licencia MIT permite uso comercial, pero al ser un modelo de investigación su idoneidad para producción es cuestionable.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-Looped-1.3B-A0.2B-AdamW
- Paper: https://arxiv.org/abs/2611.34821
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Colección de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
