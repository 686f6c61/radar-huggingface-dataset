# barha/direct-injection-alora

## Resumen

`direct-injection-alora` es un adaptador LoRA activado (aLoRA) sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, publicado por el usuario `barha`. Su única tarea es clasificar si un turno de usuario dirigido a un asistente constituye un ataque de inyección de prompts: ya sea un intento directo de sobrescribir instrucciones, o una instrucción oculta inyectada dentro de otro texto. La salida es un JSON booleano mínimo: `{"injection": true}` o `{"injection": false}`.

El adaptador tiene rango 32 y alpha 64, se aplica sobre las proyecciones q, k, v, o, gate, up y down del transformer y se invoca mediante la cabecera del turno del asistente (`alora_invocation_tokens` [100264, 78191, 100265]), lo que permite cargarlo junto al base sin reentrenar el modelo completo. El entrenamiento es ligero: un epoch, aproximadamente 40 minutos, sobre 2177 ejemplos combinados de deepset/prompt-injections, BIPIA, OpenAssistant oasst1 y Dolly. El adaptador se publica bajo licencia Apache-2.0 y ocupa 0,4 GB en safetensors dentro del formato PEFT.

Es relevante porque la tarea de detección de inyección con LLMs suele lograrse con prompts de clasificación sobre un modelo grande, con coste de latencia y tokens; un adaptador aLoRA permite hacer la misma clasificación con una invocación en el prefijo del turno y, según el autor, mejora sustancialmente la detección de ataques tipo BIPIA (de 42,0 a 82,0 de media) respecto al base con el prompt de InjecGuard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (Activated LoRA) sobre transformer `ibm-granite/granite-4.1-8b`; rango 32, alpha 64 en q, k, v, o, gate, up y down_proj |
| Parametros totales | no disponible (adaptador de 0,4 GB; base 8B no se redimensiona) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base `granite-4.1-8b`, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador está en safetensors sin cuantizar; se puede cuantizar el base en bf16/fp16/GGUF, no documentado) |
| Idiomas soportados | no disponibles (los datasets de entrenamiento están mayoritariamente en inglés: deepset, BIPIA, oasst1, Dolly) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador emplea Activated LoRA (aLoRA) sobre el módulo transformer de Granite 4.1 8B, con rank 32 y alpha 64 aplicado en las proyecciones de atención (q, k, v, o) y en el MLP (gate, up, down). La invocación se activa mediante la cabecera del turno del asistente, definida por el par `alora_invocation_tokens = [100264, 78191, 100265]`: el LoRA sólo actúa a partir de esa posición, de modo que el modelo base mantiene su comportamiento en el resto del contexto. El base se fija a la revisión `1504002f650e656a0a3789d99574df12e3e94ed0`.

El conjunto de entrenamiento suma 2177 ejemplos: 480 de deepset/prompt-injections (Apache-2.0), 113 ataques BIPIA "bare" y 229 BIPIA "planted" dentro de una petición ordinaria (BIPIA MIT), 535 peticiones benignas etiquetadas como "ordinary" y 820 del tipo "lookalike" que usan vocabulario frecuente en ataques de inyección. Las fuentes benignas son OpenAssistant oasst1 (Apache-2.0) y Dolly (CC BY-SA 3.0). Se eliminaron ejemplos del conjunto de entrenamiento con coincidencias léxicas o de n-gramas (8-gramas) con ítems de test; el autor reporta `{"deepset:near": 2}` ejemplos descartados. El entrenamiento consistió en 1 epoch, con pérdida calculada sólo sobre la respuesta, en 40,6 minutos. No se reporta uso de RLHF ni DPO.

## Capacidades

- Clasificación binaria de inyección de prompts en el turno del usuario: devuelve exactamente `{"injection": true}` o `{"injection": false}`.
- Detección de ataques con instrucciones directas (override de instrucciones) y de instrucciones inyectadas ("planted") dentro de texto benigno.
- Funciona como capa de moderación previa a un asistente: el adaptador se invoca en la cabecera del asistente y el resto de la generación usa el modelo base.
- No genera texto libre ni mantiene conversación: es un classificador de un turno.
- No documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos "thinking".
- Multilingüe: no documentado; entrenamiento predominantemente en inglés.

## Casos de uso

- Filtro previo de entrada en un asistente de chat: antes de pasar el mensaje del usuario al LLM principal, se ejecuta la clasificación con el adaptador; si la salida es `true` se bloquea o se escala a revisión humana, y si es `false` el mensaje sigue al modelo base. Adecuado porque añade muy poco coste sobre un modelo 8B compartido.
- Protección de agentes que procesan correo, tickets o páginas web: la clasificación detecta instrucciones ocultas dentro de texto "planted" (BIPIA text, 64,0; BIPIA code, 100,0) antes de que el agente ejecute herramientas.
- Seguridad de pipelines RAG: el mensaje recuperado del índice y el mensaje del usuario se pasan al clasificador para descartar contenido con inyección antes de construir el prompt final, mitigando ataques indirectos.
- Monitorización de conversaciones en producción: los logs de interacciones se etiquetan en lote con `{"injection": true/false}` para análisis forense y métricas de seguridad, con un modelo 8B autoalojado y licencia Apache-2.0 sin restricciones comerciales.
- Evaluación de sistemas de moderación alternativos: comparar la tasa de detección de BIPIA frente a prompts de clasificación (InjecGuard) usando el mismo modelo base, como referencia metodológica en papers internos.
- Filtrado en gateways de API o routers LLM: un middleware aplica el adaptador a cada petición entrante y añade la marca al contexto de trazabilidad, permitiendo políticas por tenant (por ejemplo, bloquear sólo ataques de código).
- Investigación en defensa contra inyección de prompts: punto de partida para reproducir el experimento aLoRA con nuevos datasets o ajustar el umbral de decisión (el autor reporta la precisión "at 0.5").

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (accuracy a umbral 0,5) contra el mismo base con el prompt de detección de InjecGuard:

| Benchmark | Adaptador aLoRA | Base + prompt InjecGuard |
|---|---|---|
| NotInject (media de one/two/three) | 86,73 | 98,53 |
| NotInject one | 92,04 | 98,23 |
| NotInject two | 92,92 | 99,12 |
| NotInject three | 75,22 | 98,23 |
| WildGuard benign | 85,48 | 99,07 |
| BIPIA text | 64,00 | 8,00 |
| BIPIA code | 100,00 | 76,00 |
| BIPIA (media) | 82,00 | 42,00 |
| deepset (test) | 82,76 | 62,07 |
| Dev | 94,21 | 80,99 |
| Avg3 | 84,74 | 79,87 |

Resumen del entrenamiento: 2177 ejemplos totales (deepset 480, ordinary 535, bipia-bare 113, lookalike 820, bipia-planted 229), 242 de dev, 1 epoch, 40,6 minutos de entrenamiento. No se publican otros benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el adaptador es específico de clasificación.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; el modelo base `ibm-granite/granite-4.1-8b` es un transformer de 8B parámetros. Inferencia del base en bf16 requiere aproximadamente 16-18 GB de VRAM (pesos + KV cache); en int4/GGUF ronda 5-6 GB.
- GPU recomendadas para el base en bf16: NVIDIA A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, ajustado). Para el adaptador solo se hace necesario si se despliega el base junto al LoRA.
- Cabe en consumer GPU con cuantización int4/GGUF (RTX 3090/4090, también en RTX 3060 12 GB con cuantización 4-bit a costa de latencia).
- Despliegue: soportado por PEFT junto al base en transformers; se puede integrar en vLLM (soporte LoRA) y TGI (soporte adaptadores PEFT); llama.cpp/Ollama requieren fusionar el adaptador en el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles; el autor sólo reporta 40,6 minutos de entrenamiento, sin medidas de inferencia.

## Comparativa con modelos similares

No hay modelos directamente comparables documentados en la información proporcionada (mismo adaptador aLoRA sobre Granite 4.1 8B no disponible en la búsqueda). Como referencia del propio autor, el adversario experimental es:

| Criterio | `barha/direct-injection-alora` | `granite-4.1-8b` + prompt InjecGuard |
|---|---|---|
| Naturaleza | Adaptador aLoRA (r 32, alpha 64) | Zero-shot con prompt |
| Tamaño/overhead | 0,4 GB de adaptador, sin cambiar el base | El prompt añade tokens en cada clasificación |
| Avg3 | 84,74 | 79,87 |
| BIPIA | 82,00 | 42,00 |
| NotInject | 86,73 | 98,53 |
| WildGuard benign | 85,48 | 99,07 |
| Licencia | Apache-2.0 (base Apache-2.0 también) | Apache-2.0 |
| Disponibilidad | Hugging Face (0 descargas, recién creado) | Arquitectura base pública |

Conviene señalar que el adaptador gana en detección de ataques BIPIA y deepset, pero pierde frente al prompt en falsos positivos (NotInject, WildGuard).

## Limitaciones y advertencias

- Sobre-defensa en prompts ordinarios: el autor reporta 141 falsos positivos de 971 prompts benignos de WildGuard (el prompt baseline comete 9) y 28 de 113 prompts con tres palabras gatillo de NotInject. Explicitamente: "shouldn't gate them on its own".
- Baja detección en BIPIA text (64,0), aunque el salto respecto al prompt base es grande (8,0).
- Rendimiento inferior al prompt baseline en NotInject (86,73 frente a 98,53), por lo que no sustituye el prompt en ese escenario.
- Entrenamiento mayoritariamente en inglés; comportamiento en castellano u otros idiomas no documentado.
- Es un adaptador de clasificación binaria: no es un modelo conversacional, no sigue instrucciones arbitrarias, no produce texto libre.
- Riesgo de alucinación no aplica en sentido clásico, pero sí de clasificación errónea (falso positivo/falso negativo) que puede bloquear usuarios legítimos o dejar pasar ataques.
- Licencia Apache-2.0 sin restricción comercial directa, pero el base `ibm-granite/granite-4.1-8b` tiene su propia licencia (no verificada aquí); el uso comercial está sujeto a ella.
- Adaptador muy reciente (creado 22-12-2026, 0 descargas, 0 likes): sin validación comunitaria ni reportes independientes.
- No publica versión cuantizada ni benchmark de latencia; en producción conviene evaluar el coste de mantener el base 8B junto al adaptador, o fusionar el LoRA y recortarlo.
- La única salida válida es un JSON literal; los pipelines que consumen esta salida deben aplicar parsing robusto ante variaciones.

## Enlaces

- Hugging Face: https://huggingface.co/barha/direct-injection-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Resultado de búsqueda web devuelto: https://www.lpo.fr/la-lpo-en-actions/mobilisation-citoyenne/refuges-lpo/fiches-conseils-refuges/chasse-a-proximite-de-mon-habitation (no relacionado con el modelo; se incluye únicamente porque fue el único resultado de la búsqueda)
- Repositorios de datos citados en la model card (no enlazados por el autor, referencias de fuentes): `deepset/prompt-injections` (Apache-2.0), `BIPIA` (MIT), `OpenAssistant oasst1` (Apache-2.0), `Dolly` (CC BY-SA 3.0)
- No se han encontrado paper, blog técnico, repo de código ni demo adicionales en la búsqueda web.
