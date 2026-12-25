# Elijaht-dev/dis-atlas-openwakeword

## Resumen

Dis Atlas es un modelo de deteccion de palabra de activacion (wake word) para frances de Francia (`fr-FR`), creado por Elijaht-dev. Es un clasificador de audio compacto pensado para el ecosistema openWakeWord y su uso en EchoMuse (incluida la inferencia local en dispositivos Amazon Echo con ARM de 32 bits) y en Home Assistant Assist.

Tecnicamente no es un modelo de lenguaje: es un clasificador DNN de 102.849 parametros que recibe embeddings de openWakeWord con forma `[1, 16, 96]` en `float32` y devuelve una puntuacion de activacion `[1, 1]`. Se distribuye en un unico fichero ONNX de 521,2 KB (opset 13, ir_version 7) que incluye 32 plantillas `echomuse.wakeend.v1` de DTW para la deteccion en dispositivo.

Su relevancia es practica: el soporte de wake words en frances en openWakeWord es escaso y este modelo aporta una evaluacion publica detallada (falsos positivos en horas de audio continuo, pruebas de silencio y ruido, y recall sobre voces TTS no vistas), ademas de una licencia Apache-2.0 permisiva y un tamano que permite ejecutarlo en microcontroladores y altavoces inteligentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DNN `64x1` con LayerNorm y ReLU, sin Dropout |
| Parametros totales | 102.849 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como ventana de texto; la entrada es una matriz de embeddings `[1, 16, 96]` de openWakeWord |
| Tipos de cuantizacion | No disponible (se distribuye en `float32` ONNX) |
| Idiomas soportados | Frances (`fr-FR`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 13, ir_version 7); tamano de fichero 521.167 bytes |
| Entrada / salida | `[1, 16, 96]` float32 a `[1, 1]` float32 |
| Paridad PyTorch vs ONNX en CPU | Diferencia absoluta maxima de 1,8e-6 |
| SHA-256 (`dis_atlas.onnx`) | `d911594bf8a69adb7f0aec23fdbd1c684a66f062c4fd2ccadde3746ed1d0b5b1` |
| Umbral recomendado por el modelo | 0,80 (por defecto); 0,70-0,75 en EchoMuse |
| Metadatos EchoMuse | `wake_word`, `target_phrases`, `language=fr-FR`, umbral recomendado 0,8 y 32 plantillas DTW `echomuse.wakeend.v1` |

## Arquitectura y entrenamiento

El modelo es una red neuronal densa pequena (`dnn/64x1`) con LayerNorm y activacion ReLU y sin Dropout, que opera sobre los embeddings acusticos producidos por el pipeline de openWakeWord. No procesa audio crudo directamente: el consumidor debe alimentarlo con los embeddings `[1, 16, 96]` generados por openWakeWord, o bien invocar directamente `dis_atlas.onnx` desde EchoMuse, que gestiona el pipeline en dispositivo.

El entrenamiento se apoyo en datos sinteticos de voz francesa generados con TTS (Voxtral de Mistral condicionado en voces de referencia de `google/fleurs` `fr_fr`, y voces francesas limpias de Piper), cubriendo tanto el ritmo TTS normal como la cadencia conversacional humana mediante `ffmpeg atempo`, e incluyendo negativos foneticamente confundibles en frances. Antes del entrenamiento se aplico aumento acustico con respuestas de impulso de sala de MIT, ruido de fondo de AudioSet y FMA entre +3 dB y +20 dB de SNR, features negativas de openWakeWord de ACAV100M (2.000 horas), extractos de habla francesa real de `google/fleurs` `fr_fr` y flujos continuos especificos de nocturnidad y silencio.

Una advertencia relevante de la model card: los lotes positivos mezclan aproximadamente un 9% de clips aumentados (6 de 64 por lote) procedentes de un unico hablante masculino frances real junto al dataset sintetico multi-locutor. No se incluyen grabaciones personales crudas en el repositorio y las 32 plantillas `echomuse.wakeend.v1` se generaron exclusivamente con clips sinteticos.

## Capacidades

