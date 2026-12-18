# grizzleyyybear/elly-screening-encoders

## Resumen

El repositorio `grizzleyyybear/elly-screening-encoders` reúne los modelos que la aplicación Elly descarga para ejecutarse en el propio teléfono sin servidor: dos codificadores de voz para cribado vocal, un modelo de emoción de voz y cinco modelos de fondo de ojo (fundus) empaquetados en un único archivo TFLite. Lo publica el autor grizzleyyybear y está pensado para inferencia local con `onnxruntime` y `tflite`, con tamaños de archivo y hashes sha256 fijados por la aplicación.

El conjunto incluye un encoder de Whisper small truncado tras la capa 8 (82,4 MB), un encoder de wav2vec2-base truncado tras la capa 8 (94,6 MB), un modelo de emoción derivado de WavLM base plus con pooling de estadísticas atentivo de 4 cabezas (123,2 MB) y cinco ResNet-18 de fundus en un solo archivo float16 (22,4 MB). El tamaño total del repositorio es de 0,3 GB.

Su relevancia radica en el enfoque: modelos de cribado no diagnósticos que caben en un móvil, con cuantización int8 mixta y verificaciones explícitas frente a la ruta en precisión completa. El autor advierte que ninguno es un dispositivo médico ni ha sido validado clínicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders transformer truncados (Whisper small, wav2vec2-base), WavLM base plus con attentive statistics pooling (emoción) y ResNet-18 (fundus) |
| Parametros totales | No disponible de forma agregada; tamaños de archivo: 82,4 MB (Whisper enc8), 94,6 MB (wav2vec2 enc8), 123,2 MB (emoción), 22,4 MB (fundus) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 16 kHz; Whisper con log-mel de 80 × 3000 (30 s con padding); wav2vec2 admite longitud arbitraria; emoción con ventanas de 3 s |
| Tipos de cuantizacion | int8 dinámico per-channel en MatMul; proyecciones de salida feed-forward en fp16 almacenado con cómputo fp32; convoluciones del modelo de emoción en float (de-cuantizadas) y 89 capas MatMul int8; fundus en float16 TFLite |
| Idiomas soportados | No disponible (los encoders de voz son modelos generales de habla) |
| Licencia | per-file (MIT para Whisper y WavLM, Apache 2.0 para wav2vec2; fundus solo investigación y demostraciones) |
| Formato de pesos | ONNX (opset 17 para encoders de voz, opset 14 para emoción) y TFLite |

## Arquitectura y entrenamiento

Los dos codificadores de voz son recortes de modelos preentrenados: `whisper-small-enc8-int8mix.onnx` parte de `openai/whisper-small` y se corta tras la capa 8, devolviendo el estado oculto de esa capa promediado sobre los frames que contienen audio; `wav2vec2-base-enc8-int8mix.onnx` parte de `facebook/wav2vec2-base` y también se corta tras la capa 8, promediando el estado oculto en el tiempo. El modelo de emoción es un ajuste fino de `microsoft/wavlm-base-plus` con pooling de estadísticas atentivo de 4 cabezas que produce probabilidades para seis emociones (angry, disgust, fear, happy, neutral, sad). Los cinco modelos de fundus comparten un backbone ResNet-18 idéntico y solo difieren en las capas finales, lo que permite empaquetarlos en un único TFLite float16.

En cuanto a la cuantización, los encoders de voz usan int8 dinámico con pesos MatMul per-channel, pero conservan las proyecciones de salida feed-forward en fp16 almacenado con cómputo fp32 porque el int8 puro desplazaba demasiado las puntuaciones aguas abajo. Sobre 49 grabaciones, las puntuaciones de estos encoders quedaron a menos de 0,015 de la ruta PyTorch en precisión completa y ninguna cruzó un umbral de decisión. El modelo de emoción conserva 89 capas MatMul int8 y pasa 8 capas de convolución a float porque ONNX Runtime no puede ejecutar `ConvInteger` en CPU; frente a una copia totalmente float coincidió en la emoción principal en 18 de 19 grabaciones de prueba, con una diferencia máxima de 0,045 (el original int8 coincidía en 12 de 19). Los modelos de fundus quedan a menos de 0,003 de los checkpoints PyTorch en tres fotos de muestra.

