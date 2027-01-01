# IteraCompute/IteraCoder-4B-v8-GGUF

## Resumen

IteraCoder-4B-v8-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-4B-v8, desarrollado por IteraCompute sobre la arquitectura Qwen3.5. Se trata de un modelo compacto de aproximadamente 4.326 millones de parametros, orientado a generacion de codigo y a uso de herramientas (tool calling), y ajustado mediante un pipeline propio de tres etapas (SFT, ORPO y KL-RLVR) sobre el modelo base Qwen/Qwen3.5-4B.

Su relevancia reside en que ofrece mejoras notables sobre el modelo base en tareas de codigo y de uso de herramientas manteniendo un tamano que cabe en GPUs de gama consumer: pasa de 53,66 % a 86,00 % en EvalPlus HumanEval+ (un delta de +32,34 puntos porcentuales) y de 86,45 % a 87,50 % en BFCL v3, con un uso mucho menor de etiquetas think (reduccion del 79,0 % en HumanEval+). Ademas, se publica en cuantizaciones Q4_K_M, Q6_K y Q8_0, lo que permite ejecutarlo en un portatil de 8 GB de RAM.

El modelo esta licenciado bajo Apache 2.0, admite ingles y chino, y se integra en flujos de trabajo habituales de llama.cpp, Ollama y LM Studio, lo que lo hace adecuado tanto para agentes de codigo en local como para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; no se detalla si es transformer denso o MoE) |
| Parametros totales | 4.326.350.848 (~4,33B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta release) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo, mas alla de indicar que esta basado en Qwen/Qwen3.5-4B. Por el numero de parametros y la naturaleza del modelo base, previsiblemente se trata de un transformer, aunque no se especifica si es denso o si incorpora mezcla de expertos ni otros componentes (atencion flash, atencion lineal, etc.). Tampoco se proporciona la longitud de contexto oficial ni el numero de tokens de entrenamiento utilizados.

El entrenamiento de IteraCoder-4B-v8 se describe como un pipeline de tres etapas compuesto por SFT, ORPO y KL-RLVR, segun la informacion del ecosistema de IteraCompute. Se indica que el modelo utiliza etiquetas think con modo de razonamiento activado por defecto (enable_thinking=True) y que el ajuste reduce de forma significa el numero de tokens de razonamiento comparado con el base: -79,0 % en HumanEval+ y -25,8 % en BFCL v3, mejorando ademas la tasa de cierre de la etiqueta de fin de razonamiento del 62,8 % al 98,8 % en HumanEval+. No se detalla la composicion del dataset de entrenamiento.

## Capacidades

- Generacion de codigo: alcanza un 86,00 % de Pass@1 en EvalPlus HumanEval+, lo que indica capacidad solida para resolver problemas de programacion en pocos intentos.
- Uso de herramientas y function calling: 87,50 % en BFCL v3 (tool-use AST), con buen comportamiento en llamadas simples, multiples y en deteccion de irrelevancia (85,0 % en el split de irrelevance, +4,2 pp sobre el modelo base).
- Modo de razonamiento controlado: admite etiquetas think para razonamiento iterativo, con cierre correcto de la etiqueta en el 98,8 % de los casos en HumanEval+ y 99,9 % en BFCL v3.
- Conversacion multi-turno: etiqueta conversational y pipeline de text-generation, apto para dialogos con memoria de contexto.
- Multilingue: soporta ingles y chino, tanto como idiomas de interfaz como de datos de entrenamiento.
- Compatibilidad con agentes: la model card lo describe como "adaptive coding agent", orientado a tareas de varios pasos con herramientas.
- No se documentan capacidades de vision, audio ni de generacion de imagenes en esta release (aunque otras versiones del ecosistema IteraCoder si mencionan Vision y MTP, no aparece confirmado para esta version v8).

## Casos de uso

- Asistente de codigo en local: un desarrollador puede ejecutar el modelo Q4_K_M (2,62 GiB) en un portatil de 8 GB o en una GPU de 4-6 GB para autocompletar funciones, responder preguntas sobre un repositorio y proponer parches sin conexion, con una calidad de codigo sustancialmente superior al modelo base Qwen3.5-4B.
- Agentes de automatizacion de tareas con herramientas: gracias al 87,50 % en BFCL v3, el modelo puede encadenar llamadas a funciones (APIs, comandos de shell, consultas a bases de datos) en flujos multi-paso, siendo util en entornos de automatizacion de DevOps o en asistentes de escritorio.
- Integracion en pipelines de CI/CD para revision de codigo: el modelo puede evaluar diffs, detectar errores comunes y sugerir correcciones en pull requests al habilitar la etiqueta think para razonamiento moderado, reduciendo coste computacional gracias a la reduccion del 79 % en tokens de razonamiento.
- Chat conversacional tecnico en ingles o chino: util en documentacion, traduccion tecnica y soporte a usuarios en ambos idiomas, aprovechando la capacidad multilingue y el formato conversacional.
- Prototipado de agentes en Ollama, LM Studio o llama.cpp: al ser un GGUF con cuantizaciones Q4, Q6 y Q8, se puede probar rapidamente en local sin requisitos de red o de API, ideal para investigacion y evaluacion de prompts.
- Educacion en programacion: el modelo puede explicar fragmentos de codigo, generar ejercicios y corregir soluciones de estudiantes, ejecutandose en un portatil de 8 GB.
- Generacion de scripts curados en entornos con restricciones de conectividad: en industrias o administraciones donde no se permite el uso de APIs externas, el modelo permite ejecutar un asistente de codigo sin salidas a la red.

