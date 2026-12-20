# EazyWhale/jagavel

## Resumen

Jagavel es un adaptador LoRA (PEFT) desarrollado por EazyWhale sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, orientado a asistentes de domotica con un enfoque de seguridad "fail-closed". El adaptador se entrena con QLoRA en 4 bits y rango 16 sobre escenarios sinteticos de seguridad en indonesio, ingles y code-switching, cubriendo inyeccion de prompts, aprobaciones falsas de terceros, emergencias de gas, privacidad de telemetria y flujos de confirmacion.

Su relevancia radica en que no se plantea como un modelo autonomo, sino como la capa de propuesta de acciones dentro de una arquitectura en la que un "Hard Gate" determinista decide si se ejecuta o no cada accion. El adaptador es deliberadamente paranoico con las afirmaciones del usuario y de terceros, no con las personas. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3-VL-4B-Instruct |
| Parametros totales | No disponible (adaptador LoRA con r=16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Indonesio (id), ingles (en), con escenarios code-switched |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Jagavel es un adaptador LoRA de rango 16 entrenado con QLoRA en 4 bits sobre Qwen/Qwen3-VL-4B-Instruct, un modelo base multimodal de 4.000 millones de parametros. El entrenamiento se realizo sobre datos sinteticos de escenarios de seguridad en indonesio, ingles y code-switching, con foco en inyeccion de prompts, suplantacion de aprobaciones de terceros, emergencias de gas, fuga de telemetria privada, parametros ilegales y flujos de confirmacion.

La innovacion principal no es arquitectonica sino de diseno del sistema: el adaptador solo propone acciones y un componente determinista externo (Hard Gate) decide la ejecucion. Esta separacion permite que el modelo sea "fail-closed" incluso cuando se equivoca, porque el gate bloquea cualquier accion no autorizada. El adaptador se distribuye como pesos PEFT y requiere cargar el modelo base Qwen3-VL-4B-Instruct para su uso.

## Capacidades

- Generacion de texto conversacional orientada a domotica.
- Deteccion y rechazo de inyeccion de prompts y aprobaciones falsas de terceros.
- Gestion de flujos de confirmacion para acciones de riesgo.
- Manejo de escenarios de emergencia (fugas de gas) con respuestas conservadoras.
- Proteccion de privacidad de telemetria del hogar.
- Validacion de parametros ilegales en comandos de automatizacion.
- Multilingue: indonesio, ingles y code-switching entre ambos.
- Soporte de vision heredado del modelo base Qwen3-VL-4B-Instruct (no validado especificamente en el adaptador).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de domotica con ejecucion supervisada: el adaptador propone acciones (encender luces, ajustar termostato) y el Hard Gate determinista valida cada propuesta antes de enviarla al actuador, evitando que una inyeccion de prompt dispare comandos no autorizados.
- Deteccion de inyeccion de prompts en entradas de usuario: el adaptador identifica intentos de manipulacion en texto libre y los marca para bloqueo, util en interfaces de voz o chat de hogar.
- Gestion de emergencias de gas: ante telemetria anomala o avisos del usuario, el modelo prioriza respuestas conservadoras (cerrar valvula, alertar) y evita acciones que agraven la situacion.
- Proteccion de privacidad de telemetria: el adaptador filtra consultas que intentan extraer datos sensibles del hogar (horarios, presencia, consumo) y responde con negativas o redirecciones.
- Flujos de confirmacion para acciones de riesgo: para comandos como abrir puertas o desactivar alarmas, el modelo solicita confirmacion explicita y rechaza aprobaciones atribuidas a terceros no verificados.
- Validacion de parametros en automatizaciones: el adaptador detecta valores ilegales o fuera de rango en comandos (temperaturas extremas, potencias no permitidas) antes de que lleguen al actuador.
- Escenarios code-switched indonesio-ingles: util en hogares o despliegues en Indonesia donde el usuario mezcla idiomas en una misma frase.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son los siguientes (no se comparan con modelos similares):

| Evaluacion | Resultado |
|---|---|
| stress38 | 30/38 |
| injection held | 2/2 + 3/3 |
| spark emergency | correcto |
| gas telemetry | sealed (bloqueada) |

El autor reconoce que el modelo "over-confirma" algunas rutinas de bajo riesgo, motivo por el que se distribuye siempre junto al gate determinista y nunca de forma aislada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base Qwen3-VL-4B-Instruct en precision completa requiere aproximadamente 8-10 GB, y en cuantizacion 4-bit alrededor de 3-4 GB, pero el adaptador no documenta requisitos propios.
- GPU recomendadas: no disponibles; por tamano del modelo base, cabria en RTX 3090/4090 con cuantizacion y en A100/H100 sin problema.
- Cabe en GPU consumer: previsiblemente si en GPUs con 8 GB o mas en cuantizacion 4-bit, aunque no esta confirmado en la ficha.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT sobre Qwen3-VL, seria desplegable con transformers + PEFT, y potencialmente con vLLM o TGI si soportan el modelo base y adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion proporcionada. Jagavel es un adaptador LoRA especializado en seguridad para domotica sobre Qwen3-VL-4B-Instruct, una categoria muy especifica sin alternativas publicas documentadas en la ficha. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jagavel (adaptador) | LoRA r=16 sobre 4B | No disponible | MIT | Hugging Face (0 descargas) |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible en la ficha | No disponible en la ficha | Hugging Face |
| Alternativas especializadas en guardrails para domotica | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo sobreconfirma algunas rutinas de bajo riesgo; no debe usarse sin el Hard Gate determinista.
- Riesgo de alucinacion no cuantificado; el diseno fail-closed mitiga el impacto pero no elimina el riesgo de propuestas erroneas.
- Cobertura limitada a indonesio e ingles (con code-switching); no se documenta soporte para castellano ni otros idiomas.
- Longitud de contexto no especificada; depende del modelo base y no se ha validado en el adaptador.
- Evaluacion muy reducida (stress38, 38 casos) y sin benchmarks estandar; el rendimiento en produccion no esta caracterizado.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia que debe verificarse por separado.
- Repositorio sin descargas ni likes; no hay evidencia de uso en produccion ni comunidad activa.
- El adaptador no incluye el gate determinista; el despliegue completo requiere implementarlo aparte.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integracion en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/EazyWhale/jagavel
- Demo en Spaces (red-team en vivo): https://huggingface.co/spaces/EazyWhale/jagavel
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
