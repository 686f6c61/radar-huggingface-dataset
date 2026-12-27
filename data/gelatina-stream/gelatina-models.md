# gelatina-stream/gelatina-models

## Resumen

`gelatina-stream/gelatina-models` no es un modelo individual, sino un repositorio agregado publicado por el proyecto Gelatina que agrupa copias de terceros de varios modelos abiertos en formato ONNX. El repositorio funciona como espejo de los artefactos que la extension de navegador Gelatina descarga la primera vez que se ejecuta: modelos de traduccion de Firefox Translations, conversiones ONNX de Whisper (variantes base, small y large-v3-turbo), el modelo de texto a voz Supertonic en sus versiones 2 y 3, y el extractor de embeddings de voz WeSpeaker VoxCeleb ResNet34.

La relevancia de este repositorio es logistica: centraliza todos los artefactos en un unico lugar con un tamano total de 3,3 GB y separa cada conjunto bajo su propia licencia, ya que convive MPL-2.0, MIT, OpenRAIL-M y CC BY 4.0. Incluye modificaciones propias de Gelatina sobre los grafos ONNX de Whisper y Supertonic (conversion a fp16, cuantizacion a enteros de 8 bits y simplificacion de operadores de atencion), pero sin reentrenar los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (agregado de varios modelos: Whisper encoder-decoder, Supertonic TTS, WeSpeaker ResNet34, modelos de traduccion de Mozilla) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de hasta 30 s) |
| Tipos de cuantizacion | Enteros de 8 bits (Supertonic 3 latent denoiser y operaciones de Whisper large-v3-turbo), fp16 en Supertonic 2 y 3; el resto en su precision original |
| Idiomas soportados | No disponible formalmente; Whisper y los modelos de traduccion de Mozilla son multilingues, Supertonic se documenta como TTS multilingue |
| Licencia | Varias por carpeta: MPL-2.0 (firefox-translations), MIT (Whisper), OpenRAIL-M (Supertonic 2 y 3), CC BY 4.0 (WeSpeaker); etiqueta de repo: other / several |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrega modelos heterogeneos preentrenados por terceros, sin entrenamiento nuevo por parte de Gelatina. Whisper, de OpenAI, es un modelo encoder-decoder transformer para reconocimiento automatico de voz convertido a ONNX por onnx-community; las copias modificadas en `gelatina/whisper-*` aceptan audio de menos de 30 s en el grafo del encoder y, en `whisper-large-v3-turbo`, consolidan cada atencion en un unico operador `MultiHeadAttention` y ejecutan los productos 4-bit con enteros de 8 bits, manteniendo los pesos originales.

Supertonic, de Supertone Inc., es un sistema de texto a voz con un denoiser latente; las versiones fp16 se obtuvieron por conversion de precision y, en Supertonic 3, Gelatina cuantizo a enteros de 8 bits el `latent_denoiser_quantized.onnx`. WeSpeaker es un ResNet34 entrenado para verificacion de hablante sobre VoxCeleb; `firefox-translations` procede del proyecto Translations de Mozilla. No se documentan detalles de cuantos de datos, tokenización ni procesos de alineamiento/RLHF, porque el repositorio no reentrena ninguno de los modelos.

## Capacidades

