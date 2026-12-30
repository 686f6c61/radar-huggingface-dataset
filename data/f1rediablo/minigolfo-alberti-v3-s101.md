# f1rediablo/minigolfo-alberti-v3-s101

## Resumen

minigolfo-alberti-v3-s101 es un modelo de lenguaje causal de tipo Mixture of Experts (MoE) publicado por el usuario f1rediablo dentro de la familia "Parámetro Minigolfo" y asociado al ecosistema spanislm. Cuenta con 599,90 M de parámetros totales y 91,70 M activos por token, con una longitud de contexto de evaluación de 1.000 tokens. Su entrenamiento se realizó de forma estricta sobre las primeras 500.000 filas en orden secuencial puro de un shard (500 M de tokens, sin repetición ni barajado), dentro de un presupuesto de cómputo de 2,9354e17 FLOPs.

El modelo se presenta como la iteración "Wave 6" de la serie alberti y declara un BPB ponderado v1.2 de 0,9780 (ES 0,8918 · CA 0,9702 · GL 1,0278 · EU 1,1083), lo que supone una mejora de 13,2 mBPB frente a alberti-v2. La relevancia de esta ficha radica en documentar un experimento de arquitectura MoE de escala pequeña con innovaciones poco habituales (memoria léxica neuro-simbólica, punteros neuronales, Spline-KAN compartida), publicado bajo licencia Apache 2.0.

El repositorio tiene un tamaño de 12,0 GB, y en el momento de redactar esta ficha registra 0 descargas y 0 likes. La model card está redactada íntegramente en castellano y no incluye pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (18 capas, d=640) con atención decodificada, memoria léxica y recuperación contextual |
| Parametros totales | 599,90 M |
| Parametros activos | 91,70 M |
| Longitud de contexto | 1.000 tokens (longitud máxima usada en evaluación) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en BF16 según la model card) |
| Idiomas soportados | No disponibles de forma oficial; la evaluación BPB cubre ES, CA, GL y EU |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco consta de 18 capas con dimensión oculta d=640 y atención desacoplada: atención interna con Q=512 y KV=256, GQA 8/4 con head_dim=64, y cabeza LM completa de 640 a 16.384. Incorpora U-Net skips por canal, Canon-A/C con k=8, ValueRes v0, XSA y GatedAttn. Todas las capas (18/18) son MoE-32 top-3 con experto compartido y puerta aprendida: shared=1024 (gated) más 32 expertos de 384 activando top-3. Cada capa comparte una Spline-KAN C1 de 7 nudos implementada con F.grouped_mm en BF16 compilado, y aplica un balanceo dual ponderado por idioma desde el paso 0 (40/20/20/20 × byte-density^0.35, gamma=0,005 congelado al 90 % y aux_loss=0,005).

El modelo integra una memoria léxica lex_v6 formada por 10 tablas coprimas de 262k × 96 con decodificación UTF-8 ByteLevel, junto con PLE de bajo rango (rank=48) en todas las capas. La memoria cubre bigramas y trigramas crudos y canónicos 2g/3g/4g/5g, skip-bigrama (t-2,t), bigrama de sufijo morfológico de 3 caracteres, prefijo+sufijo de 3 caracteres y bigrama de sufijo morfológico de 4 caracteres. La recuperación contextual opera en dos profundidades (ROSA crudo hasta 6-grama en capa 0 y ROSA canónico/crudo en capa 9 inyectando estado contextual h_{j+1}) y se complementa con un puntero neuronal multicapa de 4 cabezas (4×32=128: 2 finales, 1 intermedia y 1 cruzada final-Q × mid-K, 32 buckets de distancia, frecuencia causal, bono léxico 1..3g y null-key). La salida adaptativa v5 tiene 10 ramas, con 5 ramas de sufijo que usan descuento absoluto aprendido D_k, diversidad exacta U_k/C_k y entropía exacta H_k (14 estadísticas).

El entrenamiento emplea NorMuon V4 (NS=5 en el tronco, NS=3 en los expertos, con Cautious WD), AdEMAMix (alpha=4,0, beta3=0,999) en parámetros densos no-Muon (tokens, head, pointer, PLE, puertas y parámetros 1D) y AdamW con wd=0 en las 10 tablas dispersas. El batch es B=50 durante 10.000 pasos, con schedule WSD 1-sqrt al 40 % (floor=0,005), EMA 0,002, z_loss atenuada en cooldown y Domain Annealing en dos fases con global_rw_norm. El coste declarado es de 6ND = 2,7511e17 FLOPs, dentro del límite 2,9354e17 <= 3,0e17 FLOPs con un margen del +2,15 %. No se menciona RLHF ni DPO en la model card.

## Capacidades

