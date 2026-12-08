# kheradafrouz/Bozorgmehr-puncfixer-v0.1

## Resumen

Bozorgmehr PuncFixer v0.1 es un modelo de clasificación de tokens especializado en la restauración de puntuación en texto persa (farsi). Lo desarrolla el usuario kheradafrouz y se construye mediante fine-tuning del encoder `HooshvareLab/albert-fa-zwnj-base-v2` sobre el dataset `MohammadJRanjbar/persian-punctuation-restoration`. El modelo etiqueta cada palabra con el signo que la sigue (`، . ؟ ! ؛ :`) sin reescribir ni alterar las palabras originales, lo que lo convierte en una alternativa determinista a los modelos generativos que pueden introducir ediciones no deseadas.

El problema que resuelve es concreto: el texto persa procedente de transcripción automática (ASR), OCR o fuentes digitales mal formateadas suele carecer de puntuación, lo que dificulta su lectura y su procesamiento posterior. Con 11.098.375 parámetros, es un modelo compacto que puede ejecutarse en CPU y que prioriza la fidelidad léxica (tasa de cambio léxico del 0,0 %) sobre la creatividad.

Es relevante porque ofrece una solución ligera y de licencia permisiva (Apache 2.0) para un idioma con pocos recursos, con métricas publicadas sobre el split de test completo (327.939 frases) y un rendimiento muy superior al baseline sin puntuación (macro F1 de 0,8046 frente a 0,1337). No obstante, su ámbito es estrictamente la puntuación: no corrige ortografía, no parafrasea y no restaura comillas, corchetes, guiones ni puntos suspensivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (encoder transformer) con cabeza lineal de clasificación de 7 clases |
| Parametros totales | 11.098.375 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de 256 sub-tokens en entrenamiento; inferencia con ventanas solapadas sin truncamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; ejecutable en CPU y GPU) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder ALBERT preentrenado (`HooshvareLab/albert-fa-zwnj-base-v2`) al que se le añade una cabeza lineal de clasificación de 7 clases (NONE, COMMA, PERIOD, QUESTION, EXCLAMATION, SEMICOLON, COLON). La etiqueta de cada palabra se coloca en su último sub-token y el resto de posiciones se ignoran en la pérdida, lo que obliga al modelo a alinear la predicción a nivel de palabra. El entrenamiento usó AdamW con learning rate 3e-5, weight decay 0,01, warm-up lineal del 6 % seguido de decaimiento lineal, batch efectivo de 32 (16 × 2 de acumulación de gradientes), máximo de 256 sub-tokens, autocast fp16, clipping de gradiente de 1,0 y padding dinámico.

Los datos provienen del dataset `MohammadJRanjbar/persian-punctuation-restoration`: 17,3 millones de frases persas deduplicadas con al menos dos signos de puntuación objetivo, divididas en 16.952.014 de entrenamiento, 17.432 de validación y 327.939 de test. El entrenamiento efectivo utilizó un subconjunto de 640.000 frases (656.000 filas leídas, 3,87 % del split de train), 20.000 pasos de optimizador y unos 34 minutos en una única NVIDIA Tesla T4, con un pico de 1,8 GB de VRAM y un throughput de unas 330 frases/s. La selección del modelo se hizo por macro F1 de validación y el split de test se reservó para la evaluación final. Se excluyeron las frases no representables con una etiqueta por palabra (signos consecutivos como `؟!` o `...`, puntuación inicial y tokens solo de símbolos).

## Capacidades

- Restauración de puntuación en texto persa: inserta `، . ؟ ! ؛ :` tras cada palabra según corresponda.
- Preservación léxica estricta: las palabras de salida son siempre idénticas a las de entrada (verificado en cada llamada; tasa de cambio léxico de 0,0 en 324.261 frases).
- Procesamiento por ventanas solapadas para entradas largas, sin truncamiento.
- Descarte y re-predicción de la puntuación existente en la entrada.
- Preservación de números como `3.5` o `10:30` sin alterarlos.
- Normalización de `,` y `?` ASCII a `،` y `؟`.
- Soporte de inferencia por lotes manteniendo el orden.
- Ejecución en CPU por defecto y uso automático de GPU si está disponible.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo recibe el texto sin puntuar de un motor de reconocimiento de voz en persa y le añade los signos necesarios, mejorando la legibilidad sin riesgo de alterar las palabras transcritas.
- Limpieza de texto OCR: documentos escaneados en persa suelen perder la puntuación; el modelo la restaura palabra a palabra, lo que facilita la lectura y el análisis posterior.
- Preparación de corpus para entrenamiento: los textos digitales sin puntuar pueden normalizarse antes de usarse en pipelines de NLP, mejorando la calidad de los datos de entrada.
- Segmentación de frases para sistemas de traducción: una puntuación correcta permite dividir el texto en unidades oracionales, lo que beneficia a los traductores automáticos que dependen de límites de frase.
- Indexación y búsqueda documental: la puntuación restaurada mejora la tokenización y la relevancia en motores de búsqueda sobre corpus persas.
- Subtitulado y accesibilidad: los subtítulos generados automáticamente en persa pueden punctuarse para mejorar la experiencia de lectura en vídeo.
- Preprocesado en pipelines de TTS: un texto bien puntuado permite a los sistemas de síntesis de voz generar pausas y entonación más naturales.

