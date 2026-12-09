# mmimazin/cohere-transcribe-2.0-nano-ios

## Resumen

Cohere Transcribe 2.0 Nano para iOS y macOS es un port no oficial del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, exportado por el usuario mmimazin al motor cohere-metal para ejecutarse integramente en la GPU Metal de un iPhone o de un Mac con Apple Silicon. El objetivo es permitir transcripcion de voz en el dispositivo, sin conexion de red una vez descargados los ficheros, en 14 idiomas mas deteccion automatica del idioma. No se ha reentrenado ni podado nada: los pesos originales de Cohere se convierten a fp16 y se reordenan para los kernels de Metal.

El paquete consta de tres ficheros (pesos en fp16 de 886 MB, un index.json con offsets, configuracion y prompts de decodificacion por idioma, y un vocab.json del tokenizer) que suman aproximadamente 0,9 GB. El mismo conjunto de ficheros funciona tanto en iOS 26 como en macOS 26 sobre Apple Silicon, lo que simplifica el despliegue de una app que comparte motor entre movil y escritorio. Es relevante para desarrolladores que necesitan ASR privado, de baja latencia y sin coste por peticion en aplicaciones moviles.

La precision medida en LibriSpeech test-clean es de 1,77 % WER con el decodificador a 4 bits, identica practicamente al 1,78 % del codigo PyTorch de Cohere, pero con una velocidad de 397x RTFx frente a 67x, es decir, unas 5,9 veces mas rapido. En un iPhone 14 Pro Max procesa ventanas de 30 segundos en 365 ms (82x tiempo real) con un consumo de memoria de unos 194 MB tras el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano; exportado para kernels Metal del motor cohere-metal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 s por llamada |
| Tipos de cuantizacion | fp16 para los pesos principales, fp32 para unos pocos tensores pequenos; decodificador a 4 bits u 8 bits en el motor |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino, mas deteccion automatica |
| Licencia | Apache 2.0 (modelo); motor cohere-metal bajo licencia MIT |
| Formato de pesos | binario propietario del motor (`weights.bin`), mas `index.json` y `vocab.json`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card de este port no describe la arquitectura interna del modelo base: solo indica que procede de CohereLabs/cohere-transcribe-2.0-nano y que los pesos se convierten a fp16 y se reordenan para los kernels de Metal del motor cohere-metal, sin reentrenamiento ni poda. No se detalla el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de audio ni si hubo RLHF o DPO. El tag `cohere_asr_v2` sugiere una segunda generacion del sistema ASR de Cohere, pero no se aportan mas detalles tecnicos.

La innovacion relevante de este repositorio no esta en el modelo sino en el formato de exportacion y el motor de inferencia. El formato 2 de `index.json` incluye un prompt de decodificacion por idioma y por modo, con claves del tipo `<idioma>.<modo>` (por ejemplo `fr.clean` o `auto.verbatim`), mientras que las claves sin prefijo (`clean`, `verbatim`) corresponden al ingles y mantienen compatibilidad con motores que solo entienden el formato 1. El motor usa operaciones tensoriales de Metal 4, lo que excluye Macs Intel y el simulador de iOS.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma cuando no se especifica uno.
- Dos modos de salida: `clean` (texto limpio) y `verbatim` (transcripcion literal), con prompts especificos por idioma.
- Procesamiento de audio de 16 kHz mono en Float32, en fragmentos de hasta 30 segundos por llamada.
- Ejecucion completamente en el dispositivo, sin red, una vez descargados los ficheros.
- Funcionamiento en iPhone, iPad (iOS 26) y Mac con Apple Silicon (macOS 26).
- No se documentan capacidades de traduccion, diarizacion de hablantes, marcas de tiempo por palabra ni tool calling.

## Casos de uso

- Notas de voz en apps moviles: el motor transcribe fragmentos de 3 a 5 segundos en unos 100 ms en un iPhone 14 Pro Max, lo que permite mostrar texto en tiempo casi real mientras el usuario habla, sin enviar audio a un servidor.
- Subtitulado local de reuniones o clases: con ventanas de 30 segundos procesadas en 365 ms, se puede generar transcripcion por bloques de una grabacion larga en el propio dispositivo, manteniendo la privacidad del contenido.
- Dictado multilingue en una app de productividad: la deteccion automatica y los 14 idiomas permiten al usuario alternar entre espanol, ingles o frances sin configuracion manual, usando el prompt de idioma adecuado.
- Asistentes de voz offline: al no requerir red y consumir unos 194 MB de memoria tras el uso, encaja en apps de asistencia personal que deben funcionar en modo avion o en entornos sin cobertura.
- Transcripcion en macOS para herramientas de escritorio: el mismo paquete de ficheros se usa en un Mac con Apple Silicon, lo que permite compartir motor entre la version movil y la de escritorio de una aplicacion de actas o entrevistas.
- Prototipado rapido de funciones de voz en iOS: el ejemplo en Swift (`Engine(folder:)` y `engine.transcribe(samples, language:mode:)`) permite integrar ASR en un proyecto con pocas lineas y evaluar calidad antes de invertir en infraestructura.
- Procesamiento por lotes de audios cortos en local: con 397x RTFx en un M5 Pro, se pueden transcribir horas de clips de prueba en minutos sin coste de API, util para validar pipelines de datos.

