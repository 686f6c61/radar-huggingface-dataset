# cyttic/exp42-ctc-b2-p3ft-k12p-seed43

## Resumen

`exp42-ctc-b2-p3ft-k12p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el usuario `cyttic` dentro de una serie de experimentos denominada "Pinkas pilot" (exp42). Se trata de un ajuste fino (finetune) de un modelo previo del mismo autor, `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k`, entrenado sobre 326 líneas reales del *Pinkas Dataset*, un corpus de manuscritos hebreos históricos. El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC para la transcripción de texto manuscrito.

El modelo resuelve el problema de la transcripción automática de líneas de manuscritos hebreos del dataset Pinkas, un dominio especialmente difícil por la variabilidad caligráfica, la antigüedad del soporte y la ausencia de separación clara entre palabras. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a investigación más que a producción general. Su relevancia es acotada: se trata de un artefacto de experimentación reproducible (semilla 43) más que de un modelo de propósito general.

La model card reporta métricas de validación sobre tres páginas de desarrollo (108 líneas): CER de 0,2755 y WER de 0,7431 en decodificación greedy con contraste estirado. No se dispone de información sobre arquitectura exacta, contexto, idiomas o datos de entrenamiento más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC (según model card) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (dominio: manuscrito hebreo histórico, *Pinkas Dataset*) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto manuscrito basado en un codificador Vision Transformer y una cabeza de decodificación CTC (Connectionist Temporal Classification), tal como indica la model card ("vit CTC reader"). Se trata de un ajuste fino sobre el checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k`, con semilla 43 y un conjunto de 326 líneas reales extraídas de 12 páginas adaptadas del *Pinkas Dataset*. El nombre del run (`b2_k12_s43`) sugiere una configuración concreta de batch y número de páginas, aunque no se detalla en la información disponible.

No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo CTC de OCR). La innovación principal es el uso de una etapa previa de generación sintética ("llmgen") en el modelo base, sobre la que se realiza el ajuste fino con datos reales. La model card menciona decodificación greedy y preprocesado de contraste estirado en la evaluación.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) sobre líneas de manuscritos hebreos del *Pinkas Dataset*.
- Transcripción a nivel de línea con salida CTC (secuencia de caracteres, sin segmentación explícita de palabras).
- Ajuste específico al dominio de escritura histórica hebrea (caligrafía de manuscritos).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del dominio hebreo del corpus.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas de manuscritos del tipo *Pinkas* para proyectos de humanidades digitales, aprovechando su ajuste específico al dominio.
- Investigación en HWR histórico: sirve como checkpoint reproducible (semilla 43) para comparar técnicas de ajuste fino con datos reales frente a datos sintéticos.
- Preprocesado para pipelines de búsqueda documental: las transcripciones generadas pueden indexarse para búsqueda en corpus manuscritos, aunque el WER de 0,74 limita su uso directo sin revisión humana.
- Generación de datos de entrenamiento: las predicciones (dev_predictions.tsv incluido en el repo) pueden usarse para análisis de errores y para aumentar datasets de entrenamiento.
- Evaluación de modelos OCR base: sirve como referencia para medir la mejora de modelos más grandes sobre el mismo corpus.
- Prototipado en investigación académica: su tamaño compacto (0,3 GB) permite experimentación en entornos con recursos limitados.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2755 | 3 páginas de desarrollo (108 líneas), contraste estirado, greedy |
| WER | 0,7431 | 3 páginas de desarrollo (108 líneas), contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (87,3 M de parámetros), muy por debajo de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo ViT+CTC, requeriría un pipeline de inferencia personalizado (por ejemplo, con PyTorch y `transformers` si la arquitectura es compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (OCR/HWR histórico hebreo) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El WER de 0,7431 indica una tasa de error muy elevada a nivel de palabra; el modelo no es apto para transcripción automática sin revisión humana.
- El CER de 0,2755 implica que aproximadamente una de cada cuatro unidades de carácter se transcribe incorrectamente.
- Entrenado sobre un corpus muy específico (326 líneas reales de 12 páginas del *Pinkas Dataset*); probablemente no generaliza a otros manuscritos, caligrafías o idiomas.
- Riesgo de alucinación y de sesgo hacia los patrones del corpus de entrenamiento; no se documentan evaluaciones de sesgo.
- Licencia MIT permite uso comercial, pero el dataset fuente (*Pinkas Dataset*, Zenodo 2019) está bajo CC-BY-4.0, lo que exige atribución.
- No se documentan limitaciones de contexto ni de idioma más allá del dominio hebreo histórico.
- Modelo de investigación con 0 descargas y 0 likes; sin validación externa ni mantenimiento documentado.
- La fecha de creación indicada (2026-12-01) es posterior a la fecha actual; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible (URL exacta no incluida en la información proporcionada)
