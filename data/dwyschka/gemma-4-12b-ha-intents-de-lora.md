# dwyschka/gemma-4-12b-ha-intents-de-lora

## Resumen

El modelo `dwyschka/gemma-4-12b-ha-intents-de-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-12B-it`. Lo desarrolla el usuario dwyschka y su proposito es especializar el modelo base en la generacion de llamadas a herramientas (tool calling / function calling) para Home Assistant en aleman. Resuelve el problema de mapear instrucciones de voz o texto en lenguaje natural a invocaciones estructuradas de las herramientas de Home Assistant, con respuestas en aleman y esquemas y resultados de herramientas en ingles.

El adaptador se entrena sobre un dataset sintetico de 5000 ejemplos (4540 tras filtrado por longitud) con un split de test de 500, generado a partir de hogares aleatorios, y cubre un amplio conjunto de intenciones: encendido y apagado, control multimedia, estado de entidades, persianas, reproduccion, areas de luz, clima, brillo, seguimiento conversacional, volumen, acciones multiples, color y temporizadores, incluyendo dialogos de varios pasos.

Es relevante para quienes despliegan asistentes de voz locales sobre Home Assistant en aleman y necesitan un modelo que emita tool calls validas con el esquema de la version HA 2026.11, manteniendo el razonamiento desactivado y el coste de adaptacion reducido (un unico adaptador LoRA de ~0.3 GB sobre un base de 12B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-12B-it` |
| Parametros totales | 12B en el modelo base; adaptador LoRA de rango 16 (tamano de repo 0.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el adaptador puede combinarse con el base cuantizado segun el runtime) |
| Idiomas soportados | aleman (`de`) en entrenamiento y respuestas; esquemas y resultados de herramientas en ingles |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0.05, aplicado sobre los modulos de proyeccion `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base `google/gemma-4-12B-it`. El entrenamiento se realizo con precision bf16 y gradient checkpointing, optimizador `adamw_torch_fused`, learning rate 0.0001 con scheduler cosine y 3 % de warmup, batch efectivo de 8 (batch 1 con acumulacion de gradiente 8), una sola epoca y 568 pasos globales, durante 6 horas en una unica RTX 4090 de 48 GB.

Los datos son un dataset sintetico de Home Assistant con 5000 ejemplos (4540 tras filtrado por longitud) y 500 de test. Se entrena exclusivamente sobre los turnos del asistente: el system prompt, los esquemas de herramientas, el texto del usuario y los resultados de herramientas actuan como contexto con `labels = -100`. El dataset cubre intenciones como `onoff_name`, `media_ctrl`, `status`, `cover`, `play`, `light_area`, `climate`, `brightness`, `followup`, `volume`, `multi`, `color` y `timer`, e incluye dialogos de varios pasos del tipo `homeassistant__GetLiveContext` seguido de una accion, o `media_player__search_media` seguido de `media_player__play_media`. No se documenta uso de RLHF ni DPO; el loss de entrenamiento reportado es 0.1024 y el eval-loss no esta disponible.

## Capacidades

- Generacion de tool calls y function calls estructuradas para las herramientas de Home Assistant (version 2026.11).
- Comprension de instrucciones en lenguaje natural en aleman con emision de argumentos en el esquema de la herramienta.
- Dialogos de varios pasos con encadenamiento de herramientas (consulta de contexto en vivo seguida de accion; busqueda de medios seguida de reproduccion).
- Control de entidades de domotica: luces, persianas, clima, reproductores multimedia, volumen, brillo, color y temporizadores.
- Seguimiento conversacional (`followup`) para resolver referencias a turnos anteriores.
- Acciones multiples (`multi`) en una sola peticion.
- Modo de razonamiento desactivado de forma explicita (`detailed thinking off`, `enable_thinking=False`).
- Capacidades generales heredadas del base Gemma 4 12B-it (no validadas especificamente por el autor para este adaptador).

## Casos de uso

- Asistente de voz local para Home Assistant en aleman: el adaptador traduce una frase como "Mach das Licht in der Kueche an" a la tool call correspondiente con los argumentos correctos, usando el esquema de HA 2026.11 y respondiendo en aleman.
- Control de reproduccion multimedia por voz: encadena `media_player__search_media` y `media_player__play_media` para resolver peticiones del tipo "pon la cancion X en el salon".
- Consulta de estado de entidades: usa `homeassistant__GetLiveContext` para leer el estado actual antes de actuar, lo que permite respuestas condicionales y evita acciones sobre estados obsoletos.
- Gestion de persianas y clima: mapea ordenes como subir persianas o ajustar temperatura a las herramientas `cover` y `climate` con sus parametros.
- Escenas y acciones multiples: interpreta peticiones compuestas ("apaga las luces y baja la persiana") y las descompone en varias tool calls en una sola respuesta.
- Temporizadores y seguimiento conversacional: gestiona `timer` y referencias a turnos previos (`followup`), util en dialogos de varios pasos donde el usuario dice "y ahora bajala un poco".
- Integracion en pipelines de agentes domoticos: el adaptador puede servirse con vLLM o TGI junto al base para un endpoint de function calling restringido al catalogo de herramientas de Home Assistant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0.3 GB; el modelo base `google/gemma-4-12B-it` en bf16 requiere aproximadamente 24 GB de VRAM para inferencia.
- Entrenamiento realizado en una unica RTX 4090 de 48 GB (6 horas, 568 pasos, bf16 con gradient checkpointing).
- Para inferencia en bf16 se recomienda una GPU con 24 GB o mas (RTX 4090 24 GB, A100 40/80 GB, H100).
- En consumer GPU de 24 GB cabe el base en bf16; con cuantizacion de 8 bits o 4 bits (segun runtime) podria caber en GPUs de 16 GB o menos, aunque no se documentan configuraciones validadas.
- Despliegue: transformers + PEFT (como en la model card), con opcion de fusionar el adaptador (`merge_and_unload`) para servir el modelo resultante en vLLM, TGI o llama.cpp si se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dwyschka/gemma-4-12b-ha-intents-de-lora` | 12B (base) + LoRA r16 | 4096 (entrenamiento) | Tool calling Home Assistant en aleman | gemma | Hugging Face (24 descargas) |
| `google/gemma-4-12B-it` | 12B | no disponible | Proposito general, multilingue | gemma | Hugging Face |
| Alternativas especificas de Home Assistant en aleman | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables de Home Assistant en aleman ni de resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El dataset es sintetico, generado a partir de hogares aleatorios, y no contiene datos reales de usuarios; no se garantiza un 100 % de precision en las tool calls.
- Entrenado sobre los nombres de herramientas de Home Assistant 2026.11 (`intent__HassTurnOn`, etc.); no funciona con el espacio de nombres de versiones anteriores (`HA_STYLE=legacy`).
- El aleman es el unico idioma de entrenamiento y de respuesta; los esquemas de herramientas permanecen en ingles, lo que puede generar mezclas de idioma en produccion.
- El razonamiento esta desactivado (`enable_thinking=False` o `detailed thinking off`); no se ha evaluado el comportamiento con thinking activado.
- No se reporta eval-loss ni metricas de validacion, por lo que el riesgo de sobreajuste al dataset sintetico no esta cuantificado.
- Licencia `gemma`: el uso comercial esta sujeto a los terminos de la Gemma License, que imponen restricciones y obligaciones de atribucion sobre el modelo base.
- Riesgo de alucinacion en nombres de entidades o parametros no vistos durante el entrenamiento; conviene validar las tool calls contra el catalogo real de Home Assistant antes de ejecutarlas.
- Popularidad muy baja (24 descargas, 0 likes) y actualizacion unica en noviembre de 2026: no hay evidencia de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/dwyschka/gemma-4-12b-ha-intents-de-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este adaptador.
