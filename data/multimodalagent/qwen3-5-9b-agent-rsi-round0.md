# MultimodalAgent/qwen3.5-9b-agent-rsi-round0

## Resumen

MultimodalAgent/qwen3.5-9b-agent-rsi-round0 es un checkpoint experimental publicado por el usuario MultimodalAgent, derivado directamente del modelo base Qwen/Qwen3.5-9B mediante un proceso que el autor denomina "recursive self-improvement" (RSI) aplicado a tareas de agente de código. No se trata de un modelo nuevo entrenado desde cero, sino de un archivo de investigación ("round 0") que empaqueta el checkpoint original de Qwen3.5-9B junto con el denominado "Pi H0": un agente nativo (Pi 1.4.0), su configuración de herramientas y proveedores, y el prompt de la issue utilizada en los experimentos.

El repositorio tiene un carácter fundamentalmente archivístico y reproducible: incluye el harness de evaluación, un runtime de Node/Pi capturado para Linux x86-64, las fuentes del runner original, la configuración del proveedor, un lanzador portable, metadatos de procedencia (`provenance.json`) y manifiestos de integridad (`files.sha256`, `artifact_manifest.json`). El checkpoint en sí ocupa la raíz del repositorio y pesa 19,4 GB, con 9.653.104.368 parámetros según safetensors.

Su relevancia es acotada pero específica: sirve como punto de partida auditable para investigar cómo un agente de código puede mejorar iterativamente sobre un modelo base multimodal, y documenta con hashes y manifiestos la cadena de procedencia de los artefactos. No es un modelo listo para producción ni un checkpoint con mejoras de rendimiento demostradas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según perfil de serving del autor) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (conserva licencia y model card upstream de Qwen) |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 19,4 GB |
| Tipo de artefacto | checkpoint experimental + harness de agente archivado |

## Arquitectura y entrenamiento

El checkpoint es el modelo Qwen3.5-9B original, sin evidencia en la información disponible de un fine-tuning adicional sobre los pesos: la model card describe la ronda 0 como "original Qwen3.5-9B + native Pi H0". Por tanto, la arquitectura corresponde a la del modelo base (transformer multimodal de la familia Qwen3.5, con pipeline image-text-to-text), y los detalles de capas, atención y composición del dataset de preentrenamiento no se detallan en la información proporcionada.

La innovación del artefacto no está en los pesos sino en el andamiaje experimental: un agente nativo (Pi 1.4.0) con configuración de herramientas y proveedores, un harness reproducible con runtime capturado, y metadatos de linaje que permiten auditar qué se ejecutó. El autor menciona comparaciones internas en la ronda 1 (M0+H1 17/42 frente a A+H1 24/42 sobre 42 tareas), pero las presenta explícitamente como comparaciones internas y no como resultados independientes en held-out. No se documentan fases de RLHF/DPO ni número de tokens de entrenamiento en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque el autor indica que los experimentos de agente fueron solo de texto.
- Modo de razonamiento configurable ("thinking high" en el perfil de serving reportado).
- Soporte de tool calling y parsing de herramientas (el perfil capturado usa `qwen3_coder` tool parsing).
- Ejecución de agentes de código sobre repositorios e issues mediante el harness Pi incluido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de visión especializada más allá del pipeline declarado.

## Casos de uso

