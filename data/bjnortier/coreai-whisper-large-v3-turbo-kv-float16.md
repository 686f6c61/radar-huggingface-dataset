# bjnortier/coreai-whisper-large-v3-turbo-kv-float16

## Resumen

Este repositorio contiene una exportación del modelo de reconocimiento automático del habla (ASR) whisper-large-v3-turbo de OpenAI al formato Core AI de Apple, realizada por el desarrollador independiente bjnortier. No se trata de pesos PyTorch ni de un fine-tune: el contenido es un archivo comprimido de aproximadamente 1,49 GB (3,0 GB de repositorio) con activos `.aimodel` que se ejecutan exclusivamente mediante el runtime Core AI de Apple en macOS 27 / iOS 27 y posteriores, por lo que no cargan con `transformers`.

El modelo mantiene la arquitectura encoder/decoder de Whisper con d_model 1280, 4 capas de decoder, 20 cabezas de atención, vocabulario de 51.866 tokens y una ventana de encoder de 30 segundos sobre audio mono a 16 kHz en float32. La innovación práctica de esta exportación es el empaquetado de la caché KV de atención cruzada y el uso de float16, orientados a inferencia en dispositivo (on-device) sobre silicio Apple.

Su relevancia actual radica en que permite ejecutar un modelo ASR multilingüe de la familia Whisper en local dentro del ecosistema Apple sin depender de servicios en la nube. La model card advierte de un detalle crítico: el prefijo forzado del decoder fija el token de idioma en inglés, de modo que con la librería oficial `CoreAISpeech` el bundle solo transcribe correctamente inglés; el fork del autor añade selección y detección de idioma sin reexportar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder/decoder (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s; max target positions 448 |
| Tipos de cuantizacion | float16 (unica precision publicada en este repo) |
| Idiomas soportados | 100 idiomas (los pesos son multilingues; el prefijo por defecto fuerza ingles) |
| Licencia | MIT |
| Formato de pesos | `.aimodel` (Core AI de Apple) dentro de `whisper-large-v3-turbo-kv_float16.zip`; no compatible con safetensors, GGUF ni PyTorch |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un encoder que procesa ventanas de audio de 30 segundos y un decoder autorregresivo. En esta exportación concreta, el decoder tiene 4 capas, d_model de 1280 y 20 cabezas de atención, con un vocabulario de 51.866 tokens y un máximo de 448 posiciones objetivo. La caché KV de atención cruzada está empaquetada (packed) y los pesos se serializan en float16. El bundle incluye `metadata.json` con las dimensiones, `encoder.aimodel`, `decoder.aimodel`, `generation_config.json` (prefijo forzado del decoder, EOS y máximo de tokens nuevos), además de `tokenizer.json`, `tokenizer_config.json` y `added_tokens.json` con los tokens especiales de idioma y tarea.

No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); la model card remite explícitamente a la model card upstream de OpenAI para datos de entrenamiento y evaluación. Este repositorio solo cambia el formato de serialización. La innovación técnica destacable es la integración con el runtime Core AI de Apple y la detección de idioma en un único paso de decoder: la primera predicción tras el token de inicio de transcripción es el token de idioma, con un coste aproximado de 110 ms en un clip de 62 segundos. En audio largo, el idioma se detecta una vez sobre la primera ventana y se reutiliza.

## Capacidades

- Transcripción de voz a texto multilingüe sobre los 100 idiomas que soporta Whisper large-v3-turbo, incluidos español, catalán, gallego, euskera y portugués.
- Detección automática de idioma a partir del audio, con un coste de un paso de decoder, disponible a través del fork del autor.
- Selección explícita de idioma mediante API (`language: .code("fr")`) o paso del locale desde `CirceFileTranscriber`.
- Procesamiento de audio largo mediante ventanas sucesivas de 30 segundos, reutilizando la detección de idioma entre ventanas.
- Inferencia on-device en silicio Apple, sin llamadas a servicios externos.
- Salida de texto plano; las marcas de tiempo requieren un `generation_config.json` distinto, ya que el prefijo fija el token de ausencia de timestamps.
- No soporta tool calling, function calling, razonamiento multi-paso ni visión: es un modelo ASR puro.

## Casos de uso

