# digarcia33/parametro-golfo-stack4-base

## Resumen

`digarcia33/parametro-golfo-stack4-base` es un modelo de lenguaje causal (causal-lm) entrenado desde cero por el usuario digarcia33 en el marco del proyecto CervantesLabs / Parámetro golfo, en su etapa Minigolfo. Se trata de un checkpoint base de 392.293.170 parámetros entrenado sobre 842 millones de tokens del corpus `rubenfb23/parametro-golfo-train`, con un presupuesto de cómputo de 2,9333e+17 FLOPs (el 97,78 % del objetivo de 3×10¹⁷ FLOPs de Minigolfo), ejecutado en una NVIDIA GeForce RTX 5090 durante 3,809 GPU-horas.

El modelo está orientado a las lenguas iberorromances y al euskera (español, catalán, gallego y euskera), lo que lo hace relevante para investigadores que trabajan en modelos pequeños y eficientes para lenguas con menos recursos que el inglés. Al ser un modelo base (no instruido), su función principal es la continuación de texto y el preentrenamiento, y sirve como punto de partida para ajuste fino posterior.

El repositorio incluye cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) con evaluaciones oficiales de BPB (bits per byte) en los cuatro idiomas, lo que permite analizar la evolución del entrenamiento y elegir el checkpoint más adecuado según el compromiso entre coste y calidad. La arquitectura y el código son personalizados y requieren `trust_remote_code=True` para cargarse con la librería de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con implementación personalizada (`auto_map`), detalles internos no disponibles |
| Parametros totales | 392.293.170 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no disponibles) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Checkpoints publicados | ck_010, ck_025, ck_050, ck_075, ck_100 |
| Tokens de entrenamiento | 842.000.000 |
| Cómputo (6ND) | 2,9333e+17 FLOPs (97,78 % del presupuesto Minigolfo de 3×10¹⁷) |
| Semilla | 101 |
| Hardware de entrenamiento | NVIDIA GeForce RTX 5090 (3,809 GPU-h) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 392 millones de parámetros entrenado desde cero, con una implementación propia integrada en el repositorio mediante `auto_map` de Hugging Face (requiere `trust_remote_code=True`). La model card no detalla la configuración interna (número de capas, dimensiones, tipo de atención, normalización), por lo que esos datos se consideran no disponibles. El proyecto se enmarca en la etapa Minigolfo de CervantesLabs, con un presupuesto objetivo de 3×10¹⁷ FLOPs, del cual este entrenamiento consume el 97,78 % (2,9333e+17 FLOPs).

