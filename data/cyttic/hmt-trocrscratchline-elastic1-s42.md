# cyttic/hmt-trocrscratchline-elastic1-s42

## Resumen

`cyttic/hmt-trocrscratchline-elastic1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic` en el marco de un estudio de aumento de datos denominado `htr-metrics-transfer`. Es una variante de TrOCR entrenada desde cero ("scratch") con decodificación CTC y una configuración concreta de aumento de datos (`elastic1`, semilla 42) sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo.

El modelo resuelve la tarea de transcribir imágenes de texto manuscrito a secuencia de caracteres, en este caso para hebreo (`he`). Con 22,4 millones de parámetros y un repositorio de apenas 0,1 GB, es un modelo compacto orientado a experimentación sobre métricas y transferencia de resultados, más que a un producto final. Su relevancia radica en documentar el efecto de una política de aumento concreta sobre CER/WER en un benchmark reproducible (HHD Option-B) y en servir como línea base para estudios comparativos de HTR.

La información pública disponible es mínima: no hay pipeline declarado, no hay datos de benchmarks comparativos ni detalles de composición del dataset más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con decodificación CTC |
| Parámetros totales | 22.421.004 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización GGUF/ONNX no documentada) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR en modo "scratch", es decir, entrenada desde cero en lugar de partir de un checkpoint preentrenado de la familia TrOCR. La salida se gestiona mediante CTC (Connectionist Temporal Classification) con decodificación greedy y sin modelo de lenguaje externo, tal como recoge la model card.

El entrenamiento emplea el split `cyttic/hhd-optionb-split`, concretamente la partición de train sin los escritores del conjunto de desarrollo. La configuración experimental corresponde al aumento `elastic1` con semilla 42, dentro del estudio `htr-metrics-transfer`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicó RLHF/DPO (poco probable en una tarea HTR supervisada).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC greedy, sin modelo de lenguaje post-corrección.
- Salida a nivel de carácter (métrica CER) y de palabra (métrica WER).
- Entrenamiento con aumento de datos elástico (`elastic1`), pensado para evaluar robustez frente a distorsiones geométricas.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Línea base reproducible para investigación en HTR: permite comparar el efecto de distintas políticas de aumento de datos (frente a `elastic1`, `elastic2`, etc.) bajo las mismas condiciones de evaluación en HHD Option-B.
- Transcripción de manuscritos hebreos históricos en proyectos de digitalización de archivos, siempre que se aplique un postprocesado posterior para paliar el elevado WER reportado.
- Estudio de transferencia de métricas (`htr-metrics-transfer`): sirve para analizar cómo varían CER y WER entre particiones al cambiar solo la semilla o el aumento.
- Prototipado académico de sistemas OCR/HTR para hebreo con recursos limitados: 22,4 M de parámetros y 0,1 GB permiten entrenamiento e inferencia en GPU modesta.
- Evaluación de pipelines CTC sin LM: útil para medir cuánto aporta (o no) un modelo de lenguaje de corrección posterior frente a la decodificación greedy pura.
- Benchmark de robustez geométrica: la configuración `elastic1` se puede usar como referencia para comparar modelos entrenados con aumento elástico frente a modelos sin aumento.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los resultados del estudio:

| Evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0.3391 | 0.9297 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es específico de HTR y no de tareas generales de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22,4 M de parámetros en safetensors y un repo de 0,1 GB, la inferencia en FP32 ronda 0,1-0,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060/4060/4090 son más que suficientes; también ejecuta en A100/H100 sin aprovechar su capacidad.
- Cabe en consumer GPU y en CPU (inferencia en CPU viable dado el escaso tamaño de parámetros).
- Opciones de despliegue: PyTorch/Hugging Face Transformers (pipeline HTR o forward manual); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-elastic1-s42 | 22,4 M | No disponible | HTR hebreo (CTC) | cc-by-nc-sa-4.0 | Hugging Face (repo de 0,1 GB) |
| TrOCR base (Microsoft) | ~334 M (base) | No disponible | HTR/OCR inglés y otros | MIT (checkpoint estándar) | Hugging Face |
| Alternativas HHD (otras semillas/aumentos del estudio htr-metrics-transfer) | 22,4 M (previsible, misma arquitectura) | No disponible | HTR hebreo | cc-by-nc-sa-4.0 | No disponibles en la información |

La comparación debe tomarse con cautela: no hay datos de rendimiento público de modelos similares en el mismo benchmark (HHD Option-B) dentro de la información disponible. TrOCR base tiene licencia MIT y más parámetros, mientras que este modelo es de licencia CC BY-NC-SA 4.0, lo que restringe uso comercial.

## Limitaciones y advertencias

- El WER reportado (0.9297) es muy alto: en la práctica, la decodificación greedy sin LM produce transcripciones con un número muy elevado de errores a nivel de palabra, por lo que no es adecuado como sistema de transcripción directo en producción.
- El CER de 0.3391 indica que aproximadamente un tercio de caracteres se reconocen erróneamente en HHD Option-B test.
- Idoneidad limitada al hebreo: no hay evidencia de soporte multilingüe.
- Licencia CC BY-NC-SA 4.0: prohíbe uso comercial y obliga a compartir bajo la misma licencia las obras derivadas; atención a cláusulas ShareAlike al integrarlo en productos.
- Riesgo de alucinación en tareas abiertas: al ser un HTR con CTC y sin LM, no genera texto libre, pero sí puede confundir glifos y producir secuencias incorrectas.
- La model card no documenta el proceso de entrenamiento en detalle, lo que dificulta reproducir exactamente las condiciones y auditar sesgos.
- Uso previsto claramente académico/de investigación (estudio `htr-metrics-transfer`); no hay garantías de robustez fuera del benchmark HHD Option-B.
- El modelo no declara pipeline en el Hub, lo que indica ausencia de una configuración estandarizada de inferencia; el integrador debe construir el preprocesado de imagen manualmente.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-elastic1-s42
- Repositorio del dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split` (buscar en https://huggingface.co/cyttic/hhd-optionb-split)
- Documentación TrOCR (arquitectura base): https://huggingface.co/docs/transformers/model_doc/trocr
- Paper TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- No se han encontrado otros enlaces (paper del estudio, blog, demo o repositorio de código) en la información proporcionada.
