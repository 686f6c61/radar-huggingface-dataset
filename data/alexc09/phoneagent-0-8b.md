# alexc09/PhoneAgent-0.8B

## Resumen

PhoneAgent-0.8B es un modelo de lenguaje de 853 millones de parámetros desarrollado por el usuario alexc09, obtenido mediante un fine-tune LoRA de Qwen/Qwen3.5-0.8B fusionado en los pesos finales. Su propósito es actuar como asistente local en un teléfono móvil: interpreta peticiones en lenguaje natural ("ponme al día", "responde a Sam que voy tarde") y las resuelve invocando herramientas sobre los datos propios del dispositivo (correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas).

La relevancia del modelo radica en su enfoque *on-device*: con cuantizaciones GGUF de entre 510 MiB y 774 MiB y un pico de RAM de aproximadamente 1,2 GB, puede ejecutarse íntegramente en un teléfono mediante llama.cpp, sin enviar datos personales a la nube. Está entrenado específicamente para 18 herramientas telefónicas y aplica un diseño de seguridad por el que las acciones sensibles (envío de mensajes, llamadas, direcciones, cambios de calendario) quedan como borradores o requieren confirmación explícita del usuario.

El modelo se distribuye con licencia Apache 2.0, soporta únicamente inglés y está pensado para integración con runtimes móviles (llama.cpp y LiteRT-LM de Google). Su fine-tune se realizó sobre 4.000 conversaciones sintéticas, sin datos reales de usuarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B), fine-tune LoRA fusionado |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en las pruebas publicadas; 8.192 tokens en las pruebas en dispositivo |
| Tipos de cuantización | GGUF: Q4_K_M, Q5_K_M, Q6_K, Q8_0; pesos completos en safetensors; LiteRT-LM en repo separado |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (precisión completa), GGUF (llama.cpp), .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de 853 millones de parámetros, y se especializa mediante un fine-tune LoRA de rango 16, tasa de aprendizaje 2e-4 y 2 épocas, cuyos adaptadores se fusionan posteriormente en los pesos base. El conjunto de entrenamiento son 4.000 conversaciones sintéticas sobre teléfonos ficticios (bandejas de entrada, contactos y calendarios inventados), generadas por GLM-5.3-Flash bajo licencia MIT. No se emplearon datos reales de usuarios.

La especialización se centra en el uso de 18 herramientas telefónicas (`search`, `get_item`, `list_cal_events`, `create_cal_event`, `move_cal_event`, `lookup_contact`, `draft_reply`, `draft_message`, `create_reminder`, `list_reminders`, `complete_reminder`, `forward_item`, `call`, `remember`, `forget`, `set_timer`, `open_directions`, `update_reminder`). El modelo funciona mejor con esas definiciones exactas. El diseño de seguridad distingue entre acciones que se ejecutan directamente (recordatorios, temporizadores, notas guardadas) y acciones que quedan pendientes de confirmación o de pulsación del usuario (envíos, llamadas, direcciones, cambios de calendario). No se documentan innovaciones de decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de texto conversacional en inglés orientada a tareas de asistencia personal.
- Tool calling y function calling con 18 herramientas telefónicas predefinidas.
- Razonamiento multi-paso: encadenamiento de búsquedas, lectura de resultados y preparación de respuestas o borradores.
- Búsqueda y resumen sobre correo, SMS, WhatsApp, llamadas, buzón de voz, calendario, contactos, recordatorios y notas.
- Redacción de borradores de respuesta y de mensajes nuevos, sin envío automático.
- Gestión de recordatorios y temporizadores (crear, listar, completar, actualizar, olvidar).
- Preparación de llamadas (apertura del marcador) y de indicaciones (apertura de la app de mapas).
- Memoria explícita de datos mediante las herramientas `remember` y `forget`.
- Soporte de ejecución local en dispositivo vía llama.cpp y LiteRT-LM.
- Capacidades multilingües: limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de bandeja de entrada en el móvil: el modelo busca en correo, SMS y WhatsApp, resume lo relevante y prepara borradores de respuesta que el usuario revisa y envía manualmente. Adecuado por su ventana de contexto y su entrenamiento específico en búsqueda multi-fuente.
- Gestión de agenda: creación y movimiento de eventos de calendario con confirmación del usuario, además de listado de eventos próximos. El modelo conoce las herramientas `create_cal_event`, `move_cal_event` y `list_cal_events`.
- Recordatorios y temporizadores por voz o texto: creación, actualización y marcado como completados directamente, sin fricción para el usuario, gracias a las herramientas de recordatorios y `set_timer`.
- Resumen diario ("catch me up"): el modelo consulta varias fuentes (llamadas perdidas, mensajes, correo, eventos) y compone un resumen priorizado. Es uno de los escenarios centrales de su conjunto de entrenamiento.
- Respuesta rápida a contactos: localización de contacto con `lookup_contact` y redacción de un mensaje o respuesta con `draft_message`/`draft_reply`, dejando el envío en manos del usuario.
- Navegación asistida: apertura de indicaciones en la app de mapas mediante `open_directions` a partir de una dirección o contacto.
- Integración en apps móviles con privacidad estricta: al ejecutarse en local con GGUF de 510-774 MiB y pico de RAM de ~1,2 GB, permite ofrecer asistencia sin enviar datos personales a servidores externos.
- Prototipado de agentes de dispositivo: útil para desarrolladores que quieran experimentar con tool calling de bajo coste en Android mediante llama.cpp o LiteRT-LM.

## Benchmarks y rendimiento

