# anudit/scribe-coreml

## Resumen

Scribe Core ML es un paquete de conversiones a Core ML de los modelos que utiliza la aplicación Scribe, un transcriptor en local para macOS. Lo publica el desarrollador anudit (repositorio GitHub `anudit/scribe`) y agrupa seis piezas: reconocimiento de voz en inglés y lenguas europeas (Parakeet TDT 0.6B v3 de NVIDIA), reconocimiento de voz en hindi e identificación de idioma hablado (TinyASR de TelegramMessenger), diarización de hablantes hasta cuatro voces (Sortformer 4spk v2.1 de NVIDIA), eliminación de ruido (DeepFilterNet3) y detección de actividad de voz (Silero VAD).

No es un modelo entrenado desde cero: son conversiones de formato de pesos ajenos, sin reentrenamiento, compiladas en ficheros `.mlmodelc` listas para cargar en Apple silicon con macOS 15 o posterior. Resuelve el problema de ejecutar una tubería completa de transcripción con separación de hablantes y limpieza de audio completamente en el dispositivo, sin enviar audio a servidores externos, aprovechando las unidades neurales de los chips Apple.

Su relevancia es de despliegue más que de investigación: expone cómo empaquetar modelos de ASR, diarización y VAD de terceros en Core ML con entradas de longitud fija y pasos de decodificación separados, lo que permite integrar ASR local en aplicaciones de escritorio sin dependencias de frameworks de Python. El repositorio ocupa 1,7 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: encoder-decoder Transformer con decodificacion TDT (Parakeet), modelo ASR pequeno (TinyASR), diarizador Sortformer, red de eliminacion de ruido y detector de actividad de voz; todas convertidas a Core ML |
| Parametros totales | No disponible (el componente principal, Parakeet TDT, tiene 0,6 B; el resto no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los encoders usan ventanas de entrada de longitud fija en cubos) |
| Tipos de cuantizacion | No disponible (se distribuyen ficheros Core ML `.mlmodelc` compilados; sin cuantizacion documentada) |
| Idiomas soportados | Ingles y otras lenguas europeas (Parakeet), hindi (TinyASR), identificacion de idioma hablado (TinyLID) |
| Licencia | Mixta (`other` / `mixed-see-model-card`): CC-BY-4.0 (Parakeet), Apache-2.0 (TinyASR, TinyLID), NVIDIA Open Model License (Sortformer), MIT o Apache-2.0 (DeepFilterNet3), MIT (Silero VAD) |
| Formato de pesos | Core ML compilado (`.mlmodelc`), con encoder, pasos de decodificacion y filtros de caracteristicas en ficheros separados |

## Arquitectura y entrenamiento

El paquete no es un unico modelo sino una cadena de componentes independientes. El nucleo de reconocimiento de voz es Parakeet TDT 0.6B v3 de NVIDIA, un modelo de tipo token-and-duration transducer con 0,6 mil millones de parametros y soporte para ingles y varias lenguas europeas. Para hindi se usa TinyASR, de TelegramMessenger, junto con TinyLID para identificacion de idioma hablado. La diarizacion la aporta `diar_streaming_sortformer_4spk-v2.1`, un modelo en streaming de NVIDIA capaz de separar hasta cuatro hablantes, y la cadena se completa con DeepFilterNet3 para eliminacion de ruido y Silero VAD para deteccion de actividad de voz.

No se entrenaron nuevos pesos: todas las cifras de entrenamiento, composicion de datos y metodos de ajuste pertenecen a los modelos fuente y no se detallan en la informacion disponible. Las modificaciones documentadas son de conversion: los encoders admiten cubos de entrada de longitud fija (el encoder de Parakeet incluye ademas una funcion para lotes de cuatro), los pasos del decodificador y los bancos de filtros se separan en ficheros distintos, y Silero incorpora una variante que procesa 1024 pasos de una vez. Los scripts de conversion estan en el directorio `conversion/` del repositorio de Scribe.

## Capacidades

