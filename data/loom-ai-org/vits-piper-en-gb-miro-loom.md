# loom-ai-org/vits-piper-en-gb-miro-loom

## Resumen

`vits-piper-en-gb-miro-loom` es un modelo de sintesis de voz (text-to-speech) en ingles britanico, exportado al formato GGUF propio del motor loom.cpp. No es un modelo nuevo: empaqueta los pesos sin modificar de `OpenVoiceOS/pipertts_en-GB_miro`, una voz Piper compatible basada en la arquitectura VITS, en un unico fichero autodescriptivo que incluye las topologias del grafo, la tabla de simbolos y el script controlador necesario para ejecutarlo. El autor del empaquetado es `loom-ai-org`, el equipo detrás de loom.cpp y loom-py.

El modelo es deliberadamente pequeno: 15.652.419 parametros (unos 15,6 M) y un repositorio de 0,4 GB, lo que lo situa en la categoria de TTS ligero apto para ejecucion en CPU. Su funcion no es la generacion de texto ni el razonamiento, sino convertir secuencias de identificadores de fonemas en audio a 22.050 Hz. El modelo no acepta texto directamente como entrada nativa: trabaja sobre fonemas, y el paso de grafemas a fonemas (G2P) queda fuera del checkpoint, delegado al runtime o al usuario.

