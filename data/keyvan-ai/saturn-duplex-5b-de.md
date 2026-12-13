# keyvan-ai/Saturn-Duplex-5B-DE

## Resumen

Saturn-Duplex-5B-DE es un modelo de audio a audio (speech-to-speech) disenado para dialogo hablado en tiempo real y en modalidad full-duplex, es decir, capaz de escuchar y hablar de forma simultanea. Lo desarrolla el usuario keyvan-ai y se construye sobre el modelo base higurashi-ai/Haru-4B, del que hereda la arquitectura y al que anade la capa de procesamiento de audio bidireccional. Con 5.270.000.897 parametros, se posiciona en el rango de los 5B, un tamano que permite despliegue en infraestructura moderada frente a los grandes modelos de voz propietarios.

El modelo esta orientado a casos de agentes de voz conversacionales, NPC en videojuegos y asistentes telefonicos, con especial atencion al aleman (de) y al ingles (en). Su enfoque full-duplex lo diferencia de los pipelines clasicos de turnos (ASR -> LLM -> TTS), ya que integra la conversacion hablada en un unico modelo audio-a-audio, lo que reduce latencia acumulada y permite interrupciones naturales.

Es relevante ahora porque la demanda de agentes de voz con baja latencia crece en atencion al cliente y entornos interactivos, y porque los modelos open source de speech-to-speech siguen siendo escasos. No obstante, su licencia CC-BY-NC-ND-4.0 limita el uso comercial y prohibe obras derivadas, y el acceso esta restringido (gated) en Hugging Face, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de higurashi-ai/Haru-4B, orientada a audio-to-audio full-duplex) |
| Parametros totales | 5.270.000.897 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors y GGUF (formatos publicados en el repo) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | cc-by-nc-nd-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo deriva de higurashi-ai/Haru-4B y que su pipeline es audio-to-audio. El tag "haru" y el modelo base sugieren una arquitectura de tipo transformer adaptada a modalidad de voz, con un diseno full-duplex que permite procesar entrada y salida de audio de forma concurrente. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

Los datasets referenciados en los tags incluyen deepset/germanquad, OpenAssistant/oasst2, wikimedia/wikipedia y BrunoHays/callhome-telephony. Esta combinacion apunta a un entrenamiento que mezcla datos de comprension lectora en aleman, dialogos instruidos, texto enciclopedico y audio telefonico real, lo que resulta coherente con un objetivo de dialogo hablado en aleman. No se han publicado detalles sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Dialogo hablado audio-a-audio en modalidad full-duplex, con capacidad de escuchar y responder de forma simultanea.
- Conversacion multi-turno orientada a agentes de voz y NPC.
- Soporte de aleman e ingles como idiomas principales.
- Procesamiento de audio telefonico, segun el dataset callhome-telephony referenciado.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Distribucion en safetensors y GGUF, lo que facilita inferencia en distintos entornos.
- No se documenta soporte explicito de tool calling, function calling, vision, audio de entrada distinto de voz ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo puede mantener conversaciones habladas multi-turno en aleman con interrupciones naturales gracias a su naturaleza full-duplex, adecuado para centralitas telefonicas automatizadas.
- NPC en videojuegos: al ser audio-a-audio y ligero (5B), permite integrar personajes que responden por voz en tiempo real sin depender de servicios en la nube, siempre que se respete la licencia no comercial.
- Asistentes telefonicos en entornos de habla alemana: el entrenamiento con audio telefonico (callhome-telephony) lo hace apropiado para dominios de baja calidad de senal.
- Prototipos de investigacion en dialogo hablado: util para estudiar interacciones full-duplex y latencias en pipelines de voz open source.
- Demos interactivas y experiencias conversacionales: su formato GGUF permite desplegarlo en entornos de demostracion con recursos moderados.
- Evaluacion comparativa de modelos speech-to-speech: sirve como referencia de 5B para benchmarking academico frente a alternativas mayores.
- Traduccion conversacional aleman-ingles en contextos hablados, aprovechando el soporte bilingue declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.270 millones de parametros, en FP16 requeriria aproximadamente 10-11 GB solo para pesos, y en cuantizaciones GGUF de 4 bits en torno a 3-4 GB, aunque estas cifras son estimaciones y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria esperar funcionamiento en GPUs de 16 GB o superiores (RTX 4080/4090, A10, L4) para FP16, y en GPUs consumer de 8 GB con cuantizacion.
- Cabe en GPU consumer: probablemente si con cuantizacion GGUF, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp y Ollama por la presencia de GGUF; vLLM o TGI no estan confirmados para esta modalidad de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de speech-to-speech con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia CC-BY-NC-ND-4.0: prohibe el uso comercial y la creacion de obras derivadas, lo que limita seriamente su adopcion en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Solo soporta aleman e ingles; no se documentan otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido y debe validarse antes de cualquier uso.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en modalidad de voz por la dificultad de verificacion en tiempo real.
- Sesgos potenciales derivados de los datasets de entrenamiento (Wikipedia, oasst2, germanquad, audio telefonico), no evaluados por el autor.
- No se documentan limitaciones de contexto ni de idioma mas alla de los idiomas declarados.
- Ausencia de informacion sobre tool calling, seguridad o moderacion de contenido en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/keyvan-ai/Saturn-Duplex-5B-DE
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Dataset germanquad: https://huggingface.co/datasets/deepset/germanquad
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset callhome-telephony: https://huggingface.co/datasets/BrunoHays/callhome-telephony