- Deteccion de palabra de activacion puntual: reconoce la frase "Dis Atlas" en frances de Francia y devuelve una puntuacion continua de activacion.
- Integracion nativa con openWakeWord mediante el framework de inferencia ONNX, alimentandolo con tramas PCM de 16 kHz, 16 bits, mono (1280 muestras = 80 ms).
- Integracion con EchoMuse en Home Assistant, incluida la inferencia local en Amazon Echo con ARM de 32 bits (`emOS`), donde el modelo se despliega con su fichero ONNX y los metadatos embebidos.
- Plantillas DTW `echomuse.wakeend.v1` incorporadas (32 plantillas) para el mecanismo de verificacion de la activacion en dispositivo.
- Robustez frente a ruido y silencio: sin activaciones en la prueba de silencio y ruido de 2.106 ventanas, y 0,18 eventos/hora en la validacion negativa continua de 11,3 horas.
- Ajuste fino de la sensibilidad mediante umbral, de modo que el integrador puede priorizar precision (0,80) o sensibilidad (0,65-0,75) segun el caso.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un clasificador de audio.

## Casos de uso

- Asistente de voz en Home Assistant: cargar `dis_atlas.onnx` como modelo de wake word personalizado en Ajustes -> Configuracion -> 02 Wake word, seleccionarlo como activador principal o secundario y fijar la sensibilidad en 0,75; el modelo esta pensado precisamente para este flujo.
- Activacion local en Amazon Echo con EchoMuse: subir el ONNX al controlador, pulsar "Update assets" para distribuir el modelo y ejecutar la deteccion en dispositivo en ARM de 32 bits, con el umbral recomendado de 0,75 validado en uso real.
- Prototipado de asistentes de voz en frances en Python: usar `openwakeword.model.Model` con `inference_framework="onnx"` y alimentar tramas de 1280 muestras para obtener una puntuacion por trama, adecuado para unidades de escritorio, Raspberry Pi o entornos de investigacion.
- Control de domotica por voz en escenarios nocturnos: la ausencia de activaciones en la prueba de silencio de 2.106 ventanas (maxima 0,00255, p99 0,00143) lo hace apto para dispositivos siempre activos en habitaciones donde el ruido de fondo es hiss de microfono, hum de 50/100 Hz o clics.
- Aplicaciones embebidas con restricciones de memoria: el fichero ONNX de 521 KB y 102.849 parametros permiten empotrarlo en dispositivos con RAM y almacenamiento limitados, sin necesidad de GPU ni cuantizacion adicional.
- Deteccion de activacion en entornos con voz sintetica o TTS: con un recall medido del 80,0% sobre 150 clips de voces TTS francesas no vistas, es util en pruebas automatizadas de pipelines de voz y en asistentes que hablan con voces sinteticas.
- Investigacion sobre falsos positivos en wake words en frances: los datos publicados (2,0% de falsos positivos en 200 clips de frases confundibles y habla real, 0,18 eventos/hora en 11,3 h continuas) sirven como linea base para comparar variantes de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Umbral 0,80 (por defecto) | Umbral 0,50 | Notas |
|---|---|---|---|
| Validacion negativa continua (11,3 h de TV, musica y habla) | 0,18 eventos/h (2 eventos) | 1,33 eventos/h | Cooldown de EchoMuse: 19 tramas (1,52 s) |
| Prueba continua nocturna / silencio (2.106 ventanas) | 0 activaciones (max 0,00255, p99 0,00143) | 0 activaciones | Cero digital, hiss de microfono, ruido rosa, hum de 50/100 Hz, clics |
| Voces TTS francesas no vistas, ritmo original (150 clips) | 80,0% de recall | 84,7% de recall | Voces francesas reservadas para evaluacion |
| Voces TTS francesas no vistas, ritmo natural frances (150 clips) | 79,3% de recall | 81,3% de recall | Reestriadas con `ffmpeg atempo` a cadencia humana |
| Frases confundibles en frances y habla real (200 clips) | 2,0% falsos positivos (4/200) | 2,0% falsos positivos | Incluye habla humana de `google/fleurs` `fr_fr` |
| Grabaciones reales reservadas (4 clips no vistos, 1 locutor) | 50,0% | 75,0% | Puntuaciones individuales: 0,751, 0,099, 0,881, 0,826 |

Ademas, la model card reporta una prueba en dispositivo sobre un Echo Dot con EchoMuse (`emOS` de 32 bits, sensibilidad 0,75) con varios locutores y 0 falsas activaciones observadas en uso nocturno y diurno.

## Requisitos de hardware

