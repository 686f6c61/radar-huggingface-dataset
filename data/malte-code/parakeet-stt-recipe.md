# Malte-Code/parakeet-stt-recipe

## Resumen

`Malte-Code/parakeet-stt-recipe` no es un modelo de pesos, sino una receta de despliegue del repositorio ai-stack para ejecutar el modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3 sobre CPU, con una API compatible con el esquema de OpenAI. La receta declara la versión 1.0.0 de `parakeet-stt` y automatiza la instalación de dependencias y la puesta en marcha del servicio para 25 idiomas europeos.

El modelo subyacente, `nvidia/parakeet-tdt-0.6b-v3`, emplea una arquitectura TDT (Token-and-Duration Transducer) de NVIDIA y se distribuye con licencia CC-BY-4.0 según la propia model card. La receta resulta relevante para desarrolladores que necesiten transcripción de voz local y sin dependencia de GPU: las mediciones publicadas en la model card reportan 1,52 segundos por petición y 13,3 segundos de audio procesados por segundo de cómputo sobre una DGX Spark (GB10, 128 GB) en CPU, con 20 segundos de voz sintética en alemán.

La ficha recoge únicamente los datos disponibles en la información proporcionada, que procede de la model card y de los metadatos de Hugging Face; los campos no documentados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) de NVIDIA, según la nomenclatura del modelo base `nvidia/parakeet-tdt-0.6b-v3`; detalle de capas no disponible |
| Parámetros totales | 0,6 B (según el identificador del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 25 idiomas europeos (la model card no los enumera uno a uno) |
| Licencia | CC-BY-4.0, aplicable a los pesos del modelo base; la receta se declara sin licencia en los metadatos de Hugging Face |
| Formato de pesos | no disponible (la receta no contiene pesos; remite a `nvidia/parakeet-tdt-0.6b-v3`) |

Datos operativos de la receta:

| Elemento | Valor |
|---|---|
| Versión de receta | `parakeet-stt` 1.0.0 (marcada como recomendada) |
| Requisito de ai-stack | 0,2.0 o superior |
| Máquina objetivo | aarch64, GB10, 1 nodo |
| Memoria requerida | 16 GiB de MemTotal como mínimo |
| Disco | 2 GiB |
| Imagen | `debian@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c`, plan de compilación `cpu` |
| Revisión de pesos | `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` |
| Login requerido | no |

## Arquitectura y entrenamiento

La receta desplegada ejecuta el motor NVIDIA NeMo-Speech.cpp sobre los pesos de `nvidia/parakeet-tdt-0.6b-v3`. La familia TDT de Parakeet es un transductor que predice conjuntamente tokens y duraciones, pero la información proporcionada no incluye detalles sobre número de capas, mecanismos de atención, datos de entrenamiento, número de tokens, composición del corpus ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura TDT.

Lo que sí detalla la model card es el propio artefacto de despliegue: la receta instala y arranca el servicio mediante los comandos `./scripts/recipe.sh show parakeet-stt`, `./scripts/recipe.sh install parakeet-stt` y `./apps/sprache/install.sh parakeet`. La instalación no arranca nada por sí sola; es el último comando el que inicia el modelo. La receta no ejecuta código propio desde el repositorio y no almacena pesos: estos se descargan de la fuente upstream citada.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) con salida de texto transcrito.
- Soporte de 25 idiomas europeos según la model card; no se detalla la lista completa ni la cobertura por idioma.
- Exposición del servicio mediante una API de estilo OpenAI, lo que facilita integrarlo con clientes compatibles.
- Ejecución en CPU, sin necesidad de GPU, en máquinas aarch64 con GB10.
- Procesamiento orientado a lotes de peticiones secuenciales: las mediciones se tomaron con una petición a la vez.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio adicional o modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá de los 25 idiomas europeos indicados.

## Casos de uso

- Transcripción local de reuniones en CPU: el servicio, expuesto como API de estilo OpenAI, permite enviar fragmentos de audio y recibir texto sin depender de GPU ni de servicios en la nube, con la latencia de 1,52 s por petición documentada para audio de 20 segundos.
- Subtitulado de vídeo con voz en idiomas europeos: el modelo cubre 25 idiomas del marco europeo, lo que permite generar subtítulos en un único pipeline para contenidos multilingües sin transcribir en la nube.
- Cumplimiento de privacidad en entornos sanitarios o legales: al ejecutarse completamente en local sobre CPU, la receta evita enviar grabaciones de voz a terceros, requisito habitual en tratamiento de datos sensibles.
- Despliegue en equipos de borde con CPU ARM64: la receta está validada para aarch64 con GB10 y 16 GiB de memoria, por lo que encaja en nodos compactos donde no hay GPU disponible.
- Integración en pipelines de atención al cliente: la API compatible con OpenAI permite suplantar endpoints de transcripción existentes como capa local, manteniendo el formato de petición y respuesta.
- Procesamiento por lotes de archivos de audio almacenados: con un rendimiento de 13,3 segundos de audio por segundo de cómputo, se pueden transcribir horas de grabaciones archivo por archivo o en una cola secuencial.
- Prototipado de asistentes de voz sin infraestructura GPU: la instalación en dos pasos descrita (`recipe.sh install` y `apps/sprache/install.sh`) permite levantar un backend de ASR funcional en minutos en una máquina de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni WER sobre Common Voice, LibriSpeech u otros corpus, ni comparativas con modelos alternativos). Las únicas métricas publicadas son de despliegue de la receta:

