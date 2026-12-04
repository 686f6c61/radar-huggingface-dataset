# NaturalScale/LoopTitan-Looped-1.3B-A0.2B-Muon

## Resumen

LoopTitan-Looped-1.3B-A0.2B-Muon es un modelo de lenguaje de tipo mixture-of-experts (MoE) con capas recurrentes ("looped"), desarrollado por NaturalScale como parte de la fase 1 del proyecto LoopTitan. Se trata de un modelo base entrenado desde cero sobre 5.000 millones de tokens del dataset DCLM, concebido como banco de pruebas para investigar qué aporta la reutilización de parámetros (parameter revisit) en arquitecturas MoE. El modelo emplea 12 capas almacenadas a anchura 1056, de las cuales las 6 centrales se ejecutan dos veces, dando lugar a 18 capas efectivas en el paso hacia delante.

La arquitectura combina un esquema MoE con 88 expertos por capa (tamaño oculto de experto 384) y compartición total de pesos entre visitas del bucle, con un factor residual de 0,5 en las capas repetidas. El modelo almacena 1,31B parámetros sin embeddings y 1,64B contando la embedding de entrada y la cabeza de salida (la cifra que muestra Hugging Face), con 0,22B parámetros activos por token. El entrenamiento se realizó con el optimizador Muon, y el modelo se publica junto a otras siete variantes de diseño para facilitar la comparación controlada.

Su relevancia es fundamentalmente investigadora: permite estudiar el equilibrio entre capacidad efectiva y coste computacional en modelos MoE con profundidad recurrente, un área activa en la búsqueda de arquitecturas más eficientes en parámetros. No es un modelo instruido ni orientado a producción conversacional, sino una pieza de experimentación reproducible con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped); 12 capas almacenadas, 18 ejecutadas |
| Parámetros totales | 1.635.096.672 (1,64B con embeddings; 1,31B sin embeddings) |
| Parámetros activos | 0,22B por token (contando cada visita de las capas en bucle) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de "chain-end loop": se almacenan 12 capas transformer con anchura 1056, y las 6 capas centrales se ejecutan dos veces, resultando en 18 capas efectivas. Cada capa es un bloque MoE con 88 expertos y tamaño oculto de experto de 384. Todos los componentes (atención, expertos, normalizaciones) se comparten entre las visitas del bucle, de modo que la segunda pasada por las capas centrales reutiliza exactamente los mismos pesos, con una escala residual de 0,5 aplicada a la conexión. Esta compartición es la que permite aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados.

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), con el optimizador Muon. La model card indica que esta variante forma parte de un conjunto de ocho diseños, cada uno entrenado tanto con AdamW como con Muon, para aislar el efecto del bucle frente a otras modificaciones arquitectónicas (expertos más finos, mayor profundidad y menor anchura, distribución de expertos, versión "unrolled" y variantes con más visitas o el doble de expertos). No se menciona instrucción adicional, RLHF ni DPO: es un modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (no instruido).
- Modelado de lenguaje y estimación de probabilidad de secuencias (útil para evaluación vía bits-per-byte).
- Razonamiento y generación de código no verificados de forma específica; al ser un modelo base de 5B tokens, su competencia en estas tareas es limitada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de modo thinking, visión ni audio.
- Arquitectura experimental con capas recurrentes que permite estudiar el efecto de la profundidad efectiva sin coste adicional de parámetros.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como punto de partida reproducible para estudiar el impacto de la reutilización de parámetros en MoE, comparando su BPB con las otras siete variantes de la fase 1.
- Experimentos de destilación y ajuste fino: al ser un modelo base pequeño (1,64B almacenados, 0,22B activos), es viable ajustarlo en una sola GPU para tareas downstream concretas y medir cómo responde la profundidad recurrente al fine-tuning.
- Evaluación de optimizadores: al publicarse variantes entrenadas con AdamW y con Muon, permite comparar el efecto del optimizador sobre la calidad del modelado de lenguaje en arquitecturas con pesos compartidos.
- Generación de texto exploratoria en inglés: puede emplearse para completar texto o generar borradores en dominios generales, asumiendo la calidad propia de un modelo base de 5B tokens.
- Estudio de eficiencia en inferencia: su reducido número de parámetros activos (0,22B) lo hace adecuado para medir latencia y throughput en entornos con restricciones de memoria, comparándolo con MoE estándar de tamaño similar.
- Reproducción académica: investigadores que quieran replicar los resultados del paper LoopTitan pueden usar este checkpoint como referencia directa sin reentrenar.
- Prototipado de sistemas de scoring de texto: el modelo puede emplearse para calcular verosimilitud de secuencias (BPB) en pipelines de filtrado de datos o evaluación de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre los splits held-out de DCLM:

| Métrica | Valor |
|---|---|
| Test BPB | 0,970676 |
| Validation BPB | 0,972425 |
| Delta test vs MoE estándar (Muon) | -3,70 mBPB |

En el conjunto de ocho diseños de la fase 1, el bucle con Muon mejora en 3,70 mBPB respecto al MoE estándar, mientras que con AdamW la mejora es de 9,0 mBPB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB según longitud de secuencia.
- En cuantización de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, en torno a 0,9 GB (no hay GGUF oficial, requeriría conversión manual).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) puede ejecutar el modelo en bf16; para ajuste fino, se recomienda RTX 4090 (24 GB) o A100/H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en precisión completa; con cuantización, en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código custom del repositorio); no hay soporte oficial documentado para vLLM, llama.cpp, Ollama o TGI, aunque podría adaptarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-Looped-1.3B-A0.2B-Muon | 1,64B | 0,22B | no disponible | MIT | MoE con capas recurrentes, modelo base |
| MoE estándar de la fase 1 (referencia del paper) | similar | similar | no disponible | MIT | Sin bucle; el modelo supera en 3,70 mBPB con Muon |
| Variante "One more visit" (fase 1) | similar | similar | no disponible | MIT | Mejora de -12,2 mBPB con Muon; mayor profundidad efectiva |
| Variante "Twice the experts" (fase 1) | similar | similar | no disponible | MIT | Mejora de -9,9 mBPB con Muon; más expertos |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones de forma fiable ni está alineado para conversación; requiere ajuste fino para uso práctico.
- Entrenado únicamente con 5.000 millones de tokens, un volumen muy reducido para estándares actuales; su calidad de generación será limitada en comparación con modelos de escala similar entrenados con billones de tokens.
- Solo inglés: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, propio de un modelo base pequeño.
- Sesgos potenciales heredados del dataset DCLM, no evaluados en la información disponible.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia.
- Requiere código personalizado (`trust_remote_code=True`) para cargarse en transformers, lo que implica revisar el código del repositorio antes de ejecutarlo en producción.
- No hay pesos GGUF oficiales ni integración con herramientas de inferencia estándar; el despliegue en producción requeriría trabajo adicional.
- Licencia MIT permite uso comercial, pero al ser un modelo de investigación sin garantías de calidad, no se recomienda para aplicaciones comerciales sin validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-Looped-1.3B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Colección de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
