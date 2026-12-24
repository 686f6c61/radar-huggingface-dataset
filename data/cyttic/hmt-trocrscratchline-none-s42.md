# cyttic/hmt-trocrscratchline-none-s42

## Resumen

`cyttic/hmt-trocrscratchline-none-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el marco de un estudio de aumento de datos denominado *htr-metrics-transfer*. El modelo se corresponde con la variante `trocrscratchline` (una arquitectura TrOCR inicializada desde cero, sin pesos preentrenados) entrenada sin técnicas de aumento de datos (`augmentation: none`) y con semilla 42.

El modelo resuelve la transcripción de líneas de texto manuscrito en hebreo (`he`) utilizando un esquema de decodificación CTC. Se entrenó sobre el conjunto `cyttic/hhd-optionb-split` (partición train menos los escritores de dev) y se evaluó sobre el test HHD Option-B mediante decodificación voraz sin modelo de lenguaje, alcanzando un CER de 0,3909 y un WER de 0,9851.

Su relevancia es acotada: se trata de un artefacto experimental de investigación con 22,4 millones de parámetros, licencia no comercial (CC BY-NC-SA 4.0) y métricas de error elevadas (WER cercano al 98,5 %), por lo que su interés principal es como punto de referencia dentro del estudio de ablación del autor, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (transformer encoder-decoder) con decodificacion CTC; inicializado desde cero (`trocrscratchline`) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, atribucion, compartir igual) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR aplicada a reconocimiento de líneas manuscritas (*line-level HTR*), con un codificador y un decodificador tipo transformer entrenados desde cero (la etiqueta `trocrscratchline` indica ausencia de inicialización desde un checkpoint preentrenado). La decodificación se realiza con un cabezal CTC, tal y como reflejan las etiquetas `htr` y `ctc` del repositorio.

El entrenamiento forma parte de un estudio de transferencia de métricas HTR (`htr-metrics-transfer`) en el que se compara el efecto del aumento de datos. Esta variante concreta corresponde a `augmentation: none` y semilla 42. Los datos de entrenamiento provienen de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. No se documenta en la información disponible el número de tokens, la composición detallada del dataset, ni si se aplicaron fases de RLHF o DPO (poco habituales en HTR). La evaluación se hizo con decodificación voraz y sin modelo de lenguaje, obteniendo CER 0,3909 y WER 0,9851 sobre el test HHD Option-B.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea en hebreo.
- Decodificación CTC con salida de secuencia de caracteres.
- Evaluación con decodificación voraz sin modelo de lenguaje (configuración documentada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del hebreo.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Referencia de ablación en investigación HTR: sirve como línea base "sin aumento de datos" para medir la ganancia de técnicas de data augmentation en el estudio `htr-metrics-transfer`, comparando directamente CER y WER frente a las variantes con aumento.
- Digitalización exploratoria de manuscritos hebreos: permite transcribir líneas de documentos históricos o formularios manuscritos como primer paso de un pipeline de OCR, aunque con la advertencia de que el WER de 0,9851 exige revisión humana sistemática.
- Generación de pseudoetiquetas para preentrenamiento: sus transcripciones pueden emplearse como datos débiles para entrenar o afinar modelos posteriores, siempre que se filtre por confianza.
- Estudio de sensibilidad a la semilla: al estar etiquetado con `s42`, permite reproducir y comparar el efecto de la inicialización aleatoria frente a otras semillas del mismo estudio.
- Benchmark interno de modelos CTC en hebreo: útil como punto de comparación cuantitativo (CER/WER) para nuevos modelos HTR en el mismo conjunto de test HHD Option-B.
- Validación de pipelines de evaluación HTR: el `results.json` asociado y la configuración de decodificación voraz sin LM permiten verificar la reproducibilidad de métricas en herramientas de evaluación propias.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Configuracion |
|---|---|---|---|
| CER | 0,3909 | HHD Option-B test | Decodificacion voraz, sin LM |
| WER | 0,9851 | HHD Option-B test | Decodificacion voraz, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo especializado en HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,4 millones de parámetros; en fp32 ocupa aproximadamente 90 MB y en fp16 unos 45 MB, más el overhead de activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo safetensors con arquitectura TrOCR/CTC, puede servirse con frameworks de inferencia estándar de Hugging Face (Transformers); no se documentan recetas específicas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-none-s42 | 22,4 M | no disponible | CER 0,3909 / WER 0,9851 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| Otras variantes del estudio `htr-metrics-transfer` (con augmentation) | no disponible | no disponible | no disponible | presumiblemente CC BY-NC-SA 4.0 | no disponible |
| TrOCR base/large (Microsoft, ingles) | 334 M / 558 M aprox. | no disponible | no disponible | MIT (según versión) | Hugging Face |
| Modelos HTR en hebreo de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para modelos HTR en hebreo de la misma categoría; la comparación con TrOCR de Microsoft es orientativa por familia arquitectónica (TrOCR), no por idioma ni por conjunto de evaluación.

## Limitaciones y advertencias

- Rendimiento muy bajo en la tarea: un WER de 0,9851 implica que prácticamente ninguna palabra se transcribe correctamente a nivel de palabra; el CER de 0,3909 indica que cerca del 39 % de los caracteres son erróneos. No es apto para producción sin revisión humana.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir igual las obras derivadas; además exige atribución.
- Entrenado desde cero (`trocrscratchline`) y sin aumento de datos, lo que limita su generalización frente a modelos preentrenados o con data augmentation.
- Especializado exclusivamente en hebreo (`he`); no se documenta soporte para otros idiomas ni para escritura impresa.
- Sesgos conocidos: no disponibles en la información proporcionada, pero al entrenarse sobre un conjunto limitado de escritores (`cyttic/hhd-optionb-split`), es previsible una fuerte dependencia del estilo de escritura de esos escritores.
- Riesgo de alucinación: aunque en HTR el riesgo se manifiesta como sustituciones e inserciones de caracteres, la ausencia de modelo de lenguaje en la decodificación reduce el riesgo de "correcciones" inventadas a costa de aumentar el error bruto.
- Evaluado con decodificación voraz sin LM; los resultados podrían mejorar con un modelo de lenguaje o beam search, pero no se documentan dichos experimentos.
- Repositorio con 0 descargas y 0 likes y fecha de actualización de diciembre de 2026: se trata de un artefacto experimental sin validación comunitaria.
- Restricciones de contexto: no se documenta la longitud máxima de secuencia de entrada/salida, lo que impide garantizar el comportamiento con líneas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-none-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados referenciado en la model card: `results.json` (en el propio repositorio del modelo)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