- Reconocimiento automatico de voz (ASR) mediante Whisper en variantes base, small y large-v3-turbo.
- Traduccion automatica de texto mediante los modelos de Firefox Translations.
- Texto a voz (TTS) mediante Supertonic 2 y Supertonic 3.
- Extraccion de embeddings de voz y verificacion de hablante mediante WeSpeaker VoxCeleb ResNet34.
- Ejecucion en navegador/dispositivo gracias al formato ONNX y a cuantizaciones fp16/8-bit.
- Multilingueidad heredada de los modelos originales (idiomas concretos no disponibles en la card).
- Capacidades multimodales separadas: audio, texto y voz, pero no vision.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Extension de navegador con ASR y traduccion integradas: es el proposito literal del repositorio, descargando Whisper y los modelos de Mozilla en el primer arranque para transcribir y traducir audio sin servidor.
- Subtitulado de audio en el cliente: combinando Whisper large-v3-turbo on-device con los modelos de traduccion se pueden generar subtitulos en varios idiomas sin enviar el audio a la nube.
- Accesibilidad web con lectura en voz alta: Supertonic 3 en ONNX permite sintetizar texto a voz localmente para lectores de articulos, reduciendo dependencia de APIs externas.
- Verificacion de hablante en autenticacion ligera: WeSpeaker VoxCeleb ResNet34 esta entrenado sobre VoxCeleb y puede registrar y comparar embeddings de voz para comprobar identidad en local.
- Prototipado rapido en aplicaciones offline: al estar todo en ONNX, se integra con ONNX Runtime en Python, Rust, JS/WebAssembly y moviles sin necesidad de GPU.
- Benchmarking de cuantizacion fp16/8-bit: las carpetas `gelatina/*` y la denoiser cuantizada de Supertonic 3 sirven para medir la perdida de calidad frente a los modelos originales en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de repo: 3,3 GB en total, aunque en produccion solo se descargan las carpetas que la extension use en cada caso.
- Whisper large-v3-turbo en ONNX fp16/8-bit ronda el rango de 1 a 3 GB de pesos, dependiendo de la cuantizacion; Whisper base y small caben sin problema en cualquier GPU de consumo.
- Supertonic 2 y 3 en fp16/8-bit son pequenos (por debajo del GB tipico de TTS ligeros), adecuados para CPU y moviles.
- WeSpeaker ResNet34 VoxCeleb tiene 34 capas ResNet, muy por debajo del GB; se ejecuta en CPU.
- GPU recomendadas: no hay datos especificos; Whisper large-v3-turbo se beneficia de una RTX 3060/4090 o superior, mientras que las variantes base y small funcionan en cualquier GPU de consumo o en CPU.
- Opciones de despliegue: ONNX Runtime (Python, Rust, JS/WebAssembly, C++), importacion directa por la extension Gelatina; no se documenta vLLM, TGI, llama.cpp ni Ollama porque el repositorio no contiene modelos de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| `gelatina-stream/gelatina-models` | Agregado ONNX (ASR + TTS + traduccion + embeddings) | Audio < 30 s (Whisper) | Varias: MPL-2.0, MIT, OpenRAIL-M, CC BY 4.0 | Espejo de proyecto |
| `onnx-community/whisper-*` | Whisper ONNX individual | 30 s | MIT | Repositorio publico |
| `Supertone/supertonic-3` | TTS | No disponible | OpenRAIL-M | Repositorio publico |
| Proyecto Mozilla Translations | Traduccion en navegador | Frases/paginas segun modelo | MPL-2.0 | Repositorio publico |

No hay otros agregados directamente comparables: el valor del repositorio esta en centralizar copias verificadas que la extension Gelatina usa, no en superar a cada modelo individual.

## Limitaciones y advertencias

- Riesgo de alucinacion heredado de Whisper en audio ruidoso, silencioso o de baja calidad, especialmente con ventanas cortas.
- Supertonic 2 y 3 tienen restricciones de uso (Anexo A de su LICENSE bajo OpenRAIL-M): por ejemplo, no usar la voz para suplantacion sin consentimiento ni difundir su salida sin indicar que es generada por maquina.
- La licencia del repo se declara como `other / several`; cualquier uso comercial debe revisarse carpeta por carpeta.
- Los idiomas concretos soportados no se documentan en la model card.
- `gelatina/whisper-*` acepta audio de menos de 30 s en el grafo del encoder: los audios mas largos deben trocearse y unirse aguas abajo.
- Los cambios de Gelatina (fp16, enteros de 8 bits) pueden introducir pequenas perdidas de calidad frente a los pesos originales en fp32.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes.
- Gelatina se declara no afiliada ni respaldada por los autores de los modelos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gelatina-stream/gelatina-models
- Extension Gelatina: https://gelatina.stream
- Mozilla Translations: https://github.com/mozilla/translations
- OpenAI Whisper: https://github.com/openai/whisper
- onnx-community en Hugging Face: https://huggingface.co/onnx-community
- Supertonic 3 (Supertone): https://huggingface.co/Supertone/supertonic-3
- Supertonic 2 (Supertone): https://huggingface.co/Supertone/supertonic-2
- Supertonic-3-ONNX (open-world-group): https://huggingface.co/open-world-group/Supertonic-3-ONNX
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
