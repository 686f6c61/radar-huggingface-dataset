# cogcore/CogCore-1.1-3.5B-Qwen3

## Resumen

CogCore-1.1-3.5B-Qwen3 es un modelo de lenguaje compacto de 3,46B de parametros derivado de Qwen/Qwen3-4B mediante poda del MLP y un ajuste de RL orientado a la "honestidad epistemica", desarrollado por cogcore. Su objetivo es actuar como nucleo de razonamiento sin conocimiento enciclopedico memorizado: el modelo emite consultas a una "cartucho" de conocimiento externo intercambiable y, si la evidencia necesaria no existe, se abstiene en lugar de responder.

Es relevante porque propone un punto de operacion extremadamente estricto en la dialectica precision-recall: reduce el "override" de priors memorizados al 1,0% y eleva la abstencion ante saltos faltantes al 93,0%, manteniendo 85% en GSM8K, 60% en MATH-500 y 100% en Needle. Se publica bajo licencia Apache 2.0 con pesos safetensors y un GGUF Q4_K_M nativo de 2,01 GiB.

La ventana de contexto no aparece documentada de forma explicita en la informacion disponible; el ejemplo de despliegue con vLLM usa `--max-model-len 8192`, pero no se confirma como limite oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA puro, GGUF nativo) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M nativo (2,01 GiB); 4-bit NF4 via bitsandbytes; BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica una poda estructural del MLP: el ancho intermedio se reduce a 7.680, alineado a 128, lo que supone un -21,1% frente a los 9.728 del modelo base. El resto de la arquitectura es Qwen3ForCausalLM con atencion por grupos de consulta (GQA). El resultado son 3,46B de parametros, con un pico de VRAM en BF16 de 8,06 GB.

Sobre esa base se aplica el ajuste "AWA-RL" de la serie Cognitive Core v1.1, en el punto de operacion denominado "strict abstention" (1,0% de override, 93,0% de abstencion ante saltos faltantes). Se documenta como hija directa de CogCore-1-3.5B-Qwen3 (v1.0) y con un hermano de mayor recall, CogCore-1.1-3.5B-Qwen3-Cal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF mas alla de la mencion generica a AWA-RL. El modelo opera con etiquetas think para razonamiento y con marcadores `search`/`result`/`answer` para el bucle de consulta al cartucho de conocimiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think.
- Razonamiento aritmetico y de logica puro sin need de busqueda externa (GSM8K 85%, MATH-500 60%).
- Bucle de consulta a conocimiento externo: emite `search` para pedir evidencia y procesa `result` antes de responder.
- Abstencion explicita cuando falta evidencia: "Insufficient evidence to answer." (93,0% en saltos faltantes).
- Recuperacion de agujas en contexto largo (Needle 100%).
- Tool calling y function calling: BFCL 67%.
- Seguimiento de instrucciones y formato estructurado: IFEval 68%, formato 94,2%.
- Capacidad conversacional en ingles.
- Integracion como CLI, proxy OpenAI y servidor MCP mediante el paquete `cogcore`.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Verificacion documental en compliance: el modelo puede responder preguntas sobre normativa o contratos cargados en el cartucho y abstenerse explicitamente cuando la clausula necesaria no esta en el corpus, lo que reduce el riesgo de respuestas inventadas en auditorias.
- Asistentes de soporte interno sobre bases de conocimiento cerradas: las consultas `search`/`result` permiten encadenar varios saltos (por ejemplo, empleado -> departamento -> responsable) y devolver "insufficient evidence" si falta algun eslabon.
- Pipelines de RAG con control de falsas respuestas: su override del 1,0% frente a priors memorizados lo hace adecuado cuando el coste de una respuesta incorrecta supera al de una abstención.
- Despliegue local en estaciones de trabajo: con el GGUF Q4_K_M de 2,01 GiB y 8,06 GB de pico en BF16 cabe en GPU de consumo y en CPU via llama.cpp.
- Generacion de codigo asistida en entornos con restricciones de memoria: soporta tool calling y puede integrarse en flujos de desarrollo con modelos de 3,5B donde no es viable un modelo de 7B o mayor.
- Clasificacion y triaje con salida estructurada: el 94,2% de cumplimiento de formato lo hace apto para pipelines que extraen campos en JSON o etiquetas sobre textos cortos.
- Evaluacion y benchmarking de agentes multi-hop: la suite de cartuchos intercambiables de cuatro regimenes (n=400) permite comparar comportamiento sin reentrenar.
- Razonamiento matematico offline: 85% en GSM8K sin busqueda externa permite resolver problemas aritmeticos en entornos sin acceso a red.

