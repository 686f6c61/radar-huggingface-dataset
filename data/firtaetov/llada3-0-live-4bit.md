# Firtaetov/LLaDA3.0-Live-4bit

## Resumen

LLaDA3.0-Live es un modelo abierto de voz a voz (speech-to-speech) en modo full-duplex para chino e ingles, desarrollado por Inclusion AI, AntAfu y Venus Team (Ant Group). Su rasgo distintivo es que escucha mientras habla: mantiene la conversacion activa ante breves interrupciones o pausas, y permite actualizar una peticion en curso por voz mientras un agente trabaja en segundo plano. El checkpoint combina dos modelos de Transformers: un Thinker que procesa audio de 16 kHz en bloques de 400 ms y un Talker que convierte el texto de respuesta en tramas de audio de 80 ms a 24 kHz.

Arquitectonicamente, el Thinker usa un backbone de mezcla de expertos (MoE) de 7.9B parametros totales con 1.3B activos por token, y emplea decodificacion especulativa propia: borradores por difusion en bloque verificados de forma autorregresiva sobre el mismo backbone, con una media de 2.63 tokens por pasada forward. Esta variante concreta, publicada por el usuario de la comunidad Firtaetov, cuantiza el Thinker a NF4 con bitsandbytes (doble cuantizacion, dtype de computo float16, `lm_head` en float16) mientras mantiene intactos talker, router, assets y configuraciones.

Su relevancia actual radica en que demuestra interaccion full-duplex de baja latencia con delegacion asincrona a agentes externos en un modelo de licencia Apache 2.0, lo que facilita su evaluacion y despliegue en entornos propios frente a alternativas cerradas de voz bidireccional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker MoE con difusion en bloque y decodificacion especulativa autorregresiva; Talker de sintesis de voz; router de delegacion |
| Parametros totales | 7.9B (backbone del Thinker) |
| Parametros activos | 1.3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 con bitsandbytes, doble cuantizacion, dtype de computo float16 (`lm_head` en float16); el resto de componentes sin cuantizar |
| Idiomas soportados | Chino e ingles (zh, en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10.2 GB); requiere `trust_remote_code`, `bitsandbytes` y `accelerate` |

## Arquitectura y entrenamiento

El pipeline separa tres responsabilidades. Un encoder transforma cada bloque de 400 ms de audio mono a 16 kHz en cinco embeddings. El Thinker, con backbone MoE de 7.9B parametros y 1.3B activos por token, procesa esos embeddings y produce el estado de la conversacion, el texto de respuesta y eventos de control. El Talker convierte el texto de respuesta en tramas de audio de 80 ms y emite audio en streaming a 24 kHz. Un router en tiempo de ejecucion valida las peticiones de tarea y las deriva a un agente externo (por ejemplo, Agent-Venus).

La innovacion tecnica principal es la decodificacion especulativa propia: el Thinker genera borradores mediante difusion en bloque y los verifica de forma autorregresiva sobre el mismo backbone, alcanzando una media de 2.63 tokens por pasada forward. El Talker ofrece control sobre tono, velocidad de habla, volumen, emocion, dialecto y sonidos no verbales, con un tiempo de primera trama de aproximadamente 10 ms desde el inicio de la sintesis. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Voz a voz full-duplex en chino e ingles: escucha mientras habla y maneja solapamientos e interrupciones breves.
- Gestion de turnos conversacionales: detencion media de 600 ms tras el inicio de una interrupcion y respuesta media de 990 ms tras su fin.
- Delegacion asincrona a agentes: acepta nuevas instrucciones por voz mientras el agente ejecuta una tarea en segundo plano.
- Sintesis de voz expresiva en streaming a 24 kHz con control de prosodia, emocion, dialecto y sonidos no verbales.
- Decodificacion especulativa autocontenida que reduce el coste por token generado.
- Razonamiento y reconocimiento de voz evaluados en el informe tecnico junto a las capacidades conversacionales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (la delegacion se realiza mediante router hacia backends externos).
- Capacidades multilingues mas alla de chino e ingles: no disponibles.

## Casos de uso

