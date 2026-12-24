# cyttic/exp42-crnn-real-k6p

## Resumen

exp42-crnn-real-k6p es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. Forma parte del "Pinkas pilot (exp42)", una serie de experimentos orientados al reconocimiento de texto manuscrito histórico en documentos denominados Pinkas (registros comunitarios manuscritos en hebreo). El run concreto, identificado como `crnn_real_k6_s42`, se ha entrenado desde cero con semilla 42 sobre 136 líneas reales extraídas de 6 páginas de adaptación del corpus Pinkas.

El modelo tiene 5.329.926 parámetros y se distribuye en formato safetensors. Su relevancia es acotada: se trata de un experimento de investigación de bajo perfil (0 descargas, 0 likes en el momento de la consulta) más que de un modelo listo para producción. Aun así, resulta interesante como referencia reproducible de fine-tuning ligero de CRNN sobre líneas manuscritas reales con un conjunto de datos muy reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (corpus de origen en hebreo manuscrito) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para OCR de líneas: capas convolucionales para extraer características visuales de la imagen de entrada, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida con CTC para alinear las predicciones con el texto transcrito sin necesidad de segmentación explícita a nivel de carácter.

El entrenamiento se realizó desde cero ("finetune from scratch") en el run `crnn_real_k6_s42`, con semilla 42, sobre 136 líneas reales procedentes de 6 páginas de adaptación del corpus Pinkas. Los resultados se evaluaron sobre 3 páginas de desarrollo (108 líneas) con imágenes con estirado de contraste y decodificación greedy, obteniendo CER 0,2853 y WER 0,7513. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si se empleó RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR de líneas) mediante CRNN + CTC.
- Salida de secuencia de caracteres sin segmentación previa gracias a la decodificación CTC.
- Evaluación reproducible con métricas CER y WER incluidas en el repositorio (`results.json`, `dev_predictions.tsv`).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documenta soporte multilingüe ni modo de razonamiento; el dominio aparente es el corpus Pinkas.

## Casos de uso

- Digitalización de registros históricos manuscritos: el modelo puede transcribir líneas de documentos Pinkas escaneados y servir como base para pipelines de OCR sobre patrimonio documental.
- Investigación en OCR de manuscritos: reproduce un experimento concreto (semilla 42, 6 páginas, 136 líneas) que puede usarse como línea base para comparar métodos de entrenamiento con pocos datos.
- Prototipado de sistemas de transcripción asistida: integrado en una aplicación que muestre la predicción por línea y permita corrección humana, aprovechando las métricas CER/WER publicadas para estimar el esfuerzo de revisión.
- Evaluación de preprocesado de imagen: el run emplea estirado de contraste en las páginas de desarrollo, por lo que sirve para medir el impacto de técnicas de mejora de imagen en el reconocimiento.
- Benchmarks internos de CRNN: comparación frente a otros runs del mismo piloto (exp42) para seleccionar configuración de entrenamiento.
- Educación y reproducción científica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita replicar el experimento en entornos académicos.

## Benchmarks y rendimiento

| Conjunto | Líneas | Métrica | Valor |
|---|---|---|---|
| Dev (3 páginas, contraste estirado, greedy) | 108 | CER | 0,2853 |
| Dev (3 páginas, contraste estirado, greedy) | 108 | WER | 0,7513 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes para un modelo de ~5,3 millones de parámetros en precisión completa; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GPUs integradas o CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso sin GPU, en CPU).
- Opciones de despliegue: no se documentan; al ser safetensors, requiere cargar los pesos con PyTorch u otro framework compatible. No hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-k6p | 5,33 M | no disponible | OCR de líneas manuscritas (CRNN + CTC) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros runs del piloto exp42 | no disponible | no disponible | OCR de líneas manuscritas | no disponible | no disponible |
| Modelos OCR generales (p. ej. TrOCR, CRNN clásicos) | no disponible en la información proporcionada | no disponible | OCR | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Entrenado sobre un conjunto muy pequeño (136 líneas de 6 páginas), lo que limita su generalización a otros documentos o estilos de escritura.
- CER de 0,2853 y WER de 0,7513 en desarrollo indican un rendimiento bajo para uso directo en producción sin revisión humana.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- No se documentan idiomas soportados ni se garantiza el comportamiento fuera del dominio Pinkas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto; al ser un modelo OCR, el riesgo principal es la transcripción errónea.
- El repositorio aparece con 0 descargas y 0 likes y un tamaño declarado de 0,0 GB, lo que sugiere un experimento de investigación sin mantenimiento.
- No se especifican requisitos de preprocesado más allá del estirado de contraste usado en desarrollo; la inferencia fuera de ese preprocesado puede degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k6p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
