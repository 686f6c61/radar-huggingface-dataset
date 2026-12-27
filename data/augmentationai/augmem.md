# AugmentationAI/augmem

## Resumen
augmem es un adaptador residual pequeno (192,2 KiB) para el codificador de texto `nomic-ai/nomic-embed-text-v1.5`, desarrollado por Augmentation AI (2821478 ALBERTA INC.) como componente de su motor de memoria y recuperacion local-first llamado tambien augmem. No es un modelo generativo: su funcion es mejorar la recuperacion de memoria (retrieval) sobre embeddings de `nomic-embed-text-v1.5`, anadiendo una cabeza residual de dos matrices (`head.a [32,768]`, `head.b [768,32]`, `head.scale = 0.5`) que reordena y refina las representaciones para tareas de similitud de frases y recuperacion de documentos.

El adaptador se distribuye como fichero Safetensors y se ejecuta dentro del motor nativo en Rust (v0.5.4) o del cliente Python (v0.5.5), con soporte para MCP y almacenamiento local. Su relevancia actual radica en que propone una via de memoria persistente para agentes y asistentes que corre en CPU, sin dependencias de PyTorch ni de servicios en la nube, y con una licencia AGPL-3.0-or-later que obliga a abrir el codigo de las integraciones derivadas.

El modelo base es `nomic-embed-text-v1.5`, un encoder de 768 dimensiones con contexto de 8192 tokens; el adaptador hereda esas caracteristicas y solo anade una proyeccion residual de 32 dimensiones intermedias. El repo ocupa 0,0 GB y acumula 98 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre encoder transformer `nomic-embed-text-v1.5` (cabeza `head.a [32,768]`, `head.b [768,32]`, `head.scale = 0.5`) |
| Parametros totales | No disponible (el adaptador pesa 196.836 B; los parametros del encoder base no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del encoder base, no confirmada aqui) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | Safetensors (`adapters/augmem-basic-v1.safetensors`) |
| Dimension de embedding | 768 (segun las formas de la cabeza residual) |
| Version de configuracion | 0.3.1 (`config.json`) |
| Pipeline | feature-extraction |
| Modelo base | `nomic-ai/nomic-embed-text-v1.5` |
| SHA-256 del artefacto | `553a749436ca3249b236ebdf71ef617b42b87b70367eecbe07674ac78dfd677d` |

## Arquitectura y entrenamiento
El adaptador es una cabeza residual de baja dimension (rango 32) aplicada sobre las representaciones de 768 dimensiones del encoder `nomic-embed-text-v1.5`. Segun la model card, se entreno estrictamente en CPU local con coste cero, usando unicamente el modelo base publico y tripletas contrastivas 100% sinteticas de tipo conversacional, temporal y de preferencia (semilla `20261208`), sin dependencias de PyTorch ni de runtimes ML externos. La verificacion se hizo de extremo a extremo a traves del runtime nativo en Rust `augmem_nomic::Runtime`, con una deriva maxima float32 entre Python y Rust de `9.74e-8`.

El motor augmem (Rust v0.5.4) y el cliente Python (v0.5.5) se distribuyen por separado del adaptador y aportan la capa de almacenamiento local, recuperacion hibrida con BM25 y soporte MCP. La model card distingue explicitamente entre este adaptador de inicio descargable y un adaptador privado usado en los resultados alojados de LongMemEval-S, por lo que las cifras de LongMemEval no deben atribuirse a este fichero.

## Capacidades
- Extraccion de caracteristicas y similitud de frases (`feature-extraction`, `sentence-similarity`) sobre el encoder base.
- Mejora de recuperacion de memoria local: reordenacion y refinamiento de candidatos en tareas de retrieval.
- Integracion con busqueda hibrida BM25 dentro del motor augmem.
- Ejecucion en CPU sin GPU y sin PyTorch, mediante el runtime Rust nativo.
- Soporte de servidor MCP para conectar el almacen de memoria a clientes compatibles.
- Almacen de memoria local-first (`--store`) para agentes y asistentes.
- Capacidades de herramientas guionizadas (`scripted-tools`) segun las etiquetas del repo.
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.

