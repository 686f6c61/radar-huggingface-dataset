# musahyderr/lang-id-voxlingua107-ecapa-gguf

## Resumen

`musahyderr/lang-id-voxlingua107-ecapa-gguf` es una conversión al formato GGUF del modelo de identificación de idioma hablado `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por SpeechBrain. El modelo resuelve una tarea concreta: dada una señal de audio de voz, determinar en cuál de 107 idiomas se está hablando. No genera texto ni traduce; es un clasificador de audio.

La arquitectura subyacente es ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una red neuronal convolucional con atención sobre embeddings de hablante, adaptada aquí a la clasificación de idioma. El modelo cuenta con 21.244.679 parámetros totales y está entrenado sobre el corpus VoxLingua107. Esta versión GGUF está pensada para su uso con la librería `transcribe.cpp` y, en particular, con la aplicación Quiet Type, un dictado por voz que funciona íntegramente en local.

La relevancia de esta ficha radica en que permite integrar detección de idioma offline en pipelines de voz sin depender de servicios en la nube, con un coste computacional muy bajo y una licencia permisiva (Apache-2.0). Es una pieza auxiliar habitual en sistemas de transcripción multilingüe, donde enrutar el audio al modelo ASR correcto antes de transcribir mejora la precisión global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con atención, sobre embeddings tipo x-vector) |
| Parametros totales | 21.244.679 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de audio; ventana de audio no especificada en la información) |
| Tipos de cuantizacion | F32, F16, Q8_0 (según métricas de la model card); el archivo distribuido es F16 |
| Idiomas soportados | 107 idiomas (ab, af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, ceb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fo, fr, gl, gn, gu, gv, ha, haw, hi, hr, ht, hu, hy, ia, id, is, it, iw, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sco, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, war, yi, yo, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `lang-id-voxlingua107-ecapa-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es ECAPA-TDNN, una variante de red neuronal convolucional para procesamiento de voz que combina capas convolucionales dilatadas, atención por canales (SE-Res2Block) y agregación estadística sobre la secuencia temporal para producir un embedding compacto. Sobre ese embedding se aplica una capa de clasificación softmax con 107 salidas, una por idioma. Es una arquitectura ligera y rápida en CPU, muy adecuada para tareas de identificación en tiempo real o casi real.

El entrenamiento original se realizó sobre VoxLingua107, un corpus de voz multilingüe construido a partir de vídeos de YouTube, con aproximadamente 107 idiomas y varios miles de horas de audio. Los detalles exactos de composición del dataset, número de tokens (en este caso horas de audio) y si hubo ajuste fino con RLHF o DPO no están disponibles en la información proporcionada. La conversión a GGUF realizada por el proyecto Handy no reentrena los pesos: solo transforma el formato y aplica cuantización, por lo que las capacidades del modelo son las del original de SpeechBrain.

## Capacidades

- Identificación de idioma hablado entre 107 lenguas, a partir de audio de voz.
- Clasificación de audio (pipeline `audio-classification`), no generación de texto.
- Funciona offline una vez descargado el archivo GGUF.
- Integración con la librería `transcribe.cpp` y con la aplicación Quiet Type.
- Soporte de cuantizaciones F32, F16 y Q8_0 con precisión prácticamente idéntica (ver benchmarks).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta traducción (`translate: false` en metadatos).
- No soporta streaming (`streaming: false`).
- No soporta marcas de tiempo (`timestamps: none`).
- No realiza detección de idioma sobre texto (`lang_detect: false`); su tarea es sobre audio.

## Casos de uso

- Enrutamiento previo en pipelines ASR multilingües: antes de transcribir, se pasa el audio por este modelo para identificar el idioma y seleccionar el modelo de reconocimiento de voz adecuado, reduciendo errores de transcripción en entornos con varios idiomas.
- Dictado por voz offline: integrado en aplicaciones como Quiet Type, permite que el usuario hable en su idioma y el sistema lo detecte sin enviar audio a la nube, preservando la privacidad.
- Moderación y análisis de contenido audiovisual: clasificar automáticamente el idioma de grandes volúmenes de vídeo o audio para indexación, subtitulado o cumplimiento normativo.
- Atención al cliente multilingüe: detectar el idioma del cliente al inicio de la llamada para derivarlo al agente o al flujo automatizado correcto, con latencia mínima en CPU.
- Investigación lingüística y sociolingüística: procesar corpus de audio para etiquetar idioma de forma masiva y barata, como paso previo a análisis más finos.
- Sistemas embebidos y de borde: al ser un modelo de ~21 M de parámetros y ejecutarse en CPU (RTF de 42,16 en Ryzen 4750U y 122,91 en Apple M4), es viable en dispositivos sin GPU dedicada, como Raspberry Pi o portátiles modestos.
- Preprocesado en herramientas de accesibilidad: aplicaciones de subtitulado automático que necesitan saber el idioma del hablante antes de transcribir, funcionando sin conexión.

