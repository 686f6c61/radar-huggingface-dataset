# dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M

## Resumen

CreatiPhage-1.6-300M es un modelo de lenguaje de ADN autorregresivo desarrollado por Hao Ding, Nannan Wu y Tianyi Qiu (repositorio bajo el usuario `dinghhhhhhhhhhhhhhh`). Con 299.060.608 parámetros, está especializado en genomas de bacteriófagos y emplea un vocabulario de nucleótidos individuales (`A`, `T`, `C`, `G`) con tokens estructurales para inicio y fin de registro.

El modelo resuelve el problema de modelar y generar secuencias fágicas completas con un presupuesto de parámetros muy reducido: pese a tener un 4 % de los parámetros de Evo 2 7B, alcanza una perplejidad de 2,7939 en un conjunto de 7.500 genomas fágicos retenidos, frente a 2,7412 de Evo 2 7B y 2,9628 de Evo 1 7B. Se entrenó exclusivamente con 918.726 registros víricos desreplicados (39,90 Gbp), sin genomas bacterianos en el preentrenamiento.

Su relevancia actual radica en que demuestra que un transformer pequeño con atención local más capas globales y memoria de k-mers puede igualar a modelos de biología de miles de millones de parámetros en tareas de genómica fágica, y que puede ejecutarse en una GPU de consumo o en una T4 gratuita de Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (decoder-only) de 16 capas, dim 1.024, GQA (16Q / 4KV), QK-Norm, RoPE (theta = 10.000), atención local de 4.096 tokens con capas globales (1, 5, 9, 13) |
| Parametros totales | 299.060.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (atención local de 4.096 con capas globales) |
| Tipos de cuantizacion | No disponible (la model card recomienda mantener los pesos en FP32 y usar autocast BF16 en CUDA) |
| Idiomas soportados | No disponible (vocabulario de nucleótidos: `0=<bos>/<pad>`, `1=A`, `2=T`, `3=C`, `4=G`, `5=<eos>`, `6=<fragment>`) |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para el código |
| Formato de pesos | SafeTensors (FP32) |

## Arquitectura y entrenamiento

El backbone consta de 16 capas con dimensión de 1.024, atención con query grouping (16 cabezas de query y 4 de clave/valor), QK-Norm y RoPE con theta de 10.000. La atención es local en ventanas de 4.096 tokens, con capas globales intercaladas en las posiciones 1, 5, 9 y 13 para permitir el modelado de dependencias de largo alcance dentro de la ventana de 131.072 tokens.

Incluye componentes adicionales: una memoria Engram de k-mers en la capa 2 con k en {3, 6, 12}, bloques de Attention Residuals con tamaño de bloque 4, capas SwiGLU de anchura 4.608 (2.304 en la última capa), una lectura final de 7 tokens con pesos atados y una cabeza auxiliar de tripletes de 64 vías utilizada solo durante el entrenamiento. Los registros completos se formatean como `[BOS, bases, EOS]` y los fragmentos llevan el token `<fragment>` delante.

El preentrenamiento se realizó sobre 918.726 registros víricos desreplicados que suman 39,90 Gbp, sin genomas bacterianos. La model card no detalla la composición exacta del dataset, el número total de tokens vistos ni si hubo fases de RLHF o DPO. Los pesos publicados corresponden al paso 43.562.

## Capacidades

- Generación autorregresiva de secuencias de ADN fágico a nivel de nucleótido individual.
- Modelado de contexto largo: ventana de 131.072 tokens con atención local de 4.096 y capas globales, lo que permite trabajar con genomas fágicos completos.
- Completado de fragmentos y contigs mediante el token `<fragment>` y terminación con `<eos>`.
- Predicción de marcos de lectura y operones evaluada de forma zero-shot (TM-score de cápside de operón zero-shot de 0,8304 en 28 fagos).
- Clasificación de dominios con 0,9960 de AUROC en clasificación de tres dominios.
- Predicción de eficiencia de traducción bacteriana: supera a Evo 2 7B en 3 de 4 ensayos pese a no haber visto genomas bacterianos.
- Generación de cromosomas sintéticos con coocurrencia de cinco módulos (37 de 1.024 cromosomas, incluido un contig EOS de 43,6 kb con 100 % de completitud AAI según CheckV).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible (modelo de dominio biológico con vocabulario de nucleótidos).

## Casos de uso

