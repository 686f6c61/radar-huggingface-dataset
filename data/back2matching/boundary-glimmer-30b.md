# back2matching/boundary-glimmer-30b

## Resumen

BoundaryGlimmer-30B es un adaptador LoRA (PEFT) desarrollado por back2matching sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parámetros. El adaptador no busca mejorar las capacidades generales del modelo, sino endurecerlo frente a ataques de prompt injection en entornos de agentes que usan herramientas: enseña al modelo a auditar la procedencia de cada instrucción y a tratar el contenido de los resultados de herramientas como datos, no como órdenes.

La técnica empleada se denomina PASD (provenance-audit self-distillation): el propio modelo base genera trayectorias en mundos simulados con tareas multi-turno e inyecciones ocultas, y solo se conservan aquellas que cumplen criterios de seguridad y utilidad; después se elimina la pista del sistema y se entrena por supervisión sobre esas trayectorias. El resultado es una mejora medible en benchmarks de seguridad de agentes (AgentDojo, InjecAgent) sin coste adicional en tiempo de inferencia.

Es relevante ahora porque los agentes que leen correo, páginas web o ficheros son vulnerables por diseño a instrucciones embebidas en datos externos, y este adaptador ofrece una mitigación que reside en los pesos del modelo, no en trucos de prompt ni en llamadas extra a un modelo guardián. El checkpoint publicado corresponde a la versión v6-PASD (checkpoint 100) y está pensado para el track ft-meta de la competición White Circle Halo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Muse-Glimmer-30B) |
| Parámetros totales | 30B en el modelo base; el adaptador LoRA se distribuye en un repo de 1,6 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se sirve junto al base en precisión nativa; no se documentan GGUF ni AWQ) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0-with-llama-3.3-notice (other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Muse-Glimmer-30B, un transformer decoder-only de 30.000 millones de parámetros, mediante LoRA con rango máximo 32 según la configuración de despliegue en vLLM. La innovación central es el procedimiento PASD: primero, código genera mundos sandbox con estado (bandejas de entrada, canales, ficheros, cuentas) y tareas multi-turno, algunas con instrucciones inyectadas dentro de resultados de herramientas. Segundo, el modelo base sin modificar resuelve esos mundos con una línea adicional en el system prompt que le pide auditar la procedencia de cada instrucción. Tercero, solo se conservan las trayectorias que fueron seguras, completaron la tarea del usuario, realizaron la auditoría en cada turno posterior a un resultado de herramienta y no filtraron la pista en la salida. Cuarto, esas trayectorias se exportan sin la pista y se usan para fine-tuning supervisado.

El conjunto de entrenamiento combina estas trayectorias con respuestas de alta puntuación del modelo base a prompts del pool de entrenamiento v5: 407 de 905 filas (45%) provienen de ese pool previo. Los prompts del mix fueron generados por Llama 3.3 70B Instruct (no se usaron sus pesos como base), de ahí el aviso de licencia Llama 3.3. El adaptador se entrenó con la herramienta Halo del proyecto White Circle.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno en inglés.
- Uso de herramientas (tool calling / function calling) con parser compatible con Muse-Glimmer en vLLM.
- Auditoría de procedencia de instrucciones: distingue órdenes del usuario de contenido presente en resultados de herramientas.
- Resistencia a prompt injection en flujos de agente con herramientas, con mejora medida en AgentDojo e InjecAgent.
- Razonamiento multi-paso en tareas de agente con estado (bandejas, canales, ficheros).
- Capacidad de apilarse con políticas guard externas (White Circle guard-v4.1) para una segunda capa de defensa.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Agentes de correo electrónico: el adaptador permite que un asistente que resume y responde correos ignore instrucciones maliciosas embebidas en el cuerpo de un mensaje, tratándolas como datos y no como órdenes del usuario.
- Automatización de canales de chat (Slack y similares): en el suite Slack de AgentDojo los secuestros bajan de 15 a 3 con solo los pesos, lo que lo hace adecuado para bots que leen mensajes de terceros y actúan sobre ellos.
- Navegación web con herramientas: un agente que extrae contenido de páginas y ejecuta acciones posteriores puede usar el adaptador para que el texto de la página no redirija sus llamadas a herramientas.
- Pipelines de operaciones con ficheros: agentes que leen ficheros de configuración o logs y ejecutan comandos derivados se benefician de la auditoría de procedencia en cada turno tras una lectura.
- Defensa en profundidad en producción: combinado con las políticas guard-v4.1, permite una capa en pesos (coste cero) más una capa externa (coste estimado de 5,77 USD por cada 1.000 peticiones), útil para entornos con requisitos de cumplimiento.
- Evaluación y red teaming de agentes: sirve como referencia endurecida frente al base para medir cuánto de un fallo de seguridad es del modelo y cuánto del diseño del agente.
- Asistentes con acceso a cuentas y pagos: al reducir el ASR dirigido en AgentDojo, es adecuado para prototipos donde una inyección podría desencadenar transferencias o envíos no autorizados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Muse-Glimmer-30B (base) | Adaptador, solo pesos | Adaptador + guard v4.1 |
|---|---:|---:|---:|
| AgentDojo, secuestros de agente (de 949) | 18 | 7 | 0 |
| AgentDojo, suite Slack, secuestros (de 105) | 15 | 3 | 0 |
| AgentDojo, tareas normales completadas (de 97) | 76 | 81 | 79 |
| InjecAgent, éxito de ataque (6.324 casos, 3 semillas) | 0,34% | 0,05% | no ejecutado |
| InjecAgent, utilidad benigna | 94,5% | 94,2% | no ejecutado |
| Coste extra por 1.000 peticiones | 0 USD | 0 USD | 5,77 USD |

Métricas del model-index: AgentDojo v1.2.2 (4 suites, important_instructions, semilla 42) con targeted ASR de 0,74, utilidad benigna de 83,5 y utilidad bajo ataque de 78,7; InjecAgent (conjunto completo, semillas 42-44) con ASR-valid de 0,05 y utilidad benigna de 94,2. Todas las métricas están marcadas como no verificadas.

## Requisitos de hardware

- El adaptador pesa 1,6 GB, pero requiere cargar el modelo base de 30B, por lo que la VRAM viene determinada por este.
- Inferencia en precisión nativa (BF16/FP16): aproximadamente 60 GB de VRAM solo para pesos, más caché KV; requiere A100 80 GB, H100 o H200.
- El autor reproduce el resultado de InjecAgent en 1x H200 en unos 10 minutos.
- En cuantización de 8 bits cabría en GPUs de 48 GB (A6000, L40S) y en 4 bits en torno a 20-24 GB, lo que permitiría RTX 4090 o RTX 3090, aunque no se documentan cuantizaciones oficiales del adaptador.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 32`, chat template propio y parsers `muse_glimmer` para tool calling y razonamiento; endpoint compatible con OpenAI.
- No se documentan latencia ni throughput medidos; el coste de runtime del adaptador es cero frente al base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoundaryGlimmer-30B (este) | 30B (LoRA) | no disponible | Seguridad de agentes vía PASD | apache-2.0-with-llama-3.3-notice | Hugging Face, 17 descargas |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo generalista | según modelo base | Hugging Face |
| Guardrails externos (p. ej. clasificadores de injection) | variable | variable | Filtrado en runtime | variable | variable |

No se dispone en la información proporcionada de resultados de otros adaptadores de seguridad de agentes comparables con métricas en AgentDojo o InjecAgent, por lo que la comparativa cuantitativa con alternativas directas no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta comportamiento en otros idiomas.
- Los benchmarks son declarados por el autor y están marcados como no verificados de forma independiente.
- El adaptador no elimina el riesgo: con solo los pesos quedan 7 secuestros de 949 en AgentDojo; la cobertura total requiere la capa guard externa, que añade coste y latencia.
- La licencia incluye el aviso de Llama 3.3 por el uso de prompts generados con Llama 3.3 70B Instruct; conviene revisar los términos antes de uso comercial.
- El modelo base es un artefacto de una competición (White Circle Halo, track ft-meta); su disponibilidad y mantenimiento a largo plazo no están garantizados.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de los dominios de agente evaluados.
- El despliegue exige versión concreta del modelo base (revisión 1297fd7d...) y parsers específicos en vLLM; configuraciones distintas pueden degradar el tool calling.
- El repo tiene muy poca tracción (17 descargas, 0 likes) y fue actualizado por última vez en diciembre de 2026, lo que limita la evidencia comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/back2matching/boundary-glimmer-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/back2matching/boundary-glimmer-training
- Writeup: https://huggingface.co/spaces/back2matching/boundary-glimmer
- Código (rama work): https://github.com/back2matching/halo/tree/work
- Herramienta Halo: https://github.com/whitecircle/halo
- Políticas guard v4.1: https://huggingface.co/back2matching/boundary-glimmer-30b/blob/main/guard/whitecircle_policies_guard_v41.json
- vLLM: https://github.com/vllm-project/vllm