- Transcripción local de reuniones en macOS: el modelo procesa audio de 16 kHz mono en ventanas de 30 segundos y mantiene todo el contenido en el dispositivo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual en varios idiomas: con el fork que permite seleccionar idioma, se puede transcribir un vídeo en francés, alemán o español sin reexportar los pesos, ya que el bundle contiene los 100 tokens de idioma.
- Dictado por voz en aplicaciones iOS 27 y macOS 27: la integración con Core AI y `CoreAISpeech` permite añadir transcripción a una app nativa sin empaquetar un runtime de inferencia adicional.
- Archivado y búsqueda de notas de voz: la detección automática de idioma en la primera ventana facilita indexar grabaciones de usuarios de distintas lenguas sin configuración manual.
- Atención al cliente con grabaciones telefónicas: la ventana de 30 segundos y el procesamiento por ventanas permiten transcribir llamadas completas en local, evitando enviar audio a terceros.
- Investigación en lingüística de campo: el soporte de idiomas de bajos recursos presentes en la lista (por ejemplo, galés, maorí, hausa o yidis) permite transcribir corpus orales con un modelo único desplegado en un portátil Apple.
- Prototipado rápido en Swift: con CirceKit, un desarrollador puede montar un transcriptor de archivos en pocas líneas y validar el flujo antes de decidir una integración mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una medición cualitativa y una cifra de error: sobre un clip en francés transcrito con el prefijo `<|en|>` por defecto, el resultado es una traducción fluida al inglés con aproximadamente un 96 % de WER frente a una referencia en francés. También reporta el coste de la detección de idioma (~110 ms en un clip de 62 s) y verifica la detección correcta en francés, alemán, español e italiano.

## Requisitos de hardware

- Plataforma obligatoria: runtime Core AI de Apple sobre macOS 27 o iOS 27 y posteriores; no funciona en Linux, Windows ni GPU NVIDIA.
- Espacio en disco: el archivo comprimido ocupa unos 1,49 GB y el repositorio completo 3,0 GB; el bundle descomprimido requiere espacio adicional no especificado.
- VRAM: no aplica en el sentido convencional; el consumo corresponde a memoria unificada del dispositivo Apple. No se publica una cifra concreta.
- GPU recomendadas: no disponibles; el modelo está pensado para silicio Apple (Apple Silicon) a través de Core AI.
- Compatibilidad con GPU de consumo: no procede; no hay soporte para RTX 4090, A100 ni H100.
- Opciones de despliegue: Core AI con `CoreAISpeech` de `apple/coreai-models`, o CirceKit con backend `.coreAI(.bundle(bundleURL))`.
- Latencia y throughput: solo se conoce el dato de ~110 ms para un paso de detección de idioma en un clip de 62 s; no hay cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| bjnortier/coreai-whisper-large-v3-turbo-kv-float16 | no disponible (derivado de large-v3-turbo) | 30 s de audio, 448 posiciones objetivo | 100 | MIT | `.aimodel` para Core AI; solo Apple |
| openai/whisper-large-v3-turbo | no disponible en la informacion | 30 s de audio | 100 | MIT | PyTorch/safetensors en Hugging Face; multiplataforma |
| openai/whisper-large-v3 | no disponible en la informacion | 30 s de audio | 100 | MIT | PyTorch/safetensors; mayor coste de inferencia que turbo |
| Alternativas on-device para Apple | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparación relevante es con el modelo upstream: mismos pesos y licencia, pero distinto formato y distinta compatibilidad de runtime. Frente a la versión large-v3 completa, turbo reduce el número de capas del decoder (4 en esta exportación), lo que abarata la inferencia a costa de cierta precisión, aunque no se aportan cifras comparativas.

## Limitaciones y advertencias

- El prefijo del decoder fija el token de idioma en inglés (`50259 = <|en|>`). Con audio no inglés y la librería oficial, el modelo no falla: produce una traducción fluida al inglés, lo que puede pasar desapercibido. Se midió ~96 % de WER en un clip francés en esa condición.
- La librería upstream `apple/coreai-models` no ofrece API para cambiar el prefijo; se necesita el fork de bjnortier para seleccionar o detectar idioma.
- El prefijo también fija la ausencia de timestamps; obtener marcas de tiempo exige otro `generation_config.json`.
- Los pesos no cargan con `transformers` ni con runtimes habituales (llama.cpp, vLLM, Ollama, TGI); están atados a Core AI y a versiones muy recientes de macOS/iOS.
- La ventana de audio está limitada a 30 segundos por paso; el audio se rellena hasta esa ventana, lo que puede introducir ineficiencias en clips muy cortos.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o idiomas de bajos recursos.
- Sesgos no documentados en la información disponible; la model card remite a la upstream de OpenAI.
- La licencia MIT permite uso comercial, pero se recomienda revisar la model card original de OpenAI para condiciones de uso y atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en agosto de 2026; no hay evidencia de validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bjnortier/coreai-whisper-large-v3-turbo-kv-float16
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime oficial de Apple: https://github.com/apple/coreai-models
- Fork del autor con selección de idioma: https://github.com/bjnortier
- CirceKit: https://github.com/bjnortier
- Documentación de Apple Core AI: https://developer.apple.com
- Licencia MIT: https://opensource.org/licenses/MIT
