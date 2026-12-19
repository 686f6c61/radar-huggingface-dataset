# Melxtus/bge-gate-v5-onnx

## Resumen

BGE-Gate v5 es un stack de clasificacion de intenciones de esquema abierto disenado por el usuario Melxtus para ejecutarse integramente en CPU con coste de GPU nulo. Se distribuye como repositorio ONNX con pesos cuantizados a INT8 y FP32/FP16, e integra tres etapas encadenadas: bi-encoders ultrarrapidos para filtrado inicial, cross-encoders listwise para desambiguacion y un reranker causal basado en Qwen3-Reranker-0.6B con adaptadores LoRA.

El modelo resuelve el problema de enrutamiento de intenciones zero-shot en produccion, donde etiquetas definidas en tiempo de ejecucion deben asignarse a consultas de usuario sin reentrenamiento. Su relevancia radica en que alcanza precisiones competitivas con modelos mucho mayores (hasta 105B MoE via API) usando entre 1.05B y 1.24B de parametros activos y latencias de decenas de milisegundos en CPU, con invarianza exacta al orden de las opciones (drift `0.00e+00`).

El paquete combina arquitecturas BERT-like destiladas (BGE-Nano-2L, BGE-Flash-4L, BGE-Slim-6L), cross-encoders PrismList de 12 y 24 capas, y un reranker Qwen3-0.6B con LoRA de rango 16. La licencia es Apache 2.0 y el repositorio ocupa 8.7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stack hibrido: bi-encoders BERT-like (BGE) + cross-encoders listwise (PrismList) + reranker causal (Qwen3-Reranker-0.6B con LoRA) |
| Parametros totales | 1.05B-1.24B en configuracion Tri-Brain; componentes individuales: 13.8 MB (Nano-2L), 18.4 MB (Flash-4L), 21.9 MB (Slim-6L), 185M (PrismList-12L), 436M (PrismList-24L), 600M (PrismRerank-0.6B) |
| Parametros activos | No es MoE; el enrutado en cascada activa subconjuntos segun `tau` |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (bi-encoders), FP32 (PrismList-12L), FP16 (PrismList-24L y PrismRerank) |
| Idiomas soportados | No disponibles (evaluado en Bitext-27, CLINC150, BANKING77 y MASSIVE-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8/FP32), PyTorch `.pt` (FP16) y adaptadores LoRA |

## Arquitectura y entrenamiento

El stack sigue un diseno de cascada en tres etapas. La etapa 1 usa bi-encoders BGE podados por Block Influence (eliminacion de capas muertas) y cuantizados a INT8, con tamanos de 13.8 a 21.9 MB y latencias de 0.86 a 2.69 ms en CPU. La etapa 2 emplea cross-encoders listwise PrismList destilados desde `Melxtus/prism-breaker-3b-lora` sobre 36.5k ejemplos multi-dominio, con configuraciones K=5 o K=8 y tecnicas de Cyclic-4 y PMI de consulta nula (peso 0.30). La etapa 3 es un reranker causal basado en Qwen3-Reranker-0.6B con un adaptador LoRA de rango 16 (20.3 MB) que aporta +18.1 puntos en zero-shot (de 70.30% a 88.40% en Bitext-27).

La innovacion principal es la invarianza exacta al orden de opciones (`0.00e+00` de drift en 50 permutaciones aleatorias), que elimina el sesgo posicional tipico de los clasificadores zero-shot. El sistema tambien incorpora calibracion (ECE 0.0328 en BANKING77) y un modo cascada con umbral `tau=0.75` que resuelve el 86% de consultas en la etapa rapida. No se especifican datos sobre RLHF o DPO en la informacion disponible.

## Capacidades

- Clasificacion de intenciones zero-shot con esquema de etiquetas abierto en tiempo de inferencia.
- Reranking listwise de candidatos (K=5 o K=8) con cross-encoders.
- Enrutado en cascada con escalado automatico de etapa segun confianza (`tau`).
- Invarianza verificada al orden de opciones (50 permutaciones, drift nulo).
- Calibracion de probabilidades (ECE bajo en BANKING77).
- Inferencia pura en CPU sin GPU (coste GPU `$0`).
- Auditoria integrada de invarianza (`audit_shuffle_invariance`).
- Soporte de modo `cascade` (rapido) y `max` (precision maxima con K=8 + Cyclic-4 + PMI).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Enrutamiento de chatbots de atencion al cliente: el stack clasifica consultas entrantes en etiquetas como `cancel_order`, `track_refund` o `contact_human_agent` en ~3 ms con BGE-Slim-6L para consultas claras y escala a PrismList-12L solo en casos ambiguos, manteniendo precision del 94% en BANKING77.
- Clasificacion de tickets de soporte en produccion: con 95.76% en CLINC150 y 94.03% en BANKING77, puede asignar automaticamente categorias a miles de tickets diarios sin coste de GPU, integrándose en pipelines backend sobre CPU.
- Desambiguacion de intenciones en asistentes de voz: la invarianza al orden de opciones garantiza que el resultado no dependa del orden en que el sistema presente las etiquetas candidatas, algo critico cuando las opciones se generan dinamicamente.
- Enrutado multi-dominio en agentes conversacionales: el soporte de 314 intenciones evaluadas en cuatro benchmarks permite usar el mismo stack para dominios bancarios, de viajes y de comercio sin reentrenamiento.
- Clasificacion en entornos con restricciones de hardware: al ejecutarse integramente en CPU con componentes de 13.8-21.9 MB en etapa 1, es adecuado para despliegues edge, contenedores sin GPU o entornos on-premise con presupuesto de GPU nulo.
- Filtrado previo en pipelines de recuperacion (RAG): el reranker Qwen3-0.6B con LoRA puede reordenar candidatos recuperados antes de pasarlos a un LLM generador, mejorando la precision del contexto inyectado.
- Evaluacion de calidad de clasificadores: el modo `audit_shuffle_invariance` permite verificar sesgo posicional de forma automatizada en pipelines de CI.

