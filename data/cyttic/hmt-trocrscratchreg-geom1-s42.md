# cyttic/hmt-trocrscratchreg-geom1-s42

## Resumen

`cyttic/hmt-trocrscratchreg-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR) en hebreo desarrollado por el usuario `cyttic` como parte de un estudio de aumento de datos (`htr-metrics-transfer`). Se trata de un modelo basado en TrOCR entrenado desde cero ("scratch") con una configuración de aumentación geométrica denominada `geom1` y semilla 42, entrenado sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo y evaluado sobre el split de test HHD Option-B.

El modelo tiene 22.421.004 parámetros (~22,4 M) en pesos completos, un tamaño de repositorio de 0,1 GB y se distribuye en formato safetensors con una cabecera CTC para reconocimiento de texto a nivel de línea. Su relevancia es acotada: es un artefacto de investigación centrado en medir la transferencia de métricas HTR bajo distintas estrategias de aumento geométrico, no un modelo de propósito general.

No se trata de un modelo de lenguajes de tipo decoder generativo: es un reconocedor de imágenes a texto especializado en escritura manuscrita hebrea, con licencia no comercial y sin datos de inferencia ni pipeline disponibles en el Hub.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder visión + decoder de texto con cabecera CTC) |
| Parámetros totales | 22.421.004 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea | HTR (reconocimiento de texto manuscrito) |
| Aumentación de entrenamiento | `geom1` |
| Semilla | 42 |
| Dataset | `cyttic/hhd-optionb-split` (train sin escritores de dev) |
| Decodificación evaluada | greedy, sin modelo de lenguaje |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR: un encoder de visión que procesa la imagen de la línea manuscrita y un decoder basado en transformer que genera la secuencia de caracteres, aquí con una cabecera y criterio de entrenamiento CTC (los tags del Hub indican `htr` y `ctc`). Se entrenó "scratch", es decir, sin partir de pesos preentrenados de TrOCR estándar, lo que explica el tamaño relativamente pequeño (~22,4 M de parámetros).

El entrenamiento utilizó el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores del split de desarrollo para evaluar la generalización a escritores no vistos. La configuración de augmentación geométrica `geom1` (transformaciones geométricas sobre la imagen de entrada) y la semilla 42 forman parte de un estudio sistemático de transferencia de métricas HTR. No se dispone en la información proporcionada de detalles sobre número de tokens/épocas, composición exacta del dataset, ni técnicas de regularización o refinamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) de líneas en hebreo.
- Transcripción caracter a caracter mediante decodificación greedy con cabecera CTC.
- Funcionamiento sin modelo de lenguaje externo (evaluación realizada con decodificación greedy pura).
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión general, audio, ni generación de texto libre: es un modelo de imagen-a-texto restringido a tareas HTR.
- No se dispone de información sobre capacidad multilingüe más allá del hebreo declarado.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo traduce líneas de manuscrito escaneado a texto plano, adecuado para proyectos de preservación documental con grandes colecciones históricas.
- Investigación en HTR y aumento de datos: sirve como punto de comparación frente a otras configuraciones del estudio `htr-metrics-transfer`, permitiendo aislar el efecto de la aumentación `geom1` y la semilla 42 sobre CER y WER.
- Evaluación de transferencia de métricas: permite reproducir resultados de CER/WER sobre el split HHD Option-B para validar metodologías de evaluación en reconocimiento de escritura en hebreo.
- Prototipado académico de transcripción: útil en proyectos universitarios que requieran un modelo ligero (~22,4 M parámetros, repo de 0,1 GB) para experimentar con pipelines HTR sin infraestructura pesada.
- Benchmark de referencia para escritores no vistos: al excluir escritores de dev en entrenamiento, es útil para medir robustez cruzada entre escritores.
- Integración en pipelines de indexación documental no comercial: puede alimentar sistemas de búsqueda sobre documentos hebreos manuscritos en entornos de investigación.
- Análisis comparativo de arquitecturas CTC frente a modelos con LM: sirve como baseline sin modelo de lenguaje para cuantificar la mejora aportada por post-procesado lingüístico.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son sobre el split HHD Option-B con decodificación greedy y sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER (HHD Option-B, greedy, sin LM) | 0,2383 |
| WER (HHD Option-B, greedy, sin LM) | 0,8121 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~90 MB por los 22,4 M de parámetros; con overhead de activaciones y procesamiento de imagen, típicamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; no requiere A100 ni H100.
- Cabe en GPUs integradas o CPU: al tratarse de un modelo de ~22,4 M de parámetros, la inferencia en CPU es viable, aunque con mayor latencia por línea.
- Opciones de despliegue: PyTorch/Hugging Face `transformers` es la vía natural dado el formato safetensors y la arquitectura TrOCR. No hay confirmación de soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a decoders generativos y no encajan con una cabecera CTC.
- Latencia y throughput estimados: no disponible en la información proporcionada; dependerá del tamaño de imagen y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento HTR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-geom1-s42 | 22,4 M | no disponible | CER 0,2383 / WER 0,8121 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos del estudio htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | probablemente en el mismo Hub de cyttic |
| TrOCR preentrenado estándar (Microsoft) | ~334 M | no disponible | no disponible en hebreo | MIT | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas al estudio; no disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual, además de atribución. No apto para productos comerciales sin permiso adicional.
- WER de 0,8121: aunque el CER es moderado (0,2383), el WER es muy elevado, lo que indica que la exactitud por palabra completa es baja y limita su uso en transcripción automatizada fiable.
- Evaluación sin modelo de lenguaje: los resultados reportados corresponden a decodificación greedy sin LM; con LM los números podrían variar, pero no se han publicado esos datos.
- Modelo entrenado solo en hebreo: no se ha validado en otros idiomas ni en escritura impresa.
- Riesgo de alucinación y errores sistemáticos: al ser un modelo CTC entrenado desde cero con 22,4 M de parámetros, es probable que reproduzca errores en escritores o estilos no vistos más allá del split de test.
- Sesgos: no hay documentación sobre sesgos de escritor, género, época o origen del corpus en la información disponible.
- Es un artefacto de investigación: no hay pipeline declarado en el Hub, no hay datos de descargas ni likes, lo que sugiere un uso experimental y no de producción.
- No se ha documentado el preprocesado de imagen requerido (resolución, normalización), dato crítico para reproducir la métrica reportada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-geom1-s42
- Dataset referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Referencia al estudio: `htr-metrics-transfer` (no se proporciona URL directa en la información disponible)
- Archivo de resultados: `results.json` (no se proporciona URL directa en la información disponible)
