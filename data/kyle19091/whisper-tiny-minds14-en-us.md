# Kyle19091/whisper-tiny-minds14-en-US

## Resumen

Whisper Tiny - MINDS-14 en-US es un ajuste fino del modelo de reconocimiento automático del habla openai/whisper-tiny, publicado por el usuario Kyle19091 en Hugging Face. El modelo parte de la arquitectura encoder-decoder de Whisper (transformer con atención estándar) y se ha entrenado sobre el subconjunto en inglés estadounidense (configuración en-US) del conjunto de datos PolyAI/minds14, orientado a dominios de atención al cliente y servicios financieros.

Con 37,76 millones de parámetros de pesos completos y un tamaño de repositorio de 0,2 GB, se trata de un modelo muy ligero pensado para experimentación y despliegue en entornos con recursos limitados. El autor reporta un WER de 0,3243 sobre el conjunto de evaluación de MINDS-14 (en-US), declarado como no verificado en el model-index. La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, no incluye documentación descriptiva más allá de la generada automáticamente por el Trainer, y su rendimiento reportado es modesto, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Tiny de OpenAI: un transformer encoder-decoder diseñado para transcripción de audio, con un encoder que procesa espectrogramas log-Mel y un decoder autorregresivo que genera tokens de texto. Al ser un ajuste fino de openai/whisper-tiny, conserva la misma topología y tamaño de 37,76 millones de parámetros.

El entrenamiento se realizó con el Trainer de Hugging Face sobre el dataset PolyAI/minds14 (configuración en-US, split train), con los siguientes hiperparámetros: learning rate de 1e-5, batch size de 16 (entrenamiento y evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler constant_with_warmup con 50 pasos de calentamiento, 500 pasos de entrenamiento totales y precisión mixta nativa (AMP). La evolución del entrenamiento muestra un sobreajuste claro: la pérdida de entrenamiento cae de 0,2471 en el paso 100 a 0,0006 en el paso 500, mientras que la pérdida de validación aumenta de 0,4836 a 0,6925 en el mismo intervalo. El mejor WER reportado (0,3243) se alcanza en el paso 200, tras el cual el rendimiento se degrada ligeramente hasta 0,3307 en el paso 500.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés estadounidense, con especialización en el dominio del dataset MINDS-14 (consultas de atención al cliente y servicios financieros).
- Transcripción de audio a texto en ventanas de hasta 30 segundos, limitación inherente a la arquitectura Whisper.
- Generación de transcripciones con puntuación y mayúsculas, según el comportamiento estándar de la familia Whisper.
- No dispone de soporte documentado de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio más allá de la transcripción ASR.
- Capacidad multilingüe limitada al inglés, ya que el ajuste se realizó únicamente sobre la configuración en-US.

## Casos de uso

- Transcripción de llamadas de atención al cliente en inglés: el modelo está ajustado específicamente sobre el dominio de MINDS-14 (consultas bancarias y de servicios), por lo que puede transcribir grabaciones de este tipo de interacciones, aunque su WER de ~0,32 limita su uso a tareas de indexación o búsqueda aproximada más que a transcripción literal.
- Prototipado rápido de pipelines ASR: con 37,76 millones de parámetros y 0,2 GB de pesos, es adecuado para validar arquitecturas de transcripción en entornos de desarrollo o en dispositivos con poca memoria antes de escalar a modelos mayores.
- Clasificación de intenciones a partir de audio: las transcripciones generadas pueden alimentar un clasificador posterior de intenciones en un flujo de atención al cliente, aprovechando la especialización del ajuste en el dominio MINDS-14.
- Experimentación académica con ajuste fino de Whisper: sirve como referencia reproducible de un fine-tuning ligero (500 pasos, lr 1e-5) sobre un dataset público, útil para estudiar dinámicas de sobreajuste en modelos ASR pequeños.
- Despliegue en entornos con recursos muy limitados: al caber en CPU y en GPUs de gama baja, puede integrarse en aplicaciones de escritorio o embebidas que requieran transcripción offline en inglés.
- Generación de datos sintéticos de bajo coste: las transcripciones pueden usarse como pseudoetiquetas para preentrenar o aumentar datasets de texto en el dominio financiero, aceptando el ruido introducido por el WER del modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| WER | MINDS-14 (en-US), split train | 0,3243 |
| WER Ortho | MINDS-14 (en-US), split train | 0,3257 |
| Loss (validación) | MINDS-14 (en-US) | 0,5796 |

Evolución durante el entrenamiento (según la model card):

| Paso | Epoca | Training Loss | Validation Loss | WER Ortho | WER |
|---|---|---|---|---|---|
| 100 | 3,57 | 0,2471 | 0,4836 | 0,3419 | 0,3404 |
| 200 | 7,14 | 0,0240 | 0,5796 | 0,3257 | 0,3243 |
| 300 | 10,71 | 0,0023 | 0,6409 | 0,3250 | 0,3249 |
| 400 | 14,29 | 0,0009 | 0,6716 | 0,3291 | 0,3288 |
| 500 | 17,86 | 0,0006 | 0,6925 | 0,3311 | 0,3307 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, LibriSpeech, Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (float32) para los 37,76 millones de parámetros; aproximadamente 0,2-0,4 GB en float16 o int8. El consumo real depende del tamaño del lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (biblioteca nativa), endpoints de Hugging Face (el tag endpoints_compatible está presente), y conversión a ONNX o CTranslate2 (faster-whisper) para inferencia optimizada; no se han publicado pesos GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para referencia, Whisper Tiny en GPU moderna suele procesar audio en tiempo real o más rápido, pero no hay mediciones específicas de este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyle19091/whisper-tiny-minds14-en-US | 37,76 M | Ventana de audio de 30 s | 0,3243 (MINDS-14 en-US) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-tiny | 37,76 M | Ventana de audio de 30 s | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado |
| openai/whisper-base | 74,4 M | Ventana de audio de 30 s | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | Ventana de audio de 30 s | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Whisper porque no se dispone de datos de benchmarks de otros modelos ASR en la información proporcionada. El ajuste fino de Kyle19091 no presenta mejoras verificadas frente al modelo base, y su WER de ~0,32 es alto para aplicaciones de transcripción precisas.

## Limitaciones y advertencias

- Sobreajuste evidente: la pérdida de entrenamiento cae a 0,0006 mientras la de validación sube a 0,6925, lo que indica que el modelo ha memorizado el conjunto de entrenamiento y su capacidad de generalización es dudosa.
- WER elevado (0,3243): aproximadamente una de cada tres palabras se transcribe incorrectamente en el conjunto de evaluación, un nivel insuficiente para la mayoría de aplicaciones de producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse solo con la configuración en-US de MINDS-14, el modelo puede tener un rendimiento deficiente con acentos no estadounidenses, ruido de fondo o dominios distintos al financiero.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en segmentos con silencio o ruido.
- Limitaciones de idioma: solo inglés; no se ha validado su comportamiento en otros idiomas ni en variantes del inglés distintas de en-US.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no obstante, el autor no proporciona documentación sobre el origen y las condiciones del dataset MINDS-14 más allá de su referencia.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, carece de documentación descriptiva ("More information needed" en la model card) y los resultados no están verificados; no se recomienda su uso en producción sin una evaluación independiente.
- Limitación de contexto de audio: la arquitectura Whisper procesa ventanas de 30 segundos, por lo que audios más largos requieren segmentación y pueden sufrir errores en las fronteras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kyle19091/whisper-tiny-minds14-en-US
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MINDS-14: https://huggingface.co/datasets/PolyAI/minds14
