# COSTRCorporation/cohere-transcribe-2.0-nano-gguf

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Cohere Labs. Esta ficha corresponde a una conversión al formato GGUF realizada por handy-computer y redistribuida sin modificaciones por COSTR Corporation, que la mantiene como copia fija para garantizar que su software use siempre exactamente el mismo fichero. El modelo convierte audio en texto y cuenta con 456 millones de parámetros, un tamaño que lo sitúa en la gama nano para tareas de transcripción.

La relevancia de esta versión reside en su empaquetado: al estar en formato GGUF con cuantización Q8_0, resulta desplegable en entornos con llama.cpp y herramientas derivadas, lo que facilita la inferencia local y en CPU sin necesidad de infraestructura de GPU dedicada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

No obstante, la información disponible sobre esta ficha es muy limitada: el autor de la copia remite a la model card original de handy-computer para la descripción completa, los límites y la cita, y no se publican idiomas soportados ni datos de entrenamiento en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de reconocimiento automático del habla; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 456.018.823 (aproximadamente 456 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (fichero `cohere-transcribe-2.0-nano-Q8_0.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se trata de un modelo de pipeline `automatic-speech-recognition` con 456 millones de parámetros, derivado de `CohereLabs/cohere-transcribe-2.0-nano`, del que no se especifican capas, mecanismos de atención ni tipo de encoder/decoder en los metadatos consultados.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas. La única información técnica concreta es que la versión aquí descrita es una cuantización a Q8_0 en formato GGUF, realizada por handy-computer a partir del modelo original de Cohere Labs, con SHA-256 `2afb16bce03e75f2c25aefc3dbc0eaba8734a98a6ddb3bba50147d6b6fcbcd89` y un tamaño de repositorio de 0,5 GB.

## Capacidades

- Reconocimiento automático del habla: transcripción de audio a texto, según el pipeline declarado (`automatic-speech-recognition`).
- Ejecución en formato GGUF: compatible con runtimes que consumen este formato (llama.cpp y derivados), lo que habilita inferencia local.
- Modelo de tamaño reducido (456 M de parámetros): adecuado para dispositivos con recursos limitados.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo de razonamiento, visión, audio adicional): no disponible; únicamente se declara la tarea de transcripción de voz.

## Casos de uso

- Transcripción local de reuniones: el modelo puede procesar grabaciones de audio en un equipo sin GPU dedicada gracias a su formato GGUF y sus 456 M de parámetros, generando actas o notas de forma privada sin enviar audio a servicios externos.
- Subtitulado de vídeo en pipelines de edición: al integrarse mediante runtimes de GGUF, puede insertarse en un flujo de procesamiento por lotes que convierte pistas de audio en ficheros de subtítulos.
- Dictado en aplicaciones de escritorio: su tamaño reducido permite empaquetarlo dentro de una aplicación local de toma de notas por voz, con latencia baja y sin dependencia de la nube.
- Transcripción de llamadas de atención al cliente: puede desplegarse en servidores internos para convertir grabaciones de llamadas en texto indexable, siempre que se verifiquen los idiomas soportados, dato no disponible.
- Accesibilidad: generación de transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva, ejecutándose en el propio dispositivo del usuario.
- Procesamiento de audio en entornos con restricciones de conectividad: al ser una copia fija y verificable (SHA-256 publicado), COSTR Corporation garantiza reproducibilidad en despliegues donde el fichero debe ser idéntico en cada instalación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa aproximadamente 0,5 GB (tamaño del repositorio), por lo que la huella de memoria ronda ese orden de magnitud; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño del fichero (0,5 GB), cualquier GPU consumer con al menos 1 GB de VRAM libre debería poder cargarlo; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el resto de opciones (vLLM, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (ASR de tamaño nano en formato GGUF) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas soportados no declarados: antes de usarlo en producción con un idioma concreto es imprescindible consultar la model card original de handy-computer, referenciada por el autor de la copia.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos ASR pueden generar texto plausible en segmentos de audio ambiguos o con ruido.
- Copia no oficial: COSTR Corporation declara explícitamente que no creó ni modificó el modelo y que sus autores originales no lo respaldan; la versión canónica está en handy-computer/cohere-transcribe-2.0-nano-gguf, que contiene la descripción completa, los límites y la cita.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y las atribuciones correspondientes.
- Longitud de contexto y arquitectura no disponibles: no se puede garantizar el comportamiento con audios largos sin consultar la documentación original.
- Metadatos incompletos: descargas y likes a cero en el momento de la consulta; el modelo se publicó el 2027-01-01, por lo que no hay historial de uso que permita valorar su fiabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/COSTRCorporation/cohere-transcribe-2.0-nano-gguf
- Conversión original de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Revisión citada de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/tree/e964315c3683c5c767418452ccce0819f455ac11
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Perfil de Cohere Labs: https://huggingface.co/CohereLabs
- Perfil de handy-computer: https://huggingface.co/handy-computer
