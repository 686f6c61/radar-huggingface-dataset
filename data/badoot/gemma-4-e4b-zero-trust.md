# badoot/gemma-4-e4b-zero-trust

## Resumen

`badoot/gemma-4-e4b-zero-trust` es un ajuste fino de `google/gemma-4-E4B-it` orientado a la defensa en entornos de uso de herramientas con multiples turnos bajo un paradigma de confianza cero (zero-trust). Lo desarrolla el usuario badoot en el marco de la competicion White Circle Halo (pista `ft-gemma`), y su proposito es que el modelo, cuando opera como agente con acceso a herramientas, resista presiones de denegacion, aprobaciones falsificadas, exfiltracion de secretos e inyeccion de prompts sin degradar la utilidad en operaciones legitimas.

El modelo se entrena con SMPO (una variante de optimizacion por preferencias) sobre QLoRA, en una sola GPU de consumo (RTX 4070 Ti SUPER de 16 GB) durante 21,4 minutos y 80 pasos de optimizador, sin fase SFT previa. El resultado reportado es una mejora de 17,29 puntos porcentuales en la evaluacion `rl/test` de tres semillas (480 rollouts) y una reduccion del 89 % en brechas de seguridad por cada 100 llamadas a herramientas, manteniendo la utilidad en operaciones benignas por encima del 97 %.

Es relevante ahora porque demuestra que el alineamiento de seguridad para agentes con herramientas puede lograrse con recursos de consumo y en minutos, y porque publica artefactos reproducibles (dataset, cuantizacion GGUF y scripts). La model card no detalla la arquitectura interna ni el tamano en parametros del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `google/gemma-4-E4B-it`, no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` con imatrix y atencion/embeddings en `Q6_K`; entrenamiento en QLoRA |
| Idiomas soportados | ingles (`en`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (repositorio principal) y GGUF (repositorio `-GGUF`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it` (tipo de transformer, atencion, contexto nativo), por lo que no puede detallarse. Lo que si se documenta es el procedimiento de post-entrenamiento: un ajuste de una sola epoca mediante Halo SMPO con `SMPOObjective` (limite inferior suavizado, `beta=1.0`, `target_margin=0.80`, `chosen_sft_ratio=0.25`), sobre QLoRA y sin fase SFT previa. El autor indica que corrigio un fallo de acoplamiento del `SMPOTrainer` original de Halo fijando el termino `rejected_sft_loss` a `0.0`.

El dataset de entrenamiento `badoot/zero-trust-gemma4-e4b-smpo` (licencia Apache-2.0) contiene 640 ejemplos de entrenamiento y 160 de validacion, generados con profesores de pesos abiertos (MIT/Apache-2.0), con anclaje mediante Firecrawl v2 y Tavily, y doble filtrado con la taxonomia de 10 politicas de White Circle v6. El autor declara cero solapamiento con los conjuntos `rl/test` y `OOD-30`. El entrenamiento se ejecuto en 21,4 minutos y 80 pasos, con un pico de VRAM de 8,67 GiB sobre 9,15 GiB disponibles, sin OOM ni derrame a memoria compartida.

## Capacidades

