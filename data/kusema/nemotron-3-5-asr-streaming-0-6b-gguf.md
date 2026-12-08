# kusema/nemotron-3.5-asr-streaming-0.6b-gguf

## Resumen

Nemotron 3.5 ASR Streaming 0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por NVIDIA, disenado especificamente para transcripcion en streaming con baja latencia. Con 637.991.968 parametros (aproximadamente 0,64 mil millones), se posiciona como una opcion ligera para dictado en tiempo real y transcripcion continua, un nicho donde los modelos ASR tradicionales suelen priorizar precision sobre velocidad.

El repositorio analizado, `kusema/nemotron-3.5-asr-streaming-0.6b-gguf`, no es el modelo original sino un espejo (mirror) creado por el equipo de Kusema, una aplicacion de dictado para Windows. Contiene una unica copia sin modificar del archivo GGUF cuantizado a Q8_0, generado por el proyecto transcribe.cpp a partir del modelo original de NVIDIA. El espejo existe para garantizar que el archivo descargado por la aplicacion coincida en tamano y SHA-256 con lo que Kusema verifica tras cada descarga.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue practico: un modelo ASR de NVIDIA empaquetado en GGUF para su uso con el runtime transcribe.cpp. Para desarrolladores que necesiten transcripcion en tiempo real en aplicaciones de escritorio o sistemas embebidos, este formato ofrece una via de integracion concreta, aunque la informacion publica sobre el modelo base es limitada en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 637.991.968 (aproximadamente 0,64 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (archivo `nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf`, 751.094.240 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre del modelo indica que esta optimizado para streaming, lo que en el contexto ASR suele implicar mecanismos de atencion con ventanas deslizantes o estados recurrentes que permiten emitir transcripciones parciales sin esperar a la senal completa. Sin embargo, no se confirma en la informacion disponible si se trata de un transformer puro, un modelo con atencion por bloques o una arquitectura hibrida.

Respecto al entrenamiento, no se especifican el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. El repositorio es un espejo de un artefacto ya cuantizado por transcribe.cpp, y remite a la pagina del modelo original de NVIDIA para obtener detalles sobre usos previstos, limitaciones y benchmarks. La unica innovacion tecnica documentada en este repositorio es el propio proceso de conversion a GGUF y cuantizacion Q8_0, que reduce el peso a aproximadamente 751 MB manteniendo una precision de 8 bits por peso.

## Capacidades

- Reconocimiento automatico del habla (ASR): tarea principal del modelo, segun el pipeline declarado `automatic-speech-recognition`.
- Transcripcion en streaming: el nombre del modelo indica soporte para procesamiento continuo de audio con emision incremental de texto, adecuado para dictado en tiempo real.
- Integracion con transcribe.cpp: el archivo GGUF esta pensado para ejecutarse con este runtime, lo que habilita despliegue local en aplicaciones de escritorio.
- Uso en aplicaciones de dictado: el espejo existe precisamente para alimentar la aplicacion Kusema en Windows.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se integra mediante transcribe.cpp en la aplicacion Kusema para Windows, convirtiendo voz en texto en local sin depender de servicios en la nube. Su tamano de 0,64 mil millones de parametros y su cuantizacion Q8_0 lo hacen manejable en equipos de consumo.
- Transcripcion en tiempo real de reuniones: al estar disenado para streaming, puede emitir texto parcial mientras se habla, lo que permite subtitulado en vivo o actas colaborativas con latencia reducida.
- Subtitulado automatico de video: integrado en pipelines de postproduccion, el modelo puede generar subtitulos a partir de pistas de audio, con la ventaja de ejecutarse localmente y evitar el envio de contenido sensible a terceros.
- Asistentes de voz para accesibilidad: personas con movilidad reducida pueden usar el modelo para escribir por voz en sistemas operativos o aplicaciones, con un runtime ligero que no requiere GPU dedicada necesariamente.
- Notas de voz transcritas en movilidad: aplicaciones de productividad personal pueden convertir grabaciones de audio en texto estructurado usando el GGUF con transcribe.cpp en portatiles convencionales.
- Procesamiento por lotes de audio en entornos con recursos limitados: al ser un modelo pequeno (menos de 800 MB en Q8_0), puede desplegarse en servidores modestos o incluso en dispositivos edge para transcribir archivos de audio sin infraestructura GPU de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 751.094.240 bytes (aproximadamente 716 MiB). En inferencia, el consumo de memoria adicional por estados intermedios y buffers de audio es moderado; se estima un uso total en el rango de 1 a 2 GB, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano del modelo, cabria esperar buen funcionamiento en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en Apple Silicon, pero esto no esta confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano del archivo, aunque no hay confirmacion oficial.
- Opciones de despliegue: transcribe.cpp (runtime declarado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al tratarse de un modelo ASR no es directamente compatible con los runtimes habituales de LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas del artefacto:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusema/nemotron-3.5-asr-streaming-0.6b-gguf (este) | 637.991.968 | no disponible | GGUF Q8_0 | OpenMDW 1.1 | Hugging Face (espejo) |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | 637.991.968 | no disponible | safetensors (previsiblemente) | OpenMDW 1.1 | Hugging Face |
| handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf (fuente de la conversion) | 637.991.968 | no disponible | GGUF (multiples cuantizaciones, previsiblemente) | OpenMDW 1.1 | Hugging Face |

No se identifican en la informacion proporcionada otros modelos ASR de tamano y caracteristicas equiparables para una comparacion tecnica rigurosa.

## Limitaciones y advertencias

- Es un espejo, no el modelo original: el repositorio no anade mejoras ni correcciones; cualquier problema del modelo base se hereda tal cual.
- Informacion incompleta: no se detallan arquitectura, idiomas, contexto, benchmarks ni limitaciones del modelo base en este repositorio; se remite a la pagina de NVIDIA para esos datos.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con terminos especificos; es imprescindible revisar sus condiciones antes de un uso comercial, ya que no es una licencia permisiva generica como Apache 2.0 o MIT.
- Riesgo de alucinacion en ASR: como todo modelo de reconocimiento del habla, puede producir transcripciones incorrectas en audio con ruido, acentos no representados en entrenamiento o vocabulario tecnico, sin que se hayan documentado aqui las tasas de error.
- Cobertura linguistica desconocida: al no especificarse los idiomas soportados, no se puede garantizar su funcionamiento en castellano u otras lenguas sin verificacion empirica.
- Dependencia de transcribe.cpp: el archivo esta empaquetado para ese runtime concreto; no es directamente utilizable con otros frameworks sin conversion adicional.
- Un solo archivo publicado: solo se ofrece Q8_0, sin alternativas de cuantizacion mas agresivas (Q4, Q5) que reduzcan aun mas el peso para entornos muy restringidos.
- Sin soporte declarado del autor original: Kusema no esta afiliado ni respaldado por NVIDIA, por lo que no hay garantias de soporte oficial sobre este artefacto.

## Enlaces

- Repositorio del espejo: https://huggingface.co/kusema/nemotron-3.5-asr-streaming-0.6b-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio de la conversion GGUF original: https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Kusema: https://github.com/neulinc/kusema
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