| Métrica | Valor | Condiciones |
|---|---|---|
| Segundos por petición | 1,52 | 20 s de voz sintética en alemán, una petición a la vez, mediana de 5 |
| Segundos de audio por segundo de cómputo | 13,3 | ídem |
| Entorno de medición | DGX Spark (GB10, 128 GB) | CPU con un modelo generativo cargado simultáneamente |
| Fecha de medición | 2026-12-27 | receta `parakeet-stt` 1.0.0 |

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración documentada; el despliegue está validado en CPU. No se proporciona estimación de memoria en GPU.
- GPU recomendadas: no disponibles; la receta está probada únicamente en CPU sobre DGX Spark (GB10).
- Cabe en GPU de consumo: no está documentado; la propuesta de la receta es precisamente evitar GPU.
- Memoria del sistema: al menos 16 GiB de MemTotal.
- Disco: 2 GiB.
- Arquitectura: aarch64 con un nodo; no se documenta soporte para x86-64.
- Software: ai-stack 0.2.0 o superior; imagen `debian@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c` con plan de compilación `cpu`; motor NVIDIA NeMo-Speech.cpp.
- Opciones de despliegue: la única documentada es ai-stack con los comandos `recipe.sh show`, `recipe.sh install` y `apps/sprache/install.sh`. No se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de texto.
- Latencia y throughput: 1,52 s por petición de 20 s de audio y 13,3 s de audio por segundo de cómputo, medidos en las condiciones anteriores. No se documentan métricas con concurrencia superior a una petición.

## Comparativa con modelos similares

No hay datos en la información proporcionada para construir una comparativa con otros modelos de transcripción (Whisper, Vosk, Wav2Vec2 u otros). Se incluyen los datos del modelo base como única referencia verificable.

| Aspecto | `Malte-Code/parakeet-stt-recipe` | `nvidia/parakeet-tdt-0.6b-v3` | Alternativas tipo Whisper |
|---|---|---|---|
| Naturaleza | Receta de despliegue | Modelo ASR parakeet TDT | no disponible en la información |
| Parámetros | 0,6 B (heredados de la receta base) | 0,6 B (según la búsqueda) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Idiomas | 25 europeos | 25 europeos | no disponible |
| Licencia | no indicada en la receta; los pesos CC-BY-4.0 | CC-BY-4.0 | no disponible |
| Disponibilidad | Hugging Face, ligada a ai-stack y aarch64 | Hugging Face, revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` | no disponible |
| Rendimiento | 1,52 s/petición (CPU, condiciones documentadas) | no disponible en la información | no disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una receta de ai-stack que instala y arranca `nvidia/parakeet-tdt-0.6b-v3`. Sin ai-stack 0.2.0 o superior no es ejecutable.
- La licencia declarada en los metadatos de Hugging Face del repositorio es "no disponible"; la licencia aplicable a los pesos es CC-BY-4.0 según la model card. Debe verificarse la obligatoriedad de atribución antes de un uso comercial.
- El despliegue documentado está restringido a máquinas aarch64 con GB10 y 1 nodo; no hay evidencia de funcionamiento en x86-64 u otras GPU.
- No se proporcionan métricas de calidad del reconocimiento (WER) por idioma, por lo que no es posible evaluar su precisión real en castellano u otros idiomas europeos.
- Las mediciones de latencia se tomaron con voz sintética en alemán y una sola petición simultánea, en una máquina con un modelo generativo cargado; no representan concurrencia ni audio real en múltiples idiomas.
- Existe riesgo de alucinación de texto propio de los modelos ASR y de degradación con audio ruidoso, solapado o con acentos poco representados; la información disponible no cuantifica estos casos.
- La lista completa de los 25 idiomas europeos y el comportamiento por defecto en detección de idioma no se documentan.
- No se documentan límites máximos de duración de audio por petición, por lo que la compatibilidad con audios largos debe validarse internamente.
- Los checksums SHA-256 de `recipe.toml` y `config.toml` están publicados y deben verificarse tras la instalación para evitar ejecuciones de archivos modificados.

## Enlaces

- Receta en Hugging Face: https://huggingface.co/Malte-Code/parakeet-stt-recipe
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor: https://github.com/NVIDIA/NeMo-Speech.cpp