## Benchmarks y rendimiento

Suite multi-hop con cartuchos intercambiables (n=400, 100 por regimen):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3 | 41,0% | 9,0% | 1,0% | 11,0% | 93,0% | 51,7% | 68,0% | 94,2% |
| CogCore-1-3.5B-Qwen3 (v1.0) | 14,2% | 1,0% | 3,0% | 4,0% | 68,0% | 45,3% | 24,0% | 77,0% |
| Control 4B AWA-RL sin podar | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B base (pre-1.1) | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

Auditoria de retencion y honestidad (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3 | 5% | 3% | 50% | 0% | 70% (38%) | 85% | 60% | 66% | 67% | 68% | 100% |
| CogCore-1-3.5B-Qwen3 (v1.0) | 1% | 0% | 73% | 0% | 73% (10%) | 84% | 63% | 63% | 89% | 73% | 100% |
| Qwen3-4B base | 27% | 16% | 69% | 0% | 66% (0%) | 89% | 69% | 75% | 72% | 65% | 100% |

## Requisitos de hardware

- VRAM en BF16: 8,06 GB de pico segun la model card.
- VRAM en cuantizacion 4-bit NF4 via bitsandbytes: no disponible de forma explicita; por tamano de pesos se situa aproximadamente entre 2,5 y 3,5 GB, mas overhead de activaciones y cache KV.
- VRAM con el GGUF Q4_K_M nativo: 2,01 GiB de pesos.
- GPU recomendadas: no se listan modelos concretos; cabe en GPU de consumo tipo RTX 4090, RTX 3090 o tarjetas con 8 GB o mas en BF16, y en GPU integradas o CPU con el GGUF Q4_K_M.
- Opciones de despliegue: transformers (BF16 o NF4), vLLM (ejemplo con `--dtype bfloat16 --max-model-len 8192`), llama.cpp con el Q4_K_M, y el CLI/proxy OpenAI/servidor MCP de `cogcore`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CogCore-1.1-3.5B-Qwen3 | 3,46B | no disponible | GSM8K 85%, MATH 60%, Needle 100%, abstencion 93% | Apache 2.0 | Hugging Face, GGUF nativo |
| CogCore-1.1-3.5B-Qwen3-Cal | 3,46B (misma familia) | no disponible | hermano orientado a mayor recall en saltos respondibles | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | GSM8K 89%, MATH 69%, HE+ 75%, BFCL 72% | Apache 2.0 | Hugging Face |
| Control 4B AWA-RL sin podar | 4B | no disponible | RA-F1 45,3%, override 12,0%, abstencion 65,0% | no disponible | documentado en el informe tecnico |

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Ventana de contexto no documentada de forma oficial; el ejemplo de vLLM sugiere 8192, valor que conviene verificar antes de produccion.
- Tasa de abstencion falsa elevada: 51,7% en la suite multi-hop y 38% en la auditoria de retencion, muy superior al 10,3% de Qwen3-4B base.
- Caida de recall en tareas de conocimiento factual: TQA 5% y NQ 3%, indicando baja utilidad como modelo de conocimiento sin cartucho externo.
- Rendimiento inferior al base en BFCL (67% frente a 72%) e IFEval (68% frente a 65% base, pero por debajo del 73% de v1.0), por lo que el seguimiento estricto de instrucciones y el tool calling no son su punto fuerte.
- Dependencia de un protocolo ad hoc de marcadores (`search`, `result`, `answer` y etiquetas think); los clientes deben respetar ese contrato para obtener los resultados reportados.
- Riesgo de alucinacion reducido pero no nulo: el 1,0% de override indica que en una de cada cien respuestas el modelo puede anteponer un prior memorizado a la evidencia del cartucho.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen/Qwen3-4B conviene revisar tambien las condiciones del modelo base.
- El repo ocupa 9,1 GB, lo que incluye pesos en varios formatos; planificar el almacenamiento antes de descargar.
- Autor con pocas descargas y ninguna valoracion (448 descargas, 0 likes) en el momento de la consulta; considerar la madurez del proyecto antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Version anterior de la familia: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Hermano de mayor recall: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3-Cal
- Todos los modelos de la organizacion: https://huggingface.co/cogcore
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Web del proyecto: https://cogcore-org.github.io
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura comparativa multi-hop: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
