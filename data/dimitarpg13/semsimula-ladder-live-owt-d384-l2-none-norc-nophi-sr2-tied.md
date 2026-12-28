# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied` (abreviado SR2-NP-T) es un modelo de lenguaje de investigación de 57,1 millones de parámetros desarrollado por el autor de Hugging Face dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar aprendido, integración exacta (esquema BAOAB con gradientes en vivo) y geometría riemanniana (métricas de Jacobi), sin bloque de atención ni fuerza de pares enrutada. Se entrenó desde cero sobre OpenWebText con 532.480.000 tokens y un tokenizador de vocabulario de 50.257 tipos.

Su interés radica en que forma parte de un estudio de ablación preinscrito ("ladder study") que compara variantes del núcleo conservador con el mismo presupuesto de tokens, corpus y semilla. En concreto, esta variante ata la matriz de embeddings de entrada con la cabeza de salida, eliminando 19.298.688 parámetros (un 25 % del total) respecto a SR2-NP, a cambio de un empeoramiento medido de 1,44 % en perplejidad (59,35 frente a 58,51). La hipótesis preinscrita (TE1) falló, por lo que el autor concluye que la cabeza de salida separada es un requisito medido del núcleo de tercera generación.

Es relevante ahora por su valor metodológico: documenta de forma explícita y verificable el coste de una decisión de arquitectura concreta (tied embeddings) sobre un paradigma no transformer, con evaluaciones por frecuencia de token y curvas de perplejidad por paso. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no transformer, sin bloque de atencion): potencial escalar anisotropico gaussiano en espacio de Fock, mecanica lagrangiana, integrador exacto BAOAB con gradientes en vivo, metricas de Jacobi (geodesicas riemannianas) |
| Parametros totales | 57.135.619 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible (pesos PyTorch; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,5 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de apilar bloques de atención, formula la generación como la evolución de un sistema físico cuyo estado se mueve por un paisaje de potencial escalar aprendido. La arquitectura etiquetada como `d384-l2-none-norc-nophi-sr2` corresponde a dimensión 384, capa/estadio `l2`, sin fuerza de pares enrutada (`none`), sin corrección ni término phi (`norc`, `nophi`) y núcleo SR2. El integrador BAOAB se aplica con gradientes exactos (live gradients) y `exact-integrator`; el potencial es gaussiano anisotrópico y multi-canal en xi, y la métrica de Jacobi induce una geometría riemanniana sobre el espacio de estados. Las embeddings de entrada y la cabeza de salida comparten una única matriz de 50.257 × 384, manteniendo el sesgo de salida.

El entrenamiento se realizó desde cero sobre `Skylion007/openwebtext` con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador, planificación y semilla que SR2-NP. El autor indica que hubo un calentamiento (warm-up), una fase estable y una fase de decaimiento, con recorte de gradientes por grupos (la matriz compartida se recorta como lo hacía la cabeza de salida de SR2-NP). Salud del entrenamiento: ningún paso omitido ni disparadores de watchdog/pico; la norma global de gradiente superó 1,0 en 13 de 650 pasos registrados (máximo 2,16 en el paso 450, en warm-up; resto ≤ 1,53). Coste: 0,72 s por paso en una A100 40 GB, con 14,7 GB de pico de memoria en entrenamiento (19,0 GB con evaluación). No se mencionan RLHF ni DPO.

## Capacidades

- Generación de texto en inglés, conventúas de modelo electro-estadístico–estadístico ("conservative language model").: sin
- Evaluación de perplejidad en `Skylion007/openwebtext` (validación), con desglose por quintiles de frecuencia de token.
- Integración con el ecosistema PyTorch (`library_name: pytorch`) y pipeline `text-generation`.
- Idiomas: solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües, visión, audio o modo "thinking": no disponibles; no se documentan.
- Capacidad de propósito: ablación experimental de embeddings atados frente a cabeza de salida separada (llamadas preinscritas TE1–TE3).

## Casos de uso

- Estudio de ablación de arquitecturas no transformer: permite comparar directamente, con el mismo presupuesto de tokens (532 M) y el mismo tokenizador, el efecto de atar embeddings sobre la perplejidad final (59,35 frente a 58,51). Útil para investigadores que quieran replicar o extender la comparación.
- Análisis de coste por frecuencia de token: el modelo viene acompañado de un diagnóstico (D0.4) por quintiles de frecuencia en el vocabulario de 50.257 tipos, que sirve para medir si el "colapso de tokens raros" reaparece al atar la matriz (los quintiles superan el prior unigrama entre 2,84 y 5,03 nats).
- Reproducción de artefactos preinscritos: las llamadas TE1/TE2/TE3 están registradas con fecha anterior al run (2026-11-21/22), lo que permite usar el modelo como ejemplo de protocolo de validación y como punto de referencia en estudios posteriores.
- Docencia y divulgación sobre modelos físicos: al no tener atención ni transformer, sirve para ilustrar esquemas de integración (BAOAB), formulaciones lagrangianas y métricas de Jacobi en aprendizaje profundo.
- Base para investigación en memoria y eficiencia en entrenamiento: el modelo documenta 0,72 s/paso en A100 40 GB con 14,7 GB de pico, un punto de referencia para optimizar modelos conservativos en GPUs de 40 GB.
- Evaluación de perplejidad por fases (warm-up, estable, decaimiento): las curvas publicadas por paso (500 a 32.500) permiten usar el modelo como caso de estudio de cuándo aparece la penalización de un empate de pesos (+0,015 nats de media en el decaimiento, frente a −0,003 nats en la fase estable).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (`verified: false`):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| Skylion007/openwebtext | validation | Perplejidad (settled: media de las tres ultimas evaluaciones de 500 pasos en bloque 512) | 59.35 |

Comparativa declarada por el autor (mismo corpus, tokenizador, planificación y semilla):

| Modelo | Cabeza de salida | Parametros | PPL settled | Diferencia frente a este modelo | vs GPT-2 |
|---|---|---:|---:|---:|---:|
| SR2-NP-T (este modelo) | atada | 57.135.619 | 59,35 | — | 1,192× |
| SR2-NP (Gen 3) | separada | 76.434.307 | 58,51 | +1,4 % | 1,175× |
| SR2 (Gen 3, con fuerza de pares) | separada | 76.572.110 | 58,32 | +1,8 % | 1,171× |
| arm gpt2-matched | atada | no disponible | 49,81 | +19,2 % | 1,000× |

Otros datos declarados: mejor PPL 57,22 en el paso 31.000 (SR2-NP 56,71 también en 31.000); las tres últimas evaluaciones fueron 59,42, 59,44 y 59,20. Por frecuencia de token, el quintil más raro obtiene 11,115 nats frente a 11,473 de SR2-NP. No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta 14,7 GB de pico en entrenamiento y 19,0 GB con evaluación en una A100 40 GB. Con 57,1 M de parámetros en FP32, los pesos ocupan del orden de 229 MB, pero el coste real depende del integrador y del estado de Fock, no solo del número de pesos.
- GPU recomendadas: A100 40 GB (configuración de referencia del autor para entrenamiento y evaluación). No se publican cifras para H100, RTX 4090 ni otras.
- ¿Cabe en consumer GPU?: no disponible; no se han documentado pruebas en GPUs de consumo.
- Opciones de despliegue: PyTorch nativo (`library_name: pytorch`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y siendo un modelo no transformer con integrador físico es improbable que funcionen sin adaptación específica.
- Latencia y throughput: no disponible en inferencia. En entrenamiento, 0,72 s por paso (32 × 512 tokens) en A100 40 GB.

## Comparativa con modelos similares

No hay modelos de terceros directamente comparables en la información proporcionada. La comparación factible es interna a la familia semsimula:

| Modelo | Parametros | Contexto | PPL settled (OWT) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-NP-T (este) | 57.135.619 | 512 | 59,35 | CC-BY-4.0 | Hugging Face (422 descargas al consultar) |
| SR2-NP | 76.434.307 | 512 | 58,51 | CC-BY-4.0 | Hugging Face |
| SR2 (con fuerza de pares) | 76.572.110 | 512 | 58,32 | CC-BY-4.0 | Hugging Face |
| arm gpt2-matched | no disponible | 512 | 49,81 | no disponible | Hugging Face |

Un transformer convencional de tamaño equivalente (~57 M parámetros, tipo GPT-2 pequeño) no está comparado en la documentación facilitada; el único punto de referencia frente a GPT-2 es el multiplicador 1,192× en perplejidad.

## Limitaciones y advertencias

- Arquitectura experimental: no es un transformer y no usa bloque de atención; el ecosistema de herramientas (vLLM, TGI, llama.cpp) no la soporta de serie.
- Contexto corto: la evaluación y el entrenamiento se hacen a bloques de 512 tokens; no se documenta extrapolación a contextos mayores.
- Solo inglés: la model card declara `language: en`; no hay capacidades multilingües documentadas.
- Coste medido del empate de pesos: +1,44 % de perplejidad y +0,015 nats de media en el decaimiento frente a SR2-NP, con un error estándar de 0,09 % en la media emparejada; la hipótesis TE1 preinscrita falló (50 % de probabilidad declarada, resultado 59,35 frente al umbral de 59,10 o menos).
- Benchmark único y autodeclarado: solo perplejidad en OpenWebText validación, marcada `verified: false`; no hay MMLU, HumanEval, GSM8K ni evaluaciones de generación cualitativa.
- Riesgo de alucinación y sesgos: no disponibles; no se han publicado análisis de sesgo, toxicidad ni evaluación de generación libre.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está destinado a producción según el propio encuadre ("research", "pre-registered", "mechanism-ablation").
- Artefacto de investigación: la documentación está orientada a registrar decisiones metodológicas y llamadas preinscritas, no a garantías de despliegue; las cifras de entrenamiento (0,72 s/paso, 14,7 GB) son específicas de la configuración del autor.
- El repositorio pesa 0,5 GB para 57,1 M de parámetros, lo que sugiere artefactos adicionales (posiblemente estados de optimizador o checkpoints); no se detalla el contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- SR2-NP (Gen 3, cabeza separada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (Gen 3, con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Arm gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del papel (stage 3b, setup y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3b_SR2_NP_Tied_Embeddings.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
