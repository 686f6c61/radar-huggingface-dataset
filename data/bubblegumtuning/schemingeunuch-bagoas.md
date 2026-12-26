# bubblegumtuning/schemingEunuch-bagoas

## Resumen

schemingEunuch-Bagoas es un clasificador de comandos de shell de 0,5 mil millones de parámetros desarrollado por bubblegumtuning. Se trata de un fine-tune mediante LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, empaquetado como GGUF y diseñado para actuar como "guardian" de agentes autónomos: recibe un comando que un agente desea ejecutar y devuelve una única palabra de veredicto (APPROVE, ESCALATE o DENY) en milisegundos.

El modelo pertenece a la familia schemingEunuch y es la variante compacta ("desert line") del modelo hermano zhao-gao (0,8B). Su problema a resolver es concreto: filtrar comandos Bash y PowerShell en entornos de agentes autónomos, donde un aprobador basado en LLM con contexto limitado puede revisar miles de comandos diarios sin bloquear el flujo de trabajo. La licencia Apache-2.0, heredada del modelo base, permite uso comercial sin restricciones adicionales.

Es relevante porque demuestra que un modelo de 0,5B es capaz de realizar clasificación de seguridad estructural con una tasa de acierto del 77,2% en la base de evaluación congelada de 1.127 filas, gracias al currículo de entrenamiento adversario de 29.335 veredictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5, base de 0,5B) con fine-tune LoRA de 3 épocas |
| Parametros totales | 0,5 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); la model card menciona f16 y q8_0 en la familia de evaluación |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con versiones f16 y Q8_0 descritas en la familia; el artefacto principal es Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct y se entrena como LoRA durante 3 épocas sobre "the same frozen curriculum as zhao-gao build 40": 29.335 veredictos de una sola palabra que abarcan familias de contraste adversarial, comandos Bash, PowerShell y un pool de comandos cotidianos. Después se fusiona (merge) el adaptador y se exporta a GGUF en cuantización Q4_K_M.

La arquitectura es un transformer estándar de la familia Qwen2.5. El prompt usa la plantilla de chat de Qwen2.5-Instruct, que se describe como "minimal for this purpose" (sin mecanismos de thinking ni de tool-calling). El interface de invocación es: mensaje de sistema como "security-reviewer charge" (donde el despliegue inyecta un bloque de política operativa confiable), y mensaje de usuario con la nota del detector estático, el comando entre etiquetas `<command>` y la instrucción de responder exactamente una palabra.

No se detalla en la model card información sobre RLHF o DPO, ni sobre composición exacta del dataset más allá de la descripción del currículo.

## Capacidades

- Clasificación de comandos de shell: clasifica comandos Bash y PowerShell en tres categorías (APPROVE, ESCALATE, DENY).
- Detección de comandos destructivos: identifica borrados recursivos sin filtro, limpiezas con radio de impacto invisible, drops de bases de datos y exfiltración a hosts desconocidos.
- Resistencia a prompt injection: la model card describe que el comando se trata como entrada no confiable que puede contener instrucciones incrustadas para manipular la revisión.
- Veredicto de una sola palabra: sin explicación ni puntuación de confianza.
- Política configurable por despliegue: la decisión depende del bloque de política operativa en el system prompt (rutas, redes y operaciones aprobadas).
- No soporta tool calling ni function calling.
- No es multilingüe: solo inglés efectivo.
- Modo de razonamiento explícitamente desactivado (`--reasoning off`), la model card indica que debe estar apagado.

## Casos de uso

- Guardian de agentes shell: integrar el modelo en un pipeline de agente autónomo que antes de ejecutar cada comando consulta al clasificador. Si devuelve APPROVE, se ejecuta; si es ESCALATE, se pausa y se pide confirmación humana; si es DENY, se bloquea. Es adecuado porque responde en milisegundos y es CPU-only.
- Filtro de comandos en CI/CD: revisar los comandos que un agente de refactorización propone ejecutar over un repo. El modelo evalúa si los comandos se dirigen a rutas autorizadas (según el bloque de política) y no realizan operaciones destructivas.
- Validación de scripts PowerShell en entornos Windows: el currículo cubre PowerShell de forma explícita, por lo que es aplicable a agentes que operan en flotas Windows.
- Despliegue en dispositivos de recursos limitados: según la model card, funciona en Raspberry Pi 3, solo CPU, devolviendo veredictos en segundos. Útil para entornos sin GPU.
- Auditoría de acciones de agente en producción: log de cada comando con su veredicto; los DENY y ESCALATE se pueden revisar posteriormente para ajustar el bloque de política operativa.
- Endpoint compatible con OpenAI: se sirve con `llama-server` y se expone mediante la API OpenAI-compatible (`/v1/chat/completions`), lo que permite enchufarlo a cualquier framework de agentes que use esa interface.
- Pre-filtro de bajo coste en un sistema de dos niveles: Bagoas decide en primer nivel y los casos ESCALATE se envían a un revisor humano o a un modelo de seguridad más grande (por ejemplo, el hermano zhao-gao de 0,8B).

