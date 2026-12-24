# bgub/pokka

## Resumen
Pokka 1.0 es una familia de modelos de texto a voz (TTS) desarrollada por bgub, publicada en Hugging Face bajo licencia Apache 2.0. Se distribuye en dos niveles principales: Pokka (421M parametros, 25 idiomas, 497 MB en Q8) y Pokka Mini (91M en backbone y 120M con vocoder, 15 idiomas, 162 MB en Q8). Ofrece clonacion de voz zero-shot a partir de 5 segundos de audio y 40 voces de estudio integradas.

El punto diferencial es su runtime unico en Rust, con backends nativos para Metal, WebGPU, CPU SIMD y WASM en navegador, sin dependencias de PyTorch ni MLX en inferencia. En un Apple M4 Pro alcanza 75,4x tiempo real (TTFA de 15,1 ms) para Pokka Mini en Metal y 24,6x tiempo real (TTFA de 35,5 ms) para Pokka.

Incluye un frontend fonetico propio (normalizacion de texto, diccionarios de pronunciacion y un etiquetador POS en Rust para heteronimos en ingles) y un vocoder Vocos optimizado para latentes de Kyutai Mimi. Su enfoque es el habla local rapida y limpia para lectura de articulos, asistentes de voz y accesibilidad, no la actuacion emocional ni el dialogo full-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con transformer de backbone, cabecera flow-matching y vocoder Vocos sobre latentes de Kyutai Mimi; runtime unico en Rust (Metal, WebGPU, CPU SIMD, WASM) |
| Parametros totales | 421M (Pokka); 91M backbone / 120M con vocoder (Pokka Mini) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (articulacion por frases con chunking automatico en `generate`/`stream`) |
| Tipos de cuantizacion | Q8 (transformer), Q8_64 (cabecera flow fusionada), Q8 (vocoder Vocos), FP16 (entrenador de voz Mimi), PyTorch FP32 canonico |
| Idiomas soportados | 25 en Pokka (en, es, fr, de, it, pt, ru, ar, zh, ja, ko, hi, cs, uk, fa, tr, id, pl, nl, vi, yue, sv, ur, th, bn); 15 en Pokka Mini |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bundle Q8 nativo del runtime `pokka`, checkpoints PyTorch FP32, bundle WASM slim de 143 MB |

## Arquitectura y entrenamiento
Pokka combina un backbone transformer con una cabecera de generacion por flow-matching que predice latentes acusticos en el espacio de Kyutai Mimi, posteriormente convertidos a audio por un vocoder Vocos independiente. En Pokka Mini el backbone se reduce a 91M de parametros (120M contando el vocoder). El runtime de inferencia esta escrito integramente en Rust y comparte los mismos bundles Q8 entre backend nativo Metal, WebGPU, CPU SIMD y WASM SIMD128 en navegador.

El frontend de texto cubre 25 idiomas con normalizacion determinista (numeros, monedas, fechas de calendario, unidades, abreviaturas), variantes regionales como en-US/en-GB/en-AU, pt-BR/pt-PT y cinco variedades de arabe. Incluye un etiquetador POS en ingles basado en perceptron promedio de 1,29 MB con 98,9% de precision sobre 731 heteronimos de Misaki y un coste de 0,005 ms en Rust. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Sintesis de voz multilingue en streaming en 25 idiomas (15 en Pokka Mini), con normalizacion de texto determinista.
- Clonacion de voz zero-shot a partir de aproximadamente 5 segundos de audio, tambien entre idiomas; la codificacion de voz tarda unos 7,6 ms en Metal.
- 40 voces de estudio pre-codificadas accesibles por identificador (por ejemplo, `en-gb-m`).
- Generacion por frases y chunking automatico en `tts.generate(...)` y `tts.stream(...)` para parrafos largos.
- Frontend fonetico con diccionarios de pronunciacion y etiquetador POS para heteronimos en ingles.
- Runtime multiplataforma con backends Metal, WebGPU, CPU SIMD y WASM en navegador; sin dependencia de PyTorch ni MLX en inferencia.
- Variantes regionales de pronunciacion para ingles, portugues y arabe.
- No soporta indicaciones escenicas (`[whispering]`, `[crying]`, `[shouting]`), canto, efectos de sonido ni dialogo full-duplex.