## Benchmarks y rendimiento

La model card presenta dos benchmarks oficiales de terceros evaluados con `do_sample=False`, `max_new_tokens=4096` y `vllm_bfloat16` sobre NVIDIA A100-SXM4-80GB, con `enable_thinking=True`. No se han publicado resultados adicionales (MMLU, GSM8K, etc.).

| Benchmark (dataset upstream) | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v8 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66 % | 86,00 % | +32,34 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45 % | 87,50 % | +1,05 pp |

Desglose de BFCL v3 por split (base -> IteraCoder): simple 90,2 % -> 89,8 % (-0,5 pp); multiple 92,0 % -> 91,5 % (-0,5 pp); parallel 84,0 % -> 86,5 % (+2,5 pp); parallel_multiple 82,5 % -> 83,0 % (+0,5 pp); irrelevance 80,8 % -> 85,0 % (+4,2 pp).

Consumo de etiquetas think: en HumanEval+ baja de 2185,8 a 459,3 tokens (-79,0 %); en BFCL v3 de 160,0 a 118,8 tokens (-25,8 %). La tasa de cierre correcto sube de 62,8 % a 98,8 % en HumanEval+ y se mantiene en 99,9 % en BFCL v3.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y aproximando 0,5-1 GB adicionales para KV cache y overhead en usos tipicos):
  - Q4_K_M: ~2,62 GiB de pesos, apto para GPU de 4 GB o portatil con 8 GB de RAM.
  - Q6_K: ~3,32 GiB de pesos, apto para GPU de 6-8 GB.
  - Q8_0: ~4,29 GiB de pesos, apto para GPU de 8 GB o superior.
- GPU recomendadas: la model card apunta a "1x GPU de 4-6 GB / portatil de 8 GB" como objetivo. Cualquier RTX de la serie 30/40 con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060, RTX 4070) puede ejecutarlo holgadamente con Q4_K_M o Q6_K; GPUs de datacenter (A100 80 GB, H100) no son necesarias para inferencia, aunque se usaron para los benchmarks de evaluacion (A100-SXM4-80GB).
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 6-8 GB o mas, y en portatiles de 8 GB mediante cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/IteraCompute/IteraCoder-4B-v8-GGUF:Q4_K_M`), LM Studio, y servidores compatibles con endpoints OpenAI (etiqueta endpoints_compatible). vLLM y TGI no aparecen documentados para este fichero GGUF.
- Latencia y throughput: la model card menciona un "31,36x faster" asociado al modelo, pero no se detalla la metrica ni la comparacion en la informacion proporcionada; no disponible en terminos absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v8-GGUF | ~4,33B | no disponible | HumanEval+ 86,00 %; BFCL v3 87,50 % | Apache 2.0 | HF, GGUF en Ollama/llama.cpp |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | HumanEval+ 53,66 %; BFCL v3 86,45 % | no disponible en la informacion | HF |
| IteraCoder-4B-v4 | no disponible | no disponible | 100 % tight-budget tool-use; -40,2 % etiquetas think | no disponible | HF |
| IteraCoder-9B-v3 | ~9B | no disponible | 100 % tight-budget tool-use; -36,5 % etiquetas think | no disponible | HF |

La comparativa con modelos de codigo de otros fabricantes no se ha podido elaborar porque la busqueda no devuelve datos de modelos equivalentes; solo se dispone de los datos del propio ecosistema IteraCompute y del base Qwen.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos ni evaluaciones de equidad en la informacion disponible. Al estar entrenado con datos en ingles y chino, el rendimiento en otros idiomas no esta garantizado.
- Alucinacion: como cualquier modelo de 4B, puede generar codigo o llamadas a herramientas con API inexistentes o parametros incorrectos, especialmente fuera de los dominios cubiertos por el dataset de evaluacion. No se ha publicado una evaluacion especifica de alucinacion.
- Limitaciones de contexto e idioma: la longitud de contexto no se indica en la informacion, lo que dificulta planificar tareas que requieran ventanas largas. Solo se declaran ingles y chino; el espanol no figura entre los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar la compatibilidad con la licencia del modelo base Qwen/Qwen3.5-4B antes de distribuirlo en productos.
- Caveat de evaluacion: los benchmarks de la model card han sido generados por el propio laboratorio (aunque con datasets oficiales) y no se han replicado de forma independiente en el momento de redactar esta ficha.
- Caveat de cuantizacion: las cuantizaciones Q4_K_M, Q6_K y Q8_0 pueden degradar ligeramente el rendimiento frente a la version en bf16; la model card no publica evaluaciones independientes por cuantizacion.
- Fecha de creacion de la ficha (2026-12-31) muy reciente y sin descargas ni likes, por lo que la comunidad no ha validado aun el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v8-GGUF
- Modelo base (no GGUF): https://huggingface.co/IteraCompute/IteraCoder-4B-v8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Repositorio de evaluacion y pipeline: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (desktop assistant): https://iteracompute.com/harness/ y https://github.com/IteraCompute/IteraBot-Releases
- Otros modelos IteraCoder: https://huggingface.co/IteraCompute/IteraCoder-27B-v4 , https://huggingface.co/IteraCompute/IteraCoder-9B-v3 , https://huggingface.co/IteraCompute/IteraCoder-4B-v4