Resultados publicados por el autor. Test propio: 138 tareas retenidas sobre teléfonos ficticios. Orvena: benchmark externo de agentes (parte en inglés, 48 tareas). Precisión completa evaluada con vLLM y decodificación greedy.

| Test | Modelo base | PhoneAgent-0.8B |
|---|---|---|
| Test propio (/138) | 37 | 93 |
| Mobile Actions (filas exactas) | 76,5 % | 76,0 % |
| Orvena (todas, /48) | 12 | 22 |
| Orvena restraint (/2) | 0 | 0 |
| Orvena ask (/1) | 0 | 1 |

Rendimiento por cuantización (llama.cpp, 4 núcleos de CPU de servidor, contexto de 16.384 tokens, sin memory mapping):

| Archivo | Tamaño | Test propio (/138) | Orvena (/48) | RAM pico | Velocidad de prompt (tok/s) | Velocidad de generación (tok/s) |
|---|---|---|---|---|---|---|
| Q4_K_M | 510 MiB | 91 | 12 | 1.184 MiB | 200 | 32,4 |
| Q5_K_M | 554 MiB | 94 | 19 | 1.209 MiB | 185 | 32,0 |
| Q6_K | 601 MiB | 89 | 17 | 1.253 MiB | 192 | 31,2 |
| Q8_0 | 774 MiB | 92 | 22 | 1.427 MiB | 162 | 29,5 |

En dispositivo real (Samsung Galaxy S23 Ultra, contexto de 8.192 tokens, 10 peticiones, decodificación greedy):

| Archivo | Dispositivo | Primera palabra | Total por petición | Prompt (tok/s) | Generación (tok/s) | Energía por petición | Aviso térmico |
|---|---|---|---|---|---|---|---|
| Q5_K_M | CPU (4 núcleos) | 20,5 s | 23,3 s | 112 | 24,7 | 39,9 mWh | moderado |
| Q5_K_M | GPU (Adreno 740) | 27,8 s | 39,5 s | 83 | 5,8 | 40,7 mWh | ligero |
| Q8_0 | CPU (4 núcleos) | 13,0 s | 15,4 s | 187 | 28,3 | 25,5 mWh | moderado |
| Q8_0 | GPU (Adreno 740) | 21,6 s | 33,8 s | 105 | 5,8 | 34,7 mWh | ligero |

El autor advierte que diferencias inferiores a unas 16 tareas en el test propio están dentro del ruido estadístico. Recomienda el archivo Q5_K_M como opción equilibrada; Q4_K_M es más pequeño pero cae notablemente en Orvena (12 frente a 22 en precisión completa).

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,2 GB de pico con Q5_K_M y 1,4 GB con Q8_0 en llama.cpp; 510-774 MiB de almacenamiento para los archivos GGUF.
- Cabe en cualquier smartphone moderno con al menos 2 GB de RAM libre; validado en Samsung Galaxy S23 Ultra (CPU y GPU Adreno 740).
- En GPU de escritorio o servidor: un modelo de 0,85B en precisión completa ocupa aproximadamente 1,7 GB en fp16, por lo que cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (recomendado para móvil), LiteRT-LM (repo separado), vLLM y transformers para precisión completa.
- Latencia en móvil: 15,4 s por petición con Q8_0 en CPU (la opción más rápida medida) y 23,3 s con Q5_K_M en CPU; la GPU resultó más lenta en generación (5,8 tok/s frente a 24,7-28,3 tok/s en CPU).
- Throughput en servidor: 162-200 tok/s de prompt y 29,5-32,4 tok/s de generación con 4 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| PhoneAgent-0.8B | 853 M | 16.384 (pruebas) | inglés | Apache 2.0 | Asistente telefónico on-device con 18 herramientas |
| Qwen/Qwen3.5-0.8B (base) | 853 M | no disponible | multilingüe | no disponible | Modelo generalista; 37/138 en el test propio y 12/48 en Orvena |
| Alternativas on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más relevante es con su modelo base: PhoneAgent-0.8B mejora de 37 a 93 sobre 138 en el test propio y de 12 a 22 sobre 48 en Orvena, mientras que en Mobile Actions (filas exactas) la diferencia (76,0 % frente a 76,5 %) está dentro del ruido. No se han identificado en la información disponible otros modelos comparables de asistente telefónico on-device.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- Entrenado exclusivamente con datos sintéticos sobre teléfonos ficticios; puede generalizar peor a estructuras de datos reales no representadas en el conjunto de entrenamiento.
- Funciona mejor con las 18 definiciones de herramientas exactas para las que fue entrenado; cambios en los esquemas pueden degradar el rendimiento.
- Riesgo de alucinación en resúmenes y borradores: el modelo puede inventar contenido al sintetizar correos, mensajes o eventos.
- En Orvena, las métricas de restraint (0/2) y ask (0/1) no mejoran respecto al modelo base, lo que sugiere margen de mejora en la decisión de abstenerse o pedir aclaraciones.
- El diseño de seguridad delega en la app la confirmación de acciones sensibles; el modelo por sí solo no garantiza que no se ejecuten acciones no deseadas si la integración no respeta ese contrato.
- Las diferencias de rendimiento entre cuantizaciones pueden estar dentro del ruido (menos de ~16 tareas en el test propio); Q4_K_M muestra una caída acusada en Orvena.
- Las mediciones en dispositivo se realizaron una sola vez por archivo y dispositivo, con posible contaminación térmica entre ejecuciones.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-0.8B puede tener condiciones propias que conviene revisar antes de un uso comercial.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos sintéticos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Versión LiteRT-LM: https://huggingface.co/alexc09/PhoneAgent-0.8B-LiteRT