El entrenamiento utilizó 842 millones de tokens del corpus `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), con semilla 101, sobre una NVIDIA GeForce RTX 5090 durante 3,809 GPU-horas. No se indica en la información disponible si hubo fases de ajuste por instrucciones (RLHF, DPO o SFT), por lo que se asume que se trata de un modelo estrictamente base. La evaluación se realizó con la métrica oficial BPB (bits per byte) sobre un conjunto held-out v1.2 con `prefix_token_id=1`, desglosada por idioma.

## Capacidades

- Generación de texto autorregresiva en español, catalán, gallego y euskera (modelo base, sin ajuste por instrucciones).
- Continuación de texto y modelado de lenguaje: predicción de tokens y puntuación de secuencias mediante la métrica BPB.
- Capacidad multilingüe limitada a las cuatro lenguas entrenadas (es, ca, gl, eu); el rendimiento en otros idiomas no está documentado.
- Punto de partida para ajuste fino supervisado (SFT) y tareas posteriores de razonamiento, código o diálogo tras el ajuste correspondiente.
- No dispone de modo de razonamiento visible ni etiquetas think propias; el comportamiento conversacional no está documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en este modelo base.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Investigación en modelado de lenguaje para lenguas iberorromances y euskera: el modelo permite medir perplejidad y BPB por idioma y comparar la calidad de un modelo de 392 M de parámetros entrenado desde cero frente a baselines multilingües.
- Ajuste fino para clasificación o etiquetado de texto: tras un SFT ligero, puede utilizarse como encoder de facto o modelo generativo para tareas de clasificación en español, catalán, gallego y euskera, aprovechando su tamaño reducido para iterar rápido.
- Generación asistida de texto en entornos con recursos limitados: con 392 M de parámetros y 7,8 GB de repo total, puede desplegarse en una sola GPU de consumo para prototipos de autocompletado o generación de texto en las cuatro lenguas.
- Estudio de la dinámica de entrenamiento: los cinco checkpoints (`ck_010` a `ck_100`) con BPB por idioma permiten analizar curvas de aprendizaje, elegir el punto óptimo calidad/coste y reproducir experimentos con la semilla 101.
- Base para modelos especializados de dominio en lenguas minorizadas: al estar entrenado sobre un corpus específico del proyecto Parámetro golfo, sirve como inicialización para ajustes finos en tareas de dominio (administración, educación, medios) en catalán, gallego o euskera.
- Evaluación y benchmarking de infraestructura: el modelo es útil para probar pipelines de inferencia (vLLM, llama.cpp, TGI) con un modelo pequeño y con `trust_remote_code=True`, validando tiempos de carga, throughput y consumo de VRAM antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card publica la evaluación oficial BPB Held-Out v1.2 (`prefix_token_id=1`) por checkpoint y por idioma. Valores más bajos indican mejor rendimiento.

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1,0778 | 1,1990 | 1,2565 | 1,3908 | 1,2004 |
| ck_025 | 0,9780 | 1,0769 | 1,1363 | 1,2424 | 1,0823 |
| ck_050 | 0,9283 | 1,0184 | 1,0759 | 1,1713 | 1,0244 |
| ck_075 | 0,9082 | 0,9933 | 1,0525 | 1,1450 | 1,0014 |
| ck_100 | 0,8839 | 0,9614 | 1,0194 | 1,1055 | 0,9708 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La tendencia observada muestra una mejora monótona del BPB en todos los idiomas entre `ck_010` y `ck_100`, con un BPB ponderado final de 0,9708.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,8 GB solo para pesos (392 M parámetros × 2 bytes), más overhead de activaciones y KV cache; el repo completo ocupa 7,8 GB por incluir los cinco checkpoints.
- GPU recomendadas para entrenamiento: la model card indica NVIDIA GeForce RTX 5090 (3,809 GPU-h). Para inferencia, cualquier GPU con al menos 2-4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para inferencia en cuantización de 8 o 4 bits.
- Opciones de despliegue: carga con `transformers` usando `trust_remote_code=True`; el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible y requeriría conversión a GGUF o implementación compatible con la arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| digarcia33/parametro-golfo-stack4-base | 392 M | No disponible | es, ca, gl, eu | Apache 2.0 | BPB 0,9708 (ck_100) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (tamaño similar y enfoque en lenguas iberorromances y euskera) en la información proporcionada, por lo que la comparativa no está disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está diseñado para responder preguntas ni seguir instrucciones directamente; requiere SFT o prompting de continuación.
- Riesgo de alucinación: al ser un modelo entrenado sobre 842 M de tokens, la generación libre puede producir contenido factualmente incorrecto o incoherente.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus específico puede heredar sesgos de la fuente; el autor no publica análisis de sesgo.
- Limitaciones de idioma: solo se ha entrenado y evaluado en es, ca, gl y eu; no hay datos de rendimiento en inglés u otros idiomas.
- Longitud de contexto no documentada, lo que impide garantizar el comportamiento en secuencias largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la arquitectura personalizada requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y debe revisarse antes de uso en producción.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado y actualizado el mismo día (2026-12-31), por lo que no existe validación externa de su comportamiento.
- Los cinco checkpoints están en un único repo de 7,8 GB; debe seleccionarse el checkpoint concreto (`ck_100` recomendado por BPB) para evitar descargas innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack4-base
- Proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Código y arquitectura: https://github.com/DAG00DAG33/parametro-golfo/commit/2ce21fd37f1e49ff8fa4cf12a36857f4d64b59e1
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (commit `afaac338583a34e7437504a26f2bfb12f7424285`)
