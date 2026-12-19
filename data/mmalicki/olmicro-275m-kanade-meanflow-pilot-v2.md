# mmalicki/olmicro-275m-kanade-meanflow-pilot-v2

## Resumen

OlMicro 275M · delayed Kanade speech prediction v2 es un checkpoint de investigación desarrollado por mmalicki que combina un backbone de lenguaje OlMicro de 275 millones de parámetros (adaptado de Ai2 OlMicro 275M Base) con una cabeza temporal de generación de voz basada en representaciones Kanade a 25 Hz y modelado MeanFlow. El objetivo es evaluar hasta qué punto una cabeza temporal pequeña con acceso a la ortografía de la palabra puede mejorar la inteligibilidad del habla generada cuando el backbone de texto procesa un único paso por token BPE.

El modelo parte del checkpoint v1 (que incluía una actualización de embeddings de entrada de rango 16) y añade una ruta ortográfica que recupera hasta 16 letras ASCII y apóstrofos a partir de las cinco piezas BPE previas, junto con bloques convolucionales temporales que operan en paralelo dentro de cada palabra. El entrenamiento combina supervisión de texto (SmolTalk) con supervisión de voz (derivados Kanade de LibriTTS-R y DailyTalk), y se realizó en una única RTX 4090 con 214.485.653 parámetros entrenables.

