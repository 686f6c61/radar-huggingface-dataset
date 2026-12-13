# flintglass/PrismDiff-9B

## Resumen

PrismDiff-9B es un ajuste fino por LoRA SFT (rango 64) del modelo base Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs. Su proposito es la revision automatica de pull requests de codigo con alta precision y baja tasa de falsos positivos, incluyendo la categorizacion de errores en ocho clases. El modelo se entrena exclusivamente sobre el corpus sintetico PrismDiff-Hard-Corpus, compuesto por diffs contrafactuales verificados por ejecucion en 14 dominios de ingenieria de software.

La propuesta diferencial es el enfoque contrafactual: el corpus empareja variantes de un mismo diff donde una introduce un fallo y la otra no, lo que fuerza al modelo a razonar sobre la semantica del cambio en lugar de sobre patrones superficiales. Esto se traduce en una mejora de 40,20 puntos en precision por pares frente al modelo base sin ajustar, y una reduccion del 49% en tokens generados, lo que abarata la inferencia en produccion.

Con 8.953.803.264 parametros reales (aproximadamente 9B) y licencia Apache-2.0, el modelo se posiciona como una alternativa ligera y de licencia permisiva frente a modelos frontera mucho mayores que, segun la evaluacion del autor, rinden peor en esta tarea especifica. El modelo esta publicado en BF16 con cuantizaciones GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B), ajuste fino LoRA SFT r=64 |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repositorio separado (niveles no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3.5-9B y se ajusta mediante LoRA con rango 64 sobre el corpus PrismDiff-Hard-Corpus. Dicho corpus es 100% sintetico y esta compuesto por pares contrafactuales de diffs de pull request verificados por ejecucion, distribuidos en 14 dominios de entrenamiento. La generacion del dataset se realizo con un pipeline dual de modelos (openai/gpt-oss-120b y google/gemma-4-26b-a4b-it) bajo licencia Apache-2.0.

El checkpoint seleccionado es la epoca 2, elegida estrictamente sobre el conjunto de validacion (300 pares en 2 dominios disjuntos, con una precision por pares de validacion del 86,00%). Los splits de entrenamiento, validacion y test usan dominios de ingenieria estrictamente disjuntos y diffs unicos, aunque todos fueron sintetizados por el mismo pipeline, lo que constituye una advertencia sobre la distribucion. No se detalla el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto y razonamiento sobre diffs de codigo (formato git diff).
- Revision automatica de pull requests con deteccion de errores y baja tasa de falsos positivos.
- Categorizacion de errores en ocho clases.
- Razonamiento contrafactual: comparacion entre variantes de un mismo cambio para aislar el fallo introducido.
- Generacion de salidas concisas (media de 57,3 tokens por respuesta en la evaluacion), adecuada para integrarse en pipelines automatizados.
- Conversacional y orientado a generacion de texto segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el modelo analiza el diff y emite un veredicto de bug o benigno con categorizacion, integrándose como paso previo a la revision humana para filtrar cambios de riesgo.
- Puerta de calidad en fusiones de codigo: dado su bajo FPR en casos benignos dificiles (2,60%), puede usarse como gate que bloquee solo cambios con alta probabilidad de fallo, reduciendo interrupciones innecesarias.
- Triaje y etiquetado de incidencias: la clasificacion en ocho clases permite enrutar automaticamente los hallazgos al equipo o proceso correspondiente.
- Analisis de regresiones en pipelines de integracion: comparando variantes de un mismo cambio, el modelo ayuda a identificar que modificacion concreta introduce el fallo.
- Asistencia a revisores humanos: genera un resumen breve del riesgo del diff (salidas cortas de aproximadamente 57 tokens) que el revisor puede consumir rapidamente.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft o de uso limitado.
- Evaluacion de parches de seguridad en dominios de ingenieria: el entrenamiento en 14 dominios permite aplicar el modelo a revisiones de cambios en areas diversas, siempre que el dominio no se aleje demasiado de la distribucion sintetica.

## Benchmarks y rendimiento

Evaluacion sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 diffs, 4 dominios no vistos), temperatura 0,0 y max_tokens 384.

| Modelo | Precision por pares | F1 de bugs | FPR benigno dificil | Recall de bugs | Precision 8 clases | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-9B (epoca 2) | 85,20% | 92,11% | 2,60% | 87,60% | 84,00% | 57,3 |
| Qwen3.5-9B (base sin ajustar) | 45,00% | 72,29% | 37,80% | 78,00% | 60,40% | 112,3 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Los modelos frontera se evaluaron en modo zero-shot sin ajuste sobre este corpus. Los resultados proceden de los JSON de evaluacion guardados por el autor (summary.json y prismdiff_baselines.json).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de contexto y activaciones; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion GGUF de 8 bits: aproximadamente 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones orientativas, los niveles exactos del repositorio GGUF no se detallan).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16; RTX 4090 (24 GB) suficiente para BF16 ajustado o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y en tarjetas de 12-16 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos ultimos mediante el repositorio GGUF), transformers con safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada; la salida media de 57,3 tokens por respuesta reduce el coste frente a modelos mas verbosos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (PrismDiff-Hard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismDiff-9B | 8,95B | no disponible | 85,20% | Apache-2.0 | Hugging Face + GGUF + demo |
| Qwen3.5-9B (base) | 9B | no disponible | 45,00% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 53,80% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 51,80% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 47,00% | no disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor en la model card; la licencia y el contexto de los modelos alternativos no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: aunque los splits usan dominios disjuntos, todo el corpus procede del mismo pipeline dual, lo que puede introducir sesgos de distribucion y limitar la generalizacion a codigo real.
- Solo ingles declarado: el modelo no esta validado para revisiones en castellano ni otros idiomas.
- Tarea estrecha: especializado en revision de diffs y categorizacion de bugs en ocho clases; su rendimiento en otras tareas de codigo no esta documentado.
- Riesgo de alucinacion: al ser un modelo generativo, puede emitir diagnosticos plausibles pero incorrectos; se recomienda validacion humana en decisiones de fusion.
- Dependencia del formato de entrada: espera diffs en formato git; entradas mal formateadas pueden degradar el rendimiento.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que dificulta planificar diffs grandes.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta y creado recientemente: ecosistema de validacion externa limitado.
- Los benchmarks son autoinformados por el autor y las comparaciones con modelos frontera son zero-shot, no ajustadas a la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismDiff-9B-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
