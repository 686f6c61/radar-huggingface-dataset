# cyttic/hmt-trocrscratchstem-elastic1-s42

## Resumen
hmt-trocrscratchstem-elastic1-s42 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en la arquitectura TrOCR y entrenado con un decodificador CTC. Lo desarrolla el usuario cyttic como parte de un estudio de aumento de datos denominado htr-metrics-transfer, en la variante de aumento «elastic1» y semilla 42. El modelo está pensado para transcribir texto manuscrito en hebreo (idioma `he`) y se distribuye bajo licencia CC BY-NC-SA 4.0.

Con aproximadamente 24,9 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto orientado a investigación y experimentación en HTR, no a despliegue comercial. Su interés radica en documentar de forma reproducible el efecto de un esquema concreto de aumento elástico sobre el rendimiento de transcripción, medido con CER y WER sobre el conjunto de test HHD Option-B. El campo `pipeline` no está disponible en el Hub, así que el modelo debe integrarse mediante código propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para HTR) con decodificacion CTC |
| Parametros totales | 24.928.588 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la familia TrOCR (`trocrscratchstem`), un transformer encoder-decoder orientado a reconocimiento de texto en imágenes, aquí equipado con decodificación CTC (tag `ctc`). Se entrenó desde cero sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores que componen el conjunto de desarrollo. La configuración corresponde a la variante de aumento «elastic1» y semilla 42 dentro del estudio htr-metrics-transfer; los detalles completos del esquema de aumento y del entrenamiento se remiten a `results.json`, no incluido en la información disponible.

La evaluación se realizó sobre el conjunto de test HHD Option-B con decodificación voraz (greedy) y sin modelo de lenguaje, lo que permite aislar el rendimiento puro del reconocedor. No se dispone de datos sobre número de tokens/pasos de entrenamiento, composición exacta del dataset ni sobre etapas de ajuste fino con RLHF o DPO.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de líneas o documentos.
- Decodificación CTC con decodificación voraz (greedy) durante la evaluación.
- Salida de transcripción evaluada mediante CER (0,0774) y WER (0,3478) sobre HHD Option-B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al hebreo (`he`).
- Capacidades especiales (modo thinking, visión general, audio): no disponible.
- Pipeline de Hugging Face: no disponible (integración mediante código propio).

## Casos de uso
- Transcripción de manuscritos históricos en hebreo: el modelo convierte líneas manuscritas escaneadas en texto, útil para digitalización de archivos con CER bajo (~7,7 %) en el dominio evaluado.
- Investigación en aumento de datos para HTR: sirve como punto de comparación reproducible (variante elastic1, semilla 42) frente a otras configuraciones del estudio htr-metrics-transfer.
- Evaluación de técnicas de entrenamiento: al ser compacto (24,9 M de parámetros), permite iterar rápidamente sobre esquemas de aumento y semillas sin grandes requisitos de cómputo.
- Prototipado de OCR manuscrito en hebreo: adecuado para pruebas de concepto y validación de pipelines de digitalización antes de escalar a modelos mayores.
- Generación de transcripciones para conjuntos de datos anotados: puede asistir en la creación o revisión de etiquetas de texto a partir de imágenes.
- Benchmarking de decodificación CTC: permite comparar decodificación voraz sin LM (configuración evaluada) frente a otras estrategias de decodificación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion | LM |
|---|---|---|---|---|
| CER | 0,0774 | HHD Option-B test | greedy | no |
| WER | 0,3478 | HHD Option-B test | greedy | no |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; con 24,9 M de parámetros y pesos en safetensors de ~0,1 GB, la inferencia en precisión nativa es muy ligera y cabe en la mayoría de GPUs consumer.
- GPU recomendadas: no especificadas en la información disponible.
- Cabida en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se indican modelos concretos.
- Opciones de despliegue: pipeline de Hugging Face no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la información disponible. La ficha se limita a esta instancia del estudio htr-metrics-transfer (aumento elastic1, semilla 42).

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: restringe el uso comercial y exige compartir bajo la misma licencia; no apto para producción comercial sin autorización.
- Idioma único: entrenado únicamente para hebreo (`he`); no se garantiza rendimiento en otros idiomas.
- Evaluación limitada: solo se reportan CER y WER sobre HHD Option-B test con greedy y sin LM; frente a otras condiciones (con LM, otros dominios) el comportamiento puede variar.
- Riesgo de errores de transcripción: WER de 0,3478 es significativo, por lo que la salida puede requerir revisión humana.
- Riesgo de alucinación/omisiones a nivel de carácter y palabra inherente a HTR; no se reportan estudios de sesgos.
- Sin pipeline preconfigurado ni documentación de cuantización: la integración requiere código propio.
- Datos de entrenamiento reducidos a un split específico (train sin escritores de dev): posible sobreajuste al dominio/eestilo del dataset.
- Estado experimental: descargas y likes registrados en el Hub son cero en el momento de la consulta; sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-elastic1-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Paper de referencia de TrOCR: no disponible en la información proporcionada.
- Otros enlaces (blog, demo, repos): no disponibles.
