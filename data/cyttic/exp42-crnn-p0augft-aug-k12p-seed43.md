# cyttic/exp42-crnn-p0augft-aug-k12p-seed43

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k12p-seed43` es un modelo OCR de reconocimiento de líneas de texto manuscrito histórico basado en una arquitectura CRNN con decodificación CTC. Lo publica el usuario cyttic dentro de una serie experimental denominada "Pinkas pilot" (exp42), y corresponde al run `crnn_k12p_p0augft_aug_s43`, un ajuste fino con semilla 43 del checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

El modelo se ha entrenado específicamente sobre el conjunto de datos Pinkas (Rabaev et al., Zenodo 2019), formado por registros manuscritos procedentes de libros de la comunidad judía, y está orientado a la transcripción de documentos históricos en escritura hebrea cursiva. Con 5.329.926 parámetros, es un modelo ligero pensado para tareas de reconocimiento de texto línea a línea, no para generación libre de texto.

Su relevancia actual es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el Hub, útil como referencia de una línea de trabajo en OCR histórico, pero sin validación externa ni soporte de pipeline declarado. El autor reporta sobre 3 páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy) un CER de 0,1194 y un WER de 0,3976.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN, red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no de secuencia larga con contexto extensible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dataset de origen es manuscrito historico en hebreo; el Hub no declara idiomas) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Atribucion-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repositorio | 0.0 GB (metadatos del Hub) |
| Fecha de creacion | 2026-12-05 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: un extractor de características convolucional seguido de una capa recurrente que modela la secuencia y una salida con función de pérdida CTC para alinear predicciones y etiquetas sin segmentación previa a nivel de carácter. El identificador del run (`crnn_k12p_p0augft_aug_s43`) sugiere un ajuste con 12 adaptaciones sobre páginas del corpus Pinkas y semilla 43, partiendo del modelo `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`.

El entrenamiento usa 326 líneas reales de Pinkas procedentes de 12 páginas adaptadas (según la model card), con aumento de datos activado durante el entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. No se documenta número de tokens, composición completa del dataset, ni si hubo etapas de RLHF o DPO; en un modelo CTC de OCR estas técnicas de alineamiento por preferencias no son aplicables de forma directa. Tampoco se detalla la innovación técnica concreta más allá del esquema de aumento de datos y del ajuste fino desde el checkpoint previo.

## Capacidades

- Reconocimiento de texto en líneas manuscritas de documentos históricos (OCR de línea completa).
- Salida a nivel de secuencia con decodificación greedy y CTC, adecuada para transcripción de glifos y palabras.
- Inclusión de `dev_predictions.tsv` y `results.json` en el repositorio para inspeccionar predicciones de desarrollo.
- No declaradas: generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, function calling, uso como agente, multi-step reasoning ni capacidades multilingües explícitas.
- No se documenta modo de pensamiento ("thinking mode"), audio ni otras modalidades.

## Casos de uso

- Transcripción de líneas en archivos históricos de la comunidad judía: el modelo está entrenado sobre el corpus Pinkas, por lo que su uso natural es pasar líneas segmentadas de esos manuscritos y obtener su transcripción.
- Digitalización de registros manuscritos para proyectos de humanidades digitales: al ser ligero (5,3 M de parámetros), puede ejecutarse en CPU o GPU modesta dentro de pipelines de procesamiento por lotes.
- Reentrenamiento y experimentación de OCR histórico: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y comparar runs de la serie exp42.
- Línea base para comparar técnicas de aumento de datos: el run etiqueta explícitamente `aug` y `k12p`, útil para medir el impacto del aumento de datos frente a otros checkpoints de la misma serie.
- Componente en un pipeline OCR de dos etapas: detección de línea (externa) más reconocimiento con este CRNN para documentos con estirado de contraste, condiciones que el autor reporta en la evaluación de desarrollo.
- Evaluación académica con métricas CER y WER: el autor aporta CER 0,1194 y WER 0,3976 sobre 108 líneas de desarrollo, lo que permite usarlo como referencia reproducible.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1194 | 3 paginas de desarrollo, 108 lineas, estirado de contraste, greedy |
| WER | 0,3976 | 3 paginas de desarrollo, 108 lineas, estirado de contraste, greedy |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,3 M de parámetros el modelo es muy pequeño y cabría en cualquier GPU, pero no se aportan cifras medidas.
- GPU recomendadas: no se listan; por tamaño, una GPU de consumo (por ejemplo, RTX 4090) sería sobrada para este modelo, aunque se requiere pipeline OCR externo para la detección previa de líneas.
- Cabida en GPU de consumo: sí, por el número de parámetros, aunque no hay mediciones publicadas.
- Opciones de despliegue: no se documentan (no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI; no es un modelo de generación de texto estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0augft-aug-k12p-seed43 | 5.329.926 | no disponible | CER 0,1194 / WER 0,3976 en dev | CC BY-NC-SA 4.0 | Hub, 0 descargas |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (checkpoint de partida) | no disponible | no disponible | no disponible | no disponible en la informacion | citado por el autor |
| Otros OCR historicos (Kraken, Calamari, TrOCR) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | no comparado en la informacion |

No hay datos suficientes en la información proporcionada para emitir una comparativa cuantitativa con modelos de OCR históricos o de reconocimiento de texto manuscrito.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual, lo que limita su integración en productos comerciales.
- Datos de origen del Pinkas (CC-BY-4.0) proceden de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019); hay que respetar también esa atribución.
- El entrenamiento se basa en 326 líneas reales de 12 páginas adaptadas, un volumen muy pequeño, por lo que la generalización a otros manuscritos o dominios es incierta.
- El rendimiento reportado (WER 0,3976) se ha medido en 3 páginas de desarrollo con estirado de contraste y decodificación greedy; a fuera de esas condiciones no hay validación.
- No hay pipeline declarado ni idiomas declarados; el modelo espera entradas de línea ya segmentadas.
- Riesgo de alucinación y sesgos: no documentados; al ser un OCR CTC no genera texto libre, pero puede producir errores de transcripción sistemáticos en glifos poco representados.
- Riesgo en producción: sin descargas, sin validación externa y sin documentación de cuantizaciones ni formatos de exportación distintos de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k12p-seed43
- Modelo base citado por el autor: `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (enlace no proporcionado; verificable en el Hub)
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no proporcionado en la información
