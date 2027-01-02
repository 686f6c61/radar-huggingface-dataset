# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) para línea de texto manuscrito del dataset Pinkas, publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada desde cero (`pretrain from scratch`) con semilla 44 sobre un conjunto sintético de 50 000 muestras generadas por LLM (`cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k`).

El modelo cuenta con 5 329 926 parámetros y se distribuye en formato `safetensors` bajo licencia MIT. Su relevancia es acotada pero específica: es un experimento interno de la serie `exp42` de OCR histórico hebreo, orientado a medir el efecto de la aumentación en tiempo de entrenamiento (`pinxas_augment.py`, fold A1 rotación 2) sobre la lectura de manuscritos del corpus Pinkas.

No es un modelo de lenguaje generativo ni un asistente conversacional: no hay información de contexto, idiomas, tool calling ni agentes en la model card. Sus métricas publicadas son CER 0,2518 y WER 0,7582 sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parámetros totales | 5 329 926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por línea, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompañado de `results.json`, `dev_predictions.tsv` y registro de entrenamiento |

## Arquitectura y entrenamiento

El modelo es una CRNN: un extractor convolucional de características seguido de capas recurrentes y una cabeza de clasificación por frame entrenada con pérdida CTC. La decodificación es greedy, sin modelo de lenguaje externo ni corrección posterior. Se entrenó desde cero (sin inicialización desde un checkpoint previo) con la semilla 44.

El entrenamiento empleó el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k` (50 000 muestras generadas por LLM) y aumentación en tiempo de entrenamiento definida en `exp42_pinkas/pinkas_augment.py` (variante A1, fold de rotación 2). Las páginas de evaluación retenidas son `pinkas:Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`; el conjunto de desarrollo son 3 páginas (108 líneas). No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo optimización posterior (RLHF/DPO no aplica a OCR).

## Capacidades

- Reconocimiento de texto manuscrito por línea (OCR) sobre páginas del dataset Pinkas.
- Decodificación CTC greedy sobre la salida del modelo.
- Salida de predicciones en formato TSV incluida en el repositorio (`dev_predictions.tsv`).
- No soporta generación de texto libre, razonamiento, código ni matemáticas.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Multilingüismo: no documentado (uso previsto sobre texto hebreo manuscrito histórico).
- No hay capacidades de visión general, audio ni modo de razonamiento.

## Casos de uso

- Transcripción asistida de manuscritos histórico-hebreos del corpus Pinkas: pasar recortes de línea por el modelo y obtener una hipótesis de transcripción que un revisor humano corrige después.
- Evaluación de técnicas de aumentación para OCR histórico: el modelo sirve como punto de comparación de la variante A1 (fold de rotación 2) frente a otros experimentos de la serie `exp42`.
- Generación de etiquetas sintéticas para preentrenamiento de lectores de línea: aunque en este repositorio el modelo es el consumidor, sus predicciones sobre `dev_predictions.tsv` permiten medir el dominio sobre el que el conjunto sintético transfiere.
- Medición de sensibilidad a preprocesado de imagen: las páginas de desarrollo se evaluaron con contraste estirado y decodificación greedy, lo que sirve para cuantificar el impacto del contraste en el CER.
- Filtrado de páginas o líneas problemáticas en un pipeline de digitalización: al comparar CER por línea se pueden detectar fragmentos con mala lectura para revisión manual.
- Reproducción de experimentos de investigación: con semilla 44, script de aumentación y conjunto sintético identificados, se puede reproducir el pipeline de entrenamiento para análisis comparativos en OCR histórico.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2518 | Desarrollo: 3 páginas, 108 líneas |
| WER | 0,7582 | Desarrollo: 3 páginas, 108 líneas |

Condiciones: contraste estirado y decodificación greedy. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Parámetros: 5 329 926, lo que implica una inferencia muy ligera.
- VRAM estimada: no disponible en la documentación; por tamaño, en fp32 rondaría unos 21 MB de pesos, y menos en fp16/bf16.
- GPU recomendadas: no especificadas; cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente, e incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU.
- Opciones de despliegue: no documentadas. Al ser un CRNN con pesos safetensors, requeriría cargar los pesos en un runtime propio (PyTorch o similar) con la definición de arquitectura del repositorio; no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la serie `exp42` ni lectores CRNN equivalentes con métricas publicadas.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44 | 5 329 926 | no disponible (OCR por línea) | 0,2518 | MIT | Hugging Face (0 descargas) |
| Alternativas de la serie exp42 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos OCR históricos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado: CER 0,2518 y WER 0,7582 sobre 108 líneas de desarrollo implican que una fracción elevada de palabras requiere corrección humana; no es apto para transcripción automática sin supervisión.
- Evaluación limitada: solo 3 páginas de desarrollo, por lo que las métricas tienen alta varianza y no garantizan generalización fuera del corpus Pinkas.
- Dependencia del preprocesado: las métricas se obtuvieron con contraste estirado; no se documenta el efecto de otras condiciones de imagen.
- Dominio estrecho: entrenado con datos sintéticos generados por LLM sobre un subconjunto de glifos Pinkas; puede degradarse en otras escrituras, estilos o resoluciones.
- Sesgos: no documentados; al tratarse de OCR sobre manuscritos históricos, cualquier sesgo procedería de la composición del conjunto sintético y del corpus original.
- Licencia MIT sobre los pesos, pero el corpus Pinkas está bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que su reutilización en producción debe respetar la atribución correspondiente.
- No es un modelo generativo: no debe utilizarse como LLM ni esperar comportamiento de asistente.
- Número de descargas y likes: 0, lo que indica que no ha sido validado por la comunidad.
- Riesgo de alucinación: no aplica en sentido generativo, pero la decodificación CTC sin modelo de lenguaje puede producir confusiones de glifos con alta confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f2k3p-llmgen-50k-seed44
- Dataset sintético: `cyttic/heb-pinkasglyph-cleansep-f2k3p-llmgen-50k` (referenciado en la model card; URL no proporcionada)
- Script de aumentación citado: `exp42_pinkas/pinkas_augment.py` (referenciado; URL no proporcionada)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0 (referenciado; URL no proporcionada)
- Archivos del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (referenciados; URLs no proporcionadas)
