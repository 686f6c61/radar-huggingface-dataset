# alexc09/PhoneAgent-350M-LiteRT

## Resumen

PhoneAgent-350M-LiteRT es la distribucion en formato `.litertlm` del modelo PhoneAgent-350M, un asistente de 350 millones de parametros afinado por el usuario alexc09 a partir de LiquidAI/LFM2.5-350M y empaquetado para ejecutarse en el propio telefono mediante LiteRT-LM, el runtime on-device de Google. El modelo resuelve la orquestacion de llamadas a herramientas sobre datos locales del dispositivo: busqueda en correo, mensajes, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios y notas, con un total de 18 herramientas predefinidas.

La relevancia de esta publicacion esta en el formato y el objetivo: no es un modelo conversacional general, sino un componente de agente disenado para inferencia local en movil, sin conexion a la nube, con pesos cuantizados a int8 y un consumo de memoria medido de aproximadamente 1,1 a 1,3 GiB en contexto de 4k a 8k tokens. El modelo base es un transformer pequeno de LiquidAI, del que no se detallan en la informacion disponible ni la arquitectura interna exacta ni la composicion del dataset de preentrenamiento.

El ajuste se hizo mediante LoRA fusionado en los pesos y posterior conversion al formato de LiteRT-LM. El autor reporta 4.000 conversaciones de entrenamiento publicadas en el dataset `alexc09/PhoneAgent-data` y una evaluacion sobre 138 tareas retenidas, donde la version int8 obtiene 76 aciertos frente a 80 del modelo a plena precision en GPU. Es, por tanto, una ficha de interes para desarrolladores que quieran integrar un agente de funciones telefonico totalmente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2.5-350M; detalles internos no disponibles) |
| Parametros totales | 350M |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 16.384 tokens por defecto en el archivo; recomendado 8.192; KV cache dimensionada para 32.771 tokens; maximo probado 16.384 |
| Tipos de cuantizacion | int8 (un escalado por canal de salida, activaciones float32); pesos completos y GGUF en el repo base |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI) |
| Formato de pesos | `.litertlm` (LiteRT-LM); GGUF y pesos completos en alexc09/PhoneAgent-350M |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer LFM2.5-350M de LiquidAI, sobre el que se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos y se convirtio al formato `.litertlm` para LiteRT-LM. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de preentrenamiento, la composicion del corpus original ni si hubo etapas de RLHF o DPO en el modelo base. El ajuste especifico de PhoneAgent se realizo sobre 4.000 conversaciones de entrenamiento publicadas en el dataset `alexc09/PhoneAgent-data`.

La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado y la integracion con el runtime: cada archivo `.litertlm` incluye los grafos del modelo, el tokenizador, los tokens de parada y una plantilla de chat. El autor documenta ajustes de despliegue relevantes, como cargar solo las firmas `prefill_128` y `decode` para reducir a menos de la mitad la memoria pico, usar decodificacion greedy (`top_k=1`) y eliminar el BOS inicial antes de enviar el prompt a una sesion cruda. Las llamadas a herramientas se emiten como texto con marcadores `tool_call_start` y `tool_call_end`, y deben parsearse como texto porque los nombres de argumentos pueden coincidir con palabras reservadas de Python.

## Capacidades

- Orquestacion de llamadas a herramientas sobre 18 funciones telefonicas: `search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions` y `update_reminder`.
- Busqueda y recuperacion de informacion en correo, SMS, WhatsApp, llamadas, buzon de voz, calendario, contactos, recordatorios y notas guardadas.
- Redaccion de borradores de respuesta y de mensajes nuevos, que quedan a la espera de que el usuario pulse Enviar.
- Creacion y movimiento de eventos de calendario con confirmacion del usuario.
- Creacion, listado, actualizacion y marcado como completado de recordatorios, ademas de temporizadores y notas guardadas.
- Apertura del marcador telefonico para llamadas y de la aplicacion de mapas para indicaciones, siempre a la espera de la accion del usuario.
- Capacidad conversacional multi-turno con resultados de herramientas insertados como mensajes de rol `tool`.
- No dispone de modo de razonamiento explicito ni de conmutador de pensamiento; el autor indica que el modelo no tiene "thinking switch".
- Soporte unicamente de ingles.

## Casos de uso

