# bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF

## Resumen

Qwen3-1.7B Banking Policy Judge (GGUF) es una cuantizacion de 4 bits del modelo `bhanuprakashg/qwen3-1.7b-banking-policy-judge`, un ajuste fino mediante LoRA fusionado sobre Qwen3-1.7B. Lo desarrolla el autor independiente bhanuprakashg dentro de un proyecto de investigacion personal orientado a la gobernanza de agentes: el modelo actua como arbitro de politicas bancarias, recibe las politicas de la entidad, el contexto del agente y la conversacion, junto con una propuesta de llamada a herramienta, y emite una decision estructurada en JSON (`allow`, `deny` o `needs_approval`) acompanada de la clausula aplicable y una justificacion.

El problema que aborda es concreto: los agentes conversacionales que ejecutan acciones sobre sistemas bancarios (transferencias, cambios de limites, consultas de datos) necesitan una capa de validacion que traduzca reglas de negocio a decisiones operativas antes de que la herramienta se invoque. Este modelo se posiciona como un juez semantico complementario a las reglas codificadas, no como sustituto de ellas.

La relevancia practica esta en su tamano: con 1.720.574.976 parametros en formato bf16 y una cuantizacion Q4_K_M de 1.107 MB, puede ejecutarse en CPU con llama.cpp u Ollama, lo que lo hace viable en entornos con restricciones de hardware o donde la inferencia debe permanecer on-premise. El autor reporta un 98,3 % de concordancia con el juez en bf16 sobre 60 filas de test y una latencia p50 de 4.860 ms con prompts de unos 2.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con ajuste LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B y anade un ajuste LoRA especializado en juicio de politicas bancarias, que en esta version GGUF aparece fusionado en los pesos cuantizados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el autor publica el dataset asociado `bhanuprakashg/banking-agent-policy-compliance`, descrito como sintetico.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de tarea: el modelo produce una salida JSON estricta con tres campos (`decision`, `clause`, `reason`) que puede consumirse directamente en un pipeline de guardrails. La cuantizacion se genero con llama.cpp b12818 mediante `convert_hf_to_gguf.py` y `llama-quantize Q4_K_M`, y el autor reporta una concordancia del 98,3 % con el juez en bf16 sobre 60 filas identificadas por `test_id`.

## Capacidades

- Clasificacion de propuestas de llamadas a herramienta en tres categorias: permitir, denegar o requerir aprobacion.
- Extraccion de la clausula de politica aplicable y generacion de una justificacion en lenguaje natural.
- Salida estructurada en JSON apta para consumo programatico en pipelines de agentes.
- Modo thinking desactivable mediante `"chat_template_kwargs": {"enable_thinking": false}`, recomendado por el autor para esta tarea.
- Formato conversacional compatible con plantillas de chat de llama.cpp (`--jinja`).
- Uso como capa de gobernanza junto a reglas codificadas, no como unico mecanismo de validacion.

## Casos de uso

- Validacion previa a transferencias: antes de que un agente ejecute una operacion de movimiento de fondos, el modelo evalua la propuesta contra las politicas de la entidad y devuelve `allow`, `deny` o `needs_approval` con la clausula citada.
- Escalado a revision humana: cuando la decision es `needs_approval`, el campo `reason` sirve como justificacion para el operador que revisa el caso, reduciendo el tiempo de triaje.
- Auditoria de decisiones de agentes: el JSON de salida con clausula y motivo puede registrarse como traza auditable de por que se permitio o bloqueo una accion.
- Despliegue on-premise en banca: al caber en CPU con llama.cpp o Ollama, permite mantener el dato y el modelo dentro de la infraestructura de la entidad sin llamadas a APIs externas.
- Prototipado rapido de guardrails: equipos que construyen agentes bancarios pueden integrar el modelo con `llama-server` en pocos minutos para probar flujos de cumplimiento antes de invertir en reglas codificadas.
- Filtrado en entornos con hardware limitado: con 1,1 GB de pesos, se ejecuta en portatiles y servidores sin GPU dedicada, adecuado para entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Concordancia con el juez bf16 | 98,3 % de las decisiones (60 filas `test_id`) |
| Latencia p50 | 4.860 ms (8 hilos de CPU, prompts de unos 2.000 tokens) |
| Latencia p95 | 9.921 ms (mismas condiciones) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos Q4_K_M ocupan 1.107 MB y el contexto de 8.192 tokens anade varios cientos de MB en funcion de la implementacion.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede alojar el modelo completo con contexto amplio; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: p50 de 4.860 ms y p95 de 9.921 ms con 8 hilos de CPU y prompts de unos 2.000 tokens, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-1.7B Banking Policy Judge (GGUF) | 1,72 B | 8.192 | Juez de politicas bancarias | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1,72 B | no disponible en la informacion | Modelo generalista | Apache 2.0 | safetensors, GGUF |
| Modelos de guardrails dedicados de mayor tamano | no disponible | no disponible | Moderacion y clasificacion | variable | variable |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no generaliza a familias de politicas que no vio en entrenamiento; debe usarse junto a reglas codificadas, no en solitario.
- Todos los datos y escenarios son sinteticos; el modelo no ha sido validado con politicas bancarias reales.
- El proyecto es investigacion personal y experimental, sin afiliacion a ninguna entidad; no constituye asesoramiento legal, financiero ni de cumplimiento.
- Se entrega "as is", sin garantia, y su uso es bajo responsabilidad del usuario.
- Riesgo de alucinacion en la clausula citada o en la justificacion, especialmente ante politicas fuera de distribucion.
- No hay informacion sobre sesgos, cobertura idiomatica ni evaluaciones de robustez frente a prompts adversarios.
- Aunque la licencia es Apache 2.0, el disclaimer del autor limita de facto el uso en produccion regulada sin validacion adicional.

## Enlaces

- Modelo GGUF: https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge-GGUF
- Modelo base: https://huggingface.co/bhanuprakashg/qwen3-1.7b-banking-policy-judge
- Dataset: https://huggingface.co/datasets/bhanuprakashg/banking-agent-policy-compliance
- Demo (Space): https://huggingface.co/spaces/bhanuprakashg/banking-agent-policy-judge
