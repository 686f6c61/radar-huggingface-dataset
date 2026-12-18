# bdh79/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder es una compresión experimental del modelo base DeepSeek-V4.1-Flash-1017 (763.200 millones de parámetros, de los cuales 551.900 millones residen en el transformer), publicada por bdh79 en colaboración con el laboratorio IST-DASLab. El modelo aplica dos técnicas complementarias: poda de expertos (se eliminan 192 de los 384 expertos enrutados por capa) y cuantización mixta GSQ-RCO, lo que reduce los pesos del transformer a 72,1 GB frente a los 138,2 GB de la versión sin podar.

La propuesta es un MoE de aproximadamente 1 bit por parámetro efectivo (1,05 bpw medidos contra el transformer original), orientado específicamente a código, uso agéntico de herramientas, contexto largo y visión. La poda se guió con datos de calibración mediante RCO (optimización de divergencia KL) para retener los expertos relevantes para esas capacidades.

Es relevante porque demuestra que es posible comprimir un MoE de 763B a un tamaño manejable en hardware de consumo o estaciones de trabajo con GPU de gran VRAM, manteniendo el 94,8% en SWE-bench Verified y el 98,7% en LiveCodeBench v6 respecto al modelo base, a costa de degradar capacidades fuera del dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 384 expertos enrutados por capa, 6 activos por token, más tablas Engram de lookup |
| Parametros totales | 763,2 mil millones (551,9B en el transformer; 196,6B en tablas Engram) |
| Parametros activos | 6 de 384 expertos enrutados por token (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantización mixta GSQ-RCO; per-tensor IQ2_XXS (2,00 bpw) en pesos del transformer; tablas Engram fijas a 4,50 bpw; 1,05 bpw efectivos sobre el transformer original |
| Idiomas soportados | No disponible en la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (72,1 GB de pesos del transformer; 183,7 GB de tamaño total del repo incluyendo tablas Engram) |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1017 es un MoE con 384 expertos enrutados por capa y 6 activos por token, lo que concentra la mayor parte de los parámetros en los bloques feed-forward de los expertos. Adicionalmente, el modelo incorpora dos tablas Engram de lookup (110,6 GB, 196,6B parámetros a 4,50 bpw) que se leen una fila por token y pueden permanecer en disco.

La compresión se realizó en dos fases. Primero, RCO (paper arXiv:2605.00649) selecciona qué 192 de los 384 expertos por capa se eliminan, optimizando la divergencia KL entre las salidas del modelo original y las del podado sobre un conjunto de datos de calibración orientado a código, uso agéntico, contexto largo y visión. Segundo, los pesos restantes conservan la cuantización per-tensor del build IQ2_XXS (2,00 bpw), lo que da un promedio de 2,06 bits sobre los 280,1B parámetros supervivientes. No se dispone de información sobre el proceso de entrenamiento del modelo base (tokens, RLHF/DPO, etc.) en la documentación proporcionada.

## Capacidades
- Generación de texto y razonamiento general, con degradación esperada fuera de los dominios de calibración.
- Generación de código: LiveCodeBench v6 con 88,57 puntos (98,7% del base).
- Uso agéntico de herramientas y trayectorias multi-paso: SWE-bench Verified con 77,00 puntos (94,8% del base).
- Soporte de tool calling / function calling implícito en el uso agéntico evaluado.
- Capacidad de visión (pipeline image-text-to-text; tag "vision").
- Contexto largo (mencionado como dominio objetivo de la poda; longitud exacta no disponible).
- Capacidades multilingües: no disponibles en la información.
- Modo de razonamiento: las métricas se midieron a "reasoning effort 50", lo que sugiere un modo de esfuerzo de razonamiento configurable.

## Casos de uso
- Generación de código en producción: el modelo mantiene el 98,7% de la puntuación del base en LiveCodeBench v6, por lo que es adecuado para autocompletado, generación de funciones y corrección de bugs en pipelines de CI/CD donde el coste por token y la huella de memoria importan.
- Agentes de resolución de issues en repositorios: SWE-bench Verified mide trayectorias agénticas extendidas sobre repositorios reales; el modelo retiene el 94,8%, suficiente para tareas de parcheo automático con supervisión humana.
- Asistentes de programación con tool calling: al soportar function calling y modo de razonamiento, puede integrarse en entornos tipo IDE o CLI que invocan herramientas externas (ejecución de tests, búsqueda en el repo, linters).
- Análisis de capturas y diagramas técnicos: la capacidad de visión permite procesar screenshots de errores, diagramas de arquitectura o interfaces para generar explicaciones o código asociado.
- Procesamiento de documentación técnica de contexto largo: útil para resumir o consultar repositorios y documentación extensa, siempre que la longitud de contexto real del modelo lo permita (no disponible en la ficha).
- Despliegue en estaciones de trabajo con GPU única de gran VRAM: los 72,1 GB de pesos del transformer permiten ejecución en una GPU de 80 GB o en configuraciones multi-GPU consumer, algo inviable con el modelo base en FP8/FP4.
- Investigación en compresión de MoE: el modelo sirve como referencia reproducible de poda de expertos guiada por calibración (RCO) combinada con cuantización extrema (GSQ).

## Benchmarks y rendimiento

| Benchmark | Base (FP8 / FP4) | GSQ-RCO Coder (72,1 GB, 1,05 bpw) | Retenido |
|---|---|---|---|
| SWE-bench Verified | 81,20 | 77,00 | 94,8% |
| LiveCodeBench v6 | 89,71 | 88,57 | 98,7% |

Todas las métricas se midieron con "reasoning effort 50". No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 72,1 GB para los pesos del transformer; las tablas Engram (110,6 GB) pueden permanecer en disco y leerse una fila por token, por lo que no exigen VRAM residente completa.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) permite cargar el transformer completo; en consumer, configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB = 48 GB no bastan solas, se necesitarían al menos 4× RTX 4090 o una RTX 6000 Ada de 48 GB combinada con offload).
- Cabe en consumer GPU: no en una sola; sí en configuraciones multi-GPU o con offload parcial a RAM/SSD.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (Ollama, LM Studio); vLLM y TGI no soportan GGUF de forma nativa en todos los casos, por lo que la ruta recomendada es llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base, FP8/FP4) | 763,2B (551,9B transformer) | No disponible | MIT | Hugging Face | Referencia de calidad; requiere hardware de datacenter |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO (sin podar, IQ2_XXS) | 763,2B (551,9B transformer) | No disponible | MIT | Hugging Face (ISTA-DASLab) | 138,2 GB de transformer; uso general, sin sesgo hacia código |
| GSQ-RCO Coder (este modelo) | 763,2B nominales, 280,1B retenidos | No disponible | MIT | Hugging Face (bdh79) | 72,1 GB de transformer; especializado en código/agentes/visión |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- La poda del 50% de los expertos degrada capacidades fuera de los dominios de calibración (código, agentes, contexto largo, visión); para uso general se recomienda la versión sin podar.
- El modelo es una release experimental; el autor solicita feedback, especialmente sobre capacidades no representadas en los datos de calibración.
- Riesgo de alucinación no cuantificado en la documentación; aplican las advertencias habituales de modelos cuantizados a 1-2 bits.
- La tasa de 1,05 bpw es efectiva y se calcula contra el transformer original; los pesos retenidos promedian 2,06 bits, y las tablas Engram (196,6B parámetros a 4,50 bpw) se excluyen del cómputo, lo que puede inducir a error si se compara con otras cifras de bpw.
- Longitud de contexto e idiomas soportados no están documentados en la ficha; deben verificarse antes de usar en producción.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo base DeepSeek-V4.1-Flash-1017 por si impusieran condiciones adicionales.
- El tamaño total del repo (183,7 GB) incluye las tablas Engram; el despliegue debe planificar almacenamiento y acceso a disco para esas tablas.
- Las métricas se midieron con "reasoning effort 50"; el rendimiento con otros niveles de esfuerzo no está documentado.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/bdh79/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión sin podar GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Repositorio IST-DASLab: https://github.com/IST-DASLab
