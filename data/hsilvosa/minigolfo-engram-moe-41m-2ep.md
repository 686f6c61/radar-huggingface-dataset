# hsilvosa/minigolfo-engram-moe-41m-2ep

## Resumen

minigolfo-engram-moe-41m-2ep es una familia de checkpoints de lenguaje causal publicado por el usuario hsilvosa dentro del proyecto Parámetro Golfo (variante Minigolfo), con arquitectura transformer de mezcla de expertos (MoE) enriquecida con módulos de memoria léxica de tipo Engram. El modelo tiene 41.116.010 parámetros activos y 562.868.053 parámetros totales, con una ventana de contexto fija de 1.000 tokens, y está orientado a las cuatro lenguas peninsulares: español, catalán, gallego y euskera.

Su interés radica en que combina una arquitectura MoE de 16 capas con memoria léxica y morfológica causal explícita (tablas ByteLevel coprimas, n-gramas ROSA y DeepSeek Engram en varias capas) y una cabeza de salida de 11 ramas adaptativas que mezcla generación neuronal con mecanismos de puntero y sufijos exactos. Todo ello bajo un presupuesto de entrenamiento declarado de 1.000 millones de tokens (500.000 filas distintas repetidas dos épocas en orden secuencial) y un límite de 3 × 10¹⁷ FLOPs, lo que lo sitúa como un experimento de escala pequeña y reproducible más que como un modelo de producción generalista.

La licencia Apache 2.0 y el formato safetensors BF16 con `auto_map` facilitan su inspección y replicación, aunque el repositorio no presenta descargas ni valoraciones y la información pública sobre rendimiento se limita a métricas de perplejidad en bits por byte sobre un conjunto de evaluación propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE en las 16 capas (MoE-32 top-3, experto compartido), atención desacoplada GQA 6/2 con RoPE, QK-Norm, XSA, head-gate H², ValueRes v0, Canon-A/C, skips U-Net y ReadoutSkip |
| Parametros totales | 562.868.053 |
| Parametros activos | 41.116.010 |
| Longitud de contexto | 1.000 tokens (ventana fija) |
| Tipos de cuantizacion | No disponible (los pesos publicados están en BF16 safetensors) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, autocontenido con `auto_map`) |

## Arquitectura y entrenamiento

La arquitectura consta de 16 capas con dimensión de modelo d=448 y atención desacoplada con proyecciones Q=384 y KV=128 (GQA 6/2, cabeza de 64 dimensiones), RoPE, QK-Norm con gain y máscara causal intra-documento delimitada por `<eos>`. Cada una de las 16 capas incorpora un bloque MoE-32 top-3 con expansión de 320 y un experto compartido con compuerta de dimensión 704, además de un Spline-KAN7 C1 por capa. El balanceo de expertos es dual y está ponderado por idioma (40/20/20/20 × byte^0,35). Se añaden mecanismos auxiliares como XSA, head-gate H², ValueRes v0, Canon-A/C con k=8 y reinicio en `<eos>`, skips tipo U-Net y ReadoutSkip.

La memoria léxica y morfológica causal se implementa en la capa 0 mediante `lag + lag2 + lex_v6` con 10 tablas coprimas UTF-8 ByteLevel de 262k × 96 y ROSA-0 hasta 6-grama; DeepSeek Engram se aplica en las capas [2, 6, 10, 14] y en la pre-cabeza, junto con PLE=48 (rangos 1..15) y ROSA-2 contextual (h_{j+1} en la capa 8). La cabeza de salida tiene 11 ramas adaptativas: una rama generativa con z_loss (decaimiento lineal a 0 en cooldown y calibración afín), un puntero multicapa 4×32 con null-key, 32 buckets logarítmicos, frecuencia causal y bono léxico 1..3g, cinco sufijos exactos con selección top-24 sin matmuls y descuento absoluto tipo Kneser-Ney, una rama canónica 1..3g y 14 estadísticas exactas (U_k/C_k, H_k).

El entrenamiento utiliza 1.000.000.000 tokens sobre el conjunto `rubenfb23/parametro-golfo-train` (commit afaac338583a34e7437504a26f2bfb12f7424285), con 500.000 filas distintas repetidas exactamente dos épocas en orden secuencial. El optimizador es NorMuon V4 combinado con AdEMAMix y AdamW para las tablas, con planificador WSD 1-sqrt y 40 % de cooldown, WeightEMA de 0,002 y annealing de dominio en dos fases. El cómputo declarado es de 2,9220 × 10¹⁷ FLOPs verificados con FlopCounterMode (SDPBackend.MATH, ctx=1000) y 2,9390 × 10¹⁷ FLOPs analíticos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera con ventana fija de 1.000 tokens.
- Modelado de lenguaje con memoria léxica y morfológica explícita mediante tablas Engram y n-gramas ROSA hasta 6-grama.
- Capacidad de copia y continuación exacta de secuencias mediante ramas de puntero multicapa y sufijos exactos seleccionados top-24.
- Modelado de n-gramas canónicos (1..3g) y estadísticas exactas de frecuencia (U_k/C_k, H_k) en la cabeza de salida.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta multitarea más allá del modelado de lenguaje; las etiquetas de la model card no incluyen capacidades adicionales.

## Casos de uso

