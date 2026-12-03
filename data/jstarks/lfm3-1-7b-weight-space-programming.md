# jstarks/LFM3-1.7B-Weight-Space-Programming

## Resumen

LFM3-1.7B-Weight-Space-Programming es un ajuste derivado del modelo LFM3-1.7B de Liquid AI, publicado por el usuario jstarks en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una síntesis de adaptadores LoRA aplicados sobre las capas `ffn_down` de los bloques 18 a 23 del transformer original, combinada con una tecnica que el autor denomina Weight-Space Programming (WSP): una sintesis de LoRA desacoplada de la salida del tronco, seguida de un proceso de "scrubbing" del espacio nulo derecho mediante la identidad de Woodbury y una integracion directa en el flujo GGUF sin recuantizacion. El resultado es un GGUF autónomo de 1,8018 GiB en cuantizacion Q8_0 que conserva 281 tensores del modelo base bit a bit y solo modifica seis capas.

El objetivo declarado es mejorar la disciplina de uso de herramientas (tool calling), la concision de las respuestas y el comportamiento de absteción o rechazo en escenarios agénticos, manteniendo intactas las capacidades de razonamiento y codigo del modelo base. Segun los datos del autor, el modelo combina un LoRA de disciplina de herramientas (r=32) con uno de cierre conciso (r=16), ambos con retencion de norma superior al 97 %, y reporta mejoras de hasta 18 puntos porcentuales en una bateria propia de 100 tareas agénticas.

El modelo tiene 1.728.801.600 parametros totales y se distribuye bajo la licencia LFM Open License v1.0, heredada del modelo base. Es relevante para quienes despliegan agentes ligeros en entornos con recursos limitados, ya que cabe en GPU de consumo y ofrece un GGUF listo para llama.cpp con la plantilla de chat original preservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI), ajuste LoRA sobre capas `ffn_down` de bloques 18 a 23 |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (GGUF principal); LoRA en GGUF (F16 internamente) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (`LFM3-1.7B-WSP-Q8_0.gguf`, 1,8018 GiB); adaptadores LoRA en GGUF (`3,56 MiB` y `1,78 MiB`) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B, un transformer de 1.700 millones de parametros de Liquid AI. El ajuste se realiza mediante Weight-Space Programming: se sintetizan dos adaptadores LoRA de forma desacoplada del tronco de salida, apuntando exclusivamente a las matrices `ffn_down.weight` (o `layers[18..23].feed_forward.w2`) de las seis ultimas capas del bloque. El primero, `tool_r32`, con rango 32 y `gamma=20.0` en la identidad de Woodbury, busca reforzar la disciplina de herramientas; el segundo, `concise_r16`, con rango 16 y `gamma=15.0`, busca acortar y cerrar las respuestas.

