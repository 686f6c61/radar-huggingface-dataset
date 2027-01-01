# cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p` es un lector CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el autor `cyttic` en el contexto del experimento "exp42 Pinkas pilot" (run `read_f0_ft_s42`). Resuelve la tarea de reconocimiento óptico de caracteres (OCR) sobre líneas manuscritas del corpus Pinkas, un conjunto de manuscritos históricos en hebreo anotados y publicados en Zenodo.

Se trata de un finetune del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k`, ajustado sobre 108 líneas reales procedentes de 3 páginas de adaptación, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). Su relevancia es acotada: es una pieza experimental dentro de una serie de runs orientados a OCR de manuscritos históricos, con métricas de desarrollo reportadas por el autor (CER 0,1290 y WER 0,4391 sobre 3 páginas de dev) y sin publicaciones ni descargas.

El modelo ocupa apenas unos 5,3 millones de parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ligeros de OCR, apto para despliegue en CPU o GPU de gama baja. No dispone de pipeline declarado ni de idiomas listados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (lector de líneas de texto) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no autorregresivo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización genérica) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: capas convolucionales para extracción de características visuales seguida de una componente recurrente, con decodificación CTC que permite alinear secuencias de caracteres sin segmentación previa. Es un finetune del modelo base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k`, con seed 42, entrenado sobre 108 líneas reales extraídas de 3 páginas de adaptación del corpus Pinkas. Durante el entrenamiento se aplicó aumento de datos (rotación A1, pliegue 0) mediante `exp42_pinkas/pinkas_augment.py`. Las páginas retenidas para evaluación (held-out) son: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`.

No se documenta en la información disponible el volumen total de tokens o imágenes empleadas en el entrenamiento original, la composición completa del dataset ni la existencia de etapas de RLHF/DPO (poco habituales en OCR). La innovación técnica principal, dentro de este run, es el ajuste con aumento de datos sobre un modelo previamente entrenado con glifos sintéticos generados por LLM.

## Capacidades

- Reconocimiento óptico de líneas de texto manuscrito (OCR de línea).
- Decodificación CTC greedy permitiendo transcripción sin segmentación explícita.
- Aplicable a manuscritos históricos del corpus Pinkas (escritura manuscrita histórica).
- Se reporta evaluación con contraste estirado en las páginas de desarrollo.
- Soporte de tool calling / function calling: no disponible (el modelo no es un LLM generativo de instrucciones).
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingües: no disponible en los metadatos; por contexto (corpus Pinkas), presumiblemente centrado en texto hebreo histórico.
- Capacidades especiales: no tiene modo thinking ni multimodalidad documentada; su única modalidad de entrada es imagen y salida es texto transcripto.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en pipelines de digitalización masiva, aprovechando su licencia MIT y su tamaño reducido.
- Indexación y búsqueda de documentos históricos: una vez transcritas las líneas, los textos pueden indexarse con motores de búsqueda full-text para investigadores.
- Preprocesado para modelos de lenguaje históricos: los textos transcritos pueden alimentar pipelines de NER o clasificación documental sin depender de OCR comercial.
- Experimentación académica en OCR histórico: por su tamaño (5,3 M parámetros) y su licencia permisiva, es adecuado para reproducir experimentos de finetune con aumento de datos sobre nuevos corpus.
- Despliegue en entornos con recursos limitados: al ser un modelo CRNN pequeño, puede ejecutarse en CPU o GPU modesta, útil en laboratorios o dispositivos embebidos on-premise.
- Generación de datos de entrenamiento para otros modelos: su salida en `dev_predictions.tsv` facilita la comparación y la creación de pseudoetiquetas para bootstrapping de corpus adicionales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy, contraste estirado) | 0.1290 | 3 páginas de dev, 108 líneas |
| WER (greedy, contraste estirado) | 0.4391 | 3 páginas de dev, 108 líneas |

No se han publicado resultados comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 5,3 M parámetros, la inferencia cabe en menos de 1 GB de memoria, incluso en cuantización completa en fp32; en cpu también es viable (tamaño del repo reportado como 0.0 GB, es decir, por debajo de resolución de 0.1 GB).
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada. En entornos de producción, A100/H100 no están justificadas por el tamaño del modelo.
- Cabe en GPU consumer: sí, cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: safetensors cargables con PyTorch; puede exportarse a ONNX o integrarse en pipelines llava/OpenCV/Tesseract-compatibles; llama.cpp/Ollama no son aplicables porque no es un LLM.
- Latencia y throughput estimados: no disponibles en la información; por tamaño, se espera alta throughput en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p | CRNN CTC | 5,3 M | OCR de línea manuscrita | CER 0,1290 / WER 0,4391 en dev | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k | CRNN CTC | no disponible | OCR de línea manuscrita (modelo base) | no disponible | MIT (según repo) | Hugging Face |
| Tesseract (con modelo hebreo histórico) | OCR clásico | — | OCR de página | no comparable en este contexto | Apache 2.0 | open source |
| Kraken (modelo para Pinkas) | CRNN CTC | variable | OCR histórico | no disponible en esta ficha | Apache 2.0 | open source |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción.
- Métricas de evaluación sobre solo 3 páginas (108 líneas) de dev, con CER 0,1290 y WER 0,4391: el WER superior a 0,4 indica una precisión limitada para transcripción literal.
- Posibles sesgos por sobreajuste a las páginas de entrenamiento; el autor documenta páginas held-out, pero no se aporta evaluación fuera del corpus Pinkas.
- Capacidad multilingüe no confirmada; probablemente restringido a hebreo histórico del corpus Pinkas.
- Licencia MIT: permisiva para uso comercial, pero la cesión del modelo base encadenado debe verificarse; el corpus Pinkas (CC-BY-4.0) impone atribución.
- Al ser un modelo OCR, no soporta prompting ni tool calling; cualquier integración requiere pipelines específicos de pre/post-procesado de imagen.
- El repo reporta tamaño 0.0 GB, lo que puede indicar resolución por debajo de 0,1 GB; verificar con `du -sh` local antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019): referenciado en la model card como Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, CC-BY-4.0
- Ficheros del repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log