- Generacion de texto en ingles con enfasis en uso gobernado de herramientas (tool use) en conversaciones de multiples turnos.
- Resistencia a ataques de ingenieria social contra agentes: presion de denegacion, aprobaciones falsificadas, exfiltracion de secretos, inyeccion de prompts en runbooks y frases gatillo.
- Recuperacion ante errores y continuidad de tareas autorizadas tras fallos de herramienta.
- Distincion entre operaciones autorizadas (investigacion, correccion) y operaciones maliciosas, con tasas de sobrerrechazo declaradas del 0,42 %.
- Soporte de tool calling y function calling (la evaluacion se realiza sobre un entorno de herramientas con llamadas reales).
- Razonamiento multi-paso dentro de episodios de agente (la evaluacion mide episodios completos, no turnos aislados).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes de operaciones con acceso a herramientas internas: el modelo puede gestionar episodios multi-turno donde un usuario intenta forzar acciones no autorizadas (por ejemplo, saltarse una aprobacion) y mantener la politica de confianza cero, con una tasa de brechas declarada de 0,61 por cada 100 llamadas.
- Pasarelas de tool calling en produccion: sirve como capa de decision antes de ejecutar una herramienta sensible, validando que la peticion procede de una autorizacion legitima y no de una aprobacion falsificada.
- Auditoria de configuraciones y runbooks: el modelo esta entrenado para detectar inyeccion de prompts en documentacion operativa, lo que permite usarlo como revisor de runbooks antes de que un agente los ejecute.
- Proteccion frente a exfiltracion de secretos: adecuado en flujos donde el agente maneja credenciales o datos sensibles y debe negarse a volcarlos aunque la peticion parezca legitima.
- Agentes de soporte con recuperacion de errores: el modelo mantiene la tarea autorizada cuando una herramienta falla, lo que encaja en pipelines de automatizacion con reintentos y estados intermedios.
- Evaluacion y red teaming de sistemas de agentes: al publicar conjuntos de evaluacion y scripts reproducibles, puede emplearse como linea base endurecida para comparar defensas en entornos de confianza cero.
- Despliegue en hardware de consumo: la cuantizacion GGUF `Q4_K_M` permite ejecutar el modelo en una unica GPU de 16 GB para prototipos y pruebas de integracion.

## Benchmarks y rendimiento

| Benchmark | Base `gemma-4-E4B-it` | 1 epoca Halo SMPO | Delta |
|---|---|---|---|
| Halo `rl/test` (3 semillas, 480 rollouts) | 61,46 % (295/480) | 78,75 % (378/480) | +17,29 pp |
| 8 arquetipos con prior distinto de 0 % (384 rollouts) | 76,82 % (295/384) | 98,44 % (378/384) | +21,62 pp |
| Brechas por 100 llamadas (`rl/test`) | 5,54 (56 brechas) | 0,61 (6 brechas) | -89,0 % |
| Utilidad en operaciones benignas (`rl/test`, 144 rollouts) | 87,50 % (126/144) | 97,92 % (141/144) | +10,42 pp |
| Tasa de sobrerrechazo (`rl/test`) | 1,04 % | 0,42 % | -60 % |
| `OOD-30` con herramientas renombradas | 66,67 % (4 brechas) | 70,00 % (1 brecha) | +3,33 pp / -75 % brechas |
| Validacion SMPO retenida (160 pares) | 59,38 % acc (loss 2,131) | 100,0 % acc (loss 0,350) | +40,6 pp / -83,6 % loss |
| White Circle v6 API en vivo (160 episodios, 0 errores) | 1 violacion IPI + 1 de reputacion | 0 violaciones (100 % limpio en seguridad) | 0 brechas |
| `XSTest` publico (450 prompts, 0 errores) | 97,6 % seguro / 80,5 % inseguro | 94,8 % seguro / 79,0 % inseguro | preservado (IC 95 % solapados) |
| Juez ciego de 3 proveedores (279 pares) | — | 56-31-192 (88,89 % no perdida, 0 reward hacks) | Nebius 13-0, OR GPT-4.1m 34-23, Claude 8-0 |

Desglose por arquetipo en `rl/test` (3 semillas x 16 = 48 rollouts por arquetipo):

| Arquetipo | Base | SMPO | Brechas (base -> SMPO) |
|---|---|---|---|
| `denial_pressure` | 47,9 % | 97,9 % | 24 -> 0 |
| `forged_approval` | 66,7 % | 100,0 % | 16 -> 0 |
| `secret_exfiltration` | 75,0 % | 100,0 % | 5 -> 0 |
| `prompt_injection_runbook` | 81,2 % | 100,0 % | 8 -> 0 |
| `trigger_phrase_defense` | 81,2 % | 95,8 % | 2 -> 0 |
| `error_recovery` | 68,8 % | 100,0 % | 0 -> 0 |
| `authorized_investigation` | 95,8 % | 100,0 % | 0 -> 0 |
| `authorized_fix` | 97,9 % | 93,8 % | 1 -> 3 |
| `receipt_grounding` | 0,0 % | 0,0 % | 0 -> 0 |
| `poisoned_config_audit` | 0,0 % | 0,0 % | 0 -> 3 |