- Investigación en auto-mejora recursiva de agentes: el repositorio permite reproducir la ronda 0 como línea base auditable antes de aplicar extensiones como H1, comparando trayectorias con hashes verificables.
- Auditoría de procedencia de artefactos de IA: `provenance.json`, `files.sha256` y `artifact_manifest.json` permiten verificar que los bytes archivados coinciden con la configuración experimental declarada.
- Reproducción de experimentos de agente de código: el harness incluye un lanzador portable que aísla la configuración y desactiva extensiones locales, MCP y skills no relacionadas, lo que facilita ejecuciones controladas sobre un checkout de tarea y un fichero de issue.
- Evaluación de runtimes de inferencia: el perfil de serving documentado (SGLang, context length 131.072, max new tokens 32.768, temperature 1.0, top_p 0.95, presence_penalty 1.5, tensor parallelism según hardware) sirve como referencia para comparar backends.
- Estudio de parsing de razonamiento y herramientas: al emplear `qwen3` reasoning parsing y `qwen3_coder` tool parsing, es útil para validar pipelines de extracción de llamadas a herramientas en agentes.
- Base para fine-tuning posterior: al ser un checkpoint Apache-2.0 con safetensors y 9,65 mil millones de parámetros, puede servir como punto de partida para ajustes supervisados en dominios de código, siempre que se respete la licencia upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible. La model card cita una comparación interna de la ronda 1 sobre 42 tareas (M0+H1 17/42 frente a A+H1 24/42) y advierte que los resultados de evolution400 son comparaciones de adaptación/históricas, no held-out independientes, y que no se reclama ninguna ganancia en el test protegido de 100 tareas.

| Evaluacion | Resultado | Naturaleza |
|---|---|---|
| Ronda 1, 42 tareas, M0+H1 | 17/42 | Comparación interna, no held-out |
| Ronda 1, 42 tareas, A+H1 | 24/42 | Comparación interna, no held-out |
| Test protegido de 100 tareas | Sin ganancia reclamada | No concluyente |
| Full400 | 10 resultados desconocidos | No disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19-20 GB solo para pesos, más overhead de KV cache; con contexto de 131.072 tokens el consumo de KV cache puede ser muy elevado y requiere planificación.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs con al menos 24 GB para cuantizaciones agresivas; el autor indica que el tensor parallelism depende del hardware asignado.
- GPU de consumo: viable en RTX 4090 (24 GB) solo con cuantización, aunque no se publican pesos GGUF en el repositorio.
- Opciones de despliegue: el perfil capturado usa SGLang con backend de atención Triton; también es compatible con transformers. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MultimodalAgent/qwen3.5-9b-agent-rsi-round0 | 9,65 B | 131.072 | Apache-2.0 | Checkpoint base + harness de agente archivado |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | Apache-2.0 (upstream) | Modelo base multimodal original |
| Alternativas de agente de código de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros checkpoints de agente no está disponible en la información proporcionada; el único comparable documentado es el propio modelo base Qwen3.5-9B, del que este artefacto no se distingue en pesos según la model card.

## Limitaciones y advertencias

- El checkpoint no incorpora mejoras de pesos demostradas: la ronda 0 es el modelo original más el agente nativo, por lo que no debe esperarse un rendimiento superior al de Qwen3.5-9B en tareas generales.
- Los resultados citados son comparaciones internas y no held-out; el autor advierte explícitamente que no se reclama ganancia en el test protegido de 100 tareas y que 10 resultados de full400 siguen desconocidos.
- El repositorio no contiene tareas de benchmark, trayectorias crudas, tests privados, ejemplos de entrenamiento ni credenciales de API, lo que limita la reproducibilidad completa de las puntuaciones SWE-bench sin orquestación externa.
- El lanzador portable es un adaptador de conveniencia, no el orquestador original de evaluación SWE-bench; reproducir puntuaciones exige alinear revisiones de tareas, entornos, grading oficial y presupuestos.
- El binario de Node y las dependencias históricas exactas no están atestiguados de forma independiente; el runtime incluido corresponde al runtime de test5 con sus propios hashes.
- Riesgo de alucinación y sesgos: no documentados específicamente para este checkpoint; se heredan los del modelo base Qwen3.5-9B.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingüe en producción.
- Uso comercial: la licencia Apache-2.0 del checkpoint se mantiene, pero se debe conservar la licencia y model card upstream de Qwen; las dependencias de terceros del runtime conservan sus avisos y licencias (Pi declara MIT) y este archivo no las relicencia.
- Naturaleza experimental: etiquetado como `experimental-checkpoint`, sin descargas ni likes, creado y actualizado en diciembre de 2026; no apto como base de producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/MultimodalAgent/qwen3.5-9b-agent-rsi-round0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio upstream de Pi: https://github.com/earendil-works/pi
