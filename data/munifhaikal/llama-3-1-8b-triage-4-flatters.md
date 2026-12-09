# munifhaikal/Llama-3.1-8B-triage-4-Flatters

## Resumen

Llama-3.1-8B-triage-4-Flatters es un adaptador LoRA de 16 bits (con RS-LoRA) entrenado sobre `unsloth/Llama-3.1-8B-Instruct` por el equipo 4-Flatters (Munif Haikal y Salahuddin Burhan). Su proposito es muy concreto: convertir mensajes de atencion al cliente de comercio electronico malasio en registros de triaje estructurados en JSON con tres claves fijas (`category`, `urgency`, `needs_human`). No es un modelo generalista, sino un clasificador generativo especializado que sustituye la salida libre del modelo base por una salida determinista y parseable.

El modelo base es un transformer decoder-only de la familia Llama 3.1 con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens, aunque el adaptador se entrena con una longitud maxima de secuencia de 512 tokens, suficiente para mensajes de soporte. El adaptador ocupa unos 168 MB y se distribuye en formato PEFT sobre safetensors, lo que permite cargarlo sobre el modelo base en 4 bits sin necesidad de reentrenar los pesos originales.

Su relevancia practica esta en el salto medido frente al modelo sin ajustar: la puntuacion global (las tres etiquetas correctas) pasa del 31 % al 77 % en un conjunto ciego de 100 ejemplos, y la precision de urgencia sube del 40 % al 93 %. Es un caso de estudio de como un LoRA pequeno y barato (8 minutos de entrenamiento en una NVIDIA L4) puede resolver una tarea de clasificacion estrecha mucho mejor que el modelo base con prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de ~168 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 512 tokens en entrenamiento |
| Tipos de cuantizacion | Adaptador en 16 bits; el modelo base admite 4 bits (load_in_4bit) y cuantizaciones GGUF del base |
| Idiomas soportados | Ingles (~84,4 %) y bahasa melayu / manglish (~15,6 %) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | PEFT (safetensors), libreria `peft`, exportacion LoRA only |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only Llama 3.1 de 8B con modulos objetivo `all-linear`, rango LoRA 16, alpha 32, dropout 0,05 y RS-LoRA activado. Se entreno en 16 bits (sin cuantizacion del base) con Unsloth Studio, 3 epocas, learning rate 1e-4 con scheduler coseno, batch efectivo de 8 (2 x 4 de acumulacion), weight decay 0,02 y longitud maxima de 512 tokens. El entrenamiento completo duro 8 minutos 6 segundos en una NVIDIA L4 de 22 GB, con 261 pasos y 308.436 tokens procesados, alcanzando una perdida media de entrenamiento de ~0,02 (final 0,0001, eval loss ~0,0165).

Los datos de entrenamiento son 667 ejemplos JSONL conversacionales unicos: 207 filas proporcionadas por el curso y 460 creadas por el equipo (asistidas por IA) bajo CC BY 4.0. La distribucion por categoria es equilibrada (delivery 119, product_fault 113, refund_return 112, payment_billing 110, general_enquiry 107, account_access 106); por urgencia, low 202, medium 288, high 177; y para `needs_human`, 252 verdaderos frente a 415 falsos. No hay duplicados exactos ni solapamiento con el conjunto de test ciego de 100 preguntas (24 estandar, 76 dificiles). La innovacion principal no es arquitectonica sino de metodologia: ablaciones controladas que muestran que LoRA de 16 bits con RS-LoRA supera a QLoRA y a LoRA sin RS-LoRA en esta tarea, manteniendo el adaptador ligero.

## Capacidades

- Clasificacion de mensajes de soporte en seis categorias cerradas: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignacion de urgencia en tres niveles: low, medium, high.
- Decision binaria de escalado a humano (`needs_human`: true o false).
- Salida estrictamente en JSON con las tres claves, sin texto adicional (100 % de cumplimiento de forma JSON en el test ciego).
- Comprension de mensajes en ingles y en bahasa melayu / manglish, incluidos registros coloquiales.
- Generacion determinista con decodificacion greedy (`do_sample=False`, `temperature=0`), lo que da resultados reproducibles.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido; su ambito es la tarea de triaje.

## Casos de uso

- Triaje automatico en el primer nivel de atencion al cliente: cada mensaje entrante se envia al adaptador y el JSON resultante enruta el ticket al equipo de delivery, devoluciones, pagos o cuenta, reduciendo la clasificacion manual.
- Priorizacion de colas de soporte: la etiqueta de urgencia permite ordenar la bandeja de entrada y atender primero los casos marcados como high, con una precision medida del 93 %.
- Deteccion de escalado a agente humano: la salida `needs_human` sirve como disparador para derivar casos complejos, con un 87 % de recall sobre el conjunto ciego.
- Preprocesado para analitica: el JSON estructurado alimenta dashboards de volumen por categoria y urgencia sin necesidad de etiquetado manual posterior.
- Filtrado en pipelines de ticketing: integrado como paso previo a sistemas como Zendesk o Freshdesk, asigna categoria y prioridad antes de que el ticket llegue a un operador.
- Prototipado rapido de clasificadores de soporte en mercados del sudeste asiatico: el adaptador sirve como punto de partida para equipos que necesitan manejar ingles y bahasa melayu con un coste de entrenamiento minimo (8 minutos en una L4).
- Evaluacion de calidad de respuestas de soporte: el JSON de triaje puede compararse con la etiqueta asignada por el agente para auditar la coherencia del proceso.