## Casos de uso
- Lectura de articulos y libros en local: Pokka Mini procesa parrafos a 78,5x tiempo real en Metal, lo que permite sintetizar capitulos completos en cuestion de segundos sin conexion a la nube.
- Asistentes de voz en dispositivo: la latencia de 15,1 ms de TTFA en Metal para Pokka Mini y 35,5 ms para Pokka permite respuestas habladas casi inmediatas en aplicaciones de escritorio y moviles.
- Accesibilidad web en navegador: el bundle WASM slim de 143 MB con SIMD128 permite sintetizar voz dentro de la pagina sin enviar texto a servidores externos.
- Clonacion de voz personalizada en aplicaciones: a partir de 5 segundos de audio se replica una voz concreta, util para narraciones personales o interfaces de marca.
- Internacionalizacion de aplicaciones: las 25 lenguas y las variantes regionales permiten generar locuciones localizadas para demos y documentacion.
- Integracion en pipelines de Rust o Python: la libreria `pokka-tts` (pip) y la CLI `pokka` facilitan la generacion automatizada de audios por lotes con control explicito de backend (`metal`, `wgpu`, `cpu`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos estandar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo de texto a voz. Los datos de evaluacion disponibles en la model card son:

| Metrica | Valor |
|---|---|
| UTMOS22 EN Studio | 4,325 |
| Praat HNR | 11,85 dB |
| Curvatura de tono | 12,25 ¢ |
| Error macro MiniMax (21 idiomas) | 2,88% (Pokka Mini: 2,78% en 14 idiomas, 0 cap-hits en 2.100 clips) |
| CER en cantonés | 2,08% |
| WER Seed-TTS-Eval EN | 1,40% (400 hablantes no vistos) |
| CER ZH (paraformer-zh) | 2,22–2,65% |
| Throughput Apple M4 Pro | Pokka Mini: 75,4x RT Metal (15,1 ms TTFA), 39,7x RT CPU; Pokka: 24,6x RT Metal (35,5 ms TTFA), 9,7x RT CPU; 17,6x RT WebGPU |
| Precisión heteronimos (POS tagger) | 98,9% en 731 heteronimos Misaki |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; los bundles Q8 ocupan 497 MB (Pokka) y 162 MB (Pokka Mini) en disco, por lo que la huella de memoria sera del orden de ese tamano mas buffers de runtime.
- GPU recomendadas: Apple Silicon (Metal) como plataforma de referencia; GPU con soporte WebGPU para el backend `wgpu`; CPU con SIMD como alternativa sin GPU.
- Idoneo para GPU de consumo: si, tanto Pokka como Pokka Mini caben en tarjetas consumer y en Apple Silicon; Pokka Mini esta optimizado para entornos escasos de recursos (bundle web de 143 MB).
- Opciones de despliegue: libreria Python `pokka-tts` (ruedas para macOS Apple Silicon, Linux x86_64/aarch64 y Windows x64, Python 3.12+), CLI `pokka`, backend nativo Metal, WebGPU, CPU SIMD y WASM en navegador.
- Latencia y throughput: en Apple M4 Pro, Pokka Mini 15,1 ms TTFA y 78,5x RT en parrafos; Pokka 35,5 ms TTFA y 24,6x RT; codificacion de voz 7,6 ms en Metal.

## Comparativa con modelos similares
No se han facilitado datos comparativos frente a otros modelos en la informacion disponible. A modo de referencia estructural, el propio autor situa a Pokka fuera de la categoria de modelos cloud de miles de millones de parametros orientados a actuacion emocional y dialogo full-duplex, y lo posiciona en el nicho de TTS local rapido y ligero. No se dispone de cifras de terceros para construir una tabla comparativa fiable.

## Limitaciones y advertencias
- No acepta indicaciones escenicas ni genera emociones teatrales, canto o efectos de sonido no verbales.
- Es un modelo de texto a voz, no un sistema de dialogo full-duplex speech-to-speech.
- Los prompts largos deben procesarse mediante `tts.generate(...)` o `tts.stream(...)`; una llamada unica de 1.000 tokens no es el uso previsto.
- La naturalidad no es uniforme: ingles, europeo principal y CJK tienen mayor calidad que los idiomas de cola con menos recursos.
- Riesgo de alucinacion fonetica o errores de pronunciacion en textos con nombres propios, siglas o idiomas mixtos, mitigado parcialmente por los diccionarios y el POS tagger.
- Requiere instalar el extra `pokka-tts[cjk]` (o `pyopenjtalk-plus`) para japones.
- Licencia Apache 2.0: el uso comercial esta permitido, aunque conviene revisar las dependencias opcionales y el runtime Rust para cumplir con sus licencias.
- Los datos de entrenamiento no estan detallados, por lo que no se puede evaluar sesgo ni composicion del corpus.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bgub/pokka
- Demos y comparativas ciegas: https://pokka.bgub.dev
- Repositorio: https://github.com/bgub/pokka
- Patrocinador: https://generaltranslation.com
- Instalacion PyPI: `pip install pokka-tts`