- Modelado de lengua peninsular a escala de investigación: permite estudiar el efecto de módulos Engram y ROSA en un transformer MoE pequeño con presupuesto de cómputo acotado, comparando checkpoints intermedios (ck_010 a ck_100) para analizar dinámicas de entrenamiento.
- Evaluación de técnicas de memoria léxica: la combinación de tablas coprimas ByteLevel y n-gramas ROSA hace del modelo un banco de pruebas para medir cómo la memoria explícita reduce la perplejidad en lenguas con morfología rica como el euskera.
- Experimentos de tokenización subword frente a byte-level: al operar con tablas ByteLevel UTF-8 y sufijos exactos, el modelo es útil para comparar estrategias de codificación en catalán, gallego y euskera.
- Generación de texto con copia exacta: las ramas de puntero y sufijos top-24 permiten reproducir cadenas literales presentes en el contexto, útil en tareas de extracción o reformateo controlado sobre ventanas cortas de 1.000 tokens.
- Investigación sobre cabezas híbridas neuronales/no paramétricas: la cabeza de 11 ramas con z_loss y descuento tipo Kneser-Ney sirve para estudiar alternativas a la softmax estándar en modelos pequeños.
- Reproducibilidad y auditoría de entrenamiento: al documentar FLOPs, dataset, optimizador y checkpoints intermedios, el modelo se puede usar como referencia en estudios de escalado con límites estrictos de cómputo.
- Prototipado de modelos de bajo coste para lenguas minorizadas: con 41 millones de parámetros activos, puede desplegarse en entornos de recursos limitados para pruebas de concepto de generación en euskera o gallego.

## Benchmarks y rendimiento

Los únicos resultados publicados son de `spanislm_bpb_heldout` v1.2 con `lm_eval==0.4.13` y `max_length=1000`. Las métricas son bits por byte (BPB), donde menor es mejor, con pesos por idioma de 0,40 para español y 0,20 para catalán, gallego y euskera.

| Corte | Tokens (filas repetidas) | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 100 M (0) | 1,0703 | 1,1915 | 1,2482 | 1,3616 | 1,1884 |
| ck_025 | 250 M (0) | 0,9648 | 1,0600 | 1,1187 | 1,2110 | 1,0639 |
| ck_050 | 500 M (0) | 0,9141 | 0,9995 | 1,0558 | 1,1382 | 1,0044 |
| ck_075 | 750 M (250.000) | 0,9005 | 0,9831 | 1,0433 | 1,1247 | 0,9904 |
| ck_100 | 1.000 M (500.000) | 0,8911 | 0,9734 | 1,0337 | 1,1169 | 0,9812 |

No se han publicado resultados de benchmarks en la información disponible para tareas como MMLU, HumanEval o GSM8K, ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 562.868.053 parámetros totales en BF16, los pesos ocupan aproximadamente 1,1 GB; con 41 millones de parámetros activos por token, el coste de cómputo es bajo, pero el peso completo debe residir en memoria o descargarse por capas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para BF16, como RTX 2060, RTX 3050, RTX 4090, A10G, L4 o superiores; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en gamas de entrada con 4 GB o más; el repositorio ocupa 5,6 GB en disco porque contiene varios checkpoints intermedios.
- Opciones de despliegue: transformers con `trust_remote_code=True` (uso documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. El modelo es una variante específica dentro del proyecto Parámetro Golfo (Minigolfo) y no se dispone de datos de rendimiento de alternativas equivalentes para realizar una comparación rigurosa.

| Modelo | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minigolfo-engram-moe-41m-2ep | 41.116.010 (562.868.053 totales) | 1.000 | Apache 2.0 | Hugging Face: hsilvosa/minigolfo-engram-moe-41m-2ep |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (1.000 millones de tokens y 2,92 × 10¹⁷ FLOPs): el modelo tiene capacidad limitada para conocimiento factual general y no debe esperarse un rendimiento de calidad de producción.
- Contexto fijo de solo 1.000 tokens, lo que impide tareas de recuperación de largo alcance, resúmenes extensos o conversaciones multi-turno largas.
- La evaluación publicada se limita a bits por byte sobre un conjunto propio (`spanislm_bpb_heldout`); no hay evidencia de rendimiento en benchmarks estándar, tareas de razonamiento ni código.
- Riesgo de alucinación: como cualquier modelo causal pequeño entrenado con pocos tokens, la generación libre puede producir texto plausible pero incorrecto; las ramas de puntero y sufijos exactos mitigan, pero no eliminan, este riesgo.
- Restricciones de idioma: soporta únicamente español, catalán, gallego y euskera según los metadatos; no se documenta ningún otro idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de código remoto (`trust_remote_code=True`) que debe auditarse antes de desplegar.
- Repositorio sin descargas ni valoraciones y con documentación centrada en detalles internos de entrenamiento; no se describe el prompt esperado, la plantilla de chat ni procesos de seguridad.
- Tamaño del repositorio de 5,6 GB por los múltiples checkpoints, lo que puede complicar el despliegue en entornos con espacio limitado.
- No se documenta ninguna versión cuantizada (GGUF, AWQ, GPTQ), por lo que la inferencia por defecto requiere BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/minigolfo-engram-moe-41m-2ep
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- No se han encontrado en la información disponible enlaces a papers, blogs, demos ni repositorios adicionales.
