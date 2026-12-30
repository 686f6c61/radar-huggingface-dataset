# EduardGM/lexical-splinekan-v3-minigolfo-s101

## Resumen

Lexical SplineKAN v3 (Minigolfo, semilla 101) es un conjunto de cinco checkpoints de un modelo de lenguaje entrenado desde cero por EduardGM dentro del marco Parámetro Minigolfo de cervanteslabs. El modelo emplea una arquitectura híbrida que combina capas transformer de 12 niveles con 30.336 splines cuadráticas C¹ (SplineKAN), convolución causal depthwise, memoria léxica hasheada de n-gramas y mecanismos de copia intradocumento. Cuenta con 128.094.594 parámetros únicos y 78.812.514 activos por token.

El modelo está orientado a lenguas iberorromances y vasco: castellano (es), catalán (ca), gallego (gl) y euskera (eu), con un tokenizador oficial de 16.000 tokens (`spanislm-16k-baseline`). Su relevancia radica en que explora una alternativa a la arquitectura transformer pura mediante splines aprendidas (Kolmogorov-Arnold Networks) bajo un presupuesto de cómputo estrictamente auditado de 3 × 10¹⁷ FLOPs, lo que lo convierte en una referencia reproducible para investigación en eficiencia y arquitecturas alternativas en lenguas de recursos medios.

Los cinco checkpoints (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) corresponden a cortes del entrenamiento al 10 %, 25 %, 50 %, 75 % y 100 %, lo que permite analizar la evolución del rendimiento por BPB a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 12 capas con SplineKAN (30.336 splines cuadráticas C¹ de 7 nudos), convolución causal depthwise de 3 posiciones, memoria léxica hasheada (2 tablas de bigramas + 1 de trigramas), copia causal intradocumento de 2 cabezas, value residuals e input skips |
| Parametros totales | 128.094.594 únicos |
| Parametros activos | 78.812.514 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; los coeficientes de splines se almacenan en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de modelo | 704 (11 cabezas de 64) |
| Dimension FFN | 2.528 |
| Tokenizador | spanislm-16k-baseline (16.000 tokens) |
| Presupuesto de computo | 299.969.393.369.299.408 FLOPs (99,9898 % de 3 × 10¹⁷) |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

La arquitectura consta de 12 capas independientes con dimensión de modelo 704, 11 cabezas de atención de 64 dimensiones y una FFN de 2.528. La innovación principal es la inclusión de 30.336 splines cuadráticas C¹ de 7 nudos con nodos en 0, ±0,6, ±1,5 y ±3,0, que suman 273.024 coeficientes en FP32. Estas splines funcionan como capas Kolmogorov-Arnold que sustituyen o complementan las proyecciones lineales tradicionales. Se añaden convoluciones causales depthwise de 3 posiciones, value residuals, input skips y una memoria léxica hasheada compuesta por dos tablas de bigramas y una de trigramas de dimensión 131.072 × 96. Además, dos cabezas de copia causal intradocumento con temperaturas aprendidas permiten reproducir tokens del propio documento de entrada, y los embeddings de entrada y salida están desacoplados.