- Asistentes de voz en atencion al cliente: el modelo mantiene conversaciones multi-turno full-duplex, permite interrumpir y retomar sin corte de audio, con latencias medias de 0.73 s por turno, 0.60 s de parada y 0.99 s de respuesta posterior a la interrupcion.
- Agentes de escritorio controlados por voz: integrado con Agent-Venus, el usuario puede cambiar la tarea en curso hablando mientras el agente trabaja, con un 53.0% Pass@1 en Full-Duplex-Bench v3 en cada uno de los tres backends probados (Qwen3.5-9B, DeepSeek4.1-Flash y Ling3.2-Flash).
- Centros de llamadas con soporte en chino e ingles: el Talker a 24 kHz y el control de emocion y velocidad permiten ajustar el registro de la respuesta al contexto del cliente.
- Interfaces de voz para aplicaciones accesibles: la baja latencia de primera trama (unos 10 ms) y la capacidad de escuchar durante la respuesta habilitan experiencias conversacionales naturales para usuarios con movilidad reducida.
- Traduccion e interpretacion conversacional chino-ingles: el pipeline speech-to-speech evita etapas separadas de ASR y TTS, reduciendo la latencia acumulada en dialogos en tiempo real.
- Evaluacion e investigacion de modelos full-duplex: la licencia Apache 2.0 y los pesos safetensors permiten reproducir y comparar el comportamiento frente a las lineas base del informe tecnico.
- Despliegue en hardware con VRAM limitada: la variante NF4 del Thinker reduce la huella del componente principal manteniendo el resto del pipeline sin cambios, util para prototipado en GPU de consumo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index, Conversational Dynamics | 94.3/100 |
| Full-Duplex-Bench v1.5, tiempo medio de parada tras interrupcion | 600 ms |
| Full-Duplex-Bench v1.5, tiempo medio de respuesta tras fin de interrupcion | 990 ms |
| Full-Duplex-Bench v1.5, tiempo medio de cambio de turno | 0.73 s |
| Full-Duplex-Bench v3, Pass@1 (Qwen3.5-9B, DeepSeek4.1-Flash, Ling3.2-Flash) | 53.0% en cada backend |
| Decodificacion especulativa, tokens por pasada forward | 2.63 (media) |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 10.2 GB, de los cuales el Thinker cuantizado a NF4 con `lm_head` en float16 representa la mayor parte; el Talker, el router y los demas componentes se cargan sin cuantizar. No se dispone de una medicion oficial de VRAM en inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, una GPU con 24 GB de VRAM (por ejemplo, RTX 4090) es la referencia habitual para checkpoints de esta magnitud con cuantizacion de 4 bits, aunque no hay confirmacion del autor.
- GPU de consumo: no hay datos confirmados; la cuantizacion NF4 sugiere viabilidad en GPU de consumo de gama alta, pendiente de verificacion.
- Opciones de despliegue: Transformers con `AutoProcessor` y `AutoModelForCausalLM`, `trust_remote_code=True`, `device_map="auto"`, mas `bitsandbytes` y `accelerate` para el Thinker. No consta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 10 ms hasta la primera trama de audio en sintesis; 2.63 tokens por pasada forward con decodificacion especulativa. El throughput no esta disponible. Las latencias de las API alojadas citadas en el informe excluyen el tiempo de ida y vuelta de red.

## Comparativa con modelos similares

No se han identificado modelos comparables con datos en la informacion proporcionada. Como referencias de la misma familia aparecen inclusionAI/LLaDA3.0-Live (checkpoint original sin cuantizar, Apache 2.0) y los backends usados en la evaluacion de delegacion (Qwen3.5-9B, DeepSeek4.1-Flash, Ling3.2-Flash), de los que no se detallan parametros, contexto ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA3.0-Live-4bit (Firtaetov) | 7.9B totales, 1.3B activos | no disponible | 94.3/100 Conversational Dynamics; 53.0% Pass@1 en FDB v3 | apache-2.0 | Hugging Face |
| inclusionAI/LLaDA3.0-Live | 7.9B totales, 1.3B activos | no disponible | Identico al original (Thinker sin cuantizar) | apache-2.0 | Hugging Face, ModelScope |
| Qwen3.5-9B (backend) | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSeek4.1-Flash (backend) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta evaluacion especifica; en un modelo speech-to-speech el riesgo afecta tanto al contenido generado como a la transcripcion de la peticion del usuario.
- Idiomas: solo chino e ingles; no hay datos de cobertura para otros idiomas, incluido el espanol.
- Contexto: la longitud maxima de contexto no esta disponible, lo que impide planificar conversaciones de larga duracion.
- Licencia: Apache 2.0 permite uso comercial, pero se debe cumplir con las condiciones de atribucion y conservar los avisos de licencia.
- Dependencias del codigo remoto: requiere `trust_remote_code=True`, `bitsandbytes` y `accelerate`; la cuantizacion NF4 depende de kernels compatibles con la GPU y introduce una perdida de precision frente al checkpoint original.
- Componentes sin cuantizar: `talker`, `router`, `assets` y configuraciones se copian sin modificar, por lo que el ahorro de memoria solo afecta al Thinker.
- Latencias de referencia: los datos de latencia de las API alojadas excluyen el tiempo de red; las mediciones locales no estan disponibles.
- Repositorio sin datos de adopcion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que implica ausencia de validacion comunitaria.
- Estructura de carga: el repositorio no tiene `AutoModel` en la raiz; el Thinker y el Talker deben cargarse desde sus directorios respectivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firtaetov/LLaDA3.0-Live-4bit
- Checkpoint original: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Checkpoint en ModelScope: https://modelscope.cn/models/inclusionAI/LLaDA3.0-Live
- Informe tecnico (arXiv 2612.44721): https://arxiv.org/abs/2612.44721
- Blog: https://www.inclusion-ai.org/LLaDA-Research/blog/llada3-live/
- Repositorio GitHub: https://github.com/inclusionAI/LLaDA3.0-Live
- Inference Cookbook: https://github.com/inclusionAI/LLaDA3.0-Live/tree/HEAD/docs/cookbook
- Agent-Venus: https://github.com/inclusionAI/Agent-Venus
