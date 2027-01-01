# cyttic/exp42-crnn-p3augft-aug-cleanink-f2k3p

## Resumen

`exp42-crnn-p3augft-aug-cleanink-f2k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. El modelo se ha entrenado para leer líneas manuscritas del corpus Pinkas (manuscritos históricos en hebreo), un dominio de reconocimiento de escritura que presenta retos específicos de variabilidad caligráfica y calidad de escaneo.

Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k` con semilla 42, sobre 83 líneas reales de Pinkas extraídas de tres páginas de adaptación. El entrenamiento incluye aumentación de datos en tiempo de entrenamiento (rotación A1, *fold* 2) y reserva páginas *held-out* para evaluación. Los datos de desarrollo reportan un CER de 0,1466 y un WER de 0,4667 sobre 108 líneas de tres páginas.

Es relevante porque documenta el proceso de adaptación de un lector CRNN a un manuscrito histórico concreto, un caso de uso creciente en humanidades digitales y transcripción de archivos, y porque el modelo es de pequeño tamaño (unos 5,3 millones de pesos) y licencia MIT, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC: capas convolucionales que extraen características visuales de cada línea de imagen, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que produce la transcripción sin necesidad de segmentación previa por carácter. Esta arquitectura es la habitual en reconocimiento de líneas de texto manuscrito y se adapta bien a longitud variable de las líneas.

El modelo parte de un checkpoint previo (`exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k`) y se somete a un ajuste fino con 83 líneas reales de Pinkas provenientes de tres páginas de adaptación, con semilla 42. El entrenamiento utiliza aumentación de datos activada mediante el módulo `exp42_pinkas/pinkas_augment.py`, con rotación A1 y *fold* 2. La evaluación se realiza sobre tres páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, y se han reservado páginas *held-out* (Pinkas:Page 112_2, Page 127_2, Page 131_1, Page 116_2, Page 105_2 y Page 113_1). No se indica el número total de tokens de entrenamiento, la composición del dataset más allá del corpus Pinkas ni si hubo RLHF o DPO (no aplica a una arquitectura de reconocimiento de secuencias).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre documentos del corpus Pinkas.
- Transcripción de escritura manuscrita histórica con variabilidad caligráfica, mediante aumentación de datos (rotación) durante el entrenamiento.
- Decodificación CTC greedy para generar la secuencia de caracteres a partir de la imagen de línea.
- Ajuste fino sobre dominios específicos: el modelo está adaptado a las páginas de Pinkas indicadas.
- No incluye tool calling ni function calling.
- No dispone de modo de razonamiento ni de capacidades de visión generalistas; su entrada es una imagen de línea de texto.
- Capacidades multilingües: no disponible; el entrenamiento se asocia al corpus Pinkas, aunque no se detalla el idioma.

## Casos de uso

- Transcripción de archivos históricos: aplicar el modelo a páginas escaneadas de Pinkas para obtener transcripciones automáticas de líneas manuscritas, aprovechando el ajuste fino sobre el dominio.
- Humanidades digitales: procesar lotes de manuscritos históricos para construir corpus consultables, con revisión humana posterior dado el WER reportado del 46,67 %.
- Ajuste fino adicional: usar el checkpoint como base para adaptar el lector a otras páginas o estilos caligráficos con un pequeño conjunto de líneas etiquetadas, como demuestra el propio proceso de adaptación con 83 líneas.
- Automatización de flujos de digitalización: integrar el modelo en pipelines de OCR para pretranscribir líneas y reducir el esfuerzo manual de corrección.
- Evaluación comparativa de lectores CTC: emplearlo como referencia en experimentos con CRNN y aumentación de datos sobre el corpus Pinkas.
- Despliegue en entornos con recursos limitados: con 5,3 millones de parámetros y licencia MIT, puede ejecutarse en CPU o en GPU de gama baja para tareas de transcripción por lotes.
- Investigación sobre aumentación de datos: replicar la configuración de rotación A1 y *fold* 2 para analizar su impacto en CER y WER en manuscritos históricos.

## Benchmarks y rendimiento

| Métrica | Conjunto de evaluación | Valor |
|---|---|---|
| CER | Páginas dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,1466 |
| WER | Páginas dev (3 páginas, 108 líneas, contraste estirado, greedy) | 0,4667 |

No se han publicado resultados de benchmarks adicionales en la información disponible. No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,3 millones de parámetros, el modelo es muy pequeño y cabe en memoria de CPU y en GPU de gama baja.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos cientos de MB de VRAM, aunque no se proporcionan medidas concretas.
- Opciones de despliegue: no disponible; el formato de pesos es safetensors y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El checkpoint predecesor `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f2k3p-llmgen-50k` es la referencia natural del proceso de ajuste fino, pero no se aportan sus métricas ni especificaciones para una comparación cuantitativa.

## Limitaciones y advertencias

- El WER reportado (0,4667) es alto, lo que implica una tasa de error considerable a nivel de palabra; no es adecuado para transcripción sin revisión humana.
- El ajuste fino se realizó con solo 83 líneas reales de Pinkas, lo que limita la generalización fuera de las páginas de adaptación indicadas.
- Las páginas *held-out* están reservadas, pero no se reportan métricas sobre ellas en la información disponible.
- No se especifican sesgos conocidos ni el idioma exacto de entrenamiento (no disponible).
- Riesgo de alucinación en el sentido de transcripciones incorrectas: el decodificador CTC puede producir caracteres erróneos en caligrafía ambigua o imágenes de baja calidad.
- Limitaciones de contexto o idioma: no disponible.
- Licencia MIT: permite uso comercial, aunque el corpus Pinkas está bajo CC-BY-4.0 y debe respetarse su atribución.
- En producción, conviene validar el modelo sobre el dominio objetivo antes de desplegarlo, dado el reducido conjunto de adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanink-f2k3p
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