El entrenamiento se realizó desde cero sobre el dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`) con el tokenizador `spanislm-16k-baseline`. El presupuesto de cómputo auditado incluye atención cuadrada completa, splines, convoluciones, n-gramas, copia, tres pases directos y las operaciones matriciales del optimizador Split Q/K/V NorMuon más AdamW, totalizando 299.969.393.369.299.408 FLOPs, prácticamente el límite completo de 3 × 10¹⁷ FLOPs. No se dispone de información sobre RLHF, DPO ni fases de ajuste por preferencias.

## Capacidades

- Modelado de lenguaje autoregresivo en es, ca, gl y eu.
- Evaluación y modulación de la perplejidad mediante las splines KAN, que aportan capacidad de modelar no linealidades de forma explícita.
- Memoria léxica hasheada de bigramas y trigramas que mejora la predicción de n-gramas frecuentes y la coherencia local.
- Copia causal intradocumento con dos cabezas y temperaturas aprendidas, útil para tareas de resumen extractivo, relleno de campos y reproducción de entidades del contexto.
- Entrenamiento reproducible bajo presupuesto de FLOPs auditado, con cinco checkpoints intermedios para análisis de curvas de aprendizaje.
- No se ha documentado soporte de tool calling, function calling, modo thinking, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como referencia reproducible para comparar SplineKAN frente a MLP convencional con el mismo presupuesto de 3 × 10¹⁷ FLOPs y el mismo dataset.
- Análisis de curvas de aprendizaje: los cinco checkpoints (10 %, 25 %, 50 %, 75 %, 100 %) permiten estudiar cómo evoluciona la BPB en es, ca, gl y eu y ajustar estrategias de escalado o curricula.
- Modelado de lenguas de recursos medios en la Península Ibérica: su cobertura simultánea de castellano, catalán, gallego y euskera con un tokenizador de 16.000 tokens compartido lo hace útil como base para experimentos de adaptación lingüística o continuación de preentrenamiento.
- Tareas extractivas y de relleno de campos: las dos cabezas de copia causal intradocumento y la memoria de n-gramas facilitan tareas como extracción de entidades, normalización de formularios o completado de cadenas literales repetidas en el documento.
- Compresión y cuantificación experimental: con 128 M parámetros y pesos en safetensors, es un banco de pruebas viable para estudiar cuantización post-entrenamiento de capas spline y su impacto en BPB.
- Educación y divulgación técnica: el proyecto está vinculado al marco Parámetro Minigolfo de cervanteslabs y a la documentación de sus PR, lo que lo hace adecuado como caso de estudio en cursos sobre entrenamiento desde cero bajo límites de cómputo.
- Evaluación de modelos pequeños en producción embebida: con 78,8 M parámetros activos por token, entra en el rango de modelos desplegables en hardware modesto para prototipos de autocompletado o scoring de texto en las cuatro lenguas soportadas.

## Benchmarks y rendimiento

Los resultados oficiales del examen BPB v1.2 (`prefix_token_id=1`, 600 documentos) son los siguientes:

| Corte | Tokens | ES | CA | GL | EU | BPB ponderado |
|---:|---:|---:|---:|---:|---:|---:|
| 10 % | 49,47 M | 1,1721 | 1,3244 | 1,3795 | 1,5329 | 1,3162 |
| 25 % | 123,65 M | 1,0789 | 1,2191 | 1,2701 | 1,4030 | 1,2100 |
| 50 % | 247,30 M | 1,0271 | 1,1520 | 1,2047 | 1,3251 | 1,1472 |
| 75 % | 370,94 M | 0,9750 | 1,0866 | 1,1445 | 1,2550 | 1,0872 |
| 100 % | 494,66 M | 0,9296 | 1,0321 | 1,0870 | 1,1867 | 1,0330 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de razonamiento o generación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman 2,6 GB en el repositorio (coeficientes de splines en FP32), por lo que en FP32 la inferencia requiere aproximadamente entre 3 y 4 GB de VRAM considerando el estado del contexto.
- GPU recomendadas: no hay datos específicos de latencia; por tamaño, una NVIDIA A100, H100 o L40S son sobradas, y una RTX 4090 (24 GB) permite múltiples instancias simultáneas.
- Consumer GPU: cabe en GPUs con 6-8 GB de VRAM en precisión reducida si se aplica cuantización a 8 o 4 bits, aunque los tipos de cuantización soportados no están documentados.
- Opciones de despliegue: no se ha publicado compatibilidad explícita con vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura personalizada con capas SplineKAN, la carga requiere código de inferencia del proyecto Parámetro Golfo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparaciones directas con modelos equivalentes de la misma familia SplineKAN ni de resultados frente a modelos estándar. Como referencia cualitativa, los modelos transformer de ~125 M parámetros comparables en tamaño no ofrecen cobertura simultánea de es, ca, gl y eu con tokenizador compartido de 16.000 tokens, ni presupuesto de cómputo auditado. Para establecer una comparativa cuantitativa habría que consultar los benchmarks de los modelos base del marco Parámetro Minigolfo publicados en el repositorio cervanteslabs/parametro-golfo.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación para este modelo.
- Cobertura lingüística restringida a es, ca, gl y eu; no hay evidencias de capacidades en inglés u otros idiomas pese a que la licencia y el ecosistema permitan ampliarlas.
- El rendimiento en BPB en euskera (1,1867) y gallego (1,0870) es peor que en castellano (0,9296), lo que refleja un posible sesgo hacia el castellano en la distribución del dataset.
- La arquitectura personalizada con capas SplineKAN limita la compatibilidad con herramientas estándar (vLLM, llama.cpp) y con formatos GGUF; la carga en producción requiere implementación específica.
- No hay información sobre el contexto máximo soportado ni sobre el comportamiento en secuencias largas.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; sin embargo, no se han documentado condiciones adicionales por parte del autor.
- El entrenamiento se realizó bajo un presupuesto FLOPs muy ajustado (3 × 10¹⁷), lo que limita la calidad esperable frente a modelos de mayor escala entrenados con más tokens.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que no existe validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/EduardGM/lexical-splinekan-v3-minigolfo-s101
- Repositorio Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- PR #89: https://github.com/cervanteslabs/parametro-golfo/pull/89
- PR #90: https://github.com/cervanteslabs/parametro-golfo/pull/90
- Commit de código: https://github.com/cervanteslabs/parametro-golfo/commit/2888fc54d7279209faea0b4ca14270d978c06378
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
