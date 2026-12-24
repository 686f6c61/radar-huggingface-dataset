# CullPen/Qwen3.5-2B-Audio

## Resumen

Qwen3.5-2B-Audio es una modificación de investigación, no oficial, del modelo base Qwen/Qwen3.5-2B realizada por el usuario CullPen. Integra en un único checkpoint de 2.340 millones de parámetros (2,33 mil millones más búferes fijos y tablas de proyección) capacidades de reconocimiento de voz y sonido ambiental junto con las capacidades nativas de imagen y vídeo de Qwen3.5-2B. El resultado es un modelo multimodal que acepta audio, imagen, vídeo o combinaciones de los tres junto con una pregunta en texto y genera una respuesta textual.

La relevancia de esta ficha es metodológica: el autor declara explícitamente que no se ha realizado ningún entrenamiento nuevo. Las capacidades de audio añadidas provienen de capas ya entrenadas de FastConformer (voz) y YAMNet (sonido ambiental), que se incorporan al forward pass mediante proyecciones fijas hacia el espacio de embeddings de Qwen. No hay preentrenamiento multimodal conjunto, por lo que el modelo es un experimento de composición de módulos en lugar de un modelo multimodal entrenado de extremo a extremo.

El pipeline declarado es `audio-text-to-text`, el idioma soportado es únicamente inglés, la licencia es dual Apache-2.0 y CC-BY-4.0, y el estado del repositorio indica `inference: false` en la model card, lo que implica que la inferencia requiere cargar el código remoto (`trust_remote_code=True`) y revisar los ficheros Python incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (decoder de texto y visión) con codificadores externos congelados: FastConformer para voz y YAMNet para sonido ambiental; proyecciones fijas al espacio de embeddings de Qwen |
| Parámetros totales | 2.340.060.083 (según metadatos del Hub); 2,33 mil millones según la model card, más búferes fijos y tablas de proyección |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el ejemplo usa `dtype="auto"`); no se documentan cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Dual: Apache-2.0 y CC-BY-4.0 (`apache-2.0-and-cc-by-4.0`), con NOTICE en el repositorio |
| Formato de pesos | Safetensors (dos ficheros de pesos, ambos del mismo modelo); tamaño del repo 4,9 GB |

## Arquitectura y entrenamiento

El modelo combina cuatro componentes en un único decoder de Qwen. Primero, un codificador FastConformer (procedente de `nvidia/stt_en_fastconformer_ctc_large`) produce probabilidades sobre piezas de habla en inglés; el modelo conserva los pasos no en blanco más probables y proyecta sus distribuciones completas al espacio de embeddings de Qwen mediante anclas de subposición fijas, sin decodificar nunca una cadena de transcripción intermedia. Segundo, una vía basada en YAMNet analiza ventanas cortas solapadas y forma mezclas sobre 521 clases de sonido, proyectadas mediante embeddings fijos de los nombres de clase. Tercero, las capas visuales propias de Qwen procesan imágenes y vídeo, y cuando hay banda sonora los vectores acústicos siguen a los pares de fotogramas correspondientes en la entrada del decoder. Cuarto, un único decoder de Qwen genera la respuesta.

Modos experimentales documentados: `levels` usa mediciones espectrales y de amplitud con los embeddings propios de Qwen; `focus` y `match` usan la potencia del sonido para enfatizar características visuales y saltan los codificadores de sonido preentrenados; `speech` y `events` aíslan cada vía acústica. El procesador acepta muestras de audio mono a 16 kHz normalizadas en float de hasta 120 segundos, una imagen PIL o un array RGB `[H, W, 3]`, y fotogramas de vídeo RGB `[T, H, W, 3]` muestreados uniformemente con `duration` explícita y hasta 16 pares temporales (8 por defecto). El autor indica que no hubo entrenamiento nuevo ni preentrenamiento multimodal conjunto, y no se documentan RLHF, DPO ni composición de dataset.

## Capacidades

- Generación de texto condicionada a audio, imagen, vídeo o combinaciones de los tres en una misma consulta.
- Reconocimiento de voz en inglés mediante FastConformer, sin servicio de transcripción externo ni clave de API.
- Reconocimiento de sonido ambiental limitado al vocabulario de 521 clases de YAMNet.
- Comprensión de imagen y vídeo heredada de Qwen3.5-2B.
- Correlación entre banda sonora y fotogramas: preguntas del tipo "¿qué color había en pantalla cuando alguien habló?".
- Modos `focus` y `match` para localizar eventos sonoros destacados en vídeo y comparar una imagen de referencia con un vídeo.
- Modo `levels` para mediciones espectrales y de amplitud.
- El procesador maneja una sola pregunta a la vez y construye internamente el prompt de chat.
- No soporta tool calling, function calling ni comportamiento de agentes según la documentación disponible.

## Casos de uso