## Capacidades

- Extracción de características de voz: el encoder de Whisper devuelve el estado oculto de la capa 8 promediado sobre los frames con audio (entrada log-mel de 80 × 3000 más `n_valid`); el de wav2vec2 devuelve el estado oculto de la capa 8 promediado en el tiempo a partir de muestras de 16 kHz normalizadas a media cero y varianza unitaria.
- Reconocimiento de emoción en voz: probabilidades para angry, disgust, fear, happy, neutral y sad sobre ventanas de 3 s de habla sin silencio, promediando hasta cuatro ventanas.
- Clasificación de imágenes de fondo de ojo: salida de 11 valores con retinopatía diabética, glaucoma, AMD, retinopatía hipertensiva y riesgo de DME (grados 0, 1 y 2).
- Procesamiento de audio en el dispositivo: inferencia local sin servidor, con `onnxruntime` y `tflite`.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes, visión general ni modo de razonamiento.

## Casos de uso

- Cribado vocal experimental en el móvil: la aplicación usa los encoders de Whisper y wav2vec2 para calcular una estimación de cribado no diagnóstica a partir de grabaciones de voz, ejecutando la inferencia localmente sin subir audio a un servidor.
- Lectura de estado de ánimo en aplicaciones de bienestar: el modelo de emoción procesa ventanas de 3 s de habla sin silencio y promedia hasta cuatro, lo que permite estimar la emoción dominante con unos 120 ms por ventana en CPU de portátil con 4 hilos.
- Demostraciones de investigación en oftalmología: los cinco modelos de fundus clasifican fotografías RGB de fondo de ojo (redimensionado a 256 en el lado corto, recorte central a 224, normalización ImageNet) para ilustrar tareas de cribado en retinopatía diabética, glaucoma, AMD, retinopatía hipertensiva y riesgo de DME.
- Integración en pipelines de aplicaciones móviles con verificación de integridad: la app fija el tamaño y el sha256 de cada archivo, lo que permite descargar y validar los modelos en el dispositivo antes de ejecutarlos.
- Extracción de embeddings de voz para tareas posteriores: los estados ocultos promediados de la capa 8 de Whisper y wav2vec2 sirven como características para clasificadores ligeros entrenados por el equipo.
- Prototipado con ONNX Runtime en CPU: los archivos ONNX con operadores estándar (opset 17 y 14) permiten ejecutar los encoders y el modelo de emoción en portátiles sin GPU para validar resultados antes de desplegar en móvil.
- Evaluación comparativa de cuantización: el repositorio documenta las diferencias frente a precisión completa (0,015 en encoders de voz, 18 de 19 en emoción, 0,003 en fundus), lo que lo hace útil como referencia para estudiar el impacto de int8 en modelos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas propias de los modelos de fundus sobre 1.601 fotos públicas no vistas en entrenamiento:

| Modelo | Resultado |
|---|---|
| Retinopatía diabética | AUC 0,77 en 738 fotos; detecta el 43 % de los casos |
| Glaucoma | AUC 0,72 en 409 fotos; detecta el 63 % de los casos |
| AMD | AUC 0,80 en 79 fotos; detecta el 84 % de los casos |
| Retinopatía hipertensiva | AUC 0,75 en 70 fotos; detecta el 36 % de los casos |
| Riesgo de DME | AUC 0,76 en 167 fotos (exudados como aproximación) |

