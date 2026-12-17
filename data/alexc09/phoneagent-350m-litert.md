# alexc09/PhoneAgent-350M-LiteRT

## Resumen

PhoneAgent-350M-LiteRT es la version empaquetada en formato `.litertlm` de PhoneAgent-350M, un asistente conversacional de 350 millones de parametros desarrollado por el usuario alexc09 y afinado a partir de LiquidAI/LFM2.5-350M. Su proposito es ejecutarse integramente en el telefono (on-device) mediante LiteRT-LM, el runtime de inferencia local de Google, sin depender de la nube. El modelo resuelve tareas cotidianas de asistencia personal ("Catch me up", "Reply to Sam that I'm running late") llamando a herramientas sobre los datos locales del dispositivo: correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas.

La relevancia de esta ficha radica en que ejemplifica el patron de agentes de herramientas de bajo coste computacional: un modelo pequeno, cuantizado a int8, con un contrato de seguridad estricto (nunca envia nada por si mismo; las respuestas y mensajes quedan como borradores a la espera de confirmacion del usuario). Se distribuye como fichero unico con grafos, tokenizador, tokens de parada y plantilla de chat, y esta pensado para integrarse en aplicaciones Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de LiquidAI/LFM2.5-350M, fusionado en los pesos) |
| Parametros totales | 350M (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en el fichero; 8.192 recomendado; KV cache construida para 32.771 tokens, aunque no se probo por encima de 16.384 |
| Tipos de cuantizacion | int8 (un scale por canal de salida, activaciones float32); pesos completos y GGUF disponibles en el repo base |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); GGUF y pesos completos en alexc09/PhoneAgent-350M |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de LiquidAI/LFM2.5-350M cuyos adaptadores se fusionaron en los pesos antes de la conversion a LiteRT-LM. El entrenamiento se realizo sobre 4.000 conversaciones (dataset alexc09/PhoneAgent-data) orientadas a tool calling con 18 herramientas de telefono: `search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions` y `update_reminder`. El modelo funciona mejor cuando se le proporcionan exactamente esas definiciones de herramientas.

La innovacion principal no es arquitectonica sino de despliegue y seguridad: el fichero `.litertlm` empaqueta grafos de modelo, tokenizador, tokens de parada y plantilla de chat; el runtime LiteRT-LM soporta seleccion de firmas (`prefill_128` y `decode`) para reducir el pico de memoria a menos de la mitad, y el modelo aplica un contrato de acciones con distintos niveles de confirmacion (borradores para envios, confirmacion para eventos de calendario y borrado de notas, ejecucion directa para recordatorios, temporizadores y notas guardadas).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia.
- Tool calling y function calling sobre 18 herramientas de telefono (busqueda en correo, mensajes, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas).
- Razonamiento multi-paso para tareas tipo "Catch me up" o "Reply to Sam that I'm running late", encadenando busqueda, consulta y redaccion.
- Redaccion de borradores de respuesta, mensajes nuevos y reenvios que requieren confirmacion del usuario.
- Gestion de calendario (crear y mover eventos) y recordatorios (crear, listar, completar, actualizar).
- Acciones seguras de lanzamiento: abrir el marcador para llamadas y la app de mapas para direcciones.
- Memoria ligera persistente mediante las herramientas `remember` y `forget`.
- No soporta vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente de bandeja de entrada en Android: el modelo ejecuta `search` sobre correo y mensajes y redacta un resumen con `draft_reply`; el usuario revisa el borrador y pulsa Enviar, evitando envios no supervisados.
- Respuesta rapida a mensajeria: ante "Reply to Sam that I'm running late", el modelo busca el hilo con `search`, identifica el contacto con `lookup_contact` y prepara el borrador con `draft_message`.
- Gestion de agenda por voz o texto: `create_cal_event` y `move_cal_event` permiten reorganizar reuniones con confirmacion explicita del usuario antes de escribir en el calendario.
- Recordatorios y temporizadores: `create_reminder`, `list_reminders`, `complete_reminder`, `update_reminder` y `set_timer` se ejecutan directamente, lo que resulta adecuado para tareas de baja criticidad.
- Preparacion de desplazamientos: `open_directions` extrae la direccion de un correo o evento y abre la app de mapas lista para que el usuario inicie la navegacion.
- Llamadas desde contexto: `call` localiza el numero en contactos o en un hilo y abre el marcador, sin realizar la llamada automaticamente.
- Notas y memoria personal: `remember` y `forget` permiten guardar preferencias o datos recurrentes que el agente recupera en turnos posteriores.
- Integracion en apps de terceros: al empaquetar tokenizador, plantilla y tokens de parada en el `.litertlm`, un desarrollador Android puede desplegar el agente sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta una evaluacion propia sobre 138 tareas de test retenidas y mediciones de velocidad en un Samsung Galaxy S23 Ultra.

