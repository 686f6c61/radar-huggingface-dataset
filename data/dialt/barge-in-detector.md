# Dialt/barge-in-detector

## Resumen

Dialt/barge-in-detector es un modelo especializado en la deteccion de "barge-in" (interrupciones del usuario) y en la clasificacion de backchannels en el contexto de agentes de voz conversacionales. Lo desarrolla Dialt, un proyecto centrado en infraestructura para IA conversacional, y resuelve un problema muy concreto de los pipelines de voz: distinguir cuando un usuario esta interrumpiendo de verdad al agente (barge-in) frente a cuando solo emite senales de escucha activa como "si", "mm-hmm" o "ya" (backchannel). Esta distincion es critica para evitar que el agente se calle o se corte de forma incorrecta durante una conversacion manos libres.

El modelo se distribuye como un detector de audio con etiquetas orientadas a voice-agents e interruption-detection, y esta entrenado exclusivamente en ingles. Su relevancia actual viene del auge de asistentes de voz basados en LLM en tiempo real, donde el control de turno (turn-taking) y la gestion de interrupciones son uno de los principales cuellos de botella de calidad percibida.

El repositorio es de acceso restringido (gated): requiere aceptar las condiciones en Hugging Face. El tamano del repo es de 0.0 GB segun los metadatos, lo que sugiere que los pesos pueden no estar alojados directamente o que la informacion publica es minima. No se dispone de datos publicos sobre arquitectura, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | polyform-small-business-1.0.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. Por la naturaleza de la tarea (deteccion de barge-in y clasificacion de backchannel sobre audio) y las etiquetas del repositorio (audio, barge-in, voice-agents, interruption-detection, backchannel-classification), se trata previsiblemente de un modelo de clasificacion de audio orientado a eventos de habla, pero no se confirma si usa un encoder tipo wav2vec, Whisper, un clasificador convolucional o una arquitectura ligera especifica para baja latencia.

Tampoco hay datos sobre el numero de tokens de audio, la composicion del dataset de entrenamiento, si se aplico RLHF/DPO (poco probable en una tarea de clasificacion) ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible hasta que el autor publique una model card detallada.

## Capacidades

- Deteccion de barge-in: identifica cuando el usuario interrumpe activamente al agente de voz.
- Clasificacion de backchannel: distingue senales de escucha activa ("mm-hmm", "si", "ya") de interrupciones reales.
- Integracion en pipelines de voice-agents: pensado para controlar el turn-taking en conversaciones manos libres.
- Procesamiento de audio en ingles: el modelo esta entrenado y etiquetado para ingles.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Gestion de turnos en asistentes de voz en tiempo real: el detector permite al agente decidir si debe pausar su respuesta ante una interrupcion del usuario o si, por el contrario, la senal de audio es solo un backchannel y puede continuar hablando. Es adecuado porque separa explicitamente ambas clases.
- Call centers automatizados: en conversaciones telefonicas manos libres, evita que el bot se corte por ruidos de asentimiento del cliente, mejorando la fluidez percibida.
- Agentes de voz para automocion: en entornos donde el usuario habla sin pulsar botones, el modelo ayuda a distinguir interrupciones reales de muletillas.
- Asistentes de accesibilidad: para usuarios que se comunican con pausas y senales de escucha, el detector permite un control de turno mas natural.
- Evaluacion de calidad de pipelines conversacionales: puede usarse como componente de analisis para medir cuantas interrupciones reales frente a backchannels se producen en grabaciones.
- Prototipado de agentes conversacionales open source: integrable como modulo de decision en arquitecturas de turn-taking basadas en eventos de audio.
- Investigacion en interaccion humano-maquina: util para estudiar patrones de interrupcion y escucha activa en corpus de dialogo oral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo figura como 0.0 GB y no se confirma el tamano real de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por la tarea (clasificacion de audio de baja latencia) es plausible que quepa en GPU consumer, pero no se puede confirmar.
- Opciones de despliegue: no disponible; al ser un modelo de audio, previsiblemente se sirva via un runtime de inferencia de audio o mediante la libreria de transformers si los pesos estan en formato compatible, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas de la misma categoria. Existen detectores de actividad de voz (VAD) genericos como Silero VAD, que resuelven un problema distinto (presencia de habla, no tipo de interrupcion), y clasificadores de backchannel academicos, pero no se han encontrado datos publicos que permitan comparar parametros, contexto, rendimiento o licencia con Dialt/barge-in-detector.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialt/barge-in-detector | no disponible | no disponible | barge-in y backchannel | polyform-small-business-1.0.0 | gated en HF |
| Silero VAD | no disponible | no aplica | deteccion de voz | MIT (segun su repo) | publica |
| Alternativas de backchannel | no disponible | no disponible | clasificacion de backchannel | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles: no hay evidencia de capacidad multilingue.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar pesos.
- Licencia Polyform Small Business 1.0.0: no es una licencia open source clasica; restringe el uso comercial a pequenas empresas segun sus terminos. Es imprescindible revisar las condiciones antes de integrarlo en produccion.
- Falta de informacion tecnica publica: sin arquitectura, parametros ni benchmarks, la evaluacion previa a produccion exige pruebas propias.
- Riesgo de falsos positivos y negativos: al ser un clasificador de eventos de audio, puede confundir ruidos ambientales con interrupciones o backchannels; no se han publicado metricas de error.
- Sensibilidad a dominio y calidad de audio: el rendimiento puede degradarse con ruido, acentos no vistos en entrenamiento o microfonos de baja calidad.
- Sin datos sobre sesgos: no se ha publicado informacion sobre sesgos demograficos, de genero o de acento.
- No se confirma compatibilidad con frameworks estandar de inferencia: verificar el formato de pesos antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dialt/barge-in-detector
- Repositorio de Dialt en Hugging Face: https://huggingface.co/Dialt
- Licencia Polyform Small Business 1.0.0: https://polyformproject.org/licenses/small-business/1.0.0/
- No se han encontrado en la busqueda web papers, blogs, repos de codigo ni demos adicionales asociados a este modelo.