## Benchmarks y rendimiento

Resultados en LibriSpeech test-clean sobre un MacBook Pro M5 Pro (24 GB), 2.620 clips (5,4 horas), un clip a la vez, medidos por el autor de cohere-metal:

| Motor | WER | Velocidad (RTFx) | Por clip (mediana) | Por clip (p95) |
|---|---|---|---|---|
| cohere-metal (decodificador 4 bits) | 1,77 % | 397x | 16,1 ms | 34,0 ms |
| cohere-metal (decodificador 8 bits) | 1,77 % | 351x | 18,1 ms | 40,2 ms |
| Codigo PyTorch de Cohere (transformers via MPS, bf16) | 1,78 % | 67x | 92,3 ms | 232 ms |
| Parakeet TDT 0.6B v2 (FluidAudio Core ML, CPU + Neural Engine) | 2,00 % | 165x | 41,7 ms | 69,0 ms |

El WER se calcula con el normalizador de ingles de Whisper, como en el Open ASR Leaderboard. En un iPhone 14 Pro Max (A16, iOS 26) se reportan: carga de 2,98 s, primera pasada en frio de 149 ms, clips de 3 a 5 s en unos 100 ms (30-43x tiempo real), ventana de 30 s en 365 ms (82x tiempo real) y 194 MB de memoria tras el uso. En la prueba multilingue con una frase sintetica por idioma, los 14 idiomas coincidieron con el texto fuente salvo puntuacion y un diacritico en arabe, a unos 40 ms por clip de 3 a 4 s.

## Requisitos de hardware

- Almacenamiento: aproximadamente 900 MB para los tres ficheros del modelo.
- Memoria en uso: unos 194 MB en un iPhone 14 Pro Max tras la inferencia.
- Dispositivos compatibles: iPhone o iPad con iOS 26, o Mac con Apple Silicon y macOS 26. El motor usa operaciones tensoriales de Metal 4, por lo que no funciona en Macs Intel ni en el simulador de iOS.
- GPU: cualquier GPU Metal de Apple Silicon; los resultados publicados corresponden a un M5 Pro (24 GB) y a un A16.
- Cabe en hardware de consumo: si, en iPhone y iPad recientes y en cualquier Mac con Apple Silicon; no se plantea para GPU NVIDIA.
- Despliegue: motor cohere-metal integrado como dependencia Swift en la app; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: 397x RTFx en M5 Pro con decodificador de 4 bits; 82x tiempo real en ventanas de 30 s en iPhone 14 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este port, cohere-metal 4 bits) | no disponible | hasta 30 s por llamada | 1,77 % | Apache 2.0 | Hugging Face, motor Swift en GitHub |
| Cohere Transcribe 2.0 Nano (PyTorch, MPS bf16) | no disponible | hasta 30 s por llamada | 1,78 % | Apache 2.0 | Hugging Face (CohereLabs) |
| Parakeet TDT 0.6B v2 (FluidAudio Core ML) | 0,6 B | no disponible | 2,00 % | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre otros modelos ASR on-device para ampliar la tabla.

## Limitaciones y advertencias

- Es un port no oficial y no esta afiliado a Cohere; la calidad y el mantenimiento dependen del autor del repositorio y del motor cohere-metal.
- Solo funciona en iOS 26, iPadOS 26 y macOS 26 sobre Apple Silicon; quedan fuera Macs Intel, el simulador de iOS y versiones anteriores del sistema.
- El audio debe entregarse a 16 kHz mono en Float32 y en fragmentos de hasta 30 segundos; no se documenta manejo de audios mas largos ni solapamiento de ventanas.
- Los resultados de precision publicados se basan en LibriSpeech (ingles leido) y en una unica frase sintetica por idioma; no hay evaluacion amplia en espanol ni en otros idiomas con habla espontanea o ruido.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en audio con ruido, acentos o solapamiento de hablantes.
- El formato de pesos es propietario del motor; no es directamente interoperable con safetensors, GGUF ni con otras herramientas de inferencia.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia del motor (MIT) y las condiciones del modelo base antes de distribuir una app.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmimazin/cohere-transcribe-2.0-nano-ios
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal (GitHub): https://github.com/BradleyFarquharson/cohere-metal
- Resultados del motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal#results
