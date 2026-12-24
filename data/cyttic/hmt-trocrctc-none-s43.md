# cyttic/hmt-trocrctc-none-s43

## Resumen

`cyttic/hmt-trocrctc-none-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic en el marco de un estudio de aumentación de datos denominado `htr-metrics-transfer`. La variante corresponde al modelo `trocrctc` entrenado sin aumento de datos ("none") y con semilla 43, sobre el conjunto `cyttic/hhd-optionb-split` tras excluir los escritores de validación.

Se trata de un modelo de aproximadamente 87,3 millones de parámetros, con pesos en formato safetensors y un repositorio de 0,3 GB. La salida se decodifica de forma voraz (sin modelo de lenguaje externo) y está especializada exclusivamente en hebreo (`he`), tal como indican los metadatos. No está pensado como modelo de propósito general, sino como un punto de comparación reproducible dentro de un estudio experimental sobre transferencia de métricas HTR.

Su relevancia es, por tanto, metodológica: permite reproducir una línea base concreta (sin aumento de datos, semilla 43) y compararla con otras variantes del mismo estudio. El resultado publicado en la model card es de CER 0,1265 y WER 0,5055 sobre el conjunto de test HHD Option-B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR con salida CTC (indicado por el nombre `trocrctc` y la etiqueta `ctc`) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo (`trocrctc`) indica una arquitectura basada en TrOCR (encoder de visión tipo transformer junto a un decoder) con decodificación por CTC, coherente con las etiquetas `htr` y `ctc` de la model card. La entrada es presumiblemente imagen de línea de texto manuscrito y la salida, secuencia de caracteres en hebreo. No se detalla en la información disponible el encoder visual concreto, el número de capas del transformer ni la resolución de entrada.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. La variante evaluada corresponde al experimento sin aumento de datos y con semilla 43, dentro del estudio `htr-metrics-transfer`. Los detalles completos se remiten a un archivo `results.json` del repositorio. No hay información disponible sobre número de tokens, composición del dataset, eyeball de ajuste fino con RLHF/DPO ni sobre innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de línea de texto.
- Decodificación CTC con estrategia voraz, sin modelo de lenguaje externo aplicado.
- Salida de transcripciones como secuencia de caracteres, evaluable con CER y WER.
- No se documentan capacidades de generación libre de texto, visión general, razonamiento multiturno, matemáticas, código ni tool calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingüismo: limitado al hebreo según los metadatos.

## Casos de uso

- Reconocimiento de archivos manuscritos en hebreo en proyectos de digitalización de colecciones históricas; el modelo está entrenado específicamente sobre el corpus HHD y sirve como base para transcripción de líneas.
- Línea base de investigación en HTR: reproducir el resultado de referencia (CER 0,1265 / WER 0,5055) para comparar con variantes con aumento de datos y otras semillas del estudio `htr-metrics-transfer`.
- Evaluación de transferencia de métricas: al comparar CER/WER con el resto de variantes del estudio, permite analizar cuánto aporta cada técnica de aumento de datos.
- Integración en pipelines de OCR/HTR para comunidades interesadas en textos hebreos, siempre que el uso sea no comercial por la licencia.
- Generación de datos etiquetados para entrenar modelos posteriores o para validar herramientas de transcripción en hebreo.
- Investigación sobre decodificación CTC sin LM: al no incluir modelo de lenguaje, es útil para medir el impacto aislado del modelo visual sobre la precisión final.

## Benchmarks y rendimiento

Los resultados disponibles en la model card, sobre el conjunto de test HHD Option-B con decodificación voraz y sin LM, son los siguientes:

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Voraz, sin LM | 0,1265 | 0,5055 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, lo cual es esperable en un modelo especializado en HTR.

## Requisitos de hardware

- El tamaño del repositorio es de 0,3 GB y hay 87,3 millones de parámetros; en fp32 los pesos ocupan aproximadamente 350 MB.
- Con cuantización a 8 bits o 16 bits el consumo baja a unos 175–90 MB de pesos, pero no se ofrecen pesos cuantizados en el repositorio.
- VRAM estimada para inferencia: aproximadamente 1–2 GB incluyendo activaciones y el encoder visual (estimación a partir del número de parámetros; no se detallan requisitos oficiales).
- Debería caber en GPUs de consumo como RTX 3060, RTX 4090, así como en GPUs de datacenter (A100, H100).
- Opciones de despliegue: al estar en safetensors, es desplegable con PyTorch/Transformers; no se documentan versiones GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de tablas comparativas con otros modelos. La comparación más directa es con las demás variantes del estudio `htr-metrics-transfer` (diferentes configuraciones de aumento de datos y semillas), pero sus resultados no constan en esta ficha. Como referencia de categoría general, los modelos TrOCR de Microsoft para texto impreso y manuscrito en inglés son la família más cercana, aunque no están orientados a hebreo.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad en HF |
|---|---|---|---|---|
| cyttic/hmt-trocrctc-none-s43 | 87,3 M | no disponible | CC BY-NC-SA 4.0 | público (0 descargas) |
| Otras variantes de htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible |
| TrOCR (Microsoft) | ~334 M | no disponible | MIT (según versión) | público |

No se han encontrado datos suficientes para una comparativa numérica detallada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia. No es apta para productos comerciales sin permiso explícito.
- Modelo altamente especializado: entrenado únicamente en hebreo y sobre un dataset concreto (`hhd-optionb-split`). El rendimiento fuera de ese dominio (otra caligrafía, documentos contemporáneos, otros alfabetos) es desconocido.
- WER de 0,5055 indica una tasa de error elevada a nivel de palabra; el modelo sirve como base de estudio más que como herramienta de producción.
- No incorpora modelo de lenguaje, por lo que no corrige errores ortográficos ni contextualiza las transcripciones.
- Riesgo de alucinación y de inserción/omisión de caracteres inherente a la decodificación CTC voraz.
- Sin cuantizaciones ni formatos alternativos publicados, lo que limita el despliegue en entornos ligeros.
- El modelo tiene 0 descargas y no hay evidencia de uso en producción ni de mantenimiento activo.
- No se ha documentado sesgo demográfico ni cultural del dataset de entrenamiento; debe asumirse que refleja la distribución de los escritores del corpus HHD.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-none-s43
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Resultados del experimento: archivo `results.json` dentro del repositorio del modelo
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
