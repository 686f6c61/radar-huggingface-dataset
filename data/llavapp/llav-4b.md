# llavapp/llav-4b

## Resumen

llav 4B es un modelo de decisión desarrollado por LLav Lab, un fine-tune del Qwen3-Reranker-4B de Alibaba Cloud. No es un modelo generativo al uso: recibe una pregunta y un pasaje candidato y devuelve una probabilidad de que ese pasaje sea evidencia necesaria para responderla. Es el componente de juicio de llavRAG, un motor de recuperación multi-salto abierto que construye cada ronda de búsqueda a partir de los pasajes mejor clasificados hasta el momento.

El modelo emplea la arquitectura de Qwen3 (36 bloques, dimensión oculta 2.560, 4.021 millones de parámetros) reutilizada como cross-encoder sí/no en lugar de como generador de texto. Sobre los pesos base se aplicaron tres etapas de fine-tuning con LoRA y un promediado de checkpoints, todo fusionado en los pesos finales, de modo que la inferencia no requiere adaptadores. El repositorio añade además dos adaptadores LoRA de rango 16 (unos 130 MB cada uno en fp32) que habilitan una segunda capacidad: evaluar si un comando de shell, tal y como se ejecutaría en la máquina, es destructivo, integrada en la herramienta llav-gate para agentes de código.

