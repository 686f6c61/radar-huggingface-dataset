# Elijaht-dev/dis-atlas-openwakeword

## Resumen

Dis Atlas es un clasificador de palabra de activación (wake word) en francés (`fr-FR`) para la frase "Dis Atlas", desarrollado por Elijaht-dev y publicado bajo licencia Apache-2.0. Está construido para el ecosistema openWakeWord de David Scripka y para EchoMuse, la plataforma que permite inferencia en dispositivos Amazon Echo con ARM de 32 bits, así como para Home Assistant Assist. El modelo resuelve el problema de la detección de palabra de activación en francés de forma local y con baja tasa de falsos positivos, algo poco cubierto por los modelos preentrenados estándar de openWakeWord, orientados al inglés.

Técnicamente es una red neuronal densa pequeña (`dnn/64x1`) con 102.849 parámetros, exportada a ONNX (opset 13, ir_version 7) con un tamaño de fichero de 521,2 KB, que incluye 32 plantillas DTW `echomuse.wakeend.v1` embebidas como metadatos. La entrada es un tensor `[1, 16, 96]` float32 de embeddings de openWakeWord y la salida es `[1, 1]` float32, con una paridad máxima absoluta de 1,8e-6 entre PyTorch y ONNX en CPU.

Su relevancia radica en que combina un tamaño mínimo (apto para dispositivos con recursos muy limitados), una tasa de activaciones falsas de 0,18 eventos por hora en 11,3 horas de validación continua con umbral 0,80, y cero disparos en pruebas nocturnas de silencio y ruido (2.106 ventanas). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB según la información de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa `dnn/64x1` (LayerNorm + ReLU, sin Dropout) |
| Parametros totales | 102.849 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador por ventana de embeddings `[1, 16, 96]`, no un modelo de contexto) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Francés (`fr-FR`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 13, ir_version 7); 521,2 KB (`521.167` bytes) |
| Entrada / salida | `[1, 16, 96]` float32 -> `[1, 1]` float32 |
| Libreria | openwakeword |
| Pipeline | audio-classification |
| SHA-256 de `dis_atlas.onnx` | `d911594bf8a69adb7f0aec23fdbd1c684a66f062c4fd2ccadde3746ed1d0b5b1` |
| Metadatos EchoMuse | `wake_word`, `target_phrases`, `language=fr-FR`, `recommended_threshold=0.8`, 32 plantillas `echomuse.wakeend.v1` |

## Arquitectura y entrenamiento

El modelo es una red densa de 102.849 parámetros con normalización LayerNorm y activación ReLU, sin Dropout, que opera sobre embeddings de openWakeWord. Recibe ventanas de 16 frames de 96 dimensiones y produce una puntuación escalar de activación. Se exporta a ONNX con opset 13 e ir_version 7, y la paridad entre la implementación PyTorch y la de ONNX en CPU tiene una diferencia absoluta máxima de 1,8e-6. Además del fichero ONNX, se embeben 32 plantillas DTW `echomuse.wakeend.v1` que permiten la verificación de la frase activada en EchoMuse.

El entrenamiento se basa en datos de voz sintética generada con voces francesas diversas: TTS Mistral Voxtral condicionado en voces de referencia de `google/fleurs` `fr_fr`, junto con voces limpias de Piper en francés, cubriendo tanto ritmo TTS normal como cadencia conversacional natural (estiramiento temporal con `ffmpeg atempo`), y negativos franceses fonéticamente confundibles. La aumentación acústica y los negativos duros incluyen respuestas de impulso de sala MIT RIR, ruido de fondo de AudioSet y FMA con SNR de +3 dB a +20 dB, características negativas de openWakeWord de ACAV100M (2.000 horas), extractos de habla real francesa de `google/fleurs` `fr_fr` y flujos continuos específicos de noche y silencio. Los lotes positivos mezclan aproximadamente un 9% de clips aumentados (`6/64` por lote) de un hablante masculino francés real con el conjunto sintético multihablante; no se incluyen grabaciones personales sin procesar en el repositorio y las 32 plantillas embebidas se generaron exclusivamente a partir de clips sintéticos.

## Capacidades

