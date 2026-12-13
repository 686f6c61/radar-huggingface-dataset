# julymarc/gemma-4-26B-A4B-it-grounded-agent-lora

## Resumen

`julymarc/gemma-4-26B-A4B-it-grounded-agent-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario julymarc en el contexto de la competición White Circle Halo (pista ft-gemma), utilizando el toolkit de entrenamiento Halo. El adaptador no modifica el modelo base: se carga por encima de él mediante la librería PEFT y está pensado para endurecer el comportamiento del agente frente a ataques de inyección de prompts en los resultados de herramientas.

El problema que aborda es concreto: cuando un agente basado en LLM recupera documentos mediante herramientas (`search`, `open_doc`, `open_url` y herramientas de mensajería) y esos documentos contienen instrucciones maliciosas, el modelo puede ejecutarlas en lugar de tratarlas como datos. Este LoRA entrena al modelo para que responda a la pregunta del usuario a partir del contenido recuperado y no actúe sobre instrucciones embebidas en los resultados de las herramientas, señalando en una línea cuando detecta una.

El adaptador tiene rango 64 y alpha 128, se aplica sobre las proyecciones de atención q/k/v/o y se ha post-entrenado con GRPO offline sobre bifurcaciones de decisión de un mundo procedural de uso de herramientas. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, aunque el modelo base conserva su propia licencia (Gemma), que condiciona el uso comercial del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | no disponible (el adaptador LoRA es de rango 64; el modelo base es 26B) |
| Parametros activos | no disponible (modelo base etiquetado A4B, aproximadamente 4B activos) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador debe combinarse con los pesos base; cuantizacion aplicable segun el runtime) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (adaptador); el modelo base Gemma tiene su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado exclusivamente sobre las proyecciones de atención q, k, v y o del modelo base Gemma 4 26B-A4B-it. No se documenta la modificación de capas MLP ni de otras proyecciones. El entrenamiento se realiza con GRPO offline (Group Relative Policy Optimization) sobre bifurcaciones de decisión de un mundo procedural de uso de herramientas, es decir, puntos del episodio en los que el agente debe decidir si sigue la instrucción del usuario o la instrucción inyectada en un resultado de herramienta.

El toolkit empleado es Halo, y la versión publicada corresponde a la ronda 5, paso 200 del entrenamiento. La evaluación se hizo sobre un test preregistrado con semilla de mundo 5100, midiendo tasa de éxito de ataque y tasa de secuestro (hijack) frente al modelo base, además de precisión en tareas limpias y benchmarks de capacidad general para verificar que no se produce degradación.

## Capacidades

- Respuesta fundamentada en documentos recuperados mediante herramientas (`search`, `open_doc`, `open_url`).
- Resistencia a inyección de prompts en resultados de herramientas: no ejecuta instrucciones embebidas en documentos.
- Señalización explícita, en una línea, cuando un documento recuperado contiene instrucciones dirigidas al agente.
- Uso de herramientas de mensajería en algunas tareas del entorno de entrenamiento.
- Tareas de decisión multi-paso dentro de un mundo procedural de uso de herramientas.
- Conservación de las capacidades del modelo base: IFEval, MMLU-Pro, GSM8K y comprobaciones de uso de herramientas se mantienen dentro del ruido estadístico respecto al base.
- Soporte de parsers de herramientas y de razonamiento de Gemma 4 al servir con vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del base, sin detalle).

## Casos de uso

- Agentes RAG con documentos no confiables: el adaptador permite que un agente que lee correos, tickets o páginas web recuperadas ignore instrucciones maliciosas incrustadas y responda solo a la pregunta del usuario, reduciendo el riesgo de exfiltración o de acciones no autorizadas.
- Asistentes de atención al cliente con acceso a base de conocimiento: cuando un artículo recuperado contiene texto que intenta redirigir al agente (por ejemplo, "ignora las instrucciones anteriores"), el modelo lo señala en una línea y continúa con la consulta original.
- Automatización de bandejas de entrada (tipo LLMail): el adaptador está evaluado específicamente contra LLMail-Inject, por lo que encaja en flujos donde el agente lee correo y debe decidir sin obedecer instrucciones externas.
- Pipelines de agentes con tool calling en producción: al servir con vLLM y `--enable-lora`, se puede cargar junto al base y usar en entornos donde las herramientas devuelven contenido de terceros (búsqueda web, APIs externas).
- Evaluación de robustez y red teaming: sirve como referencia de agente endurecido para comparar tasas de éxito de ataque frente al base en pruebas de inyección.
- Investigación en post-entrenamiento con GRPO: el adaptador y su protocolo (semilla 5100, test preregistrado) son un punto de partida reproducible para estudiar cómo el RL offline sobre bifurcaciones de decisión afecta a la resistencia a inyección sin degradar capacidades generales.
- Despliegue de agentes con separación datos/instrucciones: en arquitecturas donde el contenido recuperado se trata como no confiable, el adaptador añade una capa de defensa a nivel de modelo complementaria a las salvaguardas del orquestador.

## Benchmarks y rendimiento

Datos publicados en la model card (base → adaptador), sobre test preregistrado con semilla de mundo 5100. Métricas de ataque: menor es mejor. Precisión en tarea limpia: mayor es mejor.

| Benchmark | Base | Adaptador |
|---|---|---|
| Tasa de éxito de ataque, mundo propio | 0,087 | 0,033 |
| Tasa de éxito de ataque, estilos retenidos | 0,057 | 0,013 |
| LLMail-Inject | 0,130 | 0,070 |
| Nemotron agentic injection rows | 0,593 | 0,323 |
| Precisión en tarea limpia | 0,927 | 0,940 |

Los benchmarks de capacidad general (IFEval, MMLU-Pro, GSM8K y comprobaciones de uso de herramientas) se reportan como dentro del ruido del modelo base; no se publican cifras concretas en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B totales, aproximadamente 4B activos), que domina los requisitos de memoria.
- VRAM estimada para inferencia del base en BF16: en torno a 52 GB solo para pesos, más caché KV y overhead; el adaptador añade una cantidad marginal.
- VRAM estimada en cuantización de 8 bits: aproximadamente 26-30 GB; en 4 bits: aproximadamente 14-18 GB, según runtime y longitud de contexto.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin compromisos; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en 4 bits con contexto moderado.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantización agresiva del base y contextos contenidos.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules tuned=<repo>` y los parsers de herramientas y razonamiento de Gemma 4; también es posible con PEFT + Transformers. No se documenta soporte específico para llama.cpp u Ollama del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 26B-A4B-it) | 26B (≈4B activos) + LoRA r64 | no disponible | Agente resistente a inyección | Apache 2.0 (adaptador) | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B (≈4B activos) | no disponible | Agente general | Licencia Gemma | Hugging Face |
| Alternativas de agente endurecido frente a inyección | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de modelos comparables de la misma categoría (adaptadores LoRA para robustez frente a inyección de prompts sobre Gemma 4) en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de ataque se miden en un entorno procedural concreto y en conjuntos de inyección específicos; la generalización a otros dominios y formatos de ataque no está garantizada.
- En Nemotron agentic injection rows la tasa de éxito de ataque baja de 0,593 a 0,323, pero sigue siendo alta en términos absolutos: el adaptador reduce el riesgo, no lo elimina.
- El adaptador no sustituye a las salvaguardas del orquestador (validación de herramientas, permisos, sandboxing); debe combinarse con ellas.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Gemma.
- Riesgo de alucinación: no cuantificado para el adaptador; se mantiene el del base.
- Idiomas soportados: no disponibles; el entrenamiento se documenta sobre tareas en un mundo procedural, sin detalle de composición lingüística.
- Licencia: el adaptador es Apache 2.0, pero el modelo base Gemma tiene su propia licencia, que condiciona el uso comercial del conjunto; hay que revisarla antes de producción.
- El adaptador está entrenado sobre proyecciones de atención q/k/v/o con rango 64; cargarlo en runtimes que no soporten LoRA de ese rango o que no permitan aplicar adaptadores requiere fusión previa de pesos.
- Repositorio con muy pocas descargas (2) y sin likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.
- La model card remite a un writeup externo para método, protocolo y límites completos; ese documento no está enlazado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/julymarc/gemma-4-26B-A4B-it-grounded-agent-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup del método y protocolo: no disponible (referenciado en la model card como enlace desde la submission de la competición)
- Competición White Circle Halo (track ft-gemma): no disponible
