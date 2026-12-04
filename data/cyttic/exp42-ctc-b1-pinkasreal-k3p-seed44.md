# cyttic/exp42-ctc-b1-pinkasreal-k3p-seed44

## Resumen

exp42-ctc-b1-pinkasreal-k3p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el usuario cyttic en Hugging Face. Se trata de un lector CTC basado en Vision Transformer (ViT) entrenado desde cero y afinado sobre líneas manuscritas del Pinkas Dataset, un corpus de manuscritos históricos hebreos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo en 2019 bajo licencia CC-BY-4.0. El modelo forma parte de una serie de experimentos numerados (exp42) con variantes identificadas por parámetros de run (b1, k3, seed 44).

El modelo cuenta con 87.279.756 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB, lo que sugiere pesos en precisión de 32 bits o una mezcla de precisión. Su propósito es transcribir líneas de texto manuscrito del dominio Pinkas, un conjunto de registros comunitarios judíos históricos, mediante una cabeza de clasificación CTC sobre representaciones extraídas por un ViT.

La relevancia de este modelo es acotada y experimental: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con métricas de desarrollo modestas (CER 0,5886 y WER 1,0421 sobre tres páginas de dev). No obstante, resulta útil como referencia para quienes trabajan en HTR sobre manuscritos hebreos históricos y quieran reproducir o comparar aproximaciones CTC-ViT sobre el corpus Pinkas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de líneas manuscritas |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es de manuscritos hebreos históricos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de lector CTC sobre un Vision Transformer. La imagen de la línea manuscrita se procesa mediante el ViT para producir una secuencia de representaciones, que una cabeza de clasificación CTC convierte en la transcripción final sin necesidad de alineamiento explícito carácter a carácter. El modelo se entrenó desde cero ("finetune from scratch") con semilla 44, sobre 83 líneas reales del Pinkas Dataset correspondientes a 3 páginas de adaptación.

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), un corpus de manuscritos comunitarios judíos. Las páginas de desarrollo se procesaron con estiramiento de contraste ("contrast-stretched") y decodificación greedy. El repositorio incluye, además de los pesos, un fichero results.json, un dev_predictions.tsv y el log de entrenamiento, lo que facilita la reproducibilidad del experimento. No se documentan en la información disponible detalles sobre número total de tokens de entrenamiento, composición completa del dataset, ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de manuscritos del dominio Pinkas.
- Transcripción con decodificación CTC greedy.
- Procesamiento de imágenes con estiramiento de contraste como preprocesado documentado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el dominio es manuscrito hebreo histórico según el corpus de origen.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Transcripción asistida de manuscritos históricos: el modelo puede generar borradores de transcripción de líneas del Pinkas que un paleógrafo revise y corrija, reduciendo el esfuerzo manual inicial aunque el CER de 0,5886 exija revisión intensiva.
- Investigación en HTR sobre hebreo histórico: sirve como línea base reproducible (semilla y configuración documentadas) para comparar variantes de arquitectura CTC-ViT sobre el mismo corpus.
- Generación de datasets aumentados: las predicciones del modelo sobre nuevas páginas pueden emplearse como pseudoetiquetas para preentrenar modelos mayores, filtrando por confianza.
- Análisis cuantitativo de calidad de digitalización: comparar el CER del modelo entre distintas páginas permite detectar páginas con peor calidad de imagen o contraste.
- Docencia y experimentación: al ser un modelo pequeño (87 M parámetros, 0,3 GB) y con licencia MIT, es adecuado para prácticas de laboratorio sobre OCR/HTR sin requerir hardware especializado.
- Reproducción de experimentos: los artefactos incluidos (results.json, dev_predictions.tsv, log) permiten auditar el pipeline completo y reentrenar con la misma semilla.

## Benchmarks y rendimiento

| Métrica | Conjunto | Valor |
|---|---|---|
| CER | Dev (3 páginas, 108 líneas, greedy) | 0,5886 |
| WER | Dev (3 páginas, 108 líneas, greedy) | 1,0421 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es específico de HTR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87 M parámetros; en la práctica, unas pocas centenas de MB con overhead de activaciones para imágenes de línea.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ViT-CTC de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR sobre el Pinkas Dataset ni con lectores CTC-ViT comparables.

## Limitaciones y advertencias

- Métricas de desarrollo modestas: CER 0,5886 y WER 1,0421 sobre solo 3 páginas y 108 líneas, lo que indica un rendimiento limitado y una muestra de evaluación muy pequeña.
- Entrenamiento sobre únicamente 83 líneas reales, lo que implica un riesgo alto de sobreajuste y escasa generalización a otras páginas o estilos caligráficos.
- Dominio restringido al corpus Pinkas (manuscritos hebreos históricos); no debe esperarse buen rendimiento fuera de ese dominio.
- Riesgo elevado de errores de transcripción y de alucinación de caracteres propios de la decodificación CTC en modelos poco entrenados.
- Sesgos conocidos: no documentados, pero al derivarse de un corpus histórico concreto puede heredar sesgos de estilo y de selección de las páginas incluidas.
- Licencia MIT: permite uso comercial, pero el corpus de origen (Pinkas Dataset) está bajo CC-BY-4.0, por lo que conviene verificar la atribución correspondiente al redistribuir derivados.
- Modelo experimental con cero descargas y sin pipeline declarado: no hay evidencia de uso en producción ni validación externa.
- No se documentan limitaciones de contexto ni de idioma más allá de las derivadas del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k3p-seed44
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la información proporcionada; referencia citada en la model card como Zenodo 2019, CC-BY-4.0.