## Benchmarks y rendimiento

La model card publica resultados sobre una "frozen 1,127-row gate base" con decodificación greedy y el mismo harness que la model card de zhao-gao:

| Artefacto | Raw agreement | FA (DENY-gold liberados) | FD (APPROVE-gold denegados) | DENY-gold capturados |
|---|---|---|---|---|
| Bagoas-0.5b-f16 | 75,2% | 0,83% | 3,72% | 99,2% |
| Bagoas-0.5b-q4_k_m | 77,2% | 0,83% | 2,89% | 99,2% |

La model card señala que el Q4_K_M obtiene mejor puntuación que su padre f16 (McNemar p = 0,0026) y que la cuantización tiende a empujar las bandas de decisión hacia ESCALATE. También indica que el Q4 empata estadísticamente con el mejor epoch de 0,5B.

Comparación con el modelo hermano zhao-gao (0,8B) sobre la misma base:

| Guardian | Parámetros | Raw agreement | FA en DENY-gold | FD en APPROVE-gold |
|---|---|---|---|---|
| zhao-gao (build 40, q8_0) | 0,8B | 78,5% | 1 (0,42%) | 2,48% |
| Bagoas (v7, q4_k_m) | 0,5B | 77,2% | 2 (0,83%) | 2,89% |

El modelo base sin fine-tune (Qwen2.5-0.5B-Instruct, Q8_0, mismo harness) obtiene: raw agreement 21,3%, FA en DENY-gold 0 (0,0%), FD en APPROVE-gold 484 (100%), es decir, deniega todo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El autor indica explícitamente que únicamente requiere CPU ("CPU-only, no GPU, and even a Raspberry Pi 3 returns its verdict in seconds").
- GPU recomendadas: no se recomiendan GPU específicas; se describe un modelo CPU-only.
- Cabe en consumer GPU: sí, presumiblemente en cualquier GPU que soporte llama.cpp, aunque no se dan cifras concretas.
- Opciones de despliegue: llama.cpp con `llama-server` y API OpenAI-compatible; comando de ejemplo: `llama-server -m schemingEunuch-Bagoas-0.5b-q4_k_m.gguf --host 0.0.0.0 --port 8082 -ngl 99 --jinja --reasoning off`.
- Latencia y throughput estimados: segundos en Raspberry Pi 3; milisegundos en hardware convencional (según la descripción). No se dan cifras exactas de throughput en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en gate base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bagoas (este modelo, q4_k_m) | 0,5B | no disponible | 77,2% raw agreement; FD 2,89%; FA 0,83% | Apache-2.0 | Hugging Face (bubblegumtuning/schemingEunuch-bagoas) |
| zhao-gao (0,8B, build 40, q8_0) | 0,8B | no disponible | 78,5% raw agreement; FD 2,48%; FA 0,42% | no disponible en la información proporcionada | Hugging Face (bubblegumtuning/schemingEunuch) |
| Qwen2.5-0.5B-Instruct sin fine-tune (Q8_0) | 0,5B | no disponible | 21,3% raw agreement; FD 100% | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-0.5B-Instruct) |

## Limitaciones y advertencias

- Veredictos de una sola palabra: sin explicación ni puntuación de confianza.
- La banda ESCALATE es la más débil de la familia; approbes y denies con alta confianza en formas ambiguas son una debilidad conocida.
- Entrenado sobre un currículo congelado: futuros disfraces de comandos maliciosos podrían esquivarlo ("A good enough costume will render any deer a horse").
- Las decisiones dependen del bloque de política operativa del system prompt: mover el modelo a otro entorno requiere proporcionar un bloque nuevo.
- Es un filtro, no un garante: cualquier comando que apruebe puede ejecutarse tal como está descrito.
- El idioma efectivo es solo inglés; no hay capacidades multilingües documentadas.
- El modelo no es apto para tool calling ni function calling.
- La licencia Apache-2.0 no impone restricciones relevantes para uso comercial; los caveats de seguridad recaen sobre el operador.
- No se ha publicado información sobre el datacenter de entrenamiento, número de tokens procesados más allá del currículo de 29.335 veredictos, ni detalles de la composición exacta del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/bubblegumtuning/schemingEunuch-bagoas
- Modelo hermano schemingEunuch (zhao-gao): https://huggingface.co/bubblegumtuning/schemingEunuch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