- VRAM para inferencia: no disponible como requisito de GPU; el modelo es un ONNX de 521 KB y 102.849 parametros que se ejecuta en CPU sin problema.
- GPU recomendadas: no necesita GPU; funciona en CPU x86 y en ARM de 32 bits (Amazon Echo con EchoMuse).
- Compatibilidad con GPU de consumo: cabe en cualquier GPU, e incluso no es necesaria; la ejecucion habitual es en CPU o en dispositivo embebido.
- Opciones de despliegue: openWakeWord con `inference_framework="onnx"`, EchoMuse (incluida la inferencia en dispositivo en Echos), y cualquier runtime compatible con ONNX opset 13 / ir_version 7.
- Latencia y throughput: no disponibles de forma explicita; la model card solo indica que la inferencia en dispositivo en Echo se valido en uso real y que el cooldown de EchoMuse es de 19 tramas (1,52 s).
- Alimentacion de audio: tramas de 1280 muestras a 16 kHz, 16 bits, mono (80 ms por trama).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dis Atlas (`Elijaht-dev/dis-atlas-openwakeword`) | Clasificador de wake word para frances `fr-FR`, ONNX | 102.849 | Embeddings `[1, 16, 96]` de openWakeWord | Apache-2.0 | Fichero ONNX en Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Modelos de wake word oficiales de openWakeWord | Clasificadores de wake word en ingles | No disponible | Embeddings de openWakeWord | No disponible en la informacion | Incluidos en el repositorio `dscripka/openWakeWord` |
| Otros modelos de wake word personalizados para EchoMuse | Clasificadores de wake word | No disponible | Embeddings de openWakeWord con metadatos `echomuse.wakeend.v1` | No disponible en la informacion | Distribuidos por la comunidad de EchoMuse |

No se dispone en la informacion proporcionada de cifras de parametros, contexto ni rendimiento de los modelos alternativos que permitan una comparacion cuantitativa directa; la diferenciacion principal de Dis Atlas es el idioma objetivo (frances `fr-FR`) y la publicacion de metricas detalladas de falsos positivos y recall.

## Limitaciones y advertencias

- Sesgo de locutor: los lotes positivos de entrenamiento incluyen aproximadamente un 9% de clips aumentados de un unico hablante masculino frances real; el rendimiento puede degradarse con voces que se alejen de la distribucion de entrenamiento.
- Recall limitado en grabaciones reales: en las 4 grabaciones reales no vistas de un solo locutor el recall fue del 50,0% con umbral 0,80 (75,0% con 0,50), con una puntuacion individual tan baja como 0,099.
- Dependencia del pipeline: el modelo no procesa audio crudo; requiere los embeddings de openWakeWord o el pipeline gestionado por EchoMuse, por lo que no es portable a otro marco sin ese preprocesado.
- Riesgo de falsos positivos en audio continuo: 0,18 eventos/hora con umbral 0,80 y 1,33 eventos/hora con umbral 0,50 en la validacion negativa de 11,3 h; bajar el umbral para ganar sensibilidad incrementa las activaciones espurias.
- Alcance de idioma: exclusivamente frances `fr-FR`; no se ha evaluado en otros idiomas ni en variantes regionales del frances.
- Caveat operativo en EchoMuse: si se sobrescribe un `dis_atlas.onnx` ya instalado con el mismo nombre de fichero, hay que cambiar temporalmente "Wake word detection" de "On this Echo" a "On the controller" y volver, o reiniciar el Echo, para que los nuevos pesos se carguen en RAM (incidencia wilbowes/EchoMuse#1444).
- Licencia: los pesos se distribuyen bajo Apache-2.0, permisiva para uso comercial; los datasets auxiliares de entrenamiento tienen sus propias licencias (`google/fleurs` es CC-BY-4.0, y AudioSet, FMA, MIT RIR y ACAV100M tienen condiciones propias), aunque no se redistribuyen en el repositorio.
- Madurez del modelo: el repositorio registra 0 descargas y 0 likes, y el modelo es de creacion reciente, por lo que la validacion comunitaria es practicamente inexistente; las pruebas en dispositivo reportadas provienen solo del autor y de un unico Echo Dot.
- Sin cuantizaciones alternativas publicadas: solo se ofrece el ONNX en `float32`; no hay versiones int8 u otras para reducir aun mas el coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elijaht-dev/dis-atlas-openwakeword
- openWakeWord (David Scripka): https://github.com/dscripka/openWakeWord
- EchoMuse (wilbowes): https://github.com/wilbowes/EchoMuse
- Incidencia de recarga de modelos personalizados en EchoMuse: https://github.com/wilbowes/EchoMuse/issues/1444
- Metricas completas del modelo: `dis_atlas_report.json` en el repositorio del modelo
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