## Benchmarks y rendimiento

Evaluación sobre el split de test completo (327.939 frases; 1,11 % excluidas por no ser representables con el esquema de etiquetas):

| Metrica | Modelo | Baseline (sin puntuacion) |
|---|---|---|
| Macro F1 | 0,8046 | 0,1337 |
| Micro F1 (solo clases de puntuacion) | 0,8499 | no disponible |
| Accuracy (todas las posiciones) | 0,9692 | 0,8797 |
| Precision / recall de inserción | 0,9195 / 0,8515 | no disponible |
| Tasa de error de puntuación | 0,2560 | 1,0 |
| Exact match de frase completa | 0,6175 | 0,0000 |
| Tasa de cambio léxico | 0,0 | no disponible |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| NONE (sin signo) | 0,9799 | 0,9898 | 0,9848 | 5.962.767 |
| COMMA ، | 0,8262 | 0,7228 | 0,7711 | 405.830 |
| PERIOD . | 0,9496 | 0,9841 | 0,9665 | 288.013 |
| QUESTION ؟ | 0,9125 | 0,8344 | 0,8717 | 12.903 |
| EXCLAMATION ! | 0,7126 | 0,4268 | 0,5338 | 23.345 |
| SEMICOLON ؛ | 0,9357 | 0,4688 | 0,6246 | 4.966 |
| COLON : | 0,9216 | 0,8410 | 0,8794 | 80.547 |

En validación (17.432 frases, 17.254 utilizables): macro F1 0,8144, micro F1 de puntuación 0,8520, accuracy 0,9696, exact match 0,6212. La selección durante el entrenamiento usó una porción de 5.000 frases de validación (macro F1 0,695), no comparable con las cifras del split completo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en fp16 durante el entrenamiento; en inferencia cabe holgadamente en menos de 1 GB en fp16 y en torno a 500 MB en CPU con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA Tesla T4. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y similares.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 o superior) e incluso en CPU.
- Opciones de despliegue: transformers con los helpers `punc_core.py` y `punc_inference.py` incluidos en el repositorio; también es compatible con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo requiere la alineación a nivel de palabra de `punc_core.py` para reconstruir el texto).
- Latencia y throughput: no disponible para inferencia; en entrenamiento se midieron unas 330 frases/s en una T4.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de restauración de puntuación en persa en la documentación proporcionada. Como referencia del mismo ecosistema, el modelo base `HooshvareLab/albert-fa-zwnj-base-v2` es un encoder ALBERT para persa, pero no está especializado en puntuación. No disponible para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al entrenarse sobre un subconjunto del dataset (3,87 % del train), puede reflejar la distribución de ese subconjunto.
- Riesgo de alucinación: bajo en el sentido léxico (no reescribe palabras), pero puede insertar puntuación incorrecta; el recall de exclamación (0,4268) y de punto y coma (0,4688) es bajo, por lo que estos signos se omiten con frecuencia.
- Limitaciones de contexto o idioma: solo persa; no soporta otros idiomas. La ventana de entrenamiento es de 256 sub-tokens, aunque la inferencia usa ventanas solapadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento está restringido (gated) y debe aceptarse sus condiciones por separado.
- Caveats para producción: no corrige ortografía, no parafrasea, no restaura comillas, corchetes, guiones ni puntos suspensivos; no garantiza puntuación correcta en todos los casos (exact match de frase completa del 61,75 %). La carga directa con `AutoModelForTokenClassification` devuelve logits por token y requiere la alineación de `punc_core.py` para reconstruir el texto; se recomienda usar `PunctuationRestorer`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kheradafrouz/Bozorgmehr-puncfixer-v0.1
- Modelo base: https://huggingface.co/HooshvareLab/albert-fa-zwnj-base-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/MohammadJRanjbar/persian-punctuation-restoration
