# cyttic/hmt-htrvt-elastic2-s42

## Resumen

cyttic/hmt-htrvt-elastic2-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con arquitectura htrvt (transformer para visión de documentos) y decodificación CTC, desarrollado por el usuario cyttic. Forma parte de un estudio de aumentación de datos («htr-metrics-transfer», oleada 1) en el que se comparan distintas estrategias de aumento —en este caso «elastic2»— con semilla 42 sobre el conjunto de entrenamiento cyttic/hhd-optionb-split, excluyendo los escritores del conjunto de desarrollo.

El problema que aborda es el reconocimiento de líneas o regiones de texto manuscrito en hebreo (idioma `he`), una tarea con escasez de datos anotados y alta variabilidad caligráfica. Su relevancia es de investigación: no es un modelo de propósito general, sino un punto de comparación reproducible dentro de un estudio sistemático de aumentación, con métricas publicadas (CER 0,0667 y WER 0,2967 sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje).

El modelo tiene 13.821.574 parámetros y un repositorio de 0,1 GB en formato safetensors, lo que lo sitúa en la gama ligera y permite inferencia en GPU de consumo. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | htrvt (transformer para reconocimiento de texto manuscrito) con cabeza CTC |
| Parámetros totales | 13.821.574 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se indican variantes GGUF o cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El identificador del modelo y sus etiquetas indican una arquitectura de tipo htrvt (transformer de visión para HTR) con salida CTC (*Connectionist Temporal Classification*) para el reconocimiento de secuencias de caracteres sin segmentación previa. El modelo cuenta con 13,8 millones de parámetros y fue entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición train menos los escritores de dev), es decir, una división por escritor que evita fuga de información entre entrenamiento y evaluación.

El experimento corresponde a la oleada 1 del estudio «htr-metrics-transfer» con la variante de aumentación `elastic2` y semilla 42. No se dispone de información sobre el número de tokens, la composición detallada del dataset, ni sobre técnicas de ajuste adicional como RLHF o DPO (poco habituales en HTR). Tampoco se especifican innovaciones técnicas adicionales más allá del pipeline de aumentación elástica aplicado a las imágenes de escritura.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea o región (salida de secuencia de caracteres).
- Decodificación CTC con decodificación voraz (*greedy*) validada en el test HHD Option-B.
- Evaluación reproducible con métricas CER (0,0667) y WER (0,2967) publicadas en `results.json`.
- Modelo de investigación para estudios de aumentación de datos (variante `elastic2`).
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe: limitada al hebreo (`he`).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de escritura hebrea con un CER del 6,67 % en el conjunto de test HHD Option-B, adecuado para proyectos de preservación documental con revisión humana posterior.
- Investigación en aumentación de datos para HTR: sirve como punto de referencia reproducible (semilla 42, variante `elastic2`) para comparar el impacto de distintas técnicas de aumentación sobre CER y WER.
- Línea base en experimentos de transferencia de métricas: al estar entrenado excluyendo los escritores de dev, permite medir la generalización a escritores no vistos en la partición HHD Option-B.
- Reconocimiento de formularios y documentos históricos en hebreo: integrable en pipelines OCR/HTR que necesiten un modelo ligero de 13,8 M de parámetros ejecutable en GPU de consumo.
- Evaluación de decodificación sin modelo de lenguaje: el modelo está validado con decodificación voraz y sin LM, lo que facilita comparar el efecto de añadir un LM posterior en tareas de transcripción.
- Prototipado académico de HTR en hebreo: su tamaño reducido (0,1 GB) y formato safetensors permiten cargarlo rápidamente en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,0667 | 0,2967 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es específico de HTR y no de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (13,8 M de parámetros ≈ 55 MB de pesos) más el coste de activaciones de imágenes; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también ejecutable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: carga directa con la librería `transformers` o `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo HTR CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic2-s42 | 13,8 M | hebreo | HTR (CTC) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Otras variantes del estudio htr-metrics-transfer | no disponible | hebreo | HTR | no disponible | no disponible |
| Modelos HTR generales (p. ej. TrOCR, Kraken) | no disponible en la información | multilingüe / latino | HTR | variable | no disponible en la información |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas; las únicas referencias comparables son las demás variantes del mismo estudio de aumentación.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de validación fuera del conjunto HHD Option-B.
- Entrenado únicamente en hebreo (`he`); no se garantiza funcionamiento en otros idiomas o alfabetos.
- WER de 0,2967 en el test: la tasa de error a nivel de palabra es elevada, por lo que requiere revisión humana en producción.
- Validado con decodificación voraz y sin modelo de lenguaje; el rendimiento con otras configuraciones de decodificación no está documentado.
- Riesgo de sobreajuste a los escritores del conjunto de entrenamiento; la generalización a escritores nuevos no está cuantificada más allá del test indicado.
- No se documentan sesgos específicos, pero al ser un modelo de HTR entrenado con datos limitados puede degradarse ante estilos caligráficos o calidades de escaneo alejadas de la distribución de entrenamiento.
- No se especifican requisitos de preprocesado de imagen (resolución, normalización), lo que puede afectar a la reproducibilidad de las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic2-s42
- Dataset de entrenamiento citado: cyttic/hhd-optionb-split (referenciado en la model card; no se proporciona URL directa)
- Archivo de resultados citado: `results.json` (mencionado en la model card; no se proporciona URL directa)