- Reconocimiento automatico del habla en tiempo real sobre audio en ingles y otras lenguas europeas mediante Parakeet.
- Reconocimiento de voz en hindi mediante el componente `tinyasr-hi`.
- Identificacion automatica del idioma hablado con TinyLID, que permite elegir la rama de reconocimiento adecuada.
- Diarizacion de hablantes en streaming para hasta cuatro interlocutores con Sortformer.
- Deteccion de actividad de voz (VAD) para segmentar audio y descartar silencios con Silero.
- Eliminacion de ruido de fondo con DeepFilterNet3, que mejora la entrada antes del reconocimiento.
- Ejecucion completamente en local en Apple silicon mediante Core ML, sin llamadas de red ni dependencias de Python.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Transcripcion de reuniones en macOS: la aplicacion captura el audio del sistema, aplica VAD y eliminacion de ruido, transcribe con Parakeet y asigna cada intervencion a un hablante con Sortformer, con todo el procesado en el dispositivo.
- Generacion de actas y notas de reunion: la salida etiquetada por hablante y con marcas temporales permite construir resumenes o buscadores sobre las grabaciones sin subir audio a la nube.
- Entrevistas y periodismo: la diarizacion de hasta cuatro voces y la transcripcion local permiten mantener material sensible fuera de servidores externos.
- Atencion al cliente o soporte telefónico con requisitos de privacidad: el paquete procesa llamadas grabadas integramente en un Mac, sin trasladar datos personales a terceros.
- Subtitulado y accesibilidad de contenido en video: la segmentacion por VAD y la transcripcion de audio en ingles o hindi facilitan generar subtitulos con marcas de tiempo en un flujo de escritorio.
- Dictado y entrada de voz en aplicaciones de macOS: al cargarse como Core ML, puede integrarse en una app nativa con latencia baja en chips Apple silicon, sin servidor intermedio.
- Analisis de audio en entornos con poco ruido de fondo: DeepFilterNet3 limpia la senal antes del ASR en grabaciones de campo o llamadas con ruido ambiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Apple silicon con macOS 15 o posterior; los ficheros son `.mlmodelc` compilados para Core ML y no se distribuyen pesos portables como safetensors o GGUF.
- VRAM y memoria unificada: no se documenta un consumo concreto; el repositorio completo ocupa 1,7 GB y el mayor componente individual (Parakeet) tiene 0,6 B de parametros, por lo que el requisito de memoria es manejable en equipos con 8 GB o mas de memoria unificada, aunque la cifra exacta no esta disponible.
- GPU recomendadas: no aplica en el sentido habitual de CUDA; se ejecuta sobre las unidades neurales y CPU/GPU integradas de chips de la serie M de Apple. No hay soporte para A100, H100, RTX 4090 ni aceleradores NVIDIA.
- Opciones de despliegue: carga directa mediante el framework Core ML en aplicaciones nativas de macOS; no se distribuyen integraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos comparativos de rendimiento ni de configuracion de despliegue frente a otras implementaciones de ASR y diarizacion empaquetadas para Core ML.

| Aspecto | Scribe Core ML | Whisper en Core ML | Otros empaquetados para Core ML |
|---|---|---|---|
| Tipo de distribucion | Paquete de conversiones de terceros | Conversion de un modelo unico | No disponible |
| Idiomas | Ingles y lenguas europeas, hindi | Segun variante de Whisper | No disponible |
| Diarizacion | Si (Sortformer, hasta 4 voces) | No integrada | No disponible |
| Licencia | Mixta, por componente | Segun variante | No disponible |
| Rendimiento | No publicado | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversion de formato y no un modelo nuevo: la calidad, los sesgos y las limitaciones linguisticas de cada componente provienen de los modelos fuente y no han sido reevaluados en el repositorio.
- La cobertura de idiomas se limita a ingles y otras lenguas europeas (Parakeet) y hindi (TinyASR); el espanol no figura de forma explicita en la documentacion proporcionada, por lo que su calidad debe verificarse.
- La diarizacion esta acotada a un maximo de cuatro hablantes y se distribuye como modelo de streaming de NVIDIA.
- La licencia es mixta y depende del componente que se utilice: Parakeet es CC-BY-4.0 (requiere atribucion), Sortformer se rige por la NVIDIA Open Model License y TinyASR por Apache-2.0. Cualquier uso comercial debe revisar los textos de `LICENSES/`.
- Solo funciona en Apple silicon con macOS 15 o posterior; no es portable a Linux, Windows ni aceleradores NVIDIA.
- Los encoders emplean entradas de longitud fija en cubos, lo que obliga a segmentar y rellenar el audio en la aplicacion cliente.
- Riesgo de alineacion o errores en marcas temporales y asignacion de hablante en grabaciones con solapamiento vocal o audio deficiente; la eliminacion de ruido y el VAD añaden pasos intermedios que pueden propagar errores.
- No se han publicado evaluaciones (WER, DER u otras) de la conversion; no hay cifras verificables de rendimiento.
- El repositorio registra 0 descargas y 0 valoraciones, por lo que no existe validacion de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anudit/scribe-coreml
- Repositorio de Scribe: https://github.com/anudit/scribe
- Modelo base Parakeet: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Modelo base Sortformer: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- DeepFilterNet3: https://github.com/Rikorose/DeepFilterNet
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencias del repositorio: https://huggingface.co/anudit/scribe-coreml/tree/main/LICENSES
