# cyttic/hmt-htrvt-photo3-s42

## Resumen

`cyttic/hmt-htrvt-photo3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo desarrollado por el usuario de Hugging Face `cyttic`. Forma parte de un estudio de aumento de datos denominado "htr-metrics-transfer" (oleada 1), en el que se entrena la misma arquitectura (`htrvt`) con distintas estrategias de aumento y semillas, incluyendo aquí la variante `photo3` con semilla 42. El modelo emplea decodificación CTC (Connectionist Temporal Classification) y decodificación greedy sin modelo de lenguaje, lo que lo convierte en una pieza orientada a la transcripción directa de líneas o regiones de texto manuscrito.

El modelo fue entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de dev, y evaluado sobre el conjunto de test HHD Option-B. Con 13.821.574 parámetros y un tamaño de repositorio de 0.1 GB, es un modelo compacto, pensado más como componente de investigación reproducible que como producto listo para producción. Su relevancia radica en documentar de forma cuantitativa el efecto de aumentos de datos de tipo fotográfico sobre métricas de HTR en hebreo, un idioma con recursos limitados en esta tarea.

Al tratarse de una variante experimental de un estudio de ablación, sus principales limitaciones son la licencia no comercial, la ausencia de un pipeline declarado y la falta de documentación sobre arquitectura detallada, datos de entrenamiento completos y benchmarks comparativos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `htrvt` (arquitectura de reconocimiento de texto manuscrito con decodificación CTC; detalles internos no disponibles) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en modelos HTR basados en CTC; entrada por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `htrvt`, orientada a HTR y entrenada con decodificación CTC. El nombre del repositorio indica que se trata del modelo `htrvt` entrenado con el aumento de datos `photo3` y la semilla 42, dentro de la oleada 1 del estudio `htr-metrics-transfer`. No se ha publicado en la información disponible la naturaleza concreta del backbone (por ejemplo, si es CNN-RNN, transformer o híbrido visual), el número de capas o la resolución de entrada.

Los datos de entrenamiento provienen de `cyttic/hhd-optionb-split`, en su partición de train con exclusión de los escritores de dev. La evaluación se realizó sobre el test de HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que evita sesgos introducidos por el LM y mide de forma limpia la calidad acústica/visual del modelo. El aumento `photo3` sugiere transformaciones fotográficas (ruido, iluminación, distorsión de captura) que buscan mejorar la robustez frente a escaneados reales. Los detalles completos y las métricas de ablación están documentados en el archivo `results.json` del repositorio del autor, no disponible aquí.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC con decodificación greedy, apta para inferencia directa sin LM externo.
- Producción de transcripciones evaluables con métricas CER y WER.
- No se declara soporte de tool calling, function calling ni comportamiento de agente.
- No se declara soporte multimodal más allá de la entrada de imagen propia de la tarea HTR.
- No se declara modo de razonamiento (*thinking*) ni etiquetas think.
- Capacidad multilingüe limitada al hebreo según el campo `language: he`.

## Casos de uso

- Investigación reproducida en HTR: sirve como punto de comparación dentro del estudio `htr-metrics-transfer` para cuantificar el efecto del aumento `photo3` con semilla 42 sobre CER/WER en hebreo.
- Transcripción de documentos históricos en hebreo: puede aplicarse a imágenes de manuscritos escaneados para obtener transcripciones preliminares que luego se corrigen manualmente, dado su coste computacional bajo (13.8M de parámetros).
- Digitalización de archivos administrativos manuscritos: integrable en un pipeline de digitalización para generar texto indexable en hebreo antes de una revisión humana.
- Evaluación de aumentos de datos: se puede usar como referencia en experimentos que midan transferencia de métricas entre dominios fotográficos.
- Extracción de líneas para OCR posterior: al ser un modelo HTR por línea/región, puede encadenarse con detectores de layout para transcripción a gran escala.
- Educación y cursos de visón por computador: su tamaño reducido y licencia clara lo hacen adecuado como ejemplo práctico de entrenamiento CTC en un idioma de bajos recursos.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card sobre el test HHD Option-B, decodificación greedy y sin LM:

| Metrica | Valor |
|---|---|
| CER | 0.0654 |
| WER | 0.2946 |

No se han publicado resultados de benchmarks comparativos con modelos externos (por ejemplo MMLU, HumanEval o GSM8K no son aplicables a esta tarea) en la información disponible.

## Requisitos de hardware

- Con 13.821.574 parámetros, la inferencia en fp32 requiere aproximadamente 55 MB de pesos; en fp16/bf16 en torno a 28 MB.
- Cabe con holgura en cualquier GPU de consumo: RTX 3050, RTX 3060, RTX 4090, así como en CPU, dado su tamaño reducido.
- GPU profesionales como A100 o H100 no son necesarias; su uso sería sobre-dimensionado para este modelo.
- Opciones de despliegue: al estar en formato safetensors, es directamente cargable con `transformers` o librerías de visión; no se documenta compatibilidad con GGUF, llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).
- El repositorio ocupa 0.1 GB, por lo que el almacenamiento y la transferencia son triviales.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-photo3-s42 | 13.821.574 | hebreo | HTR (CTC) | cc-by-nc-sa-4.0 | Hugging Face |
| Variantes del estudio hmt-htrvt (otras augmentations/semillas) | no disponible en la info | hebreo | HTR (CTC) | cc-by-nc-sa-4.0 | Hugging Face |
| Modelos HTR comparables de la literatura | no disponible en la info | no disponible | HTR | no disponible | no disponible |

No se dispone de información suficiente en la búsqueda web para establecer comparativas cuantitativas con modelos de HTR en hebreo de terceros.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir-igual, lo que restringe su incorporación a productos comerciales.
- Restringido al idioma hebreo; el rendimiento en otros idiomas o alfabetos no está garantizado.
- Es una variante experimental de un estudio de ablación; no hay garantía de que los pesos sean la mejor configuración del estudio.
- Decodificación sin modelo de lenguaje: la salida puede contener errores ortográficos sistemáticos que un LM sí corregiría; el WER de 0.2946 indica un margen considerable de error a nivel de palabra.
- Sensibilidad a la calidad de imagen: aunque se entrenó con aumento `photo3`, no se documentan evaluaciones de robustez fuera del test HHD Option-B.
- No se documenta pipeline de inferencia, tokenizador ni script de uso, lo que complica la reproducción exacta sin acudir al repositorio del autor (`results.json`).
- Ausencia de benchmarks comparativos con terceros limita la evaluación objetiva frente a alternativas.
- No se declaran sesgos específicos, pero los datasets de manuscritos históricos suelen estar sesgados hacia determinados escribanos y estilos, como evidencia la propia exclusión de escritores de dev en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo3-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (enlace no verificado en la información disponible)
- Archivo de resultados del estudio: `results.json` en el repositorio del autor (no disponible como URL directa)
- Paper, blog o demo: no disponible en la información proporcionada.