## Benchmarks y rendimiento

La model card incluye métricas de precisión sobre FLEURS multilingüe y factores de tiempo real (RTF) medidos en distintos hardware. No se dispone de comparación con otros modelos en la información proporcionada.

| Metrica | Valor |
|---|---|
| Precision FLEURS (F32) | 85,23 % |
| Precision FLEURS (F16) | 85,17 % |
| Precision FLEURS (Q8_0) | 86,30 % |
| RTF en Apple M4 (CPU) | 122,91 |
| RTF en Apple M4 (Metal) | 1319,2 |
| RTF en Ryzen 4750U (CPU) | 42,16 |
| RTF en Ryzen 4750U (Vulkan) | 101,7 |

El RTF (real-time factor) indica cuántas veces más rápido que tiempo real procesa el modelo; valores muy por encima de 1 implican que el audio se procesa mucho más rápido de lo que se reproduce. La precisión de Q8_0 ligeramente superior a F32 es un artefacto de medición y no debe interpretarse como mejora real.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de ~21 M de parámetros, el archivo F16 ocupa del orden de decenas de MB; cabe holgadamente en cualquier GPU consumer e incluso en memoria compartida.
- GPU recomendadas: no requiere GPU. Funciona en CPU y se acelera con Metal (Apple) o Vulkan (AMD/Intel) según los datos de RTF.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de portátil.
- Opciones de despliegue: `transcribe.cpp`, la aplicación Quiet Type y, presumiblemente, cualquier runtime compatible con GGUF para audio (no se confirma compatibilidad con llama.cpp, Ollama o vLLM en la información disponible).
- Latencia y throughput: RTF de 42,16 en Ryzen 4750U (CPU) y 122,91 en Apple M4 (CPU); con aceleración Metal en M4 alcanza 1319,2 y con Vulkan en Ryzen 4750U, 101,7. Esto implica procesamiento muy por encima de tiempo real en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| musahyderr/lang-id-voxlingua107-ecapa-gguf | 21,2 M | 107 | no disponible | Apache-2.0 | GGUF |
| speechbrain/lang-id-voxlingua107-ecapa (original) | 21,2 M | 107 | no disponible | Apache-2.0 | PyTorch (safetensors/ckpt) |
| handy-computer/lang-id-voxlingua107-ecapa-gguf | 21,2 M | 107 | no disponible | Apache-2.0 | GGUF |

No se dispone en la información proporcionada de benchmarks comparativos frente a otros modelos de identificación de idioma (por ejemplo, VoxLingua107 con otras arquitecturas o clasificadores basados en Whisper). Los datos de precisión FLEURS (85,17 % en F16) son los únicos disponibles y corresponden al propio modelo.

## Limitaciones y advertencias

- Es un clasificador de idioma, no un modelo generativo: no transcribe, no traduce y no responde preguntas.
- La precisión puede degradarse en audios con ruido, solapamiento de hablantes, acentos muy marcados o fragmentos muy cortos.
- El corpus VoxLingua107 procede de YouTube, por lo que puede heredar sesgos de representación entre idiomas y variedades dialectales.
- Riesgo de confusión entre lenguas cercanas (por ejemplo, variedades del árabe, lenguas eslavas o romances) no cuantificado en la información disponible.
- No soporta streaming ni marcas de tiempo, lo que limita su uso en transcripción en vivo con segmentación fina.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar la licencia del modelo base y del corpus de entrenamiento original para usos sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que las métricas no se han actualizado; conviene comprobar la página de archivos antes de integrarlo.
- La fecha de creación indicada (2026-12-04) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/musahyderr/lang-id-voxlingua107-ecapa-gguf
- Modelo base (SpeechBrain): https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Conversión GGUF original (Handy): https://huggingface.co/handy-computer/lang-id-voxlingua107-ecapa-gguf
- Aplicación Quiet Type: https://github.com/musahyderr/quiet-type
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