- Generación de texto autoregresiva en modelos causales, con evaluación multiidioma en castellano, catalán, gallego y euskera.
- Modelado byte-level con cabecera de 16.384 símbolos y decodificación UTF-8 ByteLevel, adecuado para idiomas con tokenización morfológicamente rica.
- Recuperación léxica contextual n-grama (hasta 6-grama) en dos profundidades, mediante ROSA y las tablas lex_v6.
- Mecanismo de puntero neuronal multicapa (4 cabezas) para copia y predicción de segmentos.
- Salida adaptativa de 10 ramas con estadísticas exactas de diversidad y entropía.
- Balanceo MoE dual ponderado por idioma para reparto equilibrado de expertos entre lenguas.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se declara ventana de contexto larga: la evaluación se realizó a max_length=1000.

## Casos de uso

- Modelado de lenguaje y experimentación académica: el modelo sirve como banco de pruebas reproducible para arquitecturas MoE pequeñas con innovaciones léxicas (lex_v6, ROSA, puntero neuronal) bajo un presupuesto de cómputo claramente acotado de 2,75e17 FLOPs.
- Evaluación comparativa de BPB en lenguas de la península ibérica: la model card publica BPB por idioma (ES, CA, GL, EU), lo que permite usar el modelo como referencia en estudios de tokenización y modelado byte-level.
- Investigación de decodificación adaptativa: las 10 ramas de salida con descuento D_k y estadísticas exactas de diversidad y entropía permiten estudiar estrategias de selección de tokens no estándar.
- Prototipos de autocompletado de bajo coste: con 91,70 M de parámetros activos y 599,90 M totales, el modelo cabe en una GPU de consumo y sirve como base para experimentos de autocompletado a 1.000 tokens de contexto en textos en castellano.
- Estudio de balanceo MoE por idioma: el esquema 40/20/20/20 × byte-density^0.35 con gamma congelado al 90 % es un caso concreto para investigar cómo se distribuyen los expertos entre lenguas con distinta densidad de bytes.
- Referencia en pipelines de evaluación lingüística: al estar bajo Apache 2.0 y en safetensors, puede cargarse en scripts de evaluación para generar métricas de perplejidad o BPB sin restricciones de licencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de BPB ponderado v1.2 (ck_100):

| Modelo | BPB ponderado | ES | CA | GL | EU |
|---|---|---|---|---|---|
| alberti-v3-s101 | 0,9780 | 0,8918 | 0,9702 | 1,0278 | 1,1083 |
| alberti-v2 | 0,9912 | no disponible | no disponible | no disponible | no disponible |

Diferencia declarada: −13,2 mBPB frente a alberti-v2. En ck_075 se reporta un BPB de 0,9992, ya por debajo de 1,00. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni tareas generativas estandarizadas.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 12,0 GB en safetensors, probablemente por la memoria léxica lex_v6 (10 tablas de 262k × 96) junto a los 599,90 M de parámetros del tronco. No se publican requisitos oficiales de VRAM.
- Con 91,70 M de parámetros activos, la inferencia por token es ligera en cómputo, aunque las tablas léxicas dominan la huella de memoria.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de parámetros, el tronco cabe en cualquier GPU de consumo con al menos 8-16 GB, pero las tablas lex_v6 pueden exigir más memoria.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. Dado que los pesos son safetensors y la arquitectura requiere código personalizado (Spline-KAN, ROSA, puntero neuronal, salida adaptativa de 10 ramas), el despliegue depende de la implementación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-alberti-v3-s101 | 599,90 M totales / 91,70 M activos | 1.000 tokens | BPB v1.2 0,9780 | Apache 2.0 | Hugging Face, safetensors |
| alberti-v2 | no disponible | no disponible | BPB v1.2 0,9912 | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de arquitectura MoE o de tamaño similar.

## Limitaciones y advertencias

- El modelo no declara capacidades de razonamiento, código, matemáticas ni agentes; sus métricas publicadas son exclusivamente de BPB, no de tareas generativas.
- La longitud de contexto documentada es de 1.000 tokens, muy limitada para aplicaciones conversacionales o de documentos largos.
- El entrenamiento se realizó sobre un único shard (500 M de tokens en orden secuencial, sin barajado), lo que produce una distribución de datos particular que puede introducir sesgos de dominio y dificultar la generalización fuera del corpus.
- No se deriva información pública sobre sesgos de género, raza, ideología ni contenido sensible.
- El modelo está muy especializado en idiomas ibéricos (ES, CA, GL, EU); su rendimiento fuera de esa familia de lenguas no está documentado.
- Los parámetros activos (91,70 M) representan solo el 15,3 % del total, y el enrutado MoE añade variabilidad en la salida que conviene monitorizar en producción.
- La licencia Apache 2.0 permite uso comercial, pero la complejidad de la arquitectura (ROSA, puntero neuronal, Spline-KAN, 10 ramas adaptativas) implica que la reproducibilidad depende del código del autor.
- El repo registra 0 descargas y 0 likes, sin pipeline declarado y sin documentación de integración, por lo que se debe tratar como un experimento de investigación y no como un modelo listo para producción.
- Existe riesgo de alucinación no cuantificado: no se han publicado eval de fidelidad factual.

## Enlaces

- [Hugging Face: f1rediablo/minigolfo-alberti-v3-s101](https://huggingface.co/f1rediablo/minigolfo-alberti-v3-s101)
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de código: no disponible
