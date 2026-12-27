# li-Chronicle/Chronicle-Gander

## Resumen

Chronicle-Gander (RL, ckpt) es la publicacion oficial de pesos abiertos del modelo Chronicle-Gander en su variante entrenada con refinamiento por refuerzo, desarrollado por el usuario li-Chronicle. Se trata de un agente de voz asincrono y full-duplex construido sobre una arquitectura minicpmo (multimodal audio-texto) con un diseno "dual-brain" (dos cerebros) que permite gestionar la escucha y la generacion de forma simultanea. El problema que aborda es el de agentes conversacionales de voz en tiempo real, en los que el modelo debe reaccionar mientras el usuario sigue hablando, algo que los pipelines clasicos de turno completo no resuelven.

El modelo se publica como checkpoint con 8.210.183.168 parametros totales (aproximadamente 8,2 mil millones), un tamano de repositorio de 16,4 GB y un pipeline declarado de audio-a-audio. Ha sido entrenado con un esquema de post-entrenamiento en tres etapas que combina SFT con un "Mixed Dual-Harness" y RL con PPO y "Five-Channel Dual-Clip".

Su relevancia actual radica en que propone un agente de voz full-duplex de pesos abiertos bajo licencia Apache 2.0, acompanado de un banco de evaluacion propio (WavAgentBench) y scripts de evaluacion para VoiceBench y Full-Duplex-Bench v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpmo (multimodal audio-texto) con diseno dual-brain; requiere `custom_code` |
| Parametros totales | 8.210.183.168 (aprox. 8,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-to-audio |
| Libreria | transformers |
| Tamano del repositorio | 16,4 GB |

## Arquitectura y entrenamiento

La arquitectura se basa en minicpmo, una familia de modelos multimodales de audio y texto, sobre la que el autor introduce un esquema "dual-brain" orientado a conversacion full-duplex asincrona: dos ramas o "cerebros" que permiten atender la entrada de audio y producir la respuesta de forma solapada, en lugar de esperar a que termine el turno del usuario. La model card etiqueta el sistema como speech-agent y full-duplex.

El entrenamiento consta de tres etapas de post-entrenamiento. La etapa 1 y la etapa 2 se basan en "Mixed Dual-Harness SFT", es decir, ajuste supervisado con dos configuraciones de arnes de conversacion. La etapa 3 aplica RL con PPO descrito como "Five-Channel Dual-Clip PPO". No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

El modelo requiere `trust_remote_code=True` tanto en el tokenizer como en el modelo, lo que implica que la carga depende de codigo personalizado publicado en el repositorio.

## Capacidades

- Generacion de audio a audio en tiempo real con interaccion full-duplex asincrona (escucha y respuesta solapadas).
- Arquitectura dual-brain para separar el procesamiento de la escucha y de la generacion.
- Procesamiento de voz en ingles y chino.
- Extraccion de caracteristicas (tag `feature-extraction` en el Hub).
- Refinamiento por refuerzo orientado a comportamiento de agente conversacional.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.
- Vision: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente por voz en tiempo real: el modelo puede mantener conversaciones habladas donde el usuario interrumpe o corrige al agente, gracias al diseno full-duplex que evita el bloqueo por turnos; esto reduce la latencia percibida en centros de contacto automatizados.
- Asistentes de voz para aplicaciones de accesibilidad: personas con movilidad reducida pueden interactuar con interfaces mediante voz continua, con el agente respondiendo mientras se sigue emitiendo audio.
- Interprete y traduccion conversacional ingles-chino: al soportar ambos idiomas en el pipeline audio-to-audio, puede emplearse en escenarios bilingues de atencion presencial o remota.
- Evaluacion de agentes de voz en investigacion: el modelo se publica junto con WavAgentBench, VoiceBench y Full-Duplex-Bench v3, lo que lo convierte en una linea base reproducible para comparar sistemas full-duplex.
- Agentes de voz embebidos en dispositivos de sala o automocion: el tamano de aproximadamente 8,2 B de parametros permite desplegarlo en infraestructura de GPU moderada para asistencia en cabina o en intercomunicadores.
- Generacion de datos de conversacion hablada: al ser un modelo audio-a-audio open-weight, puede utilizarse para sintetizar dialogos multirruido para entrenar o evaluar otros sistemas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona scripts de evaluacion para VoiceBench, Full-Duplex-Bench v3 y WavAgentBench en el repositorio de GitHub asociado, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,2 B de parametros en bfloat16, los pesos ocupan aproximadamente 16,4 GB, por lo que se necesitan al menos unos 18-20 GB de VRAM incluyendo activaciones y estado del pipeline de audio; la cifra exacta no esta publicada.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para despliegue holgado; una RTX 4090 de 24 GB es suficiente para precision bfloat16 con margen limitado.
- GPU de consumo: cabe en tarjetas de 24 GB como la RTX 4090; no cabe en tarjetas de 16 GB en bfloat16 sin cuantizacion.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI. La naturaleza audio-a-audio y el codigo personalizado sugieren que el despliegue estandar es con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronicle-Gander (RL, ckpt) | 8,2 B | no disponible | si | Apache 2.0 | Hugging Face (Hub) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo requiere `trust_remote_code=True`, por lo que se ejecuta codigo personalizado del autor; es recomendable revisar los archivos del repositorio antes del despliegue.
- Las cifras de rendimiento evaluadas por el autor (VoiceBench, Full-Duplex-Bench v3, WavAgentBench) no estan publicadas en la model card, por lo que no es posible verificar su calidad frente a alternativas.
- Solo se declaran ingles y chino como idiomas; el rendimiento en castellano u otros idiomas no esta documentado.
- No se especifica la longitud de contexto, lo que impide planificar conversaciones largas sin pruebas propias.
- El refinamiento por RL sobre agentes de voz puede introducir sesgos de comportamiento conversacional no medidos; no se documentan evaluaciones de equidad o sesgo.
- Riesgo de alucinacion en contenido factual no cuantificado; en un modelo audio-a-audio el usuario puede percibirlo como una respuesta hablada errónea.
- La licencia Apache 2.0 permite uso comercial, pero el codigo personalizado y posibles dependencias de terceros deben verificarse por separado.
- El repositorio tiene 49 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La model card usa el identificador "Chronicle-Gander-RL" en el ejemplo de codigo, distinto del ID real del Hub "li-Chronicle/Chronicle-Gander"; hay que ajustar las rutas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/li-Chronicle/Chronicle-Gander
- Repositorio de GitHub asociado (inference/ y WavAgentBench/): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles
