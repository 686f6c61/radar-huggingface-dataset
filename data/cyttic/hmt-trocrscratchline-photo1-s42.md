# cyttic/hmt-trocrscratchline-photo1-s42

## Resumen
`cyttic/hmt-trocrscratchline-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el usuario cyttic, entrenado con una variante de arquitectura TrOCR y Cabezal CTC. Pertenece a un estudio de aumento de datos denominado "htr-metrics-transfer", en el que se comparan diferentes transformaciones de imagen (`photo1`) y semillas (`s42`) sobre el conjunto de datos `cyttic/hhd-optionb-split`.

El modelo está especializado en escritura manuscrita en hebreo (`he`), un idioma con alfabeto no latino y dirección derecha a izquierda, donde los modelos OCR genéricos rinden peor. Con 22,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto y ligero orientado a tareas de transcripción y evaluación de métricas de transferencia, no a generación de texto general.

Su relevancia actual es metodológica: no busca competir con modelos de frontera, sino documentar cómo afecta el aumento fotográfico (`photo1`) al rendimiento de un TrOCR with CTC head entrenado desde cero sobre un test concreto (HHD Option-B), con métricas publicadas de CER 0,3857 y WER 0,9832. Es útil para investigadores que trabajan en HTR hebreo y quieren reproducir o comparar experimentos de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabezal CTC (codificador de visión + decodificador CTC) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de transcripción línea a línea, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura TrOCR con decodificación CTC, denominada en el identificador `trocrscratchline` (probablemente "TrOCR scratch line"). Aunque no se publican detalles de capas o dimensión oculta en la model card, el número de parámetros (22,4 M) indica un codificador y un cabezal de salida muy compactos, coherentes con un modelo entrenado desde cero para una tarea concreta de reconocimiento de líneas manuscritas.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo (train minus the dev writers), con una política de aumento de datos etiquetada como `photo1` (aumento fotográfico) y semilla 42. La decodificación indicada es greedy y sin modelo de lenguaje (no LM). Se reportan métricas en el test HHD Option-B: CER 0,3857 y WER 0,9832. No se especifican el número de tokens, el tamaño del dataset, ni si hubo RLHF/DPO u otras técnicas de ajuste. Las métricas y detalles se remiten a un archivo `results.json` no incluido en la información disponible.

## Capacidades
- Reconocimiento de texto manuscrito en hebreo sobre líneas o recortes de imagen.
- Transcripción con cabezal CTC, pensada para salidas sin modelo de lenguaje.
- Evaluación de métricas CER/WER sobre el conjunto HHD Option-B.
- Modelo ligero y rápido de entrenar e inferir por su reducido número de parámetros.
- No se documentan capacidades de generación libre, tool calling, agentes, visión general, audio ni razonamiento multi-paso.

## Casos de uso
- Transcripción de líneas manuscritas hebreas en archivos históricos o documentos digitalizados, usando el modelo como pieza de un pipeline OCR específico de hebreo.
- Investigación en aumento de datos para HTR: reproduce el experimento `photo1` sobre `cyttic/hhd-optionb-split` para comparar el efecto del aumento fotográfico frente a otras variantes.
- Evaluación de transferencia de métricas: sirve como referencia base para medir cómo cambia CER/WER al introducir transformaciones de imagen en modelos TrOCR-CTC.
- Prototipos de digitalización de manuscritos en entornos con pocos recursos, aprovechando el tamaño compacto (repo de 0,1 GB) para pruebas rápidas.
- Benchmark interno de codificadores OCR hebreos: línea base para comparar modelos desde cero (scratch) frente a ajustes de modelos preentrenados.
- Docencia y experimentación: ejemplo práctico de arquitectura TrOCR con CTC y decodificación greedy sin LM para cursos o laboratorios de OCR.

## Benchmarks y rendimiento
Los únicos resultados reportados en la model card son sobre el test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3857 |
| WER (Word Error Rate) | 0,9832 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo está especializado en HTR hebreo y no en tareas generativas generales. No se dispone de comparativas numéricas con modelos similares en el material proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes a 1 GB, dado el tamaño de 22,4 millones de parámetros en safetensors (repo de 0,1 GB).
- GPU recomendadas: no se publican requisitos específicos; cualquier GPU consumer (por ejemplo GTX 1650, RTX 3060 o superiores) debería ser suficiente.
- Cabe en GPU consumer y muy probablemente en CPU para inferencias puntuales, aunque no hay datos oficiales.
- Opciones de despliegue: no se detallan; al estar en formato safetensors, sería compatible con frameworks estándar de PyTorch/Hugging Face Transformers (no confirmado para este repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para construir una comparativa con alternativas como modelos TrOCR estándar o modelos OCR multilingües (por ejemplo TrOCR de Microsoft o modelos OCR especializados en hebreo). Se indica "no disponible" para la comparativa cuantitativa de parámetros, contexto, rendimiento y licencia frente a alternativas.

| Aspecto | cyttic/hmt-trocrscratchline-photo1-s42 | Alternativas |
|---|---|---|
| Parametros | 22.421.004 | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento (HHD Option-B) | CER 0,3857 / WER 0,9832 | no disponible |
| Licencia | CC BY-NC-SA 4.0 | no disponible |
| Disponibilidad | Hugging Face (repo 0,1 GB) | no disponible |

## Limitaciones y advertencias
- El WER de 0,9832 es extremadamente alto, lo que indica una baja precisión a nivel de palabra en el test reportado; usarlo en producción requeriría una revisión manual o post-procesado.
- CER de 0,3857 implica que casi el 39 % de los caracteres pueden ser erroneos; el modelo es experimental, no listo para producción.
- Solo soporta hebreo; otras escrituras o idiomas no están cubiertos.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y exige compartir igual, con atribución.
- No se documentan sesgos, riesgos de alucinación (es un modelo de transcripción, no generativo) ni comportamiento fuera de dominio.
- El modelo se entrenó excluyendo los escritores de desarrollo, por lo que la generalización a nuevos escritores no está verificada en el material.
- No hay pipeline declarado en el Hub ni documentación de inferencia (transformers, uso de processor, tokens), lo que complica su uso directo.
- Repositorio de autor con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-photo1-s42
- Conjunto de datos referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web proporcionada.
