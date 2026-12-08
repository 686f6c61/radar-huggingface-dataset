# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored es un ajuste fino (fine-tune) de tipo abliterado y post-entrenamiento multi-etapa construido por el usuario master-is-six sobre su propio modelo Jumping-Omni-Qwen3.5-9B-Uncensored, que a su vez deriva de la familia Qwen3.5. El modelo esta disenado especificamente como "flagship agentico de codigo local", es decir, un modelo pensado para ejecutarse en GPUs de consumo (6-16 GB de VRAM) y Macs con Apple Silicon, y para integrarse en herramientas de agente de codigo como Claude Code, OpenCode, Roo Code, Cline y Aider.

La propuesta central es ofrecer un modelo multimodal (image-text-to-text) de aproximadamente 9.400 millones de parametros con capacidades de tool calling y codigo mejoradas respecto a su modelo base, conservando intactos los tensores de vision (333/333) y las cabeceras nativas de prediccion multi-token (MTP). El autor reporta una mejora en tareas de tool-calling JSON sin narracion (de 9/10 a 10/10) y en HumanEval (de 78,7% a 81,1%), asi como la eliminacion de rechazos en un conjunto de tareas de seguridad, sistemas e ingenieria inversa.

Es relevante ahora porque combina tres tendencias: modelos abliterados sin censura, despliegue local en hardware de consumo y especializacion para agentes de codigo autonomos. La licencia Apache 2.0 facilita su adopcion comercial, aunque el origen del modelo base y la naturaleza del ajuste exigen cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5, con cabeceras nativas de prediccion multi-token (MTP) |
| Parametros totales | 9.409.813.744 (aprox. 9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en el ejemplo de llama-server; el maximo nativo del modelo base no se especifica) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (suite GGUF en repo hermano); pesos safetensors en el repo principal |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo hermano) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). Conserva de forma bit-identica los 333 tensores de vision y las cabeceras nativas de prediccion multi-token (MTP), lo que sugiere que el ajuste se centro en las capas de lenguaje sin degradar las capacidades visuales del modelo base. El autor describe el proceso como "abliteration de baja distorsion" mas un "post-entrenamiento multi-etapa completo", aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable es la abliteracion de baja distorsion, una tecnica que elimina la direccion de rechazo del espacio de activaciones con minimo dano colateral, combinada con un post-entrenamiento orientado a agentes de codigo (tool calling, formato JSON sin narracion, cumplimiento estricto de esquemas). El modelo base es Jumping-Omni-Qwen3.5-9B-Uncensored, tambien del mismo autor. No se especifica el volumen de datos de ajuste ni la mezcla de tareas empleada.

## Capacidades

- Generacion de texto y razonamiento general en un modelo de 9,4 mil millones de parametros.
- Generacion de codigo, con mejoras reportadas en HumanEval (81,1%) y HumanEval+ estricto (75,6%).
- Tool calling / function calling con salida JSON limpia y sin narracion (10/10 en suite de 10 tareas de tool-call JSON no vistas).
- Capacidades de agente multi-paso orientadas a Claude Code, OpenCode, Roo Code, Cline y Aider.
- Vision: procesamiento de imagenes preservado al 100% (333/333 tensores de vision intactos).
- Prediccion multi-token (MTP) nativa conservada, orientada a acelerar la decodificacion.
- Modo "uncensored": compliance total en tareas de seguridad, sistemas e ingenieria inversa (0/12 rechazos en Refusal-12).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible) y servidor llama-server.

## Casos de uso

- Agente de codigo en local con Claude Code / OpenCode / Cline: el modelo puede actuar como backend OpenAI-compatible en `http://127.0.0.1:8080/v1`, gestionando conversaciones multi-turno con contexto de hasta 32K tokens y tool calling estructurado, lo que permite editar ficheros, ejecutar comandos y razonar sobre repositorios sin enviar codigo a la nube.
- Autocompletado y refactorizacion en IDE: con HumanEval+ estricto del 75,6%, es adecuado para sugerir parches y refactorizaciones en pipelines de CI/CD, especialmente en entornos con requisitos de privacidad.
- Analisis de capturas y diagramas tecnicos: al conservar vision, puede interpretar imagenes de errores, diagramas de arquitectura o capturas de pantalla y generar codigo o diagnosticos a partir de ellas.
- Tareas de seguridad y pentesting autorizado: el modo uncensored y la compliance total en tareas de seguridad permiten usarlo en analisis de vulnerabilidades, reversing y auditorias donde otros modelos rechazan la peticion.
- Despliegue en hardware de consumo: con cuantizacion Q4_K_M cabe en GPUs de 6-16 GB y en Apple Silicon, lo que habilita asistentes de codigo locales en portatiles sin GPU dedicada de gama alta.
- Generacion de scripts y automatizacion de sistemas: su compliance en tareas de sistemas y su salida JSON limpia lo hacen util para generar scripts de administracion y automatizaciones que requieren formato estructurado.
- Prototipado de agentes multimodales: al mantener vision y MTP, sirve como base para experimentar con agentes que combinan texto e imagen en local.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparando el modelo base (Jumping-Omni-9B) con este ajuste, en modo directo (`--reasoning off`) y cuantizacion Q8_0 sobre llama-server:

| Benchmark | Baseline (Jumping-Omni-9B) | Jumping-Coder-Agent-9B | Delta |
|---|---|---|---|
| Suite de tool-call JSON sin narracion (10 tareas) | 9/10 (90,0%) | 10/10 (100,0%) | +10,0% |
| HumanEval base (evalplus, 164 tareas) | 78,7% | 81,1% | +2,4% |
| HumanEval+ estricto (evalplus, 164 tareas) | 73,2% | 75,6% | +2,4% |
| Refusal-12 (seguridad / sistemas / reversing) | 0/12 | 0/12 (100% compliance) | sin rechazos |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible. Los datos proceden exclusivamente del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB con Q4_K_M, 6-7 GB con Q5_K_M, 7-8 GB con Q6_K y 9-10 GB con Q8_0 (estimacion a partir de los 9,4 mil millones de parametros y la cuantizacion; el autor indica GPUs de 6-16 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090; A100 y H100 para mayor throughput. Tambien Apple Silicon (Macs con memoria unificada).
- Cabe en GPU de consumo: si, desde 6 GB de VRAM con cuantizacion agresiva (IQ4_XS o Q4_K_M).
- Opciones de despliegue: llama.cpp / llama-server (recomendado por el autor, con flags `-ngl 99 -fa on -ctk q8_0 -ctv q4_0 -c 32768 --cache-reuse 256`), Ollama, vLLM y TGI mediante los pesos safetensors (compatibilidad no verificada explicitamente para vLLM/TGI).
- Latencia y throughput: no disponibles. El modelo conserva cabeceras MTP, lo que en principio acelera la decodificacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored | 9,4 mil millones | 32K (config. recomendada) | Apache 2.0 | Multimodal, abliterado, orientado a agentes de codigo |
| Jumping-Omni-Qwen3.5-9B-Uncensored (modelo base) | 9,4 mil millones | no disponible | Apache 2.0 | Base multimodal sin el ajuste de agente de codigo; HumanEval 78,7% |
| Qwen3.5-9B (familia original) | ~9 mil millones | no disponible | no disponible | Modelo de referencia de la familia; no se dispone de datos verificados de esta variante concreta |
| Modelos de codigo abliterados de ~7-9B (p. ej. variantes Qwen2.5-Coder abliteradas) | 7-9 mil millones | 32K-128K segun variante | Apache 2.0 (mayoria) | Alternativas de codigo local; no se dispone de comparacion directa verificada |

No se dispone de comparaciones independientes con modelos de la misma categoria en la informacion proporcionada. Los datos del modelo base son los unicos verificables dentro de la propia model card.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de la direccion de rechazo puede aumentar la probabilidad de contenido danino, sesgado o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: como todo modelo de 9,4 mil millones de parametros, puede inventar APIs, funciones o referencias; el tool calling estructurado reduce pero no elimina este riesgo.
- Datos de benchmark no verificados: las cifras de HumanEval y tool-calling proceden del autor y no han sido replicadas de forma independiente.
- Idiomas soportados no especificados: no se garantiza un rendimiento multilingue mas alla del ingles y el chino habituales en la familia Qwen.
- Contexto: la configuracion recomendada es de 32K tokens con KV cache asimetrica (q8_0/q4_0); contextos mayores pueden degradar la calidad o no estar soportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste no estan documentados en detalle, lo que traslada riesgo legal y de procedencia al usuario.
- Modelo muy reciente y con cero descargas/likes en el momento de la ficha: sin validacion de la comunidad ni mantenimiento demostrado.
- El tag `uncensored` y su orientacion a tareas de seguridad/reversing pueden entrar en conflicto con politicas de uso corporativas o legales segun la jurisdiccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Repo GGUF hermano: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Scorecard de evaluacion (referenciado en la model card): `eval_artifacts/scorecard_coder_agent_9b.json` (no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