Además, el modelo de emoción tarda unos 120 ms por ventana de 3 s en CPU de portátil con 4 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de archivo (82,4 MB, 94,6 MB, 123,2 MB y 22,4 MB) indican que todos caben holgadamente en memoria de cualquier dispositivo móvil o GPU de consumo.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU y ejecución en teléfono.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el objetivo declarado es la ejecución en el propio teléfono.
- Opciones de despliegue: ONNX Runtime (opset 17 para los encoders de voz, opset 14 para emoción) y TFLite para los modelos de fundus.
- Latencia y throughput: unos 120 ms por ventana de 3 s en el modelo de emoción sobre CPU de portátil con 4 hilos; no se reportan cifras para los encoders de voz ni para los modelos de fundus.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elly screening encoders (este repo) | Archivos de 82,4 MB, 94,6 MB, 123,2 MB y 22,4 MB | Audio 16 kHz (30 s con padding en Whisper; longitud arbitraria en wav2vec2); imagen 224 × 224 | AUC 0,72-0,80 en fundus; 0,015 de diferencia frente a fp32 en voz | per-file (MIT, Apache 2.0, solo investigación en fundus) | Hugging Face, 13 descargas |
| openai/whisper-small (encoder completo) | Modelo completo de mayor tamaño que el recorte enc8 | Log-mel de 80 × 3000 | No comparable directamente (tarea distinta) | MIT | Hugging Face |
| facebook/wav2vec2-base | Modelo completo de mayor tamaño que el recorte enc8 | Audio 16 kHz de longitud arbitraria | No comparable directamente (tarea distinta) | Apache 2.0 | Hugging Face |
| microsoft/wavlm-base-plus | Modelo base completo | Audio 16 kHz | No comparable directamente (tarea distinta) | MIT | Hugging Face |

La comparación directa con los modelos originales no es posible porque este repositorio contiene recortes de capa y cabezas específicas para cribado, no los modelos completos. No se dispone de alternativas equivalentes de cribado en móvil en la información proporcionada.

## Limitaciones y advertencias

- Ninguno de los archivos es un dispositivo médico ni ha sido validado clínicamente; no realizan diagnósticos.
- Los modelos de fundus son demostradores de investigación: mejor que el azar pero no lo bastante precisos para cribado, y sus puntuaciones no son probabilidades calibradas.
- Los modelos de fundus carecen de clase "no es una foto de fondo de ojo": dan puntuaciones aparentemente seguras para cualquier imagen, por lo que la app verifica antes que la foto sea utilizable.
- No son adecuados para fotos oculares ordinarias, ultra-widefield, red-free ni imágenes OCT.
- Los encoders de voz son modelos generales de habla usados para una estimación de cribado experimental y no diagnóstica; el modelo de emoción da una lectura de estado de ánimo experimental.
- La licencia es por archivo: Whisper bajo MIT, wav2vec2 bajo Apache 2.0 y WavLM bajo MIT; los modelos de fundus solo para investigación y demostraciones de software hasta que se documenten las licencias de sus datasets de entrenamiento.
- El modelo de emoción no puede ejecutar sus convoluciones int8 originales en CPU con ONNX Runtime, por lo que 8 capas se han pasado a float; la coincidencia con la versión float es del 18 de 19 en emoción principal.
- El recorte tras la capa 8 de Whisper y wav2vec2 reduce la representación frente a los modelos completos; el autor valida que las puntuaciones se mantienen a menos de 0,015 de la ruta PyTorch completa en 49 grabaciones, pero no se documenta el impacto en otras tareas.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones de idioma más allá de la ausencia de datos de idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grizzleyyybear/elly-screening-encoders
- Modelo base de Whisper: https://huggingface.co/openai/whisper-small
- Modelo base de wav2vec 2.0: https://huggingface.co/facebook/wav2vec2-base
- Modelo base de WavLM: https://huggingface.co/microsoft/wavlm-base-plus
- Repositorio microsoft/unilm (licencia de WavLM): https://github.com/microsoft/unilm
- Licencia del repositorio: https://huggingface.co/grizzleyyybear/elly-screening-encoders/blob/main/LICENSE