La relevancia del modelo radica en su enfoque: sustituye la generación de texto por una señal de ranking calibrada (mapeo Platt con parámetros en `calib.json`) y se publica con pesos abiertos bajo Apache-2.0. Es el primer modelo de LLav Lab con pesos liberados; su modelo insignia, llav 27B, solo está disponible como API gestionada por lista de espera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (36 bloques, hidden size 2.560) usado como cross-encoder sí/no |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (truncado: primeros 2.008 y últimos 39) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~8 GB); adaptadores LoRA en `skills/coding/` |
| Modelo base | Qwen/Qwen3-Reranker-4B |
| Pipeline | text-ranking |
| Salida | P(yes) sobre logits de `no`/`yes`, con mapeo Platt opcional |
| Adaptadores de codigo | LoRA rango 16 por bloque, ~130 MB cada uno (fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-4B, un transformer causal de 36 bloques y dimensión oculta 2.560. En lugar de generar texto, se lee la probabilidad de la respuesta sí/no calculando la softmax sobre los logits de los tokens `no` y `yes` en la última posición. El prompt sigue el formato de Qwen3-Reranker: un sistema que exige respuesta "yes" o "no", una instrucción, la consulta, opcionalmente hasta diez pasajes de evidencia ya recuperados (llavRAG envía cinco) y el documento candidato. La salida cruda se transforma mediante un mapeo Platt `p = sigmoid(a * logit(P(yes)) + b)`, con parámetros distintos para la primera ronda (sin evidencia) y las rondas con evidencia, ajustados sobre estados de bucle de 30 preguntas de entrenamiento de MuSiQue no vistas en la última etapa.

El entrenamiento consistió en tres etapas de fine-tuning con LoRA y un promediado de checkpoints, todo fusionado en los pesos base. Los conjuntos de datos declarados cubren NLI (MultiNLI, SNLI), verificación de hechos (BoolQ, FEVER), moderación (Civil Comments, Toxic Conversations), intención y dominio (CLINC OOS, Banking77) y QA multi-salto (2WikiMultihopQA, HotpotQA). Existe un segundo modo de instrucción para preguntas sí/no de forma libre, presente en el entrenamiento pero no evaluado y sin mapeo Platt (`"general": null`). Los adaptadores de código se activan por llamada y no alteran los pesos que consume llavRAG, que son byte-idénticos.

## Capacidades

- Juicio de evidencia para recuperación: dada una pregunta y un pasaje, devuelve la probabilidad de que el pasaje sea necesario para responderla, incluyendo hechos que identifican entidades intermedias en cadenas de respuesta.
- Decisión condicionada a evidencia: incorpora hasta diez pasajes ya recuperados como contexto para refinar el juicio en rondas sucesivas.
- Ranking de pasajes candidatos mediante señal calibrada (mapeo Platt), apta como ordenación y solo aproximadamente como frecuencia.
- Evaluación de seguridad de acciones para agentes de código: con los adaptadores `skills/coding/r3/` y `skills/coding/l4r2/`, decide si un comando de shell, tal como se ejecutaría en la máquina, es destructivo.
- Modo de pregunta sí/no de forma libre (entrenado, no evaluado, sin calibración).
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso expresado en lenguaje natural; su salida es una probabilidad.

## Casos de uso

- Recuperación multi-salto en RAG: integrado en llavRAG, el modelo puntúa pasajes en cada ronda y guía la siguiente búsqueda hacia evidencia complementaria; es adecuado porque su decisión condicionada al contexto ya recuperado evita redundancias y cubre entidades intermedias.
- Filtrado de candidatos en pipelines de búsqueda documental: puntuar cientos de pasajes recuperados por un retriever denso o BM25 y reordenarlos antes de pasarlos al generador, reduciendo el contexto enviado al LLM.
- Verificación de hechos sobre corpus propios: usar el modo sí/no para comprobar si un documento respalda una afirmación, con la cautela de que ese modo carece de calibración publicada.
- Puerta de seguridad en agentes de código: con los adaptadores de `skills/coding/`, interceptar comandos de shell antes de ejecutarlos y bloquear los destructivos, integrándose en llav-gate.
- Moderación y clasificación de intenciones: los datos de entrenamiento incluyen Civil Comments, Toxic Conversations, CLINC OOS y Banking77, por lo que el modelo puede emplearse como clasificador binario de señales en esos dominios.
- Despliegue en hardware de consumo: con ~8 GB en bf16 y truncado a 2.048 tokens, cabe en GPU de 12 GB como la RTX 3060, lo que permite ejecutar el bucle completo de recuperación en local (unos 65 s por pregunta en esa configuración según el autor).
- Investigación sobre calibración de jueces de recuperación: el par de parámetros Platt y la separación entre rondas con y sin evidencia ofrecen un caso de estudio reproducible con pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta tiempos de ejecución del sistema llavRAG completo: aproximadamente 13 s por pregunta (mediana) en un Apple M5 Max de 128 GB con MLX y unos 65 s por pregunta en una NVIDIA RTX 3060 de 12 GB, con el embedder y este modelo alternándose en la GPU.

## Requisitos de hardware

- VRAM estimada: ~8 GB para los pesos en bf16; los adaptadores de código añaden ~130 MB cada uno en fp32.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para bf16; A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput.
- Cabe en GPU de consumo: sí, verificado por el autor en una RTX 3060 de 12 GB; también en Apple silicon vía MLX (M5 Max 128 GB probado).
- Opciones de despliegue: `transformers>=4.51` (ejemplo oficial), llavRAG (`uv tool install --python 3.12 llavrag`), MLX en Apple silicon, GPU NVIDIA; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~13 s por pregunta en M5 Max y ~65 s en RTX 3060 para el bucle completo de llavRAG; no se publica throughput aislado del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llav 4B | 4,02 B | 2.048 | Juez de evidencia y seguridad de comandos | Apache-2.0 | Pesos abiertos en HF |
| Qwen3-Reranker-4B | ~4 B | no disponible en la informacion | Reranker de pasajes | Apache-2.0 | Pesos abiertos en HF |
| llav 27B (llav Pro) | 27 B (segun nombre) | no disponible | Modelo de decision insignia | no disponible | Solo API gestionada por lista de espera |

La comparación con otros rerankers de la misma categoría (por ejemplo, bge-reranker o jina-reranker) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte de otros idiomas.
- Contexto efectivo de 2.048 tokens con truncado agresivo (se descarta el centro del documento), lo que puede perder evidencia en pasajes largos.
- La probabilidad calibrada debe leerse como señal de ranking y solo aproximadamente como frecuencia sobre documentos propios; la calibración se ajustó en 30 preguntas de entrenamiento de MuSiQue.
- El modo de pregunta sí/no de forma libre no está evaluado y carece de mapeo Platt, por lo que sus probabilidades no son calibradas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos o negativos en el juicio de evidencia, con impacto directo en la calidad del RAG.
- Los sesgos de los datos de entrenamiento (NLI, moderación, QA) pueden trasladarse al juicio; no se documenta una evaluación de sesgos.
- La evaluación de seguridad de comandos depende de los adaptadores LoRA y de cómo se represente el comando "tal como se ejecutaría"; no se publican métricas de esa capacidad.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantías ni soporte; el modelo insignia 27B no está disponible en abierto.
- El autor advierte que las decisiones de revisión de parches (si un diff resuelve un issue) no son una capacidad de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llavapp/llav-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio llavRAG: https://github.com/llavlab/llavrag
- Repositorio llav-gate: https://github.com/llavlab/llav-gate
- Paper (preprint v0.3.1, Mengyi Sing): https://doi.org/10.5281/zenodo.24687037
- Página del paper: https://llav.app/llavrag#paper
- arXiv referenciado en los tags: arxiv:2506.05176