## Benchmarks y rendimiento

Resultados sobre 100 ejemplos ciegos (24 estandar, 76 dificiles), comparando el modelo base sin ajustar (`llama3.1:latest` en 4 bits via Ollama) con el adaptador LoRA de 16 bits, ambos con el mismo system prompt y temperatura 0:

| Metrica | Modelo base | Modelo ajustado | Cambio (pp) |
|---|---|---|---|
| Puntuacion global (tres correctas) | 31 % | 77 % | +46 |
| Precision de categoria | 84 % | 90 % | +6 |
| Precision de urgencia | 40 % | 93 % | +53 |
| Recall de `needs_human` | 95 % | 87 % | -8 |
| Cumplimiento de forma JSON | 99 % | 100 % | +1 |
| Puntuacion en ejemplos dificiles (76) | 30 % | 76 % | +46 |

Notas del autor: el baseline generaba JSON valido en el 99 % de los casos, pero solo el 9 % de las respuestas contenian exclusivamente el JSON (el resto incluia bloques Markdown o prosa). Su recall del 95 % en `needs_human` se debia a una sobre-escalada masiva (precision del 58 % y exactitud global del 59 % en esa etiqueta; coincidencia exacta del 33 % en la porcion estandar).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en 16 bits requiere cargar el modelo base de 8B, lo que supone aproximadamente 16 GB en precision 16 bits; con `load_in_4bit=True` baja a unos 5-6 GB.
- GPU recomendadas: NVIDIA L4 (22 GB, la usada en entrenamiento), A100, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en 16 bits.
- Cabe en GPU de consumo: si, con cuantizacion 4 bits en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en 16 bits requiere 16 GB o mas.
- Opciones de despliegue: Unsloth (`FastLanguageModel`), PEFT con Transformers, vLLM y TGI para servir el adaptador fusionado; llama.cpp y Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput en la informacion disponible. El entrenamiento completo tardo 8 minutos 6 segundos en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-4-Flatters | 8B + LoRA (~168 MB) | 128k (entrenado a 512) | Clasificacion JSON de triaje | llama3.1 | Hugging Face (36 descargas) |
| unsloth/Llama-3.1-8B-Instruct (base) | 8B | 128k | Instrucciones generales | llama3.1 | Hugging Face |
| Llama 3.1 8B sin ajustar via Ollama | 8B | 128k | Instrucciones generales | llama3.1 | Ollama |

No se dispone de datos publicados de otros adaptadores de triaje comparables en la informacion proporcionada; la comparacion relevante es contra el propio modelo base, donde el ajuste mejora la puntuacion global en 46 puntos porcentuales.

## Limitaciones y advertencias

- Recall de escalado humano del 87 %: un 13 % de casos que requeririan intervencion humana pueden pasar desapercibidos, con el riesgo operativo que ello implica.
- Rendimiento en ejemplos dificiles del 76 %: aunque supera ampliamente al base (30 %), uno de cada cuatro casos dificiles no se resuelve correctamente.
- Entrenado con solo 667 ejemplos y 512 tokens de longitud maxima: puede degradarse con mensajes muy largos, hilos multi-turno extensos o dominios distintos del comercio electronico malasio.
- Cobertura linguistica limitada a ingles y bahasa melayu / manglish; no hay garantias en otros idiomas.
- Requiere usar exactamente el system prompt del repositorio y decodificacion determinista; variaciones en el prompt pueden alterar la salida.
- Riesgo de alucinacion en la forma: aunque el cumplimiento JSON fue del 100 % en el test, no hay garantia fuera de la distribucion de entrenamiento.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (incluida la clausula de nomenclatura "Built with Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales); revisar antes de produccion.
- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base `unsloth/Llama-3.1-8B-Instruct`.
- Proyecto academico con 36 descargas y 0 likes: sin mantenimiento ni soporte garantizado por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/munifhaikal/Llama-3.1-8B-triage-4-Flatters
- Repositorio GitHub: https://github.com/munifhaikal/Llama-3.1-8B-triage-4-Flatters
- Curvas de entrenamiento: https://github.com/munifhaikal/Llama-3.1-8B-triage-4-Flatters#training-curves
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- System prompt: https://huggingface.co/munifhaikal/Llama-3.1-8B-triage-4-Flatters/blob/main/system_prompt.txt
- Unsloth: https://github.com/unslothai/unsloth
