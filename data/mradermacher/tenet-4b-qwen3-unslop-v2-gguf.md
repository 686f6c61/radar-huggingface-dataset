# mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-4B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino sobre una base Qwen3 de 4.022.468.096 parametros (aproximadamente 4B), orientado a razonamiento, uso de herramientas (tool-use), codigo y flujos agenticos. La model card original lo etiqueta con terminos como reasoning, thinking, grpo, agentic, tool-use y coding, lo que indica un entrenamiento con refuerzo (GRPO) sobre tareas de razonamiento y agentes.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. Los idiomas declarados en la model card son ingles, chino y ruso. Esta version GGUF esta pensada para inferencia local eficiente mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB).

La relevancia de esta ficha radica en que combina un tamano contenido (4B) con capacidades de razonamiento y agenticas, lo que lo hace desplegable en hardware de consumo. No obstante, la informacion publica sobre benchmarks, contexto y detalles de entrenamiento es muy limitada: la model card del repositorio GGUF solo documenta el proceso de cuantizacion, no las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags del repositorio) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo deriva de Qwen3 y que emplea un transformer. Los tags del repositorio mencionan GRPO (Group Relative Policy Optimization), lo que sugiere un ajuste con aprendizaje por refuerzo sobre tareas de razonamiento y agentes. Tambien aparecen los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que apuntan a un entrenamiento orientado a contrastes, evaluacion tipo arena y tareas SQL de tipo RLVR (reinforcement learning with verifiable rewards).

No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card del repositorio GGUF unicamente documenta el proceso de cuantizacion estatica (quantize_version 2, convert_type hf) y no aporta detalles sobre el entrenamiento del modelo base. Cualquier afirmacion adicional sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) no esta respaldada por la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento con modo de pensamiento (el repositorio incluye los tags reasoning y thinking, y menciona etiquetas think).
- Uso de herramientas y function calling (tag tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Generacion de codigo (tag coding).
- Tareas de SQL e incidentes, segun el dataset Tenet-Incident-SQL-RLVR.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en vLLM segun tags del repositorio.
- Cuantizaciones GGUF para inferencia local en CPU/GPU.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (2,6 GB) puede ejecutarse en GPUs de consumo y ofrecer autocompletado y generacion de codigo sin depender de la nube, lo que resulta util para entornos con requisitos de privacidad.
- Agente de automatizacion con tool calling: los tags tool-use y agentic sugieren que puede encadenar llamadas a funciones y APIs en pipelines de automatizacion, aunque la ausencia de benchmarks obliga a validar su fiabilidad en cada caso.
- Razonamiento asistido en modo thinking: para tareas de analisis o resolucion de problemas donde se requiere una cadena de razonamiento explicita, el modo de pensamiento permite separar el razonamiento de la respuesta final.
- Procesamiento de consultas SQL: el dataset Tenet-Incident-SQL-RLVR indica entrenamiento en tareas de SQL, por lo que puede emplearse para generar o depurar consultas en asistentes de bases de datos.
- Despliegue en hardware modesto: con Q2_K (1,8 GB) o Q3_K_S (2,0 GB) puede ejecutarse en equipos con poca VRAM o incluso en CPU, lo que facilita prototipado rapido.
- Chat multilingue en ingles, chino y ruso: util para atencion al cliente o soporte en esos tres idiomas, siempre que se valide la calidad real en cada uno.
- Integracion en entornos de inferencia estandar: al ser GGUF, se integra con llama.cpp, Ollama y LM Studio, lo que simplifica su adopcion en herramientas de desarrollo existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q4-Q5; RTX 4090, A100 o H100 para f16 y contextos largos.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4-Q6 en GPUs con 6-8 GB de VRAM. Las versiones Q2-Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y vLLM para el modelo base en safetensors (segun tags del repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | ~4B | no disponible | Apache 2.0 | GGUF / safetensors | Ajuste sobre Qwen3 con GRPO y foco agentico |
| Qwen3-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 | safetensors / GGUF | Modelo base del que deriva; referencia natural |
| Otros GGUF de ~4B | ~4B | variable | variable | GGUF | Alternativas genericas; sin datos comparativos disponibles |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real es desconocido y debe validarse antes de produccion.
- La model card del repositorio GGUF solo documenta la cuantizacion; no detalla sesgos, alineacion ni limitaciones del modelo base.
- Riesgo de alucinacion inherente a modelos de ~4B, especialmente en tareas de razonamiento complejo o codigo.
- Idiomas limitados a en, zh y ru segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificacion.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad segun la propia model card (Q3_K_M marcada como lower quality).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3 y de los datasets empleados.
- El tag fp8 y openrouter aparecen en el repositorio, pero no se documenta su soporte real en esta distribucion GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Tenet-4B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
