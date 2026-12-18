# Dimos47/deepseek-v4.1-flash-ultimate-rp-preset

## Resumen

Este repositorio no contiene pesos de un modelo, sino un preset de SillyTavern en formato JSON para el modelo `deepseek-flash` (DeepSeek-V4.1-Flash) accesible mediante la API oficial de DeepSeek y pasarelas compatibles con OpenAI. Lo publica el usuario Dimos47 como adaptación independiente del preset de AliceThirty, que estaba pensado para la build local abliterada de DeepSeek-V4-Flash en GGUF.

El preset resuelve un problema concreto de rol: la build local original necesitaba un prefill de asistente para abrir el bloque de razonamiento, mientras que en la API oficial el canal de pensamiento es nativo (`reasoning_content`) y ese prefill puede duplicar el razonamiento o romper el turno. Por eso se elimina el prefill, se inyecta la instrucción de rol de V4 para pasar el canal de pensamiento a primera persona y se reescribe el prompt principal para corregir vicios típicos de rol (sycophancy, recaps, hablar por el usuario, deriva de idioma).

Su relevancia es práctica y acotada: es una configuración lista para usar con una ventana de contexto de 1.048.576 tokens, presupuesto de respuesta de 16.384 tokens y ajustes de `Reasoning Effort` (`low`, `high`, `max`), orientada a roleplay de formato largo, slow-burn y escenas de ensemble. No es un modelo entrenado ni un checkpoint: no hay arquitectura, parámetros ni datos de entrenamiento propios que reportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un preset JSON de SillyTavern, no un modelo de pesos |
| Parametros totales | No disponible (el preset no define pesos; el modelo subyacente es DeepSeek-V4.1-Flash) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens en el modelo; el preset configura 1.000.000 |
| Tipos de cuantizacion | No aplica al preset; el modelo local abliterado asociado se distribuye en GGUF |
| Idiomas soportados | en, ru (el preset sigue el idioma de la escena; admite otros) |
| Licencia | other |
| Formato de pesos | No aplica: archivo `deepseek-v4.1-flash-ultimate-rp-preset.json` (preset de Chat Completion) |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento que describir en este repositorio: el artefacto es un preset de SillyTavern con prompts, orden de prompts y parámetros de muestreo. El modelo objetivo es DeepSeek-V4.1-Flash (`deepseek-flash`), con contexto de 1.048.576 tokens y razonamiento nativo expuesto en el campo `reasoning_content`; el preset no documenta detalles de arquitectura, número de parámetros ni composición del dataset de ese modelo.

Las innovaciones del preset son de ingeniería de prompt: eliminación del prefill de etiquetas think (incompatible con la API oficial), inyección del marcador `【角色沉浸要求】` como mensaje de sistema en profundidad 0 para activar el modo de pensamiento en primera persona documentado para la familia V4, un Main Prompt reescrito con reglas de un beat por turno y 100-200 palabras, bloqueo de idioma de escena, manejo de `OOC:` y `(OOC)`, orden de prompts limpio con persona activa en chats individuales y un orden separado para chats grupales con ejemplos desactivados.

## Capacidades

- Generacion de texto conversacional orientada a roleplay de formato largo, slow-burn y escenas de ensemble.
- Modo de razonamiento nativo con `Reasoning Effort` configurable (`low`, `high`, `max`) y visualizacion de pensamientos (`Show Thoughts` activado).
- Pensamiento en primera persona dentro del personaje mediante la instruccion de rol de V4, en lugar de planificacion seca de escena.
- Control de formato: un beat por turno, 100-200 palabras, prosa sensorial concreta, autonomia de personaje y consecuencias persistentes.
- Bloqueo de idioma: mantiene el idioma de la escena aunque el usuario escriba un comando corto en ingles como "continue"; un mensaje completo en otro idioma cambia el idioma de respuesta.
- Gestion de OOC: `OOC:` o `(OOC)` devuelve una respuesta breve fuera de personaje y reanuda la escena.
- Soporte de chats grupales con orden de prompts propio (ejemplos desactivados, persona activada).
- Compatibilidad con la API oficial de DeepSeek y con pasarelas compatibles con OpenAI.
- No dispone de tool calling, vision, audio ni capacidades de agente: el preset solo cubre Chat Completion textual.

## Casos de uso