- Detección de palabra de activación en francés para la frase "Dis Atlas" (`fr-FR`), con salida de puntuación escalar por ventana.
- Clasificación de audio mediante embeddings de openWakeWord (`[1, 16, 96]` -> `[1, 1]`).
- Integración con openWakeWord en Python mediante `Model(wakeword_models=["dis_atlas.onnx"], inference_framework="onnx")`.
- Integración con EchoMuse y Home Assistant Assist, incluyendo inferencia en dispositivo en Amazon Echo con ARM de 32 bits (`emOS`).
- Verificación de frase activada mediante las 32 plantillas DTW `echomuse.wakeend.v1` embebidas.
- Umbral configurable: valor por defecto 0,80, y senal recomendada de 0,70 a 0,75 en EchoMuse.
- Funcionamiento local sin conexión, con enfriamiento (cooldown) en EchoMuse de 19 frames (1,52 s).
- Soporte de detección como palabra de activación primaria o secundaria en EchoMuse.
- No es un modelo generativo: no hay generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Asistente de voz en francés con Home Assistant Assist: el modelo se engrana como wake word "Dis Atlas" en EchoMuse y activa el pipeline de asistencia cuando la puntuación supera el umbral configurado (0,70-0,75 recomendado), con 0,18 eventos/hora de activaciones falsas en validación continua de 11,3 horas.
- Detección en dispositivo en Amazon Echo Dot: gracias a sus 102.849 parámetros y 521,2 KB en ONNX, puede ejecutarse en ARM de 32 bits con EchoMuse (`emOS`), reduciendo la dependencia de la nube; el autor reporta 0 falsos disparos en pruebas nocturnas y diurnas.
- Automatización doméstica multilingüe en hogares francófonos: al ser un clasificador nativo en `fr-FR`, permite disponer de una wake word francesa en instalaciones donde los modelos estándar de openWakeWord están orientados al inglés.
- Control de dispositivos por voz en entornos con ruido: la aumentación con ruido AudioSet y FMA (+3 dB a +20 dB SNR) y los negativos de ACAV100M (2.000 h) lo hacen apto para activaciones en salones con TV o música de fondo.
- Evaluación de pipelines de voz locales en investigación: el repositorio incluye `dis_atlas_report.json` con las métricas crudas, útil para reproducir umbrales y comparar con otros clasificadores de wake word.
- Sistema de activación secundaria en asistentes de voz existentes: puede seleccionarse como wake word secundaria en EchoMuse, de modo que conviva con otra palabra de activación sin reentrenar el backend.
- Integración en scripts Python con openWakeWord: permite alimentar bloques PCM mono de 16 kHz y 16 bits (1.280 muestras = 80 ms) y obtener la predicción de "dis_atlas" para prototipos de asistentes.
- Despliegue en micrófonos de bajo consumo: el tamaño reducido (521,2 KB) y la ausencia de dependencias pesadas facilitan su uso en dispositivos embebidos que no pueden cargar modelos de wake word más grandes.

## Benchmarks y rendimiento

Resultados de evaluación publicados en `dis_atlas_report.json`:

| Benchmark | Umbral 0.80 (por defecto) | Umbral 0.50 | Notas |
|---|---|---|---|
| Validación continua de negativos (11,3 h de TV, música y habla) | 0,18 eventos/h (2 eventos) | 1,33 eventos/h | Cooldown en EchoMuse: 19 frames (1,52 s) |
| Prueba continua de noche / silencio (2.106 ventanas) | 0 disparos (máx. 0,00255, p99 0,00143) | 0 disparos | Cero digital, siseo de micrófono, ruido rosa, zumbido de 50/100 Hz y clics |
| Voces TTS francesas no vistas, ritmo original (150 clips) | 80,0% de recall | 84,7% de recall | Voces francesas reservadas |
| Voces TTS francesas no vistas, ritmo natural (150 clips) | 79,3% de recall | 81,3% de recall | Estirado temporal con `ffmpeg atempo` a cadencia humana |
| Frases confundibles en francés y habla real (200 clips) | 2,0% de falsos positivos (4/200) | 2,0% de falsos positivos | Incluye habla humana de `google/fleurs` `fr_fr` |
| Grabaciones reales reservadas (4 clips, 1 hablante) | 50,0% | 75,0% | Puntuaciones individuales: 0,751; 0,099; 0,881; 0,826 |