Se trata de un experimento académico en curso ("training in progress, evaluation pending") orientado a la investigación en generación de voz acoplada a modelos de lenguaje pequeños, no a un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone OlMicro) + cabeza temporal convolucional (ConvNeXt-style) con MeanFlow y ruta ortográfica |
| Parámetros totales | 214.485.653 parámetros entrenables (según model card) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (entrenamiento en BF16 autocast con pesos FP32; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible en la ficha de Hugging Face; el modelo base Ai2 Olmicro es Apache 2.0 |
| Formato de pesos | No disponible explícitamente; requiere el código y la arquitectura base de Olmicro y el tokenizador |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone OlMicro de 275M (transformer) y le acopla una cabeza de predicción de voz. Cada estado predice el siguiente token de texto y, de forma retardada, la voz de la palabra que termina un token antes; un EOS vacía la última palabra. La voz no retroalimenta las predicciones de texto posteriores. La cabeza de duración predice entre 0 y 40 frames (hasta 1,6 s). La cabeza acústica combina estados ocultos actuales y previos con dos bloques causales estilo ConvNeXt de campo receptivo de nueve posiciones. La ruta ortográfica recupera hasta 16 letras ASCII y apóstrofos desde las cinco piezas BPE previas mediante una tabla de búsqueda congelada construida a partir de Olmicro; las letras se codifican con dos bloques convolucionales cortos y se muestrean según la posición relativa del frame. Cuatro bloques temporales adicionales ven la palabra actual y el silencio, operando en paralelo dentro de cada palabra, con un BPE de contexto derecho. No hay etiquetas G2P ni IPA separadas.

El modelado acústico usa un regresor determinista que predice el centro de cinco coordenadas FSQ normalizadas, y MeanFlow modela el doble del residuo alrededor de ese centro. La función de pérdida es 2 × MSE del centro + 2 × CE auxiliar de coordenadas FSQ + 0,45 × pérdida MeanFlow + 0,22 × CE de duración + CE de texto, con pesos 0,15 para LibriTTS-R y 0,45 para DailyTalk; el chat solo usa CE de texto. El entrenamiento se hizo en una RTX 4090 con PyTorch 2.11, BF16 autocast en el LM con pesos FP32, AdamW de 8 bits y clipping de gradiente a 1,0. Todas las capas del backbone y la cabeza de salida de texto se entrenan; la tabla de entrada original queda fija con una actualización entrenable de rango 16. Los learning rates pico son 5e-6 (backbone), 3e-6 (LM head), 1e-4 (actualización de embeddings) y 4e-4 (voz), con 200 pasos de warmup y decaimiento coseno hasta el 20 %. El ciclo de entrenamiento mezcla 7 lotes de audiolibros, 2 de diálogo y 1 de chat cada diez pasos, con 32 ejemplos de voz o 16 de chat por lote, sobre 121.734 ítems de LibriTTS-R, 19.751 turnos de DailyTalk y 6.330 intercambios de SmolTalk.

## Capacidades

- Generación de texto en inglés y continuación de texto.
- Generación de voz (speech generation) acoplada al texto mediante representaciones Kanade a 25 Hz.
- Predicción de duración por palabra (hasta 40 frames, 1,6 s).
- Ruta ortográfica que recupera grafías ASCII y apóstrofos desde piezas BPE para mejorar la inteligibilidad.
- Modo chat (con `--chat`), entrenado únicamente con pérdida de texto.
- Inferencia determinista (centro) o con corrección MeanFlow de uno o varios pasos.
- Salida de texto e IDs Kanade mediante CLI.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Investigación en síntesis de voz acoplada a LM: el modelo sirve para estudiar cómo una cabeza temporal pequeña con acceso a ortografía afecta a la inteligibilidad cuando el backbone procesa un paso por token BPE. Es su propósito declarado.
- Experimentos de modelado MeanFlow en representaciones discretas FSQ: permite comparar el regresor determinista del centro frente a la corrección MeanFlow de uno o varios pasos en un dominio de voz a 25 Hz.
- Generación de voz para frases cortas en inglés en entornos de laboratorio: útil para prototipar pipelines de texto-a-voz con representaciones Kanade y evaluar errores de pronunciación en palabras concretas.
- Evaluación de rutas ortográficas en modelos pequeños: permite medir si recuperar letras ASCII desde BPE previas mejora la inteligibilidad sin etiquetas G2P/IPA.
- Diálogo experimental en inglés: el modo chat, aunque solo entrenado con pérdida de texto, sirve para probar la coherencia de respuestas en un LM de 275M.
- Reproducción de experimentos académicos: el repositorio incluye scripts (`fetch.py`, `prepare.py`, `train.py`, `evaluate.py`, `render.py`, `dialog_check.py`) para reproducir el entrenamiento y comparar v1 frente a v2.
- Estudio de compromisos de contexto y retardos: el diseño de predicción retardada (voz de la palabra que termina un token antes, con un BPE de contexto derecho) es un caso de estudio para arquitecturas de voz con latencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Training in progress. Evaluation pending.".

## Requisitos de hardware

- Entrenamiento realizado en una única RTX 4090 con BF16 autocast en el LM y pesos FP32, AdamW de 8 bits; esto indica que el modelo cabe en una GPU de consumo de 24 GB para entrenamiento con el esquema descrito.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 214M de parámetros entrenables, la inferencia en BF16/FP16 debería ser manejable en GPUs de consumo, pero no se documenta una cifra.
- GPU recomendadas: no disponible; el único dato es el uso de RTX 4090 para entrenamiento.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. La inferencia se realiza mediante el CLI incluido (`infer.py`) con un módulo PyTorch personalizado y el código base de Olmicro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 275M · delayed Kanade speech prediction v2 | 214.485.653 entrenables | No disponible | Texto + voz Kanade 25 Hz | No disponible (base Apache 2.0) | Checkpoint de investigación en HF |
| Olmicro 275M · delayed Kanade speech prediction v1 | No disponible | No disponible | Texto + voz Kanade 25 Hz | No disponible (base Apache 2.0) | Checkpoint de investigación en HF |
| Ai2 Olmicro 275M Base | 275M (aprox.) | No disponible | LM de texto | Apache 2.0 | Público en HF |
| Kanade Tiny 25 Hz | No disponible | No disponible | Representaciones de voz Kanade | No disponible | Público en HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: la model card advierte "Expect speech errors" y "Training in progress. Evaluation pending".
- El cambio respecto a v1 modifica tanto la arquitectura como el tiempo de entrenamiento, por lo que las diferencias no pueden atribuirse a una sola variable.
- Solo soporta inglés.
- La voz no retroalimenta las predicciones de texto posteriores.
- El CLI recalcula prefijos por simplicidad, lo que puede afectar a la eficiencia en producción.
- Requiere código remoto (módulo PyTorch personalizado) y la arquitectura base de Olmicro; la model card recomienda revisar el código fijado de Ai2 antes de habilitar código remoto.
- El entrenamiento y la validación requieren acceso a los datasets de origen; solo deben cargarse cachés pickle locales de confianza.
- Licencia del checkpoint no disponible en la ficha de Hugging Face; las licencias de los datos de origen (CC BY 4.0 para LibriTTS-R, CC BY-SA 4.0 para DailyTalk, Apache 2.0 para Olmicro) imponen obligaciones de atribución y compartición que deben revisarse antes de cualquier uso derivado.
- No hay datos de benchmarks, latencia, throughput ni cuantizaciones de inferencia publicados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero propios de un LM de 275M entrenado con datos mixtos de audiolibros, diálogo y chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot-v2
- Checkpoint v1: https://huggingface.co/mmalicki/olmicro-275m-kanade-meanflow-pilot/tree/45adb9a828c4cce8ed3424e0ff1946e28dd1291f
- Modelo base Ai2 Olmicro 275M Base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset LibriTTS-R Kanade 25 Hz clean 200h: https://huggingface.co/datasets/mmalicki/libritts-r-kanade-25hz-clean-200h
- Dataset DailyTalk Kanade 25 Hz clean: https://huggingface.co/datasets/mmalicki/dailytalk-kanade-25hz-clean
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Kanade Clean 25 Hz: https://huggingface.co/frothywater/kanade-25hz-clean
- Kanade Tiny 25 Hz: https://huggingface.co/mmalicki/kanade-tiny-25hz
- Paper MeanFlow: https://arxiv.org/abs/2505.13447
- LibriTTS-R (Koizumi et al.): https://www.openslr.org/141/
