# NaturalScale/LoopTitan-MoE12-Revisit-1.3B-A0.3B-AdamW

## Resumen

LoopTitan-MoE12-Revisit-1.3B-A0.3B-AdamW es un modelo de lenguaje base de tipo mixture-of-experts (MoE) con capas recurrentes ("looped"), desarrollado por NaturalScale dentro de la Fase 1 del proyecto LoopTitan. Se trata de un modelo entrenado desde cero sobre 5.000 millones de tokens del dataset DCLM, con el objetivo de investigar qué aporta la reutilización de parámetros (parameter revisit) en arquitecturas MoE. No está ajustado por instrucciones: es un modelo base para investigación.

La arquitectura almacena 12 capas a anchura 1280 con 64 expertos por capa y tamaño oculto de experto 432; las 6 capas centrales se ejecutan dos veces (18 capas efectivas) con el residuo escalado a ×0,5. El recuento de parámetros es de 1,32B sin embeddings y 1,71B con el embedding de entrada y la cabeza de salida (el valor que muestra Hugging Face), con 0,31B activos por token contando cada visita de las capas recurrentes.

Su relevancia es fundamentalmente metodológica: forma parte de un conjunto de 8 diseños comparados (cada uno entrenado con AdamW y con Muon) que cuantifican el efecto de distintas decisiones arquitectónicas sobre la perplejidad en bits por byte (BPB). Este diseño concreto, "MoE-12 + 1 visita", es el que obtiene la mayor mejora frente al MoE estándar con AdamW: -14,80 mBPB en test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped MoE), 12 capas almacenadas, 18 ejecutadas |
| Parámetros totales | 1.706.561.280 (1,71B con embeddings); 1,32B sin embeddings |
| Parámetros activos | 0,31B por token (contando cada visita de las capas recurrentes) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo transformer con 12 capas almacenadas a anchura 1280, 64 expertos por capa y tamaño oculto de experto 432. Las 6 capas centrales se recorren dos veces (una "visita" adicional), de modo que la profundidad efectiva es de 18 capas, con el residuo de las capas repetidas escalado a ×0,5. Esta reutilización de pesos reduce el número de parámetros almacenados frente a un modelo de profundidad equivalente, manteniendo el coste computacional asociado a las visitas. El modelo se identifica en el paper como "MoE-12 + 1 visit".

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), con el optimizador AdamW. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base. El release forma parte de un estudio comparativo de 8 diseños arquitectónicos, cada uno entrenado con AdamW y con Muon, cuyo objetivo es medir el efecto de la reutilización de parámetros y otras decisiones de diseño sobre la BPB.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y continuación de texto; útil como base para experimentación y fine-tuning.
- Razonamiento y conocimiento factual limitados por el tamaño (1,3B no-embedding) y por los 5.000 millones de tokens de entrenamiento.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre arquitecturas MoE recurrentes: el modelo sirve como punto de partida reproducible para estudiar el efecto de la reutilización de parámetros en la eficiencia paramétrica, comparándolo con el MoE estándar del mismo release.
- Fine-tuning supervisado para tareas de dominio concreto: al ser un modelo base de 1,3B no-embedding con licencia MIT, puede ajustarse sobre datasets propios para clasificación, extracción o generación acotada.
- Experimentos de destilación y evaluación de BPB: útil para reproducir los resultados de la Fase 1 de LoopTitan y validar metodologías de evaluación sobre DCLM.
- Generación de texto en inglés para prototipos de bajo coste: su reducido número de parámetros activos (0,31B) permite desplegarlo en hardware modesto para pruebas de concepto.
- Estudio de eficiencia de entrenamiento con distintos optimizadores: el release incluye variantes con AdamW y Muon, lo que permite comparar dinámicas de entrenamiento.
- Base para investigación en decodificación y sampling: al ser un modelo pequeño y abierto, es adecuado para experimentar con estrategias de generación sin grandes costes de cómputo.

## Benchmarks y rendimiento

| Métrica | Valor | Δ test vs MoE estándar (AdamW) |
|---|---:|---:|
| Test BPB | 0,984730 | -14,80 mBPB |
| Validation BPB | 0,986424 | no disponible |

Los resultados proceden de la model card del autor (LoopTitan Phase 1 results, no verificados de forma independiente). El dataset de evaluación son los splits held-out de mlfoundations/dclm-baseline-1.0-parquet.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos (1,71B parámetros); con overhead de activaciones y KV cache, en torno a 4-5 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,7-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9-1,2 GB para pesos (si se generan variantes GGUF, no documentadas oficialmente).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para fp16; A100/H100 no necesarias por el reducido tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM en precisión reducida.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura looped); vLLM, llama.cpp, Ollama y TGI no están documentados como soportados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-Revisit-1.3B-A0.3B-AdamW | 1,71B (1,32B sin embeddings) | 0,31B | no disponible | MIT | MoE looped, base, inglés |
| MoE estándar del mismo release (AdamW) | no disponible | no disponible | no disponible | MIT | Referencia de comparación: +0,0 mBPB frente a sí mismo |
| Variante "Twice the experts" (AdamW) | no disponible | no disponible | no disponible | MIT | -14,3 mBPB frente al MoE estándar |
| Modelos densos de ~1,3B de propósito general | ~1,3B | ~1,3B | variable | variable | No comparables directamente por arquitectura y datos de entrenamiento |

La comparación más significativa es interna al release LoopTitan Fase 1, donde este diseño ("One more visit", -14,8 mBPB) supera al resto de variantes con AdamW. No se dispone de comparaciones con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni está alineado; requiere fine-tuning para uso conversacional.
- Entrenado solo con 5.000 millones de tokens, muy por debajo de los modelos de producción; el conocimiento factual y la calidad de generación serán limitados.
- Solo inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de generar contenido incoherente en dominios especializados.
- Sesgos presentes en DCLM (dataset web filtrado) que pueden reflejarse en las salidas.
- Requiere custom_code de transformers para cargarse; no es compatible con pipelines estándar sin el código del autor.
- No se documentan longitudes de contexto ni variantes cuantizadas oficiales; el despliegue en producción requeriría validación adicional.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigación conviene evaluar su idoneidad antes de integrarlo en productos.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-Revisit-1.3B-A0.3B-AdamW
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados Fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Paper: https://arxiv.org/abs/2611.34821
- Colección de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