Prueba en dispositivo real: Echo Dot con EchoMuse (`emOS` 32 bits, sensibilidad 0,75) con varios hablantes, con 0 falsos disparos reportados en uso nocturno y diurno. No se publican resultados de benchmarks convencionales como MMLU, HumanEval o GSM8K, dado que el modelo no es generativo ni de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX ocupa 521,2 KB en float32; con 102.849 parámetros, la huella en memoria es del orden de unos pocos megabytes, por lo que cabe en práctica cualquier entorno, incluido ARM de 32 bits.
- GPU recomendadas: no se requieren; el autor valida la paridad PyTorch/ONNX en CPU. Cualquier GPU, incluida una RTX 4090 o superiores, es sobredimensionada para esta tarea.
- Cabe en GPU de consumo: sí, sin restricciones relevantes; también en CPU y en hardware embebido.
- Despliegue: openWakeWord (Python, `inference_framework="onnx"`), EchoMuse con inferencia en dispositivo en Amazon Echo (`emOS` 32 bits) y Home Assistant Assist. No se documenta despliegue específico en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el cooldown en EchoMuse es de 19 frames (1,52 s), y las ventanas de entrada son bloques PCM de 80 ms (1.280 muestras a 16 kHz).
- Requisito de entrada: audio PCM mono de 16 kHz y 16 bits.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de wake word en francés en la información proporcionada. La siguiente tabla recoge únicamente las características de este modelo frente a referencias genéricas mencionadas en el repositorio:

| Modelo | Parámetros | Contexto / ventana | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dis Atlas (Elijaht-dev) | 102.849 | Ventana de embeddings `[1, 16, 96]` | 80,0% recall en TTS FR no visto; 0,18 eventos/h en negativos continuos (umbral 0,80) | Apache-2.0 | ONNX en Hugging Face |
| openWakeWord (modelos estándar de David Scripka) | No disponible | Ventana de embeddings openWakeWord | No disponible | No disponible | Repositorio openWakeWord |
| Alternativas de wake word en francés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de hablante: los lotes positivos mezclan aproximadamente un 9% de clips aumentados (`6/64` por lote) de un único hablante masculino francés real con el conjunto sintético multihablante, lo que puede sesgar la detección hacia ciertas voces.
- Recall moderado en habla real reservada: 50,0% con umbral 0,80 y 75,0% con umbral 0,50 en 4 clips de un solo hablante; las puntuaciones individuales varían de 0,099 a 0,881, lo que indica sensibilidad a la variabilidad de la voz.
- Recall inferior al 85% en voces TTS francesas no vistas (80,0% y 79,3% con umbral 0,80), lo que puede provocar activaciones fallidas con voces fuera de la distribución de entrenamiento; el autor recomienda umbrales de 0,65 a 0,75 para esas voces.
- Falsos positivos de 2,0% (4/200) en frases confundibles en francés y habla real; con umbral 0,50 la tasa de eventos en negativos continuos sube a 1,33 eventos/h.
- Dependencia de la infraestructura openWakeWord: el modelo consume embeddings de openWakeWord, no audio crudo, por lo que el rendimiento depende del extractor de características del pipeline.
- Cobertura lingüística limitada al francés (`fr-FR`); no se documenta soporte de otras lenguas ni de code-switching.
- Problema conocido de EchoMuse al sobrescribir un `dis_atlas.onnx` existente: los pesos nuevos pueden no cargarse en RAM hasta alternar la detección de wake word entre "On this Echo" y "On the controller" o reiniciar el Echo (issue wilbowes/EchoMuse#1444).
- El repositorio no contiene grabaciones personales sin procesar y las 32 plantillas DTW se generaron solo con clips sintéticos; esto limita la variedad acústica real de las plantillas.
- Licencia Apache-2.0 en los pesos, pero los conjuntos auxiliares usados en entrenamiento tienen sus propias licencias (`google/fleurs` CC-BY-4.0, AudioSet, FMA, ACAV100M, MIT RIR), que conviene revisar para redistribuciones o usos comerciales concretos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa acumulada.

## Enlaces

- Hugging Face: https://huggingface.co/Elijaht-dev/dis-atlas-openwakeword
- openWakeWord: https://github.com/dscripka/openWakeWord
- EchoMuse: https://github.com/wilbowes/EchoMuse
- Issue de EchoMuse sobre recarga de modelos custom: https://github.com/wilbowes/EchoMuse/issues/1444
- Fichero de métricas: `dis_atlas_report.json` (en el repositorio de Hugging Face)
- Fichero de pesos: `dis_atlas.onnx` (en el repositorio de Hugging Face)