- Roleplay de formato largo con personajes consistentes: el preset aprovecha la ventana de 1.000.000 tokens configurada para mantener historial extenso sin truncar, y las reglas de un beat por turno evitan respuestas de muro de texto.
- Narrativa slow-burn y escenas de ensemble: el orden de prompts para chats grupales y la autonomia de personaje permiten gestionar varios personajes sin que el modelo hable por el usuario.
- Sesiones con cambios de idioma: el bloqueo de idioma mantiene la escena en ruso o ingles aunque el usuario introduzca comandos cortos en otro idioma, util en partidas bilingues.
- Interacciones con interrupciones fuera de personaje: el manejo de `OOC:` permite hacer preguntas tecnicas al asistente sin romper la continuidad de la escena.
- Despliegue rapido en pasarelas compatibles con OpenAI: basta importar el JSON, seleccionar `deepseek-flash` y ajustar el contexto al limite real del proveedor, sin infraestructura local.
- Escenas con planificacion profunda: subir `Reasoning Effort` a `max` en escenas clave y bajarlo a `low` para dialogos rapidos, ajustando el presupuesto de 16.384 tokens de respuesta.
- Evaluacion comparativa de presets: sirve como referencia de adaptacion de un preset local (abliterated GGUF) a una API con razonamiento nativo, documentando que trucos de plantilla no se transfieren.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: el preset consume la API oficial de DeepSeek o una pasarela compatible con OpenAI.
- VRAM estimada para inferencia: no aplica en modo API; para la build local abliterada de DeepSeek-V4-Flash en GGUF no se proporcionan cifras de VRAM en la informacion disponible.
- GPU recomendadas: no aplica en modo API; para la build local no disponible.
- Cabe en GPU de consumo: no aplica al preset; la build local abliterada en GGUF es la via pensada para ejecucion local, pero no se detallan requisitos.
- Opciones de despliegue: SillyTavern con Chat Completion (API oficial de DeepSeek o pasarela OpenAI-compatible); para la build local abliterada, el preset original de AliceThirty sobre el GGUF de huihui-ai.
- Latencia y throughput: no disponibles; dependen del proveedor de API y del `Reasoning Effort` seleccionado.

## Comparativa con modelos similares

| Preset | Modelo objetivo | Contexto | Prefill de pensamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash — Ultimate RP Preset (este) | `deepseek-flash` via API oficial o pasarela OpenAI-compatible | 1.000.000 configurados (1.048.576 del modelo) | No (razonamiento nativo via `reasoning_content`) | other | Hugging Face, 0 descargas, 1 like |
| Preset de AliceThirty | DeepSeek-V4-Flash abliterated GGUF local (huihui-ai) | No disponible | Si, con `skip_special_tokens: false` | No disponible | Hugging Face |
| Build local abliterada (huihui-ai/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF) | Pesos GGUF de DeepSeek-V4-Flash abliterado | No disponible | No aplica (es el modelo, no un preset) | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse como checkpoint ni citarse como DeepSeek-V4.1-Flash; es una configuracion de cliente.
- El preset no esta construido para la build local abliterada; para esa build hay que usar el preset original de AliceThirty, ya que esta adaptacion elimina el prefill que su plantilla necesita.
- Licencia `other`: no se detallan terminos de uso comercial; hay que consultar la licencia del repositorio antes de redistribuir.
- Contenido 18+: el preset permite temas maduros con limites; no es apto para entornos sin control de edad.
- El marcador `【角色沉浸要求】` es chino a proposito y se inyecta como mensaje de sistema; puede requerir revision si el proveedor filtra o altera mensajes de sistema.
- `temperature`, `top_p`, `frequency` y `presence` se ignoran mientras el razonamiento esta activo; `min_p` no se usa en la API oficial, por lo que los valores recomendados para la build local (temperature 0.70, min_p 0.05) no se transfieren.
- El presupuesto de respuesta de 16.384 tokens incluye los tokens de pensamiento, de modo que un `Reasoning Effort` alto reduce el espacio disponible para la respuesta visible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; dependen del modelo subyacente y del proveedor.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo dia (2026-12-07): no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dimos47/deepseek-v4.1-flash-ultimate-rp-preset
- Preset original de AliceThirty: https://huggingface.co/AliceThirty/Deepseek-V4-Flash-SillyTavern-Preset
- Build local abliterada en GGUF: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-abliterated-ds4-GGUF
