# algoprog/subtitle-models

## Resumen

`algoprog/subtitle-models` es un repositorio de empaquetado que reúne tres modelos distintos en formato GGUF para construir un pipeline completo de generacion de subtitulos a partir del audio de un video, de forma local y sin enviar datos a servicios externos. No es un modelo entrenado por algoprog: son copias sin modificar de archivos publicados por terceros, agrupadas para que una aplicacion pueda descargarlos desde un unico punto y verificar su integridad mediante SHA-256.

El conjunto combina deteccion de actividad de voz (Silero VAD v6.2.0, 0,9 MB), reconocimiento automatico del habla en aproximadamente 100 idiomas (Whisper large-v3-turbo cuantizado en q5_0, 574 MB, ~1.942 millones de parametros totales en los pesos completos segun metadatos del Hub) y traduccion entre 150 idiomas (Index-Translate-2B en Q4_K_M, 1,31 GB). Los dos primeros se ejecutan con whisper.cpp y el tercero con llama.cpp, de modo que el pipeline completo cabe en un ordenador convencional.

Su relevancia radica en la reproducibilidad y la huella de recursos: alrededor de 1,9 GB en disco para cubrir transcripcion multilingue, segmentacion y traduccion, con licencias permisivas (MIT y Apache-2.0) y sin dependencia de APIs de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: Silero VAD (deteccion de voz) + Whisper large-v3-turbo (ASR, transformer encoder-decoder) + Index-Translate-2B (traduccion, LLM) |
| Parametros totales | 1.942.653.248 (suma de los pesos completos, metadatos del Hub); por componente: VAD 0,9 MB, Whisper 574 MB (q5_0), Index-Translate-2B 1,31 GB (Q4_K_M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGML/GGUF: q5_0 para Whisper, Q4_K_M para Index-Translate-2B; VAD en binario GGML de 0,9 MB |
| Idiomas soportados | Multilingue: ~100 idiomas en reconocimiento (Whisper), 150 idiomas en traduccion (Index-Translate-2B) |
| Licencia | MIT (Silero VAD, Whisper/whisper.cpp) y Apache-2.0 (Index-Translate-2B); el repositorio se declara como `license: other` con nombre `mit-and-apache-2.0` |
| Formato de pesos | GGML/GGUF (`.bin` y `.gguf`), compatible con whisper.cpp y llama.cpp |

## Arquitectura y entrenamiento

El repositorio no entrena ni convierte nada: agrupa tres modelos independientes con arquitecturas distintas. Silero VAD v6.2.0 es un detector de actividad de voz ligero (0,9 MB) que segmenta el audio y decide donde hay voz, evitando que el ASR invente texto en silencios. Whisper large-v3-turbo es el modelo de reconocimiento de OpenAI convertido a GGML por los autores de whisper.cpp, cuantizado a q5_0; es una variante reducida en capas del decodificador respecto a large-v3 para acelerar la inferencia manteniendo el encoder. Index-Translate-2B es un modelo de traduccion de 2.000 millones de parametros cuantizado a Q4_K_M, publicado por IndexTeam con informe tecnico asociado (arXiv:2609.40181).

La innovacion practica no esta en un componente individual sino en la orquestacion: la VAD guia a whisper.cpp (`--vad --vad-model`) para segmentar, y el resultado de la transcripcion se pasa a llama-server con `--reasoning-budget 0` para traducir con un prompt directo ("Translate the following text into <idioma>..."). No hubo RLHF, DPO ni ajuste adicional documentado en este repositorio; cada componente conserva el entrenamiento de su autor original.

## Capacidades

- Deteccion de actividad de voz (VAD) para filtrar silencios y reducir alucinaciones del ASR.
- Reconocimiento automatico del habla en aproximadamente 100 idiomas con Whisper large-v3-turbo.
- Salida directa en formato SRT mediante `whisper-cli -osrt`, lo que cubre el formato estandar de subtitulos.
- Traduccion entre 150 idiomas con Index-Translate-2B, incluyendo idiomas poco frecuentes.
- Procesado completamente local y offline, sin envio de audio a terceros.
- Soporte de `endpoints_compatible` segun las etiquetas del Hub.
- Interfaz conversacional en el sentido de que el modelo de traduccion se invoca con prompt de instruccion en lenguaje natural.
- Funcionamiento en CPU gracias a los formatos GGML/GGUF; no se documenta soporte de tool calling, agentes, vision ni modo thinking.

## Casos de uso

- Generacion de subtitulos para videos de YouTube o plataformas similares: `whisper-cli` con la VAD produce un `.srt` en un solo comando y en local, adecuado para creadores que quieren subtitular en varios idiomas sin subir el audio a un servicio.
- Traduccion de subtitulos ya existentes: el archivo SRT se pasa a `llama-server` con el prompt "Translate the following text into <idioma>...", aprovechando los 150 idiomas de Index-Translate-2B para publicar la version traducida.
- Archivado de reuniones y transcripciones corporativas: procesar grabaciones internas sin salida de datos, util cuando hay requisitos de confidencialidad y el hardware es una oficina sin GPU dedicada.
- Subtitulado de contenido docente y MOOC: transcripcion multilingue con segmentado por VAD que evita alucinaciones en pausas, apto para largas horas de clase.
- Generacion de subtitulos para cine y archivo audiovisual doméstico: el pipeline completo cabe en un portatil (1,9 GB en disco) y permite reconstruir la pista de texto de grabaciones antiguas.
- Integracion en herramientas de edicion de video como plugin local: el proyecto puede descargar los tres archivos desde un unico repositorio y verificar las sumas SHA-256 antes de ejecutarlos, simplificando la distribucion.
- Transcripcion de entrevistas y periodismo: la combinacion de VAD y ASR reduce invenciones en silencios y permite revision humana rapida antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del repositorio indica explicitamente que no se midio nada para este empaquetado y remite a las paginas de los modelos originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano en disco, el pipeline completo ocupa ~1,9 GB, por lo que cabe holgadamente en cualquier GPU con 4 GB de VRAM o mas, y funciona solo con CPU.
- GPU recomendadas: no hay requisitos detallados; cualquier GPU consumer (GTX 1060 o superior, RTX 3050, RTX 3060, RTX 4090) puede ejecutar los modelos; en entornos de servidor, A100 o H100 no son necesarias.
- Cabe en consumer GPU: si, y tambien en portatiles sin GPU dedicada mediante ejecucion en CPU con whisper.cpp y llama.cpp.
- Opciones de despliegue: whisper.cpp (para VAD y Whisper), llama.cpp / llama-server (para Index-Translate-2B); no se documenta integracion con vLLM, TGI ni Ollama en la model card.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros (pesos) | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| algoprog/subtitle-models (paquete) | 1.942.653.248 (suma, pesos completos) | No disponible | ~100 ASR / 150 traduccion | MIT + Apache-2.0 | GGML/GGUF | Pipeline completo empaquetado, sin reentrenamiento |
| openai/whisper-large-v3-turbo | No disponible en esta ficha | No disponible | ~100 | MIT | safetensors (original) | Solo ASR, sin VAD ni traduccion |
| IndexTeam/Index-Translate-2B-GGUF | 2B | No disponible | 150 | Apache-2.0 | GGUF | Solo traduccion; componente del paquete |
| snakers4/silero-vad | 0,9 MB | No disponible | N/A | MIT | GGML / PyTorch | Solo VAD; componente del paquete |

Los modelos comparables son, en realidad, los componentes individuales del repositorio con sus originales en safetensors o PyTorch. La ventaja del paquete es la verificacion de integridad y la descarga unificada; la desventaja es que no introduce mejoras respecto a los originales.

## Limitaciones y advertencias

- El reconocimiento del habla comete errores con musica alta, ruido, varias personas hablando a la vez y en idiomas con pocos datos de entrenamiento; por eso se incluye la VAD.
- En silencios o zonas sin voz, Whisper puede inventar palabras si no se le guia con la VAD.
- Index-Translate-2B es un modelo pequeno: falla en nombres propios, refranes y atribuciones de quien habla, y rinde peor en idiomas raros.
- No se han publicado mediciones propias en este repositorio; los datos de rendimiento deben buscarse en las paginas de los autores originales.
- No debe usarse en contextos donde un error causa dano (medico, legal) sin revision humana.
- Licencia `other` en el Hub con nombre `mit-and-apache-2.0`: conviene revisar el texto completo en la carpeta `licenses` del repositorio para confirmar compatibilidad con uso comercial.
- Al ser copias sin cambios de terceros, la trazabilidad de versiones depende de los repositorios originales (OpenAI, IndexTeam, Silero, ggml-org).
- No hay documentacion sobre contexto largan para el modelo de traduccion, por lo que textos muy largos pueden requerir troceado manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/algoprog/subtitle-models
- Licencias: https://huggingface.co/algoprog/subtitle-models/tree/main/licenses
- ggml-org/whisper-vad: https://huggingface.co/ggml-org/whisper-vad
- ggerganov/whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- CLI de whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Silero VAD: https://github.com/snakers4/silero-vad
- openai/whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- IndexTeam/Index-Translate-2B: https://huggingface.co/IndexTeam/Index-Translate-2B
- IndexTeam/Index-Translate-2B-GGUF: https://huggingface.co/IndexTeam/Index-Translate-2B-GGUF
- Informe tecnico de Index-Translate: https://arxiv.org/abs/2609.40181
- llama.cpp: https://github.com/ggml-org/llama.cpp
