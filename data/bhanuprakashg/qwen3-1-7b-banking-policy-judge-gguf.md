# bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF

## Resumen

El modelo `bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF` es la cuantizacion a 4 bits (Q4_K_M) del juez de politicas bancarias `bhanuprakashg/qwen3-1.7b-banking-policy-judge`, un ajuste fino mediante LoRA fusionado sobre Qwen3-1.7B. Desarrollado por el usuario bhanuprakashg, su funcion es actuar como arbitro de cumplimiento normativo en sistemas de agentes: recibe las politicas de un banco, el contexto del agente y la conversacion, junto con una propuesta de llamada a herramienta, y emite un veredicto estructurado en JSON con los campos `decision` (allow, deny o needs_approval), `clause` y `reason`.

El modelo resuelve un problema concreto de gobernanza de agentes: verificar que las acciones propuestas por un agente automatico respetan las reglas internas de una entidad financiera antes de ejecutarse. Con 1.720.574.976 parametros y una ventana de contexto configurable (el ejemplo de despliegue usa 8192 tokens), esta pensado para ejecutarse en local con llama.cpp u Ollama, sin depender de APIs externas, lo que encaja con los requisitos de confidencialidad del sector bancario.

Su relevancia practica radica en el formato de salida estrictamente estructurado y en su acuerdo del 98,3 % con el juez original en precision bf16 sobre 60 filas de test, segun la propia model card. Es, no obstante, un componente de apoyo: el autor advierte explicitamente de que debe usarse junto a reglas codificadas y no de forma aislada, porque no generaliza a familias de politicas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con LoRA fusionado, cuantizado a GGUF |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue; limite nativo de Qwen3-1.7B no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, compatible con Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3, con 1,7 mil millones de parametros. Sobre ese modelo base se aplico un ajuste fino con LoRA orientado a una tarea de clasificacion y justificacion de cumplimiento normativo, y posteriormente se fusionaron los pesos del adaptador en el modelo completo. La version aqui descrita es la conversion a GGUF con cuantizacion Q4_K_M, generada con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp build b12818, con un fichero resultante de 1107 MB.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card referencia el dataset `bhanuprakashg/banking-agent-policy-compliance` como fuente de entrenamiento y evaluacion. La innovacion tecnica destacable no esta en la arquitectura sino en el formato de la tarea: salida JSON con tres campos fijos, temperatura 0 en el ejemplo de uso y modo de razonamiento desactivado mediante `enable_thinking: false` en el template de chat, lo que reduce la latencia y evita divagacion en una tarea de decision acotada.

## Capacidades

- Evaluacion de cumplimiento de politicas bancarias: dado un conjunto de reglas, el contexto del agente y una llamada a herramienta propuesta, emite `allow`, `deny` o `needs_approval`.
- Justificacion trazable: devuelve la clausula aplicable (`clause`) y un motivo textual (`reason`) junto a la decision.
- Salida estructurada en JSON, adecuada para consumo programatico en pipelines de gobernanza.
- Comprension de conversaciones multi-turno y de contexto de agente como entrada.
- Soporte de tool use en el sentido de evaluar llamadas a herramientas, no de generar llamadas propias.
- Modo de razonamiento desactivable mediante parametros del template de chat (etiquetas think).
- Capacidades multilingues: no disponible.
- No se documentan capacidades de vision, audio ni generacion de codigo general.

## Casos de uso

- Puerta de validacion previa a la ejecucion de herramientas: antes de que un agente bancario ejecute una transferencia, consulta o modificacion de datos, el juez evalua la llamada propuesta contra las politicas cargadas y bloquea o escala la accion. Es adecuado por su salida JSON determinista y su baja latencia.
- Escalado a revision humana: cuando la decision es `needs_approval`, el sistema deriva el caso a un operador con la clausula y el motivo ya redactados, lo que reduce el trabajo de triaje manual.
- Auditoria y trazabilidad regulatoria: cada decision queda registrada con la clausula invocada, lo que facilita generar evidencias de cumplimiento para revisiones internas o supervisoras.
- Despliegue en infraestructura on-premise: al ejecutarse con llama.cpp u Ollama sobre CPU, permite mantener conversaciones y politicas dentro del perimetro de la entidad, sin enviar datos a APIs de terceros.
- Filtro en pipelines de agentes multi-paso: integrado como nodo intermedio en un grafo de agente, valida cada paso antes de continuar y evita que un error temprano se propague a acciones posteriores.
- Prototipado y pruebas de reglas: los equipos de compliance pueden cargar nuevas familias de politicas y observar el comportamiento del juez sobre conversaciones sinteticas antes de codificarlas como reglas duras.
- Control de costes en atencion al cliente automatizada: al filtrar acciones no permitidas antes de que lleguen a sistemas centrales, reduce ejecuciones erroneas y las reversiones asociadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo con el juez bf16 original | 98,3 % de decisiones (60 filas de `test_id`) |
| Latencia p50 | 4860 ms (8 hilos de CPU, prompts de ~2k tokens) |
| Latencia p95 | 9921 ms (8 hilos de CPU, prompts de ~2k tokens) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos Q4_K_M, mas el espacio de cache KV para el contexto configurado (crece con la ventana; a 8192 tokens el consumo adicional es moderado pero no cuantificado en la informacion).
- CPU: el ejemplo oficial usa 8 hilos de CPU, con latencias p50 de 4,86 s y p95 de 9,92 s para prompts de ~2k tokens.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente, aunque no hay datos de rendimiento en GPU publicados.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4060, RTX 4090) y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 8192 --temp 0`) y Ollama.
- Throughput: no disponible mas alla de las latencias indicadas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-banking-policy-judge-GGUF | 1,7 B | 8192 en despliegue de ejemplo | Juez de politicas bancarias con salida JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B (base) | 1,7 B | no disponible en la informacion | Modelo generalista | Apache 2.0 | Pesos originales y multiples cuantizaciones |
| Modelos guardrail genericos (p. ej. clasificadores de moderacion) | variable | variable | Clasificacion binaria de contenido | variable | variable |

La comparacion con alternativas especificas de gobernanza bancaria no esta disponible en la informacion proporcionada. Frente al Qwen3-1.7B base, la diferencia es el ajuste fino para la tarea y el formato de salida fijo; frente a clasificadores genericos de guardrails, la diferencia es que este modelo razona sobre clausulas concretas y devuelve justificacion textual.

## Limitaciones y advertencias

- No generaliza a familias de politicas no vistas durante el entrenamiento; el autor recomienda usarlo junto a reglas codificadas y no como unico mecanismo de control.
- Riesgo de alucinacion en la clausula citada: puede devolver una referencia plausible pero incorrecta si el contexto de politicas es ambiguo o incompleto.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, hereda los sesgos del modelo base, no evaluados aqui.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta verificado.
- Ventana de contexto limitada a 8192 tokens en la configuracion recomendada; conversaciones o conjuntos de politicas mas largos requieren truncado o troceado.
- Latencia de varios segundos en CPU (p95 cercano a 10 s), lo que puede ser incompatible con flujos de decision en tiempo real estricto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria del uso en produccion bancaria recae en el integrador, no en el autor del modelo.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- Fecha de creacion del repositorio indicada como 2026-12-05, posterior a la de esta ficha; conviene verificar la integridad y procedencia de los artefactos antes de desplegarlos.

## Enlaces

- Modelo GGUF: https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF
- Modelo base (bf16): https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge
- Dataset: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Demo (Space): https://huggingface.co/spaces/bhanuprakashg/banking-agent-policy-judge