## Casos de uso
- Memoria persistente para agentes: el adaptador se carga en el motor augmem con `AUGMEM_NOMIC_ADAPTER` y un `memory.store` local, de modo que un agente MCP recupera recuerdos de conversaciones previas en CPU sin depender de la nube.
- Recuperacion documental en ingles sobre corpus pequenos y medianos: combinando BM25 con los embeddings adaptados se obtiene un ranking hibrido adecuado para busquedas internas o bases de conocimiento personales.
- Asistentes de escritorio local-first: al pesar 192,2 KiB y no requerir GPU, el adaptador cabe en cualquier portatil y permite memoria entre sesiones sin coste de inferencia en servidor.
- Sistemas de preguntas y respuestas con contexto temporal: las tripletas de entrenamiento incluyen contraste temporal y de preferencia, lo que encaja con tareas de actualizacion de conocimiento y preferencias del usuario.
- Pipelines de evaluacion reproducible: el repo incluye `eval/reproduce_basic_adapter_eval.py` y `eval/longmemeval-s-20261212/verify.py` para comprobar pesos, hashes y etiquetas guardadas sin conexion.
- Prototipado de agentes con MCP: el servidor MCP del motor permite exponer el almacen de memoria a clientes compatibles y validar flujos multi-paso antes de pasar a un despliegue mayor.
- Clasificacion y deduplicacion de documentos por similitud semantica: usando los embeddings adaptados para agrupar o filtrar registros en ingles.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`). Evaluacion sintetica clean-room de 60 consultas disjuntas y 180 documentos (semilla `20261208`) sobre `nomic-embed-text-v1.5`:

| Configuracion | Recall@1 | Recall@3 | MRR |
|---|---:|---:|---:|
| Baseline (`nomic-embed-text-v1.5`, sin adaptador) | 88,33 % (53/60) | 100,00 % | 0,9417 |
| Adaptado (`augmem-basic-v1.safetensors`, 192,2 KiB) | 95,00 % (57/60, +6,67 pp) | 100,00 % | 0,9722 (+0,0306) |

Resultados alojados de LongMemEval-S (adaptador privado distinto del descargable, lector Claude Opus 5.5, evaluador oficial `gpt-4o-2024-08-06`): 98,0 % (490/500) global y 98,13 % (262/267) en el conjunto reservado Fresh-267; 78/78 actualizaciones de conocimiento y 30/30 elementos de abstencion solapada. El autor indica que estas cifras miden preguntas respondidas y no corresponden al adaptador de inicio.

## Requisitos de hardware
- Inferencia en CPU: el adaptador pesa 192,2 KiB y la model card indica explicitamente que se puede probar la recuperacion en CPU.
- El encoder base `nomic-embed-text-v1.5` (768 dimensiones) es el que determina el coste real de memoria y computo; no se publican cifras de VRAM en la informacion disponible.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (el adaptador en si no requiere GPU).
- Despliegue: motor Rust augmem v0.5.4, cliente Python augmem v0.5.5 en PyPI, servidor MCP integrado (`augmem --mcp --store`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos del quickstart Linux: Bash, Git, curl, sha256sum y Python 3.9 o superior.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa se limita al baseline declarado por el autor.

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento en la evaluacion del autor |
|---|---|---|---|---|---|
| `nomic-ai/nomic-embed-text-v1.5` (baseline) | Encoder de embeddings | No disponible | No disponible | No disponible en esta ficha | Recall@1 88,33 %, MRR 0,9417 |
| `AugmentationAI/augmem` (adaptador) | Adaptador residual sobre el anterior | 192,2 KiB de pesos | Heredado del base | AGPL-3.0-or-later | Recall@1 95,00 %, MRR 0,9722 |
| Otros adaptadores de retrieval | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no hay evidencia de rendimiento multilingue.
- No es un modelo generativo: no responde preguntas por si mismo, solo produce representaciones para recuperacion.
- Los resultados de benchmarks del `model-index` estan marcados como no verificados y provienen de un estudio sintetico de 60 consultas y 180 documentos; no son representativos de corpus reales.
- Los resultados de LongMemEval-S (98,0 %) usan un adaptador privado y un lector externo (Claude Opus 5.5), por lo que no son reproducibles con este fichero descargable.
- Licencia AGPL-3.0-or-later: cualquier integracion en red obliga a liberar el codigo fuente derivado; para uso comercial sin AGPL hay que contactar con el autor.
- El adaptador requiere el motor augmem y los pesos base `nomic-embed-text-v1.5` por separado; no es autonomo.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero los sistemas de QA que lo usen siguen expuestos a errores del lector.
- El repo figura con 0,0 GB y 98 descargas, lo que sugiere un proyecto muy reciente y con poca validacion externa.
- El script `eval/reproduce_basic_adapter_eval.py` solo comprueba pesos y computo, no repite el estudio de retrieval.

## Enlaces
- Hugging Face: https://huggingface.co/AugmentationAI/augmem
- Repositorio del motor: https://github.com/augmentation-ai/augmem
- Release del motor Rust v0.5.4: https://github.com/augmentation-ai/augmem/releases/tag/v0.5.4
- Cliente Python en PyPI: https://pypi.org/project/augmem/
- Benchmarks y recibos: https://augmentationai.com/benchmarks/
- Descargas y archivos fuente: https://augmentationai.com/download/
- Soporte y licencias comerciales: https://augmentationai.com/support/
- Procedimiento de evaluacion LongMemEval-S: https://github.com/augmentation-ai/augmem/tree/main/bench/longmemeval-s-20261212
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
