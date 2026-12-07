# cortex-ai-nova/NOVA-Tendo-5.5

## Resumen

NOVA-Tendo-5.5 es un ajuste fino (fine-tune) del modelo GLM-4.7-Flash, desarrollado por el usuario cortex-ai-nova, orientado a tareas de uso de herramientas (tool use). GLM-4.7-Flash es un modelo de arquitectura Mixture of Experts (MoE) de la familia GLM desarrollada por Z.ai (Zhipu AI), con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (30B-A3B), lo que lo situa en la clase de modelos ligeros de alta eficiencia.

El modelo base esta disenado para equilibrio entre rendimiento y eficiencia en despliegues ligeros, con capacidades destacadas en razonamiento, codigo y tareas agenticas. NOVA-Tendo-5.5 hereda estas capacidades y las especializa mediante un ajuste fino sobre conjuntos de datos de uso de herramientas, lo que lo hace relevante para pipelines de agentes y function calling.

El repositorio tiene un tamano de 62,5 GB en formato safetensors con pesos en bfloat16, y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, familia GLM-4 (glm4_moe_lite) |
| Parametros totales | 31.221.488.576 (~31,2 mil millones) |
| Parametros activos | ~3 mil millones (30B-A3B segun el modelo base) |
| Longitud de contexto | no disponible (el modelo base soporta hasta 131.072 tokens de generacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NOVA-Tendo-5.5 se basa en GLM-4.7-Flash, un modelo MoE de la familia GLM-4.5/4.7 con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La arquitectura es de tipo transformer con enrutamiento MoE, disenada para reducir el coste computacional por token manteniendo una capacidad de representacion cercana a modelos densos de mayor tamano. El modelo base incorpora soporte para decodificacion especulativa mediante MTP (Multi-Token Prediction) en vLLM y EAGLE en SGLang, lo que acelera la generacion.

El ajuste fino de NOVA-Tendo-5.5 se realizo sobre conjuntos de datos de uso de herramientas (tools-use datasets), segun indica la model card del autor. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino. El modelo base GLM-4.7-Flash dispone de un informe tecnico (arXiv:2508.06471) que describe la familia GLM-4.5, pero los detalles del fine-tune de NOVA-Tendo-5.5 no estan disponibles.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Uso de herramientas y function calling, reforzado mediante el ajuste fino sobre datasets de tools-use.
- Razonamiento agentico: el modelo base obtiene resultados destacados en benchmarks como τ²-Bench (79,5) y BrowseComp (42,8), indicativos de capacidad para tareas con agentes y navegacion.
- Generacion y razonamiento de codigo: SWE-bench Verified 59,2 y LCB v6 64,0 en el modelo base.
- Razonamiento matematico: AIME 25 91,6 en el modelo base.
- Modo de pensamiento preservado (Preserved Thinking mode) para tareas agenticas multi-turno, segun la documentacion del modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y, gracias al ajuste en tool use, invocar APIs de consulta de pedidos, devoluciones o estado de cuenta dentro del flujo conversacional.
- Agentes de automatizacion de tareas: su especializacion en tools-use lo hace adecuado para orquestar llamadas a funciones en pipelines de agentes, como reservas, envio de correos o consultas a bases de datos.
- Generacion de codigo en produccion: con soporte de tool calling y resultados del modelo base en SWE-bench Verified (59,2), puede integrarse en pipelines de CI/CD para sugerencias de parches, generacion de tests o revision de codigo.
- Razonamiento matematico asistido: el modelo base obtiene 91,6 en AIME 25, lo que permite su uso en tutoria automatizada, resolucion de problemas paso a paso y verificacion de calculos.
- Investigacion y navegacion web agentica: con BrowseComp 42,8 en el modelo base, es util en agentes que consultan y sintetizan informacion de multiples fuentes web.
- Despliegue ligero en entornos con recursos limitados: al ser un MoE 30B-A3B, solo activa ~3B parametros por token, lo que reduce el coste de inferencia frente a modelos densos de tamano similar y facilita su despliegue en infraestructura moderada.
- Asistencia en tareas de terminal y operaciones: el modelo base evalua Terminal Bench, lo que permite su uso en agentes que ejecutan comandos y automatizan tareas de sistema.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base GLM-4.7-Flash, no al fine-tune NOVA-Tendo-5.5. No se han publicado resultados de benchmarks especificos de NOVA-Tendo-5.5 en la informacion disponible.

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Parametros de evaluacion del modelo base: temperatura 1,0, top-p 0,95, max new tokens 131.072 para la mayoria de tareas; temperatura 0,7 y top-p 1,0 para Terminal Bench y SWE-bench Verified; temperatura 0 para τ²-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62,5 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 80 GB para despliegue comodo.
- En cuantizacion de 8 bits: aproximadamente 31-35 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 16-20 GB de VRAM, lo que permite su ejecucion en GPUs consumer de gama alta.
- GPU recomendadas: A100 80GB, H100 80GB para bfloat16; RTX 4090 (24 GB) viable en cuantizacion 4 bits con contexto reducido.
- Opciones de despliegue: vLLM (con soporte de decodificacion especulativa MTP), SGLang (con EAGLE), transformers. El modelo base documenta instrucciones para vLLM y SGLang en sus ramas principales.
- Latencia y throughput: no disponibles de forma especifica para este fine-tune; el modelo base es un MoE 30B-A3B, por lo que el coste por token es sustancialmente menor que un denso de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| NOVA-Tendo-5.5 | ~31,2B totales, ~3B activos | no disponible | MIT | Fine-tune en tools-use sobre GLM-4.7-Flash |
| GLM-4.7-Flash (base) | 30B totales, ~3B activos | hasta 131.072 tokens de generacion | no disponible en la informacion | AIME 25 91,6; SWE-bench 59,2; τ²-Bench 79,5 |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales, ~3B activos | no disponible | no disponible en la informacion | AIME 25 85,0; LCB v6 66,0; τ²-Bench 49,0 |
| GPT-OSS-20B | 20B (no confirmado si MoE) | no disponible | no disponible en la informacion | AIME 25 91,7; SWE-bench 34,0; τ²-Bench 47,7 |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks especificos de NOVA-Tendo-5.5; los datos mostrados corresponden al modelo base y pueden no reflejar el rendimiento tras el fine-tune.
- El ajuste fino sobre datasets de tools-use puede degradar capacidades generales no relacionadas con el uso de herramientas (olvido catastrofico), aunque no hay datos que lo confirmen.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto y generacion de codigo.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto efectiva del fine-tune no esta documentada, aunque el modelo base soporta hasta 131.072 tokens de generacion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base GLM-4.7-Flash puede tener condiciones adicionales que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion.
- No se documentan sesgos conocidos especificos del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe tecnico GLM-4.5 (arXiv): https://arxiv.org/abs/2508.06471
- Repositorio GitHub GLM-4.5: https://github.com/zai-org/GLM-4.5
- Documentacion de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Chat GLM-4.7: https://chat.z.ai
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