## Benchmarks y rendimiento

| Sistema | Tamano / HW | Latencia | Bitext-27 0-Shot (N=100 / 1k) | BANKING77 | CLINC150 | MASSIVE-en | Shuffle Drift |
|---|---|---|---|---|---|---|---|
| BGE-Nano-2L | 13.8 MB INT8 CPU | 0.86 ms | 72.0% / 71.70% | 92.44% | — | — | 2.98e-08 |
| BGE-Flash-4L | 18.4 MB INT8 CPU | 1.80 ms | 80.0% / 79.70% | 92.92% | — | — | 5.96e-08 |
| BGE-Slim-6L | 21.9 MB INT8 CPU | 2.69 ms | 85.0% / 82.40% | 92.63% | 94.31% | 84.30% | 0.00e+00 |
| PrismList-12L Cascade (`tau=0.75`) | 185M FP32 CPU | 21.45 ms avg | 94.0% / 90.10% | 94.09% | — | — | 0.00e+00 |
| PrismList-12L (K=8 Cyc4 + PMI) | 185M FP32 CPU | — | 98.0% / 92.40% | 93.93% | — | — | 0.00e+00 |
| PrismList-24L-Ultra | 436M | — | 96.0% / 93.00% | 93.93% | 94.98% | 85.64% | 0.00e+00 |
| Dual-Scale (S1 + 12L + 24L) | 621M CPU | — | 97.0% / 93.50% | 93.99% | — | — | 0.00e+00 |
| PrismRerank-0.6B | 600M (20.3 MB LoRA) | 133.1 ms T4 | 77.0%/70.3% -> 92.0%/88.40% | 82.86% | 87.09% | 79.59% | 0.00e+00 |
| Tri-Brain (S1 + PrismList + 0.6B) | 1.05B-1.24B | 24.3 ms cascade | 98.0% / 94.10% | 94.03% | 95.76% | 86.35% | 0.00e+00 |
| PrismBreaker-3B LoRA (GPU) | 3B FP16 (T4) | 12.75 ms avg | 95.0% / 92.00% | 94.25% | — | — | 0.00e+00 |
| Qwen2.5-7B Tri-Fusion (GPU) | 7B FP16 (2x T4) | — | 93.0% / 90.60% | — | — | — | 0.00e+00 |

ECE en Tri-Brain: 0.0447 en Bitext-27 y 0.0328 en BANKING77.

## Requisitos de hardware

- Inferencia en CPU pura: coste GPU `$0`; la etapa 1 usa 13.8-21.9 MB y la etapa 2 185M en FP32 (aproximadamente 740 MB de RAM) o 436M en FP16 (aproximadamente 872 MB).
- GPU recomendadas: T4 para PrismRerank-0.6B (133.1 ms), aunque el diseno prioriza CPU; no se publican requisitos para A100 ni H100.
- Cabe en cualquier CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: `onnxruntime` + `transformers` + `huggingface_hub` (segun quickstart); CLI incluida (`infer_cpu.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0.86-2.69 ms en etapa 1, 21.45 ms promedio en cascada PrismList-12L, 24.3 ms en cascada Tri-Brain completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Bitext-27 / CLINC150) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BGE-Gate v5 (Tri-Brain) | 1.05B-1.24B | No disponible | 98.0% / 95.76% | Apache 2.0 | Hugging Face, ONNX |
| PrismBreaker-3B LoRA | 3B | No disponible | 95.0% / — | No disponible | Hugging Face |
| Qwen2.5-7B Tri-Fusion | 7B | No disponible | 93.0% / — | No disponible | No disponible |
| sarvam-prism | 105B MoE | No disponible | 100.0% / — | No disponible | API |
| clef | Multimodal | No disponible | 84.0% / — | No disponible | API |
| DistilBERT-base (FT) | 73.5 MB INT8 | No disponible | — / 92.99% (BANKING77) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no genera texto ni soporta tool calling, agentes o vision; es exclusivamente un clasificador/reranker.
- Los idiomas soportados no estan documentados; las evaluaciones se centran en ingles (Bitext-27, CLINC150, BANKING77, MASSIVE-en).
- La longitud de contexto no esta especificada en la informacion disponible.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero la calibracion (ECE 0.0328-0.0447) implica margen de error probabilistico en produccion.
- El repositorio ocupa 8.7 GB, lo que puede ser excesivo para despliegues con almacenamiento limitado aunque los componentes activos sean pequenos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los pesos derivados de Qwen3-Reranker-0.6B ni de los modelos base BGE.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion en produccion.
- No se publican resultados de benchmarks para todos los idiomas ni para dominios fuera de los cuatro evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/Melxtus/bge-gate-v5-onnx
- Modelo base del reranker: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo fuente de destilacion: https://huggingface.co/Melxtus/prism-breaker-3b-lora
