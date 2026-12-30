# lifeandtimes/edda-v0.2-ggml

## Resumen

Edda v0.2 GGML es la conversion al formato whisper.cpp (ggml) del modelo de reconocimiento automatico del habla danes `danish-foundation-models/edda-v0.2`, desarrollado por los autores de Danish Foundation Models y entrenado por el Alexandra Institute en el marco del proyecto CoRal. El repositorio, publicado por `lifeandtimes`, distribuye una copia sin modificar de los pesos originales cuantizados a q5_0 para su uso local en aplicaciones de transcripcion de audio.

El modelo resuelve la transcripcion de voz en danes en entornos de escritorio, concretamente en macOS, sin enviar audio a servicios externos. Al derivar de `openai/whisper-large-v3-turbo` (MIT), hereda la arquitectura encoder-decoder de Whisper con atencion, optimizada para inferencia rapida, y se distribuye con licencia Apache 2.0.

Su relevancia radica en ser una distribucion lista para `whisper.cpp` de un modelo ajustado especificamente para danes, empaquetada como dependencia estable para la aplicacion Life & Times. El repositorio tiene un tamano de 1,1 GB y el archivo q5_0 concreto ocupa 574.041.195 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), derivada de openai/whisper-large-v3-turbo |
| Parametros totales | no disponible (corresponde a la familia whisper-large-v3-turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q5_0 (formato GGML para whisper.cpp) |
| Idiomas soportados | danes (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML, archivo `ggml-edda-v0.2-q5_0.bin` |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de `openai/whisper-large-v3-turbo`, un modelo encoder-decoder de tipo transformer disenado para reconocimiento automatico del habla, con atención estandar (no lineal) y soporte de traduccion/transcripcion multilingue en su version base. El ajuste fino fue realizado por el Alexandra Institute dentro del proyecto CoRal para especializarlo en danes.

Esta copia concreta no modifica los pesos: es una conversion a formato GGML y una cuantizacion a q5_0 realizada para `whisper.cpp`. No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del pipeline de cuantizacion.

## Capacidades

- Transcripcion de audio a texto en danes (automatic speech recognition).
- Ejecucion local en Mac mediante whisper.cpp, sin salida de datos a la nube.
- Inferencia sobre un unico archivo GGML cuantizado (q5_0).
- Procesamiento de audio procedente de videos y notas de voz.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking.
- Capacidad multilingue limitada al danes segun la model card.

## Casos de uso

- Transcripcion local de notas de voz en Mac: el usuario graba audio y el modelo lo convierte a texto sin conexion, adecuado por su distribucion en whisper.cpp y la ausencia de envio de datos.
- Subtitulado de videos en danes: integracion en pipelines de edicion para generar transcripciones de video de forma local.
- Aplicaciones de accesibilidad: dictado por voz para usuarios con dificultades de escritura en entorno danes.
- Procesamiento por lotes de archivos de audio: transcripcion desatendida de grabaciones archivadas, ejecutable con `whisper.cpp` en CPU o GPU.
- Integracion en apps de escritorio: dependencia estable empaquetada por Life & Times para evitar depender de mirrors de terceros.
- Investigacion sobre ASR en danes: uso como punto de partida reproducible para evaluar o reajustar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo q5_0 ocupa 574.041.195 bytes (unos 0,57 GB), por lo que la inferencia cabe en memoria modesta.
- GPU recomendadas: no disponible. El empaquetado esta orientado a Mac (whisper.cpp), que utiliza CPU y Metal segun la plataforma.
- Cabe en GPU de consumo: si, dado el tamano del archivo cuantizado; no se especifican modelos concretos.
- Opciones de despliegue: `whisper.cpp` (formato nativo); potencialmente herramientas compatibles con GGML.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda v0.2 GGML q5_0 (este) | 574.041.195 bytes | no disponible | no disponible | Apache 2.0 | Hugging Face (lifeandtimes, ladll, Angel-Freak) |
| danish-foundation-models/edda-v0.2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible | MIT | Openai / Hugging Face |

No se dispone de datos de benchmark para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Restringido al idioma danes; no se garantiza un rendimiento adecuado en otros idiomas.
- Al ser una cuantizacion q5_0, puede existir una perdida minima de precision frente a los pesos originales en punto flotante.
- Riesgo de alucinacion en audio con ruido o baja calidad, propio de los modelos ASR tipo Whisper.
- No hay resultados de benchmarks publicados que respalden su calidad frente a alternativas.
- Es una copia de terceros (`lifeandtimes`), no el repositorio oficial del modelo base; conviene verificar los checksums (SHA-256 `9bdfd79be6fad58b0a6f273526fe7e3fdc856bea7b31c19d032c8352d0bf0197`).
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Whisper (MIT), cuyas condiciones tambien deben respetarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lifeandtimes/edda-v0.2-ggml
- Modelo base: https://huggingface.co/danish-foundation-models/edda-v0.2
- Modelo original de Whisper: https://huggingface.co/openai/whisper-large-v3-turbo
- Copias independientes: https://huggingface.co/ladll/edda-v0.2-ggml y https://huggingface.co/Angel-Freak/edda-v0.2-ggml
- Proyecto whisper.cpp: no disponible en la informacion proporcionada
- Aplicacion Life & Times: https://lifeandtimes.me