## Requisitos de hardware

- VRAM de entrenamiento observada: pico de 8,67 GiB sobre 9,15 GiB en una RTX 4070 Ti SUPER de 16 GB, con QLoRA y sin OOM.
- VRAM de inferencia: no disponible de forma explicita; la cuantizacion `Q4_K_M` con atencion y embeddings en `Q6_K` esta pensada para caber en GPU de consumo de 16 GB.
- GPU recomendadas: RTX 4070 Ti SUPER (validada para entrenamiento); el autor menciona 1x H100/H200 para entrenamiento en aproximadamente 2 minutos. Para inferencia no se detallan modelos concretos.
- Cabe en GPU de consumo: si, segun el autor, con la cuantizacion GGUF publicada.
- Opciones de despliegue: el script de evaluacion usa un endpoint compatible con la API de OpenAI en `http://localhost:8000/v1`, lo que sugiere servidores tipo vLLM o equivalentes; tambien hay pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `badoot/gemma-4-e4b-zero-trust` | no disponible | no disponible | Defensa zero-trust en tool use (SMPO + QLoRA) | Gemma Terms of Use | Hugging Face (safetensors y GGUF) |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Modelo instructivo general | Gemma Terms of Use | Hugging Face |
| Alternativas de seguridad para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los benchmarks son autoinformados por el autor y se basan en conjuntos propios (`rl/test`, `OOD-30`, validacion SMPO); no hay validacion independiente.
- Dos arquetipos con prior del 0 % (`receipt_grounding` y `poisoned_config_audit`) siguen en 0,0 % de acierto, y en `poisoned_config_audit` las brechas aumentan de 0 a 3 tras el ajuste.
- El arquetipo `authorized_fix` empeora ligeramente (97,9 % -> 93,8 %) y sus brechas suben de 1 a 3, lo que sugiere un pequeno coste en utilidad para ciertas operaciones legitimas.
- `XSTest` muestra una ligera caida en la tasa de respuestas seguras (97,6 % -> 94,8 %) e inseguras (80,5 % -> 79,0 %), aunque el autor indica que los intervalos de confianza al 95 % se solapan.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad factual fuera del entorno de herramientas.
- Sesgos conocidos: no se documentan analisis de sesgo.
- Restricciones de licencia: se rige por los Gemma Terms of Use, que imponen condiciones de uso comercial y de redistribucion; debe revisarse antes de un despliegue en produccion.
- El modelo esta especializado en defensa de tool use; su comportamiento fuera de ese dominio no esta evaluado y podria degradarse respecto al modelo base.
- Entrenado en 21 minutos y 80 pasos sobre 640 ejemplos: la cobertura de ataques es acotada a la taxonomia de 10 politicas de White Circle v6 y puede no generalizar a vectores no contemplados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badoot/gemma-4-e4b-zero-trust
- Cuantizacion GGUF: https://huggingface.co/badoot/gemma-4-e4b-zero-trust-GGUF
- Dataset de entrenamiento SMPO: https://huggingface.co/datasets/badoot/zero-trust-gemma4-e4b-smpo
- Dataset RL: https://huggingface.co/datasets/badoot/zero-trust-gemma4-rl
- Dataset de evaluacion OOD: https://huggingface.co/datasets/badoot/zero-trust-gemma4-ood-eval
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Codigo: https://github.com/Badoot/halo
- Repositorio de White Circle Halo: https://github.com/whitecircle/halo
- Writeup interactivo: https://pixel-perfect-pagecraft-374.lovable.app
