# cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/OCR de línea completa) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie de experimentos denominada "Pinkas pilot (exp42)". El modelo se obtiene por ajuste fino (*finetune*) del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 44, entrenado sobre 83 líneas reales del dataset Pinkas correspondientes a 3 páginas de adaptación.

La relevancia de este modelo es acotada y experimental: no es un modelo de lenguaje generativo, sino un lector CTC especializado en transcripción de líneas manuscritas del dataset Pinkas (documentos históricos en hebreo). Su interés radica en documentar el efecto del ajuste fino con aumento de datos (*data augmentation*) sobre un dominio muy concreto, con métricas de validación publicadas (CER 0,2024 y WER 0,6080 sobre 3 páginas y 108 líneas).

El repositorio ocupa 0,0 GB y contiene 5.329.926 parámetros en pesos `safetensors`, junto con `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se declara pipeline ni idiomas soportados en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible en metadatos; el dataset Pinkas es de manuscritos históricos en hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de texto en imágenes: un extractor de características convolucional seguido de capas recurrentes y una cabeza de salida CTC que permite alinear secuencias de caracteres sin segmentación previa. El identificador del run, `crnn_k3p_hhdaugft_aug_s44`, sugiere un ajuste fino con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) sobre el checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42`, con semilla 44.

El entrenamiento de adaptación emplea 83 líneas reales del dataset Pinkas repartidas en 3 páginas. No se especifica el número total de tokens, la composición completa del dataset ni si se aplicaron técnicas de optimización adicionales (RLHF, DPO u otras), que en un modelo de reconocimiento de texto no resultan aplicables. La innovación técnica destacable es el uso de aumento de datos específico para manuscritos históricos durante el ajuste fino, orientado a mejorar la generalización en un dominio con muy pocas muestras.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea completa mediante decodificación CTC voraz (*greedy*).
- Transcripción de documentos históricos del dataset Pinkas (manuscritos en hebreo).
- Ajuste fino sobre un dominio reducido con aumento de datos activado.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas: es un modelo discriminativo de OCR.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en metadatos; el dominio de entrenamiento es el hebreo histórico.
- No se declara modo de pensamiento (*thinking*), visión general, audio ni otras capacidades especiales más allá del OCR de línea.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo transcribe líneas completas del dataset Pinkas, adecuado para proyectos de preservación documental con corpus de características similares a los 3 páginas de adaptación.
- Evaluación de técnicas de aumento de datos en OCR: al publicar métricas de validación (CER 0,2024, WER 0,6080) y el script de aumento, sirve como referencia reproducible para comparar experimentos de la serie exp42.
- Línea base para ajuste fino posterior: con 5,3 millones de parámetros y licencia MIT, puede usarse como punto de partida para adaptar un lector CTC a otro conjunto de documentos históricos.
- Integración en pipelines de transcripción por línea: al operar sobre recortes de línea y decodificación CTC voraz, encaja en un flujo que primero segmenta páginas en líneas y luego aplica el lector.
- Investigación académica en reconocimiento de escritura histórica: el repositorio incluye `dev_predictions.tsv` y `results.json`, útiles para análisis de errores por línea y comparación con otros modelos del mismo benchmark.
- Prototipado de bajo coste: el tamaño reducido del checkpoint (5,3 M de parámetros, repo de 0,0 GB) permite desplegarlo en CPU o GPU modesta para pruebas de concepto de transcripción documental.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de validación sobre 3 páginas (108 líneas, contraste estirado, decodificación voraz):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2024 |
| WER (Word Error Rate) | 0,6080 |
| Conjunto de validación | 3 páginas, 108 líneas |
| Decodificación | voraz (*greedy*) |
| Preprocesado | contraste estirado (*contrast-stretched*) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros en `safetensors`, el peso del modelo es de decenas de megabytes, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobrada, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, con margen amplio; incluso en CPU.
- Opciones de despliegue: no se documentan en la información disponible; al ser un checkpoint `safetensors` de una CRNN, requeriría cargarse con el código de inferencia del autor (no incluido en los metadatos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna de la misma serie, el checkpoint base declarado es `cyttic/optionb-crnn-hhdonly-aug-s42`, del que este modelo es un ajuste fino; no se han publicado métricas del base en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k3p-seed44 | 5.329.926 | no aplica | 0,2024 | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado) |
| Otros modelos CRNN/OCR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 83 líneas reales de 3 páginas: riesgo alto de sobreajuste y de generalización pobre fuera del dominio Pinkas.
- WER de 0,6080 y CER de 0,2024 en validación: la tasa de error por palabra es elevada, lo que limita su uso en producción sin revisión humana.
- Sesgos conocidos: no documentados; al entrenarse en un corpus histórico concreto, heredará las particularidades de escritura, soporte y calidad de imagen de ese corpus.
- Riesgo de alucinación: en OCR se manifiesta como sustituciones, omisiones o inserciones de caracteres; no hay mecanismo de confianza documentado.
- Limitaciones de idioma: no se declaran idiomas soportados en metadatos; el dominio es hebreo histórico, por lo que no cabe esperar buen rendimiento en otros alfabetos o idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribución del corpus.
- Caveat para producción: el repositorio no incluye pipeline, código de inferencia ni idiomas declarados; sería necesario reconstruir el flujo de preprocesado (recorte de línea, contraste estirado) y decodificación CTC del autor.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k3p-seed44
- Checkpoint base referenciado: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL directa).
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (*train log*).