- Asistente de bandeja de entrada en el propio telefono: el modelo recibe una peticion como "ponme al dia" y encadena `search` sobre correo y mensajes para resumir lo pendiente; encaja porque opera directamente sobre datos locales sin enviar contenido a la nube.
- Redaccion de respuestas asistida: ante "responde a Sam que voy tarde", el modelo invoca `lookup_contact` y `draft_reply` para preparar un borrador que el usuario revisa y envia manualmente, lo que limita el riesgo de envios no deseados.
- Gestion de agenda por voz: con `list_cal_events`, `create_cal_event` y `move_cal_event`, el asistente puede consultar disponibilidad y proponer cambios de eventos, que se confirman antes de aplicarse.
- Recordatorios y temporizadores manos libres: `create_reminder`, `list_reminders`, `complete_reminder` y `set_timer` permiten fijar y gestionar recordatorios directamente, sin confirmacion adicional, algo adecuado para uso en conduccion o con el telefono en el bolsillo.
- Navegacion y llamadas rapidas: `open_directions` y `call` abren las aplicaciones correspondientes con los datos ya rellenados, de modo que el usuario solo tiene que confirmar la accion.
- Memoria personal ligera: `remember` y `forget` permiten guardar y eliminar notas o datos de preferencia que el modelo puede recuperar despues mediante `search` o `get_item`.
- Integracion en asistentes de terceros para Android: al ejecutarse en LiteRT-LM sobre CPU, puede embeberse en aplicaciones que necesiten un agente de funciones sin dependencia de red ni de un servidor de inferencia.

## Benchmarks y rendimiento

| Metrica | PhoneAgent-350M int8 (LiteRT-LM) | PhoneAgent-350M plena precision (vLLM, GPU) |
|---|---|---|
| Tareas retenidas correctas (/138) | 76 | 80 |
| Diferencia frente a plena precision | -4 (dentro del ruido; el umbral de dos errores estandar es de unas 16 tareas) | referencia |
| RAM pico del proceso, contexto 4k | 1.121 MiB | no disponible |
| RAM pico del proceso, contexto 8k | 1.314 MiB | no disponible |

Las puntuaciones se midieron con LiteRT-LM 0.20.0 sobre CPU Linux x86-64 con 4 hilos, decodificacion greedy, contexto de 16.384 tokens y todas las firmas cargadas. El turno real de agente evaluado ocupa entre 3.100 y 3.600 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU del propio telefono mediante LiteRT-LM; el autor probo el runtime en CPU x86-64 con 4 hilos.
- Memoria pico del motor: aproximadamente 1.121 MiB con contexto de 4k y 1.314 MiB con 8k, solo con las firmas `prefill_128` y `decode` cargadas; la memoria de la aplicacion anfitriona se suma aparte.
- Tamano del archivo int8: 351 MiB, lo que permite almacenarlo en el almacenamiento interno de un movil moderno.
- GPU dedicadas: no aplica para este formato; el modelo esta pensado para ejecucion on-device. Para la version de plena precision en GPU se uso vLLM en la evaluacion del autor, sin especificar modelo de GPU.
- Opciones de despliegue: LiteRT-LM 0.20.0 o superior (recomendado), con `max_num_tokens=8192`, `selected_signatures=["prefill_128", "decode"]` y sampler greedy. Para otras plataformas, el repo base ofrece pesos completos y GGUF para llama.cpp.
- Latencia y throughput: no disponibles. El autor advierte que la decodificacion es varias veces mas lenta con contexto de 16k que con 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato on-device | Licencia | Notas |
|---|---|---|---|---|---|
| PhoneAgent-350M-LiteRT | 350M | 16.384 (recomendado 8.192) | `.litertlm` (LiteRT-LM) | lfm1.0 | Especializado en 18 herramientas telefonicas; solo ingles |
| LiquidAI/LFM2.5-350M | 350M | no disponible en la informacion | no disponible | lfm1.0 | Modelo base generalista; sin ajuste de herramientas telefonicas |
| PhoneAgent-350M (repo base) | 350M | no disponible en la informacion | safetensors y GGUF | lfm1.0 | Misma capacidad, pesos completos y GGUF para llama.cpp; 80/138 en la prueba del autor |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (agentes telefonicos on-device de ~350M) con los que establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha documentado comportamiento en castellano ni en otros idiomas.
- Esta especializado en un conjunto fijo de 18 herramientas telefonicas y rinde peor con definiciones distintas; no es un modelo generalista.
- Riesgo de alucinacion en la seleccion de herramientas y en la generacion de argumentos; el autor mitiga parte del riesgo haciendo que envios, llamadas y cambios de calendario requieran confirmacion del usuario, pero no elimina errores de contenido en los borradores.
- La licencia lfm1.0 es la del modelo base LiquidAI; es necesario revisar sus terminos para uso comercial, ya que la model card solo enlaza al archivo `LICENSE` sin resumir condiciones.
- El rendimiento en contexto largo no esta validado por encima de 16.384 tokens, aunque la KV cache este dimensionada para 32.771; el autor recomienda no superar 8.192 tokens en produccion por coste de memoria y latencia.
- Las llamadas a herramientas se emiten como texto con marcadores propios y deben parsearse como cadenas, no con evaluadores de Python, por la presencia de nombres de argumentos que coinciden con palabras reservadas.
- La puntuacion de 76/138 frente a 80/138 implica una perdida pequena pero real de precision por la cuantizacion int8; el autor la considera dentro del ruido, pero conviene validar en el dominio concreto de despliegue.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-350M-LiteRT
- Repo base con pesos completos y GGUF: https://huggingface.co/alexc09/PhoneAgent-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-350M
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
