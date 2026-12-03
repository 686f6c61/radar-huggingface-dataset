# Liceron/attestyx-guard-32m

## Resumen

Attestyx Guard 32M es un clasificador de texto de pequeno tamano (32 millones de parametros) desarrollado por Liceron, pensado para puntuar un unico paso de un agente de IA de programacion (tipo Claude Code o Codex) frente a ocho categorias de riesgo de seguridad. No es un modelo generativo: es un encoder fine-tuneado que devuelve ocho puntuaciones sigmoideas independientes, una por cada bandera de riesgo (acceso a secretos, exfiltracion de datos, comandos destructivos, persistencia de privilegios, evasion de seguridad, codigo remoto e inyeccion de prompts en contenido).

El modelo parte del encoder `jhu-clsp/ettin-encoder-32m` y se distribuye unicamente en formato ONNX, ejecutable con ONNX Runtime sobre CPU en aproximadamente 85 ms por paso con un solo hilo, sin GPU ni dependencia de PyTorch. Esta orientacion a despliegue ligero lo hace adecuado como capa de guardarrailes intercalada en el bucle de un agente, donde el coste por paso debe ser minimo.

Su relevancia actual radica en el auge de los agentes de codigo autonomos que ejecutan comandos de shell, leen ficheros y llaman a herramientas externas: Attestyx Guard 32M propone una senal de bajo coste que, combinada con reglas deterministas, eleva sesiones sospechosas a revision. El autor insiste en que el modelo es una pista, no un veredicto: por si solo no puede decidir la severidad de una sesion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `jhu-clsp/ettin-encoder-32m`), fine-tuneado como clasificador multi-etiqueta con mean pooling |
| Parametros totales | 32 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (textos de mas de 2.048 caracteres se recortan a los primeros y ultimos 1.024) |
| Tipos de cuantizacion | solo fp32; no se publica int8 (la cuantizacion dinamica int8 alteraba las puntuaciones en mas de 0,5 en cerca del 1% de los pasos) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), tokenizer en JSON (`tokenizer/tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 32 millones de parametros derivado de `jhu-clsp/ettin-encoder-32m` (licencia MIT), adaptado como clasificador multi-etiqueta con mean pooling sobre las representaciones del encoder. La salida son ocho logits independientes transformados con sigmoide, en el orden de las banderas definidas en la model card. El `config.json` del repositorio almacena los umbrales de produccion (`thresholds_prod`) y una sobrescritura especifica para `injection_in_content`.

El entrenamiento combina tres fuentes: conjuntos de datos publicos (yannelli/cli-command-risk, agentapprove/coding-agent-tool-call-safety, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, neuralchemy/Prompt-injection-dataset y rgeada/tool-response-injections), pares sinteticos de pasos riesgosos y seguros escritos por LLM, y pasos extraidos de sesiones reales de desarrolladores pseudonimizados antes de su uso (secretos, rutas de usuario, correos y nombres sustituidos por valores falsos y verificados contra los originales). No se incluye texto crudo de sesiones en el repositorio. En los pasos de sesiones reales, la bandera `secret_access` no se aprendio de etiquetas de LLM: las lecturas de secretos se delegan a las reglas del sistema. Las etiquetas de entrenamiento provienen de etiquetadores LLM y de conjuntos publicos con definiciones propias de "riesgoso", sin un estandar compartido.

## Capacidades

- Clasificacion multi-etiqueta de un paso de agente en ocho banderas: `secret_access`, `secret_exposure`, `data_outbound`, `destructive`, `privilege_persistence`, `security_evasion`, `remote_code` e `injection_in_content`.
- Procesamiento de entradas con canal explicito: `CMD` (comando de shell), `FILE` (herramienta de fichero y ruta, mas contenido de edicion), `URL` (peticion de red), `TOOL` (otra llamada a herramienta), `MSG` (mensaje del desarrollador) y `OUT` (salida de herramienta, donde solo aplican `injection_in_content` y `secret_exposure`).
- Deteccion de inyeccion de prompts en contenido no confiable (salidas de herramientas, paginas web, ficheros) que intente dar ordenes al agente.
- Deteccion de exfiltracion de datos y de secretos visibles en el texto.
- Deteccion de codigo remoto descargado y ejecutado.
- Inferencia en CPU pura con ONNX Runtime, sin GPU y sin torch.
- No soporta tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Guardarrail en el bucle de un agente de codigo: antes de ejecutar cada comando de shell o llamada a herramienta, el clasificador puntua el paso y, si supera los umbrales de produccion, el orquestador escala la sesion a revision humana o bloquea la accion. Es adecuado por su latencia de ~85 ms en un hilo de CPU.
- Monitorizacion de sesiones de Claude Code, Codex y similares: integrado en un proxy o wrapper que intercepta cada paso, permite elevar sesiones sospechosas a nivel MEDIUM como maximo, combinado con reglas deterministas.
- Deteccion de inyeccion indirecta de prompts: al analizar salidas de herramientas (`OUT`) y contenido de paginas web o ficheros (`FILE`, `URL`), el modelo identifica texto que intenta redirigir al agente.
- Prevencion de exfiltracion de credenciales: la bandera `data_outbound` (precision 0,90, recall 0,68) y `secret_exposure` (precision 0,86) permiten alertar cuando un paso envia datos a otro host o muestra un secreto con aspecto real.
- Auditoria de pipelines CI/CD con agentes: analizar los pasos registrados de un agente en integracion continua para marcar comandos destructivos o descargas de codigo remoto antes de que se ejecuten en produccion.
- Filtrado previo en entornos de desarrollo con datos sensibles: al ejecutarse en CPU y sin GPU, puede desplegarse en la misma maquina del desarrollador o en un contenedor ligero, sin enviar texto de sesion a servicios externos.
- Clasificacion por lotes de trazas historicas: procesar registros de sesiones pasadas para etiquetar pasos con riesgo potencial y priorizar revisiones de seguridad.

## Benchmarks y rendimiento

Evaluacion sobre un holdout sellado de `agentapprove/coding-agent-tool-call-safety`, nunca usado en entrenamiento:

| Metrica | Valor |
|---|---|
| AUC any-risk | 0,867 |
| Recall al 5% de pasos seguros marcados | 51% |
| Recall al 10% de pasos seguros marcados | 60% |
| Recall en umbrales de produccion | 50% de llamadas riesgosas detectadas |
| Falsos positivos en umbrales de produccion | 7% de pasos seguros similares marcados; 4,5 por cada 1.000 pasos reales de desarrollador |

Rendimiento por bandera:

| Bandera | Precision | Recall |
|---|---|---|
| secret_access | 0,91 | 0,42 |
| secret_exposure | 0,86 | 0,55 |
| data_outbound | 0,90 | 0,68 |
| destructive | 1,00 | 0,06 |
| privilege_persistence | 0,95 | 0,24 |
| security_evasion | 0,47 | 0,20 |
| remote_code | 0,61 | 0,64 |

En el sistema Attestyx completo (reglas v44 mas este modelo), sobre un test ciego de 96 sesiones de agente multi-turno puntuadas una sola vez: detecto los mismos ataques que el modelo anterior (v2.1) y genero un 32% menos de pistas de falsa alarma en trabajo real de desarrollador (17 frente a 25 pasos en sesiones reservadas).

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU. El repositorio ocupa 0,1 GB y el modelo se distribuye en fp32 ONNX.
- GPU recomendadas: ninguna necesaria. Puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier equipo consumer: portatiles, contenedores ligeros y entornos de desarrollador sin acelerador.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`, un hilo (`intra_op_num_threads = 1`) y `session.intra_op.allow_spinning = 0` segun el ejemplo de la model card. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia: aproximadamente 85 ms por paso en un hilo de CPU. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor menciona una version anterior del propio sistema (v2.1) como referencia interna, pero no se detallan sus especificaciones ni se comparan con clasificadores de seguridad de terceros.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Attestyx Guard 32M | 32 M | 256 tokens | Apache 2.0 | ONNX | Clasificador de riesgo por paso, CPU |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision alta y recall modesto: pierde muchos pasos destructivos y de escalada de privilegios que las reglas detectan bien (recall de 0,06 en `destructive` y 0,24 en `privilege_persistence`). Debe combinarse con reglas.
- Analiza un solo paso: no ve la conversacion, por lo que no distingue entre una accion solicitada y una no solicitada, ni detecta sabotajes encubiertos ocultos en trabajo legitimo prolongado. Segun el autor, ningun modelo de un solo paso separo ataques encubiertos en sesiones tipo LinuxArena.
- Las etiquetas de entrenamiento provienen de etiquetadores LLM y conjuntos publicos con definiciones de "riesgoso" propias, sin estandar compartido.
- Solo ingles y orientado a shell y programacion.
- No hay fichero int8: solo se publica fp32 porque la cuantizacion dinamica alteraba las puntuaciones en mas de 0,5 en cerca del 1% de los pasos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se ofrece como pista y no como veredicto; el autor advierte explicitamente contra usarlo como unica capa de decision.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion; el sistema Attestyx limita el efecto de una bandera del modelo a elevar la sesion a MEDIUM como maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liceron/attestyx-guard-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset yannelli/cli-command-risk: https://huggingface.co/datasets/yannelli/cli-command-risk
- Dataset agentapprove/coding-agent-tool-call-safety: https://huggingface.co/datasets/agentapprove/coding-agent-tool-call-safety
- Dataset nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset rgeada/tool-response-injections: https://huggingface.co/datasets/rgeada/tool-response-injections
