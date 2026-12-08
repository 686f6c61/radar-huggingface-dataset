# bonsaiai/basic-pitch

## Resumen

Basic Pitch es un modelo de transcripcion automatica de audio a MIDI (AMT, *automatic music transcription*) desarrollado originalmente por Spotify. Detecta las notas de cualquier instrumento musical, incluyendo polifonia (varias notas simultaneas) y *pitch bends* (desviaciones de afinacion), y las escribe como eventos MIDI. Su rasgo mas distintivo es el tamano: unos 36.000 parametros, varios ordenes de magnitud por debajo de los modelos generativos habituales.

El repositorio `bonsaiai/basic-pitch` no contiene el modelo original, sino una conversion cuantizada del mismo para ejecutarse en NPUs mediante la herramienta bonsaiai. Deriva de `AEmotionStudio/basic-pitch-onnx-models` (commit `327fd8ccd2f0bb84cbe56b4a0e9d318398ddf763`) y se distribuye con dos artefactos: un export Core AI para el Apple Neural Engine (ANE) y un paquete Core ML para CPU.

Es relevante porque demuestra un patron de despliegue en el borde (*edge*): inferencia de audio en tiempo real en hardware de consumo, sin GPU dedicada y sin necesidad de convertir el modelo en la maquina del usuario. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de transcripcion de audio; la model card no detalla la topologia interna) |
| Parametros totales | 36.000 (36K) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; opera sobre ventanas de audio, tamano no especificado) |
| Tipos de cuantizacion | export fp16 (Core AI y Core ML); pesos derivados de la conversion ONNX del modelo base |
| Idiomas soportados | no disponible (no es un modelo linguistico; la salida es MIDI) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`coreai`, `coreai-<chip>`) y Core ML (`.mlpackage` + `.onnxpart`); no es transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento; remite a la card del modelo original de Spotify para esos detalles. Lo unico documentado aqui es el proceso de conversion: se parte de los modelos ONNX de `AEmotionStudio/basic-pitch-onnx-models`, se cuantiza y se exporta a dos formatos. El export Core AI es identico en todos los Mac y se compila en el dispositivo la primera vez; existen variantes precompiladas por chip (`coreai-h13g` para M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5, y sus variantes c/s/d). El paquete Core ML esta pensado para ejecutarse en CPU mediante el ejecutor propio de bonsaiai en cualquier sistema operativo que esta herramienta soporte.

La innovacion tecnica destacable no esta en el modelo sino en el empaquetado: bonsaiai selecciona automaticamente el artefacto adecuado segun la NPU detectada y descarga solo lo necesario (0,09 GB en el caso del ANE). No requiere conversion previa ni dependencias de transformers.

## Capacidades

- Transcripcion de audio a MIDI de instrumentos musicales, incluyendo polifonia (varias notas simultaneas).
- Deteccion de *pitch bends* y representacion de desviaciones de afinacion en la salida MIDI.
- Funciona con cualquier instrumento, segun la descripcion del modelo original.
- Inferencia en Apple Neural Engine (macOS 27 o posterior, Mac con Core AI) y en CPU via Core ML.
- Ejecucion mediante el comando `bonsaiai-audio notes -m basic-pitch`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: no es un modelo de lenguaje.
- No soporta vision, audio generativo ni *thinking mode*.

## Casos de uso

- Transcripcion de grabaciones musicales a partitura MIDI: el modelo convierte una interpretacion de uno o varios instrumentos en eventos MIDI editables, utiles para DAWs y flujos de produccion musical.
- Extraccion de melodia o armonia para analisis musical: al detectar notas simultaneas, permite estudiar acordes y voicings a partir de audio.
- Herramientas de practica musical: comparar la interpretacion de un estudiante con la partitura de referencia detectando notas y afinacion mediante los *pitch bends*.
- Procesamiento en el dispositivo en apps de macOS: al ejecutarse en el ANE con 0,09 GB de descarga y memoria reducida, encaja en aplicaciones de escritorio que no quieren enviar audio a la nube.
- Etiquetado automatico de librerias de samples: generar metadatos MIDI de notas para catalogos de audio.
- Prototipado de sistemas MIR (*music information retrieval*) en hardware de consumo: sirve como componente ligero de transcripcion dentro de pipelines mayores de analisis musical.
- Integracion en flujos de investigacion sobre AMT: su tamano de 36K parametros lo hace util como linea base reproducible en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: aproximadamente 0,09 GB segun la model card.
- Descarga: 0,09 GB en el caso del Apple Neural Engine.
- NPU soportada: Apple Neural Engine en cualquier Mac con Core AI, con macOS 27 o posterior.
- Chips con carpeta precompilada: M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y sus variantes c/s/d. Un Mac sin carpeta para su chip compila `coreai` la primera vez.
- Memoria minima de maquina: 8 GB para el perfil ANE.
- Alternativa en CPU: paquete Core ML ejecutado por el ejecutor propio de bonsaiai en cualquier sistema operativo que esta herramienta soporte.
- Despliegue: exclusivamente mediante bonsaiai (`bonsaiai-audio notes -m basic-pitch`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | NPU / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| bonsaiai/basic-pitch (este) | 36K | Core AI, Core ML | Apple Neural Engine, CPU | Apache 2.0 | Conversion cuantizada para bonsaiai |
| AEmotionStudio/basic-pitch-onnx-models | 36K (mismo modelo) | ONNX | CPU/GPU generica | Apache 2.0 (heredada) | Modelo base del que deriva esta conversion |
| Basic Pitch original (Spotify) | 36K | TensorFlow / otros | CPU/GPU | Apache 2.0 | Implementacion de referencia |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros solo funcionan con bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX Runtime. El `config.json` no es una configuracion de transformers.
- La model card no detalla la arquitectura interna, el dataset de entrenamiento ni las metricas de calidad; para evaluar la precision hay que consultar la documentacion del modelo original de Spotify.
- Al ser una conversion cuantizada a fp16, puede existir una perdida de precision respecto a los pesos originales; no se documenta su magnitud.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Requiere macOS 27 o posterior para la ruta ANE; en otros sistemas solo cabe la ruta CPU via Core ML.
- No se documentan sesgos especificos, pero al ser un modelo de transcripcion musical su rendimiento puede variar segun instrumento, genero y calidad de la grabacion.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de licencia remite a la del proyecto original de Spotify, que conviene verificar antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/basic-pitch
- Modelo base (ONNX): https://huggingface.co/AEmotionStudio/basic-pitch-onnx-models
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original: https://github.com/spotify/basic-pitch/blob/main/LICENSE