| Metrica | Valor |
|---|---|
| Test propio (138 tareas), int8 en LiteRT-LM | 76/138 (-4 frente a pesos completos) |
| Test propio, pesos completos en GPU con vLLM | 80/138 |
| Margen de ruido indicado por el autor | menos de ~16 tareas (dos errores estandar) |

Rendimiento en Samsung Galaxy S23 Ultra (10 peticiones de test, contexto 8.192, decodificacion greedy, LiteRT-LM 0.20.0):

| Dispositivo | Primera palabra | Total por peticion | Velocidad prompt (tok/s) | Velocidad generacion (tok/s) | Energia por peticion | Aviso termico |
|---|---|---|---|---|---|---|
| CPU (4 nucleos) | 5,5 s (6 respuestas de texto) | 10,3 s | 243 | 29,5 | 22,4 mWh | light |
| GPU (Adreno 740, activaciones FLOAT32) | 2,2 s (6 respuestas de texto) | 4,3 s | 670 | 67,5 | 7,0 mWh | none |

## Requisitos de hardware

- VRAM/RAM de inferencia en CPU: pico de 1.121 MiB con contexto de 4k y 1.314 MiB con contexto de 8k, medido con el motor abierto y solo las firmas `prefill_128` y `decode` cargadas (memoria de la app aparte).
- Tamano del fichero recomendado: 351 MiB (`PhoneAgent-350M-int8.litertlm`).
- Dispositivo de referencia: Samsung Galaxy S23 Ultra (CPU de 4 nucleos y GPU Adreno 740), con 4,3 s por peticion en GPU y 10,3 s en CPU.
- Al no ser un modelo para servidor, no se especifican GPU de datacenter (A100, H100, RTX 4090); el despliegue previsto es en telefono.
- Runtime: LiteRT-LM 0.20.0 o superior, backend CPU o GPU; configuracion recomendada `max_num_tokens = 8192` y `selected_signatures = ["prefill_128", "decode"]`.
- Alternativas de despliegue: los ficheros GGUF para llama.cpp estan en el repositorio base alexc09/PhoneAgent-350M.
- Nota de latencia: la decodificacion es varias veces mas lenta con contexto de 16k que con 8k, y el consumo de RAM aumenta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada. La unica comparacion disponible es frente a su propio modelo base y a su version de pesos completos:

| Modelo | Parametros | Contexto | Test propio (/138) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-350M-LiteRT (int8) | 350M | 16.384 (8.192 recomendado) | 76 | lfm1.0 | Hugging Face, formato `.litertlm` |
| PhoneAgent-350M (pesos completos, vLLM) | 350M | no disponible | 80 | lfm1.0 | Hugging Face, repo base |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | no disponible | lfm1.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta especializado en las 18 herramientas de telefono descritas; fuera de ese contrato su comportamiento no esta garantizado.
- Riesgo de alucinacion en la seleccion de herramientas o en la redaccion de borradores; el diseno mitiga el impacto con confirmacion del usuario antes de acciones sensibles, pero no elimina errores de contenido.
- La licencia lfm1.0 impone condiciones que deben revisarse antes de uso comercial; el repositorio la etiqueta como "other".
- El margen de ruido del test propio es amplio (menos de ~16 tareas de diferencia), por lo que la caida de 4 puntos frente a pesos completos no es concluyente.
- La KV cache esta construida para 32.771 tokens, pero nada por encima de 16.384 fue probado; el autor recomienda 8.192.
- Las mediciones de velocidad se hicieron con una sola ejecucion por fichero y dispositivo, y en muchos casos sin enfriar el telefono entre pruebas, por lo que las diferencias pequenas deben tratarse como ruido.
- La memoria de la GPU no se pudo medir desde la app de pruebas.
- El modelo no envia mensajes ni realiza llamadas por si mismo; cualquier integracion que ignore ese contrato de confirmacion asume riesgos de seguridad no cubiertos por el entrenamiento.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/alexc09/PhoneAgent-350M-LiteRT
- Repositorio base (pesos completos y GGUF): https://huggingface.co/alexc09/PhoneAgent-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Modelo base LiquidAI/LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
