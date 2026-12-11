# chameleon-ai/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros desarrollado por Cohere y Cohere Labs, publicado como pesos abiertos bajo licencia Apache-2.0. El repositorio aqui descrito, `chameleon-ai/cohere-transcribe-2.0-nano`, no es el modelo original sino una conversion del checkpoint oficial a paquetes `.oasr` para el runtime OpenASR, que permite inferencia nativa en CPU y Apple Silicon sin Python en tiempo de ejecucion.

El modelo cubre 14 idiomas (arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas) y emplea una arquitectura FastConformer encoder-decoder, la misma familia que su hermano mayor Cohere Transcribe 2. Su interes practico esta en el despliegue local: con cuantizacion q8_0 ocupa 512 MB en disco y 662 MB de RAM en pico, con un factor de tiempo real (RTF) de 0,05x en CPU de M1 y 0,02x en GPU de M1.

Esta ficha se centra en los empaquetados OpenASR, que incluyen builds fp16, q8_0 y q4_k. El paquete q4_k, con pesos de precision mixta, obtuvo un 3,42% de tasa de error de caracteres normalizada frente a referencias humanas en 56 grabaciones FLEURS de 14 idiomas, y coincidio con la salida FP16 oficial en 50 de 56 clips tras normalizacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder |
| Parametros totales | 450 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio por ventanas) |
| Tipos de cuantizacion | fp16, q8_0, q4_k (precision mixta) |
| Idiomas soportados | 14: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 |
| Formato de pesos | `.oasr` (contenedor respaldado por GGUF); checkpoint original en safetensors |
| Tamano del repo | 1,8 GB |
| Libreria | openasr |
| Pipeline | automatic-speech-recognition |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer encoder-decoder, una variante de Conformer con atencion por bloques que reduce el coste computacional del encoder manteniendo capacidad de modelado local y global del audio. Es la misma familia arquitectonica y el mismo conjunto de funciones de transcripcion que Cohere Transcribe 2, del que este Nano es el hermano menor con 450 M de parametros.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla de lo que indica la model card. La conversion a `.oasr` realizada por chameleon-ai no modifica los pesos mas alla del cambio de formato y la cuantizacion; el contenedor usa enlace de pesos por mmap sin copia y reutilizacion de buffers de grafo para minimizar el pico de memoria. El checkpoint original se distribuye en safetensors junto con `config.json`, `processor_config.json` y `tokenizer.json`.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas (arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas).
- Reconocimiento automatico del habla en tiempo real o casi real: RTF de 0,05x en CPU de M1 y 0,02x en GPU de M1 con q8_0.
- Ejecucion nativa sin Python en tiempo de inferencia mediante el runtime OpenASR.
- Despliegue en CPU y Apple Silicon, sin necesidad de GPU dedicada.
- Tres niveles de cuantizacion para ajustar memoria y precision (fp16, q8_0, q4_k).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada mas alla del ASR, ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo cabe en 662 MB de RAM con q8_0 y corre a 0,05x RTF en CPU de M1, lo que permite transcribir una hora de audio en unos tres minutos sin enviar datos a la nube.
- Subtitulado automatizado de contenido audiovisual multilingue: los 14 idiomas cubiertos permiten generar subtitulos para audiencias europeas, arabes y del este asiatico con un unico modelo.
- Asistentes de voz en aplicaciones de escritorio: la ausencia de Python en inferencia y el runtime nativo OpenASR facilitan integrar el modelo en aplicaciones compiladas para macOS y Linux.
- Procesamiento por lotes en servidores sin GPU: con un pico de 1,04 GB en fp16 y RTF de 0,06x en CPU, un servidor modesto puede transcribir grandes volumenes de audio sin aceleradores.
- Cumplimiento y privacidad de datos: al ejecutarse en local, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o administrativos con requisitos de confidencialidad.
- Prototipado e investigacion en ASR: la licencia Apache-2.0 y los pesos abiertos permiten ajuste fino y evaluacion sin restricciones comerciales.
- Transcripcion en dispositivos con recursos limitados: el build q4_k ocupa 402 MB en disco, adecuado para equipos con poca memoria o almacenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card del paquete OpenASR:

| Metrica | fp16 | q8_0 | q4_k |
|---|---:|---:|---:|
| Tamano en disco (bytes) | 886.304.032 | 512.011.552 | 402.058.176 |
| RAM pico | 1,04 GB | 662 MB | no disponible |
| RTF · CPU M1 | 0,06x | 0,05x | no disponible |
| RTF · GPU M1 | 0,03x | 0,02x | no disponible |
| Delta WER vs fp16 (clip JFK) | 0,0% | 0,0% | no disponible |

Evaluacion adicional del build q4_k: sobre 56 grabaciones FLEURS de 14 idiomas, coincidio con la salida FP16 oficial en 50 de 56 clips tras normalizacion de texto, con 189 ediciones de caracter sobre 5.524 caracteres de referencia (3,42% de tasa de error de caracteres normalizada).

No se han publicado resultados de benchmarks estandar (MLS, Common Voice, LibriSpeech) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,04 GB en fp16, 662 MB en q8_0 y alrededor de 400 MB en q4_k (pico de RAM medido en subproceso aislado para fp16 y q8_0).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y Apple Silicon (M1 y posteriores). Para GPU dedicada no se documentan requisitos especificos.
- Cabe en cualquier GPU de consumo y en practicamente cualquier equipo moderno, incluidos portatiles de gama baja y dispositivos Apple Silicon.
- Opciones de despliegue: runtime OpenASR (CLI `openasr`), con paquetes `.oasr` respaldados por GGUF. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,02x a 0,06x segun cuantizacion y hardware (M1 CPU/GPU); es decir, entre 16 y 50 veces mas rapido que tiempo real en el clip de prueba de 11 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---:|---|---|---|
| Cohere Transcribe 2.0 Nano (este) | 450 M | 14 | Apache-2.0 | `.oasr` / OpenASR | ASR local sin Python, CPU y Apple Silicon |
| Cohere Transcribe 2 | no disponible | no disponible | Apache-2.0 (segun upstream) | safetensors | Hermano mayor, misma familia FastConformer |
| Whisper (variantes pequenas) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible; al ser un modelo multilingue entrenado por Cohere, es previsible que el rendimiento varie entre idiomas, pero no se aportan cifras por idioma.
- Riesgo de alucinacion: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- El rendimiento medido se limita a 56 clips FLEURS y a un clip JFK de 11 segundos; no hay evaluacion a gran escala publicada en esta ficha.
- La cobertura linguistica se limita a 14 idiomas; no se especifica la lista completa ni el rendimiento por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el paquete redistribuye pesos de Cohere y Cohere Labs; se debe conservar el copyright y el NOTICE originales.
- El modelo depende del runtime OpenASR (version 0.2.1 o posterior); no se garantiza compatibilidad con otros runtimes de inferencia.
- No se documentan limitaciones de longitud de audio ni de contexto; se desconoce el comportamiento con grabaciones muy largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chameleon-ai/cohere-transcribe-2.0-nano
- Modelo base upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio OpenASR: https://github.com/QuintinShaw/openasr
- Sitio web OpenASR: https://openasr.org
- Licencia upstream (README del modelo base): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/blob/5c711e69110b7a9759876fe2e1ad4d831ab7bdc8/README.md
