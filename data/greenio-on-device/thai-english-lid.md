# GreenIO-On-Device/thai-english-lid

## Resumen

Thai-english-lid es un modelo de identificacion de idioma hablado (spoken language identification, LID) desarrollado por GreenIO-On-Device, disenado para distinguir entre tailandes e ingles en audio, incluyendo situaciones de code-switching (cambio de idioma dentro de una misma conversacion). El modelo esta pensado para ejecutarse en dispositivos de borde, concretamente en plataformas basadas en el SoC Qualcomm QCS6490, lo que lo orienta a asistentes de voz embebidos y aplicaciones de reconocimiento de voz en tiempo real.

El modelo se construye a partir de dos sistemas ASR en streaming: iapp/OpenThai2.0-ASR-Streaming y scb10x/typhoon-asr-realtime, sobre los que se ha realizado un ajuste fino para la tarea de clasificacion de idioma a nivel de audio. La tarea que resuelve es critica en asistentes de voz bilingues: decidir que motor de reconocimiento activar en cada momento y gestionar transiciones de idioma sin latencia perceptible.

La relevancia actual del modelo reside en su enfoque on-device y en la cobertura de code-switching tailandes-ingles, un fenomeno comun en hablantes bilingues del sudeste asiatico y poco cubierto por los sistemas LID genericos. El repositorio no incluye pesos publicados (tamano de 0.0 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de modelos ASR en streaming; clasificacion de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | openmdw-1.1-and-cc-by-sa-4.0 (ver NOTICE) |
| Formato de pesos | no disponible (repositorio de 0.0 GB, sin pesos publicados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del clasificador. El modelo se presenta como un ajuste fino (finetune) sobre dos sistemas base de ASR en streaming: iapp/OpenThai2.0-ASR-Streaming y scb10x/typhoon-asr-realtime. La tarea resultante es de clasificacion de audio (pipeline audio-classification) orientada a la identificacion del idioma hablado, con enfasis en code-switching tailandes-ingles.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El tag qcs6490 indica que el modelo esta optimizado o validado para el SoC Qualcomm QCS6490, lo que sugiere despliegue en hardware de borde con recursos limitados.

## Capacidades

- Identificacion de idioma hablado entre tailandes e ingles a nivel de audio.
- Manejo de code-switching: deteccion de cambios de idioma dentro de una misma intervencion o conversacion.
- Clasificacion de audio orientada a asistentes de voz (pipeline audio-classification).
- Ejecucion on-device en plataformas Qualcomm QCS6490.
- Integracion prevista con pipelines de ASR en streaming (modelos base OpenThai2.0-ASR-Streaming y typhoon-asr-realtime).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio generativo: no disponible (el modelo clasifica, no genera).

## Casos de uso

- Enrutamiento de ASR en asistentes de voz bilingues: el modelo decide en cada turno si activar el motor de reconocimiento tailandes o el ingles, evitando transcripciones erroneas cuando el hablante alterna idiomas.
- Deteccion de code-switching en conversaciones reales: permite segmentar el audio por idioma para que cada tramo se procese con el modelo ASR adecuado, mejorando la precision en hablantes bilingues tailandes-ingles.
- Asistentes de voz embebidos en dispositivos QCS6490: al ejecutarse on-device, habilita la seleccion de idioma sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Transcripcion de reuniones y llamadas bilingues: combinado con un ASR en streaming, permite etiquetar cada segmento con su idioma para generar transcripciones y subtitulos correctos.
- Atencion al cliente automatizada en Tailandia: en centros de contacto donde los clientes mezclan tailandes e ingles, el modelo permite dirigir cada fragmento al motor de reconocimiento y respuesta apropiado.
- Control por voz en automocion o IoT: en entornos con ruido y hardware limitado, la clasificacion ligera de idioma permite activar el modulo ASR correcto sin consumir recursos excesivos.
- Filtrado y analitica de audio: clasificacion masiva de grabaciones por idioma para construir corpus, auditar calidad de datos o enrutar contenido en plataformas de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni parametros).
- GPU recomendadas: no disponible para GPU de servidor; el modelo esta orientado a SoC Qualcomm QCS6490 (edge).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se especifican en la informacion disponible; el tag qcs6490 sugiere despliegue en el runtime de Qualcomm para dicho SoC. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenIO-On-Device/thai-english-lid | LID hablado (th/en, code-switching) | th, en | no disponible | openmdw-1.1 + cc-by-sa-4.0 | Repositorio sin pesos publicados |
| iapp/OpenThai2.0-ASR-Streaming (base) | ASR en streaming | th | no disponible | no disponible | Modelo base referenciado |
| scb10x/typhoon-asr-realtime (base) | ASR en tiempo real | th, en | no disponible | no disponible | Modelo base referenciado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tailandes e ingles; no se documenta soporte para otros idiomas ni para acentos o dialectos regionales.
- No se han publicado pesos en el repositorio (tamano de 0.0 GB), por lo que el modelo no es descargable ni reproducible en el momento de la consulta.
- No hay datos de benchmarks, por lo que no puede evaluarse su precision frente a alternativas.
- El rendimiento en code-switching depende de la calidad de los modelos base de ASR; errores en estos se propagan a la clasificacion.
- La licencia combina OpenMDW-1.1 y CC-BY-SA-4.0; es necesario revisar el fichero NOTICE antes de cualquier uso comercial, ya que las condiciones de atribucion y comparticion pueden afectar a productos derivados.
- Al ser un modelo on-device para QCS6490, su portabilidad a otras plataformas no esta garantizada ni documentada.
- Riesgo de confusion en audio con ruido, musica de fondo o habla solapada: no se documentan evaluaciones en estas condiciones.
- No se detallan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenIO-On-Device/thai-english-lid
- Fichero de licencia (NOTICE): https://huggingface.co/GreenIO-On-Device/thai-english-lid/blob/main/NOTICE
- Modelo base iapp/OpenThai2.0-ASR-Streaming: https://huggingface.co/iapp/OpenThai2.0-ASR-Streaming
- Modelo base scb10x/typhoon-asr-realtime: https://huggingface.co/scb10x/typhoon-asr-realtime