- Diseño y generación de genomas fágicos sintéticos: el modelo produce secuencias completas `[BOS, bases, EOS]` de hasta decenas de kilobases, lo que permite proponer candidatos a fagos terapéuticos antes de validación experimental.
- Completado de contigs de secuenciación metagenómica: el token `<fragment>` y la ventana de 131.072 tokens permiten extender fragmentos de ADN fágico incompletos manteniendo coherencia local y global.
- Anotación zero-shot de operones y cápsides: con un TM-score mediano de 0,8304 en 28 fagos sin entrenamiento específico, sirve para priorizar regiones estructurales en genomas nuevos.
- Clasificación taxonómica de secuencias víricas: el AUROC de 0,9960 en tres dominios lo hace adecuado como filtro previo en pipelines de detección de virus en muestras ambientales o clínicas.
- Predicción de eficiencia de traducción en huéspedes bacterianos: aunque no se entrenó con genomas bacterianos, supera a Evo 2 7B en 3 de 4 ensayos, por lo que puede orientar la selección de huéspedes para fagos candidatos.
- Análisis de sintenia y arquitectura modular: la métrica de coocurrencia de cinco módulos (37 cromosomas de 1.024) permite estudiar combinaciones de módulos funcionales y auditar la novedad de las secuencias generadas.
- Prototipado en recursos limitados: al caber en una GPU T4 gratuita de Colab, es viable para laboratorios sin clúster que necesiten evaluar modelos de ADN a gran escala.

## Benchmarks y rendimiento

| Benchmark | CreatiPhage-1.5 (140M) | CreatiPhage-1.6 (299M) | Referencia |
|---|---:|---:|---|
| Perplejidad de test en genomas retenidos (7.500 genomas) | 2,9753 | 2,7939 | Evo 2 7B: 2,7412 / Evo 1 7B: 2,9628 |
| ESMFold pLDDT mediano de marcadores *de novo* | 36,06 | 52,12 | El 56,5 % de pLDDT >= 70 tiene < 50 % de identidad con el conjunto de entrenamiento |
| Cromosomas con coocurrencia de cinco módulos (de 1.024) | 10 | 37 | Incluye contig EOS de 43,6 kb con 100 % de completitud AAI (CheckV, alta calidad) |
| TM-score de cápside de operón zero-shot (28 fagos) | 0,7516 | 0,8304 | 22/28 con TM >= 0,75 frente a WT predicho por ESMFold (identidad mediana con WT del 39,1 %) |

Otros datos declarados en la model card: 0,9960 de AUROC en clasificación de tres dominios y superioridad sobre Evo 2 7B en 3 de 4 ensayos de eficiencia de traducción bacteriana. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo de secuencias de ADN.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en FP32 (299 M de parámetros a 4 bytes) más el estado de la caché KV y las activaciones; con autocast BF16 el consumo de cómputo baja sin reducir el peso en memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM. La model card apunta explícitamente a una T4 gratuita de Colab como entorno de inicio rápido.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para lotes pequeños, aunque no se documentan tiempos.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`, o el paquete independiente `creatiphage` instalable desde el repositorio de GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad fagos (menor es mejor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CreatiPhage-1.6-300M | 299 M | 131.072 tokens | 2,7939 | CC BY 4.0 (pesos) / Apache 2.0 (codigo) | Hugging Face y GitHub |
| CreatiPhage-1.5 | 140 M | No disponible | 2,9753 | No disponible en esta ficha | Hugging Face |
| Evo 1 7B | 7 B | No disponible | 2,9628 | No disponible en esta ficha | No disponible en esta ficha |
| Evo 2 7B | 7 B | No disponible | 2,7412 | No disponible en esta ficha | No disponible en esta ficha |

## Limitaciones y advertencias

- Entrenado solo con genomas víricos (918.726 registros, 39,90 Gbp) y sin genomas bacterianos; su generalización fuera de fagos o virus debe validarse caso por caso.
- La model card advierte de que las secuencias generadas, las predicciones de proteínas, los emparejamientos estructurales y las estimaciones de completitud son resultados computacionales y no establecen actividad biológica ni seguridad experimental.
- Riesgo de alucinación inherente a un modelo generativo de secuencias: puede producir marcos de lectura plausibles pero no funcionales; la model card incluye una auditoría de novedad (el 56,5 % de los marcadores con pLDDT >= 70 tiene menos del 50 % de identidad con el conjunto de entrenamiento).
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribución; el código se distribuye bajo Apache 2.0. No hay cláusula de uso restringido documentada para aplicaciones biotecnológicas.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor del modelo.
- Sin datos publicados sobre sesgos, comportamiento multilingüe (no aplica al vocabulario de nucleótidos) ni métricas de robustez ante secuencias fuera de distribución.
- El soporte de cuantización no está documentado: la model card recomienda FP32 con autocast BF16, por lo que no hay guías oficiales para GGUF, GPTQ ni AWQ.

## Enlaces

- Hugging Face: https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.6-300M
- Modelo anterior (CreatiPhage-1.5): https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.5
- Repositorio de código: https://github.com/dhnihaoya/CreatiPhage-1.6
- Licencia del código (Apache 2.0): https://github.com/dhnihaoya/CreatiPhage-1.6/blob/main/LICENSE
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/dhnihaoya/CreatiPhage-1.6/blob/main/notebooks/quickstart.ipynb
- Licencia de pesos (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Cita: Ding, Hao; Wu, Nannan; Qiu, Tianyi (2026), "CreatiPhage-1.6: Scaling an autoregressive DNA language model for bacteriophages"
