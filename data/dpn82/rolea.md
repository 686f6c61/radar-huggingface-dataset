# Dpn82/Rolea

## Resumen

Rolea no es un modelo entrenado por su autor, sino un repositorio espejo que empaqueta los artefactos que descarga la aplicación Rolea, un juego de rol narrativo para Android que funciona íntegramente sin conexión. El autor (Dpn82) publica aquí los ficheros necesarios para que la app pueda instalarse aunque falle la descarga desde los repositorios originales de cada componente. El contenido es, por tanto, un agregado de modelos de terceros más un conjunto de voces precalculadas de elaboración propia.

El componente central es Gemma 4 E2B de Google en formato LiteRT-LM (2,6 GB), que actúa como motor narrativo del juego. Le acompañan PocketTTS de Kyutai en español, cuantizado a 8 bits (85 MB), para la síntesis de voz; un fichero de 82 voces precalculadas para PocketTTS (62 MB); y Parakeet TDT 0.6B v3 de NVIDIA en versión int8 vía sherpa-onnx (670 MB) para el reconocimiento de voz. Todo el conjunto está pensado para ejecutarse en el propio dispositivo móvil.

El dato de parámetros que reporta la plataforma (79.623.168, unos 79,6 millones) corresponde al conjunto de pesos safetensors alojados en el repositorio, no al modelo generativo principal: Gemma 4 E2B es un modelo de mayor tamaño cuyo peso real no se refleja en esa cifra. El repositorio ocupa 3,4 GB y declara licencia "other" con el nombre "varias", al heredar las licencias dispares de cada componente (Apache 2.0, CC-BY-4.0 y material propio bajo licencia comercial de ElevenLabs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado de varios modelos: Gemma 4 E2B (transformer, LiteRT-LM), PocketTTS (TTS), Parakeet TDT 0.6B v3 (ASR, arquitectura FastConformer-TDT) |
| Parametros totales | 79.623.168 en los safetensors del repositorio (no representa el tamano del modelo generativo principal); Parakeet TDT 0.6B: 0,6 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PocketTTS en 8 bits (q8); Parakeet en int8; Gemma 4 E2B en formato LiteRT-LM |
| Idiomas soportados | es (espanol) |
| Licencia | other ("varias"): Apache 2.0 (Gemma 4 E2B), CC-BY-4.0 (PocketTTS, Parakeet), voces bajo licencia comercial de ElevenLabs |
| Formato de pesos | litertlm (Gemma), GGUF (PocketTTS y voces), sherpa-onnx int8 (Parakeet) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye artefactos ya entrenados por terceros. Gemma 4 E2B es un transformer de Google distribuido en formato LiteRT-LM, pensado para inferencia en dispositivo. PocketTTS de Kyutai es un sistema de síntesis de voz convertido a GGUF y comprimido a 8 bits por el autor. Parakeet TDT 0.6B v3 de NVIDIA es un modelo de reconocimiento de voz automático basado en FastConformer con decodificación TDT (Token-and-Duration Transducer), usado aquí en su versión int8 de sherpa-onnx (k2-fsa). Las 82 voces de personaje fueron creadas por el autor con ElevenLabs (plan de pago con licencia comercial) y convertidas a voces precalculadas de PocketTTS.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que la model card solo describe el empaquetado de archivos. La innovación técnica relevante es de integración: combinar narración (LLM), síntesis de voz (TTS) y reconocimiento de voz (ASR) en un pipeline totalmente offline sobre Android, con formatos optimizados para ejecución local (LiteRT-LM, GGUF, sherpa-onnx).

## Capacidades

- Narración de historias de rol en español mediante Gemma 4 E2B, con generación de texto conversacional multi-turno.
- Síntesis de voz en español con PocketTTS, incluyendo 82 voces de personaje precalculadas.
- Reconocimiento de voz en español con Parakeet TDT 0.6B v3 (int8) para entrada por micrófono.
- Funcionamiento 100 % sin conexión: todos los modelos se descargan una vez y se ejecutan en el dispositivo.
- Pipeline integrado de juego: el usuario habla, el ASR transcribe, el LLM narra y el TTS responde con voz.
- Soporte de descarga con espejo de respaldo para garantizar la instalación de la app.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito para este empaquetado.

## Casos de uso

- Juego de rol narrativo offline en Android: la app usa Gemma 4 E2B para generar la historia en tiempo real sin depender de red, lo que permite jugar en cualquier lugar.
- Accesibilidad por voz: usuarios que prefieren hablar en lugar de escribir se benefician del ASR Parakeet int8 y de la respuesta hablada de PocketTTS.
- Narrativa con voces diferenciadas: las 82 voces precalculadas permiten asignar timbres distintos a personajes, mejorando la inmersión sin coste de síntesis en tiempo real.
- Distribución resiliente: el repositorio actúa como espejo de descarga, de modo que la app sigue siendo instalable aunque fallen los repositorios originales de Google, Kyutai o NVIDIA.
- Prototipado de pipelines de voz en dispositivo: sirve como referencia de integración de LLM + TTS + ASR con formatos LiteRT-LM, GGUF y sherpa-onnx sobre Android.
- Investigación en experiencias conversacionales locales: útil para estudiar latencia, consumo y calidad de un stack de voz completo ejecutado en un móvil.
- Preservación de un juego narrativo: al empaquetar todos los artefactos, el repositorio conserva la experiencia jugable frente a cambios o retiradas en los repositorios upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 3,4 GB para el conjunto completo de archivos (2,6 GB Gemma, 85 MB PocketTTS, 62 MB voces, 670 MB Parakeet).
- VRAM/RAM estimada para inferencia: no disponible de forma desglosada; el diseño apunta a ejecución en dispositivo móvil Android, por lo que se requiere un terminal con RAM suficiente para cargar el LLM y los modelos de voz de forma secuencial o concurrente.
- GPU recomendadas: no aplica en el escenario objetivo (móvil); para pruebas en escritorio se podría usar cualquier GPU consumer, pero no hay datos publicados.
- ¿Cabe en GPU consumer? Los componentes de voz (85 MB y 670 MB) sí; Gemma 4 E2B en LiteRT-LM está pensado para móvil, no para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (Gemma), llama.cpp/GGUF (PocketTTS), sherpa-onnx (Parakeet). No se documenta soporte de vLLM ni TGI para este empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rolea (este repo) | 79,6 M en safetensors del repo (agregado) | no disponible | Stack de juego offline (LLM + TTS + ASR) | other ("varias") | Hugging Face, espejo |
| Gemma 4 E2B (litert-community) | no disponible | no disponible | LLM para dispositivo | Apache 2.0 | Hugging Face |
| PocketTTS (Kyutai) | no disponible | no aplica | TTS | CC-BY-4.0 | GitHub / Hugging Face |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6 mil millones | no aplica | ASR | CC-BY-4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos componentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único ni entrenado por el autor: es un espejo de artefactos de terceros; evaluar su calidad equivale a evaluar cada componente por separado.
- El dato de 79,6 M de parámetros de la plataforma no describe el LLM principal y puede inducir a error si se usa como referencia de tamaño.
- Licencia "other"/"varias": el uso comercial debe verificar cada componente por separado (Apache 2.0, CC-BY-4.0 y voces con licencia comercial de ElevenLabs).
- Las voces de personaje solo están disponibles en este repositorio y no en los upstream, lo que crea dependencia de este espejo.
- El modelo está orientado exclusivamente al español; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente a Gemma 4 E2B en la narración, sin datos publicados sobre mitigaciones.
- No hay información sobre sesgos, contexto máximo ni rendimiento medido; no se recomienda para producción fuera del contexto del juego sin evaluación previa.
- La fecha de creación del repositorio (2026-12-10) y la referencia a "Gemma 4 E2B" deben tratarse con cautela: no se dispone de verificación independiente en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dpn82/Rolea
- Gemma 4 E2B LiteRT-LM (origen): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- PocketTTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Parakeet TDT 0.6B v3 int8 (sherpa-onnx): https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