Es relevante ahora por dos motivos. Primero, porque representa el patron de distribucion de modelos pequenos en formato GGUF con metadatos embebidos, que simplifica el despliegue en entornos sin GPU. Segundo, porque documenta con honestidad sus limites: la model card incluye mediciones de tasa de error de palabra (WER) sobre 30 frases de LibriSpeech que cuantifican cuanto se degrada la calidad segun la calidad del fonemizador empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), exportada a grafo GGUF de loom.cpp |
| Parametros totales | 15.652.419 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa una frase por llamada) |
| Tipos de cuantizacion | no disponible (el repositorio distribuye un unico GGUF sin variantes declaradas) |
| Idiomas soportados | en (ingles britanico, voz "miro") |
| Licencia | other (heredada del modelo base; el repositorio upstream no declara etiqueta `license:` y la model card remite a el antes de redistribuir) |
| Formato de pesos | GGUF (`vits-piper-en-gb-miro.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es VITS, un modelo generativo end-to-end que combina un encoder de texto fonetico, un predictor de duracion, un flujo normalizador y un decoder generativo adversarial, entrenado con perdidas de reconstruccion, adversariales y de alineamiento monotono. Esta exportacion no reentrena ni modifica pesos: reproduce los mismos parametros de `OpenVoiceOS/pipertts_en-GB_miro` dentro del contenedor GGUF de loom.cpp, que anade las topologias del grafo, la tabla de simbolos para codificar fonemas y el driver de inferencia.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del corpus de entrenamiento ni si hubo etapas de ajuste fino o preferencia. La model card unicamente indica que la voz fue entrenada sobre fonemas del fonemizador espeak-ng con la voz `en-gb-x-rp`, dato relevante porque explica por que ese fonemizador produce la mejor calidad. Como innovacion de empaquetado, el GGUF es autodescriptivo y expone su propio driver mediante `model.driver_source`, lo que permite inspeccionar los argumentos aceptados sin consultar documentacion externa.

## Capacidades

- Sintesis de voz a partir de identificadores de fonemas, con salida de audio a 22.050 Hz.
- Ruta de texto directo mediante un G2P basado en reglas incluido en el runtime, pensado para ortografias superficiales y con calidad limitada en ingles.
- Soporte de lexico externo: acepta ficheros TSV `palabra<TAB>IPA` desde ruta local, URL http(s) o `hf://`, lo que permite mejorar la fonemizacion de palabras con estres.
- Streaming por frases: `model.text2speech.stream` emite el audio oracion a oracion, con `stream.exact = False` (las uniones difieren de una inferencia sobre el texto completo).
- Control fino mediante la API de bajo nivel `model.infer(...)`, que pasa argumentos directamente al driver embebido.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de articulos y documentos en aplicaciones de accesibilidad: el modelo convierte texto en voz con un coste computacional minimo (15,6 M de parametros) y puede ejecutarse en el dispositivo del usuario sin depender de la nube.
- Asistentes de voz locales para domotica: al caber en CPU y no requerir GPU, permite respuestas habladas en dispositivos embebidos o Raspberry Pi, fonemizando el texto con el lexico britanico incluido.
- Generacion de avisos y notificaciones habladas en ingles britanico: para cadenas cortas y plantillas fijas, la latencia por frase es baja y el resultado es consistente entre llamadas.
- Pruebas de regresion de pipelines TTS: el fichero GGUF autodescriptivo y el driver embebido facilitan fijar la version del motor y comparar la salida acustica entre revisiones de loom.cpp.
- Doblaje y prototipado de contenido en ingles britanico: para maquetas de video o podcasts donde se necesita una voz sintetica rapida antes de recurrir a un servicio comercial.
- Investigacion en fonemizacion: el modelo sirve como banco de pruebas para medir el impacto del G2P, ya que la model card reporta WER de 13,2 % con espeak-ng frente a 25,5 % con el G2P integrado y lexico ipa-dict sobre el mismo conjunto de 30 frases.
- Generacion de audio para entrenamiento de modelos de reconocimiento de voz: se puede sintetizar corpus controlados en ingles britanico con vocabulario y estres conocidos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de calidad de sintesis mediante la tasa de error de palabra (WER) de Whisper-small sobre 30 frases de LibriSpeech, comparando la ruta de fonemas de espeak-ng con la ruta del G2P integrado:

| Configuracion | Version de loom | WER (%) |
|---|---|---|
| Fonemas de espeak-ng (`en-gb-x-rp`) | 1.0.0-rc17 o posterior | 13,2 |
| G2P integrado + lexico ipa-dict | 1.0.0-rc17 o posterior | 25,5 |
| Fonemas de espeak-ng (`en-gb-x-rp`) | anterior a rc17 | 14,9 |
| G2P integrado + lexico ipa-dict | anterior a rc17 | 29,4 |

No se han publicado resultados de benchmarks estandar de TTS (MOS, MCD, RTF) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 15,6 M de parametros en precision de 32 bits el modelo ocupa del orden de 60 MB, y el repositorio completo pesa 0,4 GB.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU consumer (e incluso iGPU) es suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU integrada; tambien en dispositivos ARM de una sola placa.
- Opciones de despliegue: runtime `loom-py-rt` (PyPI, con extras `hub` y `phonemes`), sobre el motor loom.cpp. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF es propio de loom.cpp y el grafo es especifico de TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada. El streaming opera por frases, lo que sugiere que la latencia percibida depende de la longitud de cada oracion.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vits-piper-en-gb-miro-loom | 15,6 M | en-GB | GGUF (loom.cpp) | other (heredada) | Export de Piper VITS; requiere fonemas o G2P externo |
| OpenVoiceOS/pipertts_en-GB_miro | no disponible | en-GB | Piper (ONNX) | no declarada | Modelo base de este export; mismos pesos |
| Otras voces Piper en-GB | no disponible | en-GB | Piper (ONNX) | variable por voz | Misma familia y arquitectura VITS; el catalogo Piper agrupa decenas de voces |
| Coqui TTS / VITS multilingue | no disponible | multi | varios | MPL-2.0 (segun version) | Alternativa de mayor tamano y mas dependencias |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo habla ingles britanico; no cubre otros idiomas ni acentos.
- No acepta texto de forma nativa: la mejor calidad exige fonemas generados con espeak-ng (`en-gb-x-rp`), que es GPL-3.0 y por eso no se incluye en el paquete.
- El G2P integrado es de reglas y comete errores en ingles: sin lexico, "time" se transcribe como /tɪm/; con el lexico ipa-dict la WER sube al 25,5 % frente al 13,2 % con espeak-ng.
- La licencia es `other` y el repositorio upstream no declara etiqueta de licencia; es necesario verificar los terminos del modelo base antes de redistribuir o usar comercialmente.
- El modelo no transporta su propia frecuencia de muestreo: hay que pasar `sample_rate=22050` manualmente; un valor incorrecto no provoca error, solo reproduce la voz a velocidad equivocada.
- Requiere loom 1.0.0-rc17 o posterior para el enmarcado correcto de identificadores; versiones anteriores degradan la precision (14,9 % y 29,4 % de WER en el mismo test).
- El streaming no es exacto: `stream.exact` es `False` y las uniones entre fragmentos difieren de una inferencia sobre el texto completo.
- Riesgo de alucinacion acustica y artefactos en entradas largas o mal fonemizadas; no se documentan sesgos demograficos ni de otro tipo.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/vits-piper-en-gb-miro-loom
- Modelo base: https://huggingface.co/OpenVoiceOS/pipertts_en-GB_miro
- loom.cpp: https://github.com/loom-ai-org/loom.cpp
- loom-py: https://github.com/loom-ai-org/loom-py
- loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Lexico ipa-dict: https://github.com/open-dict-data/ipa-dict
- Lexico britanico incluido: https://huggingface.co/loom-ai-org/vits-piper-en-gb-miro-loom/resolve/main/lexicons/en_UK.tsv