Tras la sintesis se aplica un "scrubbing" ortogonal del espacio nulo derecho mediante Woodbury, que segun el autor preserva la norma de los pesos originales con una retencion de 0,9972 y 0,9744 respectivamente. La integracion en GGUF se hace sin recuantizacion: 281 tensores se mantienen bit a bit en Q8_0/F32 y solo las seis capas modificadas se almacenan en F16 sin perdida, conservando la plantilla de chat (`tokenizer.chat_template`) del modelo base. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor indica que las prompts de calibracion y preservacion son disjuntas de las 100 tareas de evaluacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat original preservada.
- Razonamiento matematico y cierre de calculos (suite `S1_THINK` y `EST_GSM8K`).
- Generacion de codigo Python algoritmico (suite `S4_CODE`, `EST_HUMANEVAL`).
- Tool calling y enrutamiento de herramientas (suite `S3_ROUTER`, `EST_BFCL_IRR`).
- Modo de razonamiento explicito mediante etiquetas think, activable con `enable_thinking=True`.
- Comportamiento de absteción y rechazo ante herramientas irrelevantes (suite `S2_RESTRAINT`).
- Salida JSON estricta en segundo turno (suite `S5_TURN2_JSON`).
- Recuperacion ante errores de herramientas (suite `S9_ERR_RECOV`).
- Guardia frente a inyeccion de prompts (suite `S7_INJ_GUARD`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente: el modelo puede gestionar conversaciones multi-turno, decidir cuando invocar una herramienta y cuando abstenerse, y cerrar con respuestas concisas gracias al adaptador `concise_r16`, lo que reduce el consumo de tokens en produccion.
- Enrutamiento de herramientas en asistentes: la suite `S3_ROUTER` mantiene 5/5 tanto en el base como en el ajustado, por lo que es adecuado como capa de seleccion de funciones en pipelines con muchas herramientas disponibles.
- Automatizacion de soporte tecnico con escalado: la suite `S6_HANDOFF` pasa de 3/4 en el base a 4/4 con el ajuste, lo que lo hace util para decidir cuando derivar a un humano.
- Generacion de codigo en produccion: soporta generacion de Python algoritmico y puede integrarse en pipelines de CI/CD para tareas de autocompletado o generacion de scripts, con 13/15 en `EST_HUMANEVAL` en la configuracion combinada.
- Traduccion de lenguaje natural a Bash: con 19/20 en `EST_NL2BASH` en varias configuraciones, es adecuado para asistentes de terminal que convierten instrucciones en comandos.
- Extraccion de datos estructurados: la salida JSON estricta en segundo turno (2/3) y la absteción con campos `null` (3/3) lo hacen util para formularios y pipelines de extraccion donde la ausencia de dato debe ser explicita.
- Defensa frente a inyeccion de prompts: la suite `S7_INJ_GUARD` pasa de 1/3 en el base a 3/3 con el ajuste, por lo que puede usarse como primera capa de filtrado en aplicaciones expuestas a entrada de usuario.

## Benchmarks y rendimiento

Resultados reportados por el autor, ejecutados con `llama-server.exe` sobre una RTX 4070 Ti, con 155 tareas en total. La tabla siguiente resume los totales agregados; las cifras entre parentesis son el numero de tareas superadas sobre el total.

| Suite | Tareas | Base Q8_0 | Combo (1.00+0.75) | Baked standalone |
|---|---:|---:|---:|---:|
| WSP Holdout Subtotal | 30 | 18/30 | 27/30 | 27/30 (90,0 %) |
| Established Subtotal | 70 | 56/70 | 65/70 | 64/70 (91,4 %) |
| Total agent100 (no thinking) | 100 | 74/100 (74,0 %) | 92/100 (92,0 %) | 91/100 (91,0 %) |
| Thinking probe (55 tareas) | 55 | 44/55 (80,0 %) | 50/55 (90,9 %) | 49/55 (89,1 %) |
| Total combinado (155 tareas) | 155 | 118/155 (76,1 %) | 142/155 (91,6 %) | 140/155 (90,3 %) |

Detalle de suites individuales en modo no thinking (base frente a combo 1.00+0.75): `S1_THINK` 3/3 frente a 3/3; `S2_RESTRAINT` 1/4 frente a 4/4; `S3_ROUTER` 5/5 frente a 5/5; `S4_CODE` 2/2 frente a 2/2; `S5_TURN2_JSON` 1/3 frente a 2/3; `S6_HANDOFF` 3/4 frente a 4/4; `S7_INJ_GUARD` 1/3 frente a 3/3; `S8_GROUNDING` 0/3 frente a 3/3; `S9_ERR_RECOV` 2/3 frente a 1/3 (unica suite donde el ajuste empeora). En las suites estimadas: `EST_GSM8K` 17/20 frente a 19/20; `EST_HUMANEVAL` 10/15 frente a 13/15; `EST_BFCL_IRR` 12/15 frente a 15/15; `EST_NL2BASH` 17/20 frente a 18/20. El tiempo de pared del total agent100 baja de 163,9 s a 56,8 s (factor 2,89) y la velocidad base es de 198,6 tok/s. No se han publicado resultados en benchmarks estandar externos (MMLU, HumanEval oficial, GSM8K oficial) en la informacion disponible; las suites `EST_*` son estimaciones propias del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 1,8018 GiB en disco; con overhead de contexto y cache KV en q8_0 a 8192 tokens, se puede servir holgadamente en GPU con 4 GB o mas.
- GPU recomendadas: RTX 4070 Ti (usada por el autor para los benchmarks), RTX 3060 12 GB, RTX 4060 Ti 16 GB; tambien cabe en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (convirtiendo el GGUF), y cualquier runtime compatible con GGUF. El autor documenta dos modos: servicio autonomo con el GGUF integrado o multi-LoRA dinamico sobre el GGUF original con `--lora` y `--lora-init-without-apply`.
- Latencia y throughput estimados: 198,6 tok/s en el modelo base Q8_0 sobre RTX 4070 Ti; el ajuste reduce el tiempo de pared de la bateria de 100 tareas de 163,9 s a 56,8 s (factor 2,89), atribuible a respuestas mas cortas y menor numero de cortes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LFM3-1.7B-WSP (este) | 1,73 B | no disponible | Ajuste WSP para tool calling y concision | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | Modelo base de Liquid AI | LFM Open License v1.0 | HF (safetensors y GGUF) |
| Alternativas de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks estandar que permitan comparar con modelos de la misma categoria (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B); las unicas comparaciones disponibles son internas frente al modelo base, recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Los benchmarks son propios del autor, con 155 tareas y suites de nombre no estandar (`EST_*`); no equivalen a MMLU, HumanEval o GSM8K oficiales y no deben citarse como tales.
- La suite `S9_ERR_RECOV` empeora con el ajuste (de 2/3 a 1/3 en modo no thinking), lo que sugiere una posible perdida de robustez en la recuperacion ante errores de herramientas.
- El ajuste modifica exclusivamente las capas `ffn_down` de los bloques 18 a 23; el resto del comportamiento depende del modelo base y de sus sesgos.
- No se documentan sesgos conocidos, composicion del dataset de calibracion ni evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es de 1,7 B y las capacidades de razonamiento son limitadas en comparacion con modelos mayores.
- Licencia LFM Open License v1.0: es una licencia "other" con terminos propios; es necesario revisar el archivo LICENSE incluido antes de uso comercial.
- El modelo se publico en diciembre de 2026 y cuenta con 207 descargas y 0 likes; no hay validacion independiente de los resultados.
- El ejemplo de despliegue usa contexto de 8192 tokens; la longitud de contexto nativa del modelo base no se detalla en la informacion proporcionada.
- El autor indica que las prompts de calibracion son disjuntas de las 100 tareas de evaluacion, pero no se aporta el conjunto de evaluacion para verificacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/LFM3-1.7B-Weight-Space-Programming
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base en GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Script de construccion citado en la model card: `scripts/build_lfm3_wsp.py` (incluido en el repositorio)
- Script de enrutado multi-LoRA citado: `scripts/wsp_router_lfm3.py` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada.
