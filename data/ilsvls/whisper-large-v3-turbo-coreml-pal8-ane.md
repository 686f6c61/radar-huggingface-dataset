# ilsvls/whisper-large-v3-turbo-coreml-pal8-ane

## Resumen

Whisper Large-v3 Turbo Core ML para Apple Neural Engine es un paquete de ejecución derivado de OpenAI Whisper Large-v3 Turbo, empaquetado en formato Core ML por el usuario ilsvls y optimizado para su ejecución en Apple Silicon y en la Neural Engine (ANE). No se trata de un checkpoint original de PyTorch, sino de artefactos compilados (`.mlmodelc`) listos para cargarse mediante las APIs de Core ML en macOS y plataformas Apple compatibles.

El modelo resuelve el problema de desplegar reconocimiento automático del habla (ASR) de alta calidad de forma local en hardware Apple, evitando la dependencia de frameworks de Python como Transformers y aprovechando la aceleración por hardware de la Neural Engine. Incluye el encoder de audio, el frontend de mel-espectrograma, los decodificadores de texto, los embeddings y los activos de tokenizer y alineamiento.

La relevancia actual radica en la demanda de transcripción privada y de baja latencia en dispositivos Apple: al ejecutarse en local, los datos de audio no salen del equipo. El paquete usa una configuración de alineamiento de 20 segundos y está pensado para plataformas Apple compatibles con Core ML. La información disponible no detalla el número exacto de parámetros ni la longitud de contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) empaquetado en Core ML; encoder de audio, mel-espectrograma y decodificadores de texto compilados |
| Parametros totales | no disponible (derivado de Whisper Large-v3 Turbo; el paquete no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (configuracion de alineamiento de 20 segundos) |
| Tipos de cuantizacion | pesos en formato Core ML compilado; embeddings en `f16`; el nombre del repo indica `pal8` (no se detalla el esquema exacto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilados (Core ML), embeddings `.f16`, activos de tokenizer y alineamiento |

## Arquitectura y entrenamiento

El paquete se basa en la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla. El encoder procesa representaciones de mel-espectrograma del audio y el decoder genera tokens de texto de forma autorregresiva. En este repositorio, cada componente se ha compilado por separado en bundles Core ML: `AudioEncoder.mlmodelc`, `MelSpectrogram.mlmodelc`, `TextDecoder.mlmodelc` y `TextDecoderExtra.mlmodelc`, junto con embeddings `embed_tokens.f16` y `embed_positions.f16`.

Los artefactos derivan del paquete `mashbox-labs/whisper-large-v3-turbo-coreml-ane` (revisión `de87901cec84f4e7e1ab8f2b2f5dab629fde05d3`), cuyo checkpoint original es `openai/whisper-large-v3-turbo` (revisión `41f01f3f`). No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el empaquetado para ejecución en la Neural Engine con una configuración de alineamiento de 20 segundos, que condiciona la colocación del cómputo en ANE según la versión de sistema operativo y el hardware.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución local en Apple Silicon y Apple Neural Engine, sin necesidad de cargar el modelo con `from_pretrained` de Transformers.
- Procesamiento de audio con frontend de mel-espectrograma incluido en el paquete.
- Generación de texto mediante decodificadores compilados, con activos de tokenizer incluidos.
- Alineamiento temporal con configuración de 20 segundos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio adicional: no disponible (el paquete es exclusivamente ASR).

## Casos de uso

- Transcripción local de reuniones: el paquete permite convertir audio de reuniones en texto dentro de un Mac con Apple Silicon, manteniendo el contenido sensible en el dispositivo y sin enviar audio a servicios externos.
- Subtitulado de vídeo: integrado en una aplicación macOS, el modelo puede generar transcripciones con alineamiento temporal de 20 segundos, útil para producir subtítulos sincronizados en flujos de postproducción.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse sobre Core ML y ANE, ofrece transcripción de baja latencia integrable en editores de texto o herramientas de productividad nativas de Apple.
- Notas clínicas o legales con requisitos de privacidad: la ejecución local evita la transferencia de grabaciones confidenciales a la nube, lo que facilita el cumplimiento de políticas internas de protección de datos.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones almacenadas para construir índices de texto consultables, aprovechando la aceleración por hardware en equipos Apple.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en aplicaciones macOS, con procesamiento en el propio equipo.
- Prototipado de pipelines ASR en investigación: permite evaluar el comportamiento de Whisper Large-v3 Turbo en hardware Apple sin montar un entorno Python completo, usando directamente las APIs de Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a memoria unificada de Apple Silicon y a la Neural Engine, no a GPUs discretas.
- GPU recomendadas: no aplica en el sentido convencional; requiere Apple Silicon (M-series) y una versión de macOS compatible con Core ML y ANE.
- Cabe en GPU de consumo: no aplica; el despliegue es en hardware Apple con memoria unificada, no en GPUs NVIDIA o AMD.
- Opciones de despliegue: APIs de Core ML en macOS; no es cargable con Transformers `from_pretrained`. El paquete incluye bundles `.mlmodelc` compilados específicos de plataforma.
- Latencia y throughput: no disponibles; dependen de la versión de sistema operativo y del modelo de chip Apple, según indican las notas de ejecución del autor.
- Tamaño del repositorio: 3,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilsvls/whisper-large-v3-turbo-coreml-pal8-ane | no disponible | no disponible (alineamiento 20 s) | Core ML (`.mlmodelc`) | MIT | Hugging Face |
| mashbox-labs/whisper-large-v3-turbo-coreml-ane | no disponible | no disponible | Core ML | no disponible en la informacion | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible en la informacion | PyTorch (safetensors/bin) | no disponible en la informacion | Hugging Face |

La comparación se limita a los artefactos citados en la model card; no se dispone de datos de rendimiento ni de recuento de parámetros para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El paquete es específico de plataforma: los bundles `.mlmodelc` compilados no son portables a otros sistemas ni cargables con Transformers.
- La ejecución y la colocación en ANE dependen de la versión de macOS y del hardware Apple; el comportamiento puede variar entre equipos.
- No se documentan los idiomas soportados ni la cobertura multilingüe en la información disponible.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR; no se aportan métricas de error (WER) en la información disponible.
- No se detallan sesgos conocidos del modelo base ni del proceso de conversión.
- La licencia es MIT, lo que en principio permite uso comercial, pero conviene verificar las condiciones del checkpoint original de OpenAI Whisper y del paquete intermedio `mashbox-labs` antes de un despliegue en producción.
- El nombre del repositorio sugiere una cuantización `pal8`, pero no se especifica el esquema exacto ni su impacto en la precisión.
- No hay datos publicados de latencia, throughput ni consumo de memoria para configuraciones concretas de hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreml-pal8-ane
- Paquete Core AI PAL8 ANE alternativo: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreai-pal8-ane
- Paquete Core ML de origen: https://huggingface.co/mashbox-labs/whisper-large-v3-turbo-coreml-ane
- Checkpoint original: https://huggingface.co/openai/whisper-large-v3-turbo
