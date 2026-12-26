# iqraathemanuel/bettertts-kokoro-packs

## Resumen

BetterTTS Kokoro Packs es un conjunto de exports ONNX derivados de hexgrad/Kokoro-82M (v1.0), un modelo de sintesis de voz (text-to-speech) de 82 millones de parametros, publicado por el usuario iqraathemanuel. No es un modelo nuevo entrenado desde cero, sino una re-exportacion del Kokoro existente dividida en dos grafos: un *planner* que genera caracteristicas acusticas, tono (F0) y duraciones por token, y un *generator* que renderiza ventanas de esas caracteristicas a espectro que el runtime reconstruye en audio PCM. El objetivo es habilitar reproduccion en streaming en navegador: el audio empieza a sonar antes de haber renderizado el pasaje completo.

El repo pesa 4,9 GB e incluye tres variantes de precision (`q8`, `fp16` y `fp32`), un manifiesto con hashes SHA-256, una tabla de 54 voces v1.0 y un esquema de normalizacion. Su relevancia practica es que permite TTS local en cliente sin depender de una API de voz, aunque requiere un runtime especifico compatible con el formato dividido y no funciona como sustituto directo de `model_id` en `kokoro-js`, Transformers.js o APIs alojadas de Kokoro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; export ONNX dividido en planner y generator tiled sobre Kokoro-82M v1.0 |
| Parametros totales | 82 M (modelo base Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el texto se divide en partes y el planner opera sobre secuencias de fonemas |
| Tipos de cuantizacion | Q8 (planner cuantizado y generator cuantizado, con variante `generator-cpu.onnx`), FP16 (planner Q8, generator FP16), FP32 |
| Idiomas soportados | No disponibles como lista cerrada; 54 presets de voz v1.0 con idioma/acento declarado en `q8/voices.json` |
| Licencia | No disponible |
| Formato de pesos | ONNX (`plan.onnx`, generator, `word-generator.onnx`), voz en binario Float32 little-endian, manifiesto JSON |

## Arquitectura y entrenamiento

El modelo base es Kokoro-82M v1.0, un TTS de 82 millones de parametros. Esta publicacion no aporta entrenamiento nuevo: re-exporta el checkpoint existente como dos grafos ONNX. El planner recibe tokens de fonemas, un vector de estilo de voz y la velocidad, y devuelve `x` (caracteristicas acusticas), `f0` (pitch) y `durations` (duraciones por token). El generator renderiza ventanas de esas caracteristicas a espectro, que el runtime reconstruye a PCM. La salida del planner cumple la relacion `x.shape[2] == f0.size == 2 * int(durations.sum())` y las duraciones se expresan en muestras a 24 kHz.

El paquete incluye `manifest.json` con nombres logicos, rutas, tamanos y SHA-256; `q8/voices.json` con los 54 presets v1.0 (forma del estilo y entrada de normalizacion); `q8/profile-schema.json` con los parametros de normalizacion empaquetados en Float32; y un `word-generator.onnx` opcional para pronunciacion aislada y renders cortos. Los tamanos tipicos del manifiesto son 103,8 MB (`q8`), 123,4 MB (`fp16`) y 346,8 MB (`fp32`), sin contar el generator CPU Q8 ni los archivos de voz compartidos (unos 0,60 MB combinados por voz). Se indica que la precision de almacenamiento no garantiza la precision de computo del navegador ni el execution provider.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de fonemas y un vector de estilo de voz, con control de velocidad.
- Generacion en streaming por ventanas: el runtime entrega PCM antes de renderizar todo el pasaje, y el texto largo se divide en partes.
- Planificacion de duraciones por token, aprovechable para resaltado de texto si se conserva el mapeo fonemas-texto del frontend (son tiempos predichos por el modelo, no alineamiento forzado).
- Generacion de pitch (F0) y caracteristicas acusticas separadas de la reconstruccion de audio.
- Render aislado de pronunciacion y renders cortos mediante `word-generator.onnx`.
- Multiples presets de voz (54 v1.0) con perfil de normalizacion asociado.
- Ejecucion en CPU via ONNX Runtime y en navegador con un runtime compatible.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lector web en navegador: integrar el pack en una aplicacion cliente que descargue los ONNX en primera visita y sintetice en dispositivo, empezando a reproducir audio antes de completar el pasaje gracias al split planner/generator.
- Atencion al cliente con voz local: desplegar TTS en el dispositivo del usuario para respuestas dinamicas sin enviar texto a un servicio de voz externo.
- Accesibilidad: lectura en voz alta de articulos o documentos largos dividiendolos en partes y reproduciendo por ventanas para reducir la latencia percibida.
- Resaltado sincronizado de texto: usar las duraciones por token del planner, junto al mapeo fonemas-texto del frontend, para marcar la palabra en curso durante la reproduccion.
- Pronunciacion aislada en herramientas educativas: emplear `word-generator.onnx` para palabras sueltas o renders cortos con una voz concreta.
- Prototipado offline y pruebas de integracion: ejecutar el planner en CPU con ONNX Runtime (Python 3.11+) para validar manifiesto, hashes y salidas antes de desplegar en navegador.
- Fijado reproducible de versiones: usar `manifest.json` con revision fijada y comprobacion de tamano y SHA-256 para garantizar instalaciones deterministas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta metricas comparativas de calidad, MOS, WER ni latencia. Se afirma explicitamente que no se hace ninguna promesa general de velocidad ni de equivalencia de audio, y que el tiempo hasta el primer audio depende del navegador, el dispositivo, las descargas en cache, el frontend y el buffer de reproduccion.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos son pequenos (bundles del manifiesto de 103,8 MB en `q8`, 123,4 MB en `fp16` y 346,8 MB en `fp32`, sin voces ni generator CPU), por lo que cabe en cualquier equipo de consumo; no se publican cifras de memoria pico durante la inferencia.
- GPU recomendadas: no se especifican; el smoke test oficial usa `CPUExecutionProvider` con un hilo.
- Cabe en GPU de consumo: si, dado el tamano del modelo base (82 M de parametros), aunque el pack esta orientado a ejecucion en navegador y CPU.
- Opciones de despliegue: ONNX Runtime (Python, CPU) y runtimes de navegador compatibles con el formato dividido; no es un reemplazo directo en `kokoro-js`, Transformers.js ni APIs alojadas de Kokoro. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica de forma cualitativa que el streaming reduce el tiempo hasta el primer audio.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterTTS Kokoro Packs (este repo) | 82 M (base Kokoro-82M) | ONNX dividido (planner + generator) | Si, por ventanas en el runtime | No disponible | Hugging Face, runtime compatible requerido |
| hexgrad/Kokoro-82M (modelo base) | 82 M | Checkpoint Kokoro | No por si mismo; depende del runtime | No disponible en la informacion | Hugging Face y runtimes como kokoro-js |
| Export ONNX tipico de Kokoro (grafo unico) | 82 M | ONNX de un solo grafo | Si por trozos de texto, no dentro de un mismo plan | No disponible | Multiples repos y runtimes |

La comparativa detallada de calidad y velocidad frente a alternativas de TTS no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una re-exportacion modificada de Kokoro v1.0; la calidad de voz subyacente es la del modelo base.
- Requiere un runtime compatible con el formato dividido; no funciona como cambio directo de `model_id` en `kokoro-js`, Transformers.js ni APIs alojadas de Kokoro.
- Licencia no disponible: no se puede confirmar el uso comercial sin revisar el repositorio y la licencia del modelo base.
- Idiomas: no hay lista cerrada de idiomas; una voz declarada para una locale no garantiza buen rendimiento en otra.
- Los kits de idioma en `kits/` tienen sus propios modelos y frontends; no deben mezclarse constantes, modelos ni datos de pronunciacion con el quickstart v1.0.
- Las duraciones son predicciones del modelo, no alineamiento forzado; su uso para resaltado puede acumular desviaciones.
- El quickstart solo genera caracteristicas, no audio, y usa una secuencia de tokens fija; para texto arbitrario hace falta un fonemizador compatible y el vocabulario de Kokoro.
- Riesgo de alucinacion en TTS: no se documentan controles de pronunciacion fuera del `word-generator.onnx` y el frontend; errores de fonemizacion afectan a la salida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se recomienda fijar una revision concreta y verificar hashes SHA-256 del manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/iqraathemanuel/bettertts-kokoro-packs
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Aplicacion BetterTTS: https://bettertts.top/
- Lector web BetterTTS: https://bettertts.top/reader
- Manifiesto: https://huggingface.co/iqraathemanuel/bettertts-kokoro-packs/blob/main/manifest.json
- Voces: https://huggingface.co/iqraathemanuel/bettertts-kokoro-packs/blob/main/q8/voices.json
- Esquema de perfil: https://huggingface.co/iqraathemanuel/bettertts-kokoro-packs/blob/main/q8/profile-schema.json
- Kits: https://huggingface.co/iqraathemanuel/bettertts-kokoro-packs/tree/main/kits