- Preguntas sobre mezclas de audio, imagen y vídeo: consultas del tipo "¿qué objeto de la imagen aparece en el vídeo?" en las que el modelo compara una referencia visual con fotogramas, útil para tareas de verificación multimodal.
- Análisis de vídeos con banda sonora: localización de eventos sonoros destacados mediante los modos `focus` y `match`, por ejemplo segmentos donde se produce un beep o un ruido intenso.
- Reconocimiento de voz en inglés embarcado: transcripción implícita y preguntas sobre el contenido hablado, sin depender de un servicio externo, útil para prototipos de búsqueda sobre grabaciones.
- Clasificación de sonido ambiental: identificación de eventos dentro de las 521 clases de YAMNet en grabaciones de 120 segundos o menos.
- Caracterización acústica cuantitativa: con el modo `levels` se pueden plantear preguntas sobre si una señal aumenta o disminuye de frecuencia, aplicable a diagnósticos sencillos de señales.
- Investigación sobre fusión de modalidades: el diseño con codificadores congelados y proyecciones fijas sirve como línea base reproducible para comparar arquitecturas de audio integrado.
- Demostraciones locales y auditorías de código: el repositorio incluye `demo.py` con entradas sintéticas autocontenidas, adecuado para validar el entorno antes de exponer el modelo a datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita únicamente verificaciones cualitativas: la carga del checkpoint sin pesos ausentes ni inesperados, la respuesta "pineapple" ante una pregunta sobre una palabra secreta en una frase sintética, y aciertos empíricos (`blue` y `red`) en dos pruebas con escenas roja y azul idénticas en las que solo se desplaza el beep.

## Requisitos de hardware

- Tamaño total del repositorio: 4,9 GB; el modelo tiene 2.340.060.083 parámetros, lo que en float32 equivale a unos 9,4 GB de pesos y en bfloat16 a unos 4,7 GB.
- VRAM estimada para inferencia: no disponible de forma oficial. Como orientación conservadora, en bfloat16 se necesitan alrededor de 5 a 6 GB de VRAM más la memoria de activaciones y del procesador multimodal.
- GPU recomendadas: el ejemplo oficial usa CUDA si está disponible y CPU en caso contrario; el autor advierte de que la generación puede ser lenta en máquinas pequeñas de CPU.
- Cabe en GPU de consumo: no hay confirmación oficial, pero por tamaño de pesos (2,33 B en bfloat16) es compatible con tarjetas de 8 GB o más; no disponible la lista exacta de tarjetas probadas.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, ambas con `trust_remote_code=True`; script `demo.py` local; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que en CPU pequeña la generación puede ser lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CullPen/Qwen3.5-2B-Audio | 2,34 B | No disponible | Texto, imagen, vídeo, audio | Apache-2.0 y CC-BY-4.0 | Hub, `trust_remote_code=True`, `inference: false` |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | Texto, imagen, vídeo (sin audio añadido) | No disponible | Hub |
| nvidia/stt_en_fastconformer_ctc_large | No disponible | No disponible | Voz a texto en inglés | No disponible | Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una versión no oficial y de investigación; no cuenta con el respaldo del equipo de Qwen.
- No se realizó entrenamiento nuevo ni preentrenamiento multimodal conjunto: la integración de audio depende de módulos congelados y proyecciones fijas, lo que previsiblemente limita la precisión en comparación con modelos entrenados de extremo a extremo.
- La vía de voz es exclusivamente para inglés; no hay soporte multilingüe documentado.
- El reconocimiento de sonido ambiental está acotado al vocabulario de 521 clases de YAMNet, lo que restringe lo que el modelo puede identificar.
- La vía de voz es una representación alineada al lenguaje y puede descartar el tono de voz y otros matices prosódicos.
- Los modos `focus` y `match` detectan eventos sonoros por potencia pero no identifican las palabras pronunciadas durante esos eventos.
- El audio debe ser mono a 16 kHz normalizado en float y de 120 segundos como máximo; el procesador admite una sola pregunta por llamada.
- Riesgo de alucinación no documentado oficialmente: no hay benchmarks publicados que lo cuantifiquen.
- La carga requiere `trust_remote_code=True` y ejecutar código Python del repositorio; el autor recomienda revisarlo y fijar un commit auditado con `revision`.
- Licencia dual Apache-2.0 y CC-BY-4.0: deben cumplirse ambas condiciones, y el fichero NOTICE del repositorio contiene el detalle de atribución.
- El repositorio está marcado con `inference: false` y tiene un número muy bajo de descargas (0) y likes (1), lo que indica ausencia de validación comunitaria.
- Para vídeo con banda sonora, el audio decodificado debe pasarse por separado como argumento `audio` cuando se envían fotogramas como arrays.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CullPen/Qwen3.5-2B-Audio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo de voz base: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- Fichero NOTICE con la licencia: https://huggingface.co/CullPen/Qwen3.5-2B-Audio/blob/main/NOTICE
