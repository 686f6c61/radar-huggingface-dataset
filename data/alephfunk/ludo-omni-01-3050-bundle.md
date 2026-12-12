# AlephFunk/ludo-omni-01-3050-bundle

## Resumen

LUDO-OMNI-01 es un paquete de continuacion portable (bundle) publicado por AlephFunk bajo el identificador `ludo-omni-01-3050-bundle`, derivado de la campana de investigacion LUDO-OMNI-01 del proyecto MoralityLabAI/LudoJinn (rama `research/ludo-omni-01`). No es un modelo base completo, sino un conjunto de artefactos que permiten reanudar un entrenamiento: un adaptador LoRA congelado, el estado exacto del optimizador y del planificador de learning rate, caches de embeddings precalculados y ficheros de manifiesto con checksums. El modelo subyacente sobre el que se aplica el adaptador es `Rhine-AI/basil-1b`, fijado en la revision `4a6f256d268118832c62fa6e27aa2df9c3d3bd75`.

El adaptador contiene 14.343.929 parametros entrenables y, segun la model card, no introduce deriva en los pesos del modelo base (zero base weight drift). El bundle esta disenado explicitamente para ejecutarse en una GPU consumer de 4 GiB de VRAM, en concreto una RTX 3050, lo que lo situa en la categoria de experimentos de bajo coste con modelos de aproximadamente mil millones de parametros.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de continuacion de entrenamiento con estado completo (optimizador AdamW, scheduler coseno y RNG) y de pipeline multimodal con embeddings de texto e imagen de 512 dimensiones procedentes de `tencent/WeMM-Embedding-Omni-0.9B`. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer `Rhine-AI/basil-1b` (arquitectura del base no detallada) |
| Parametros totales | 14.343.929 parametros entrenables en el adaptador; total del base no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; caches en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador), `.pt` (trainer state), caches memory-mapped FP16 |

## Arquitectura y entrenamiento

El componente central es un adaptador LoRA congelado denominado `fused_wemm_s17`, seleccionado como campeon en la fase de desarrollo, que se aplica sobre el modelo `Rhine-AI/basil-1b`. El bundle incluye el estado completo del entrenador (`trainer_state.pt`) con el optimizador AdamW, el planificador de learning rate coseno y el estado del generador aleatorio, lo que permite reanudar el entrenamiento de forma determinista. Tambien incorpora caches de embeddings de texto e imagen de 512 dimensiones generados con `tencent/WeMM-Embedding-Omni-0.9B`, junto con rejillas espaciales de vision PCA `(6,6,32)` y caracteristicas de tiles renderizados `(6,6,12)`, todo en FP16 y mapeado en memoria.

Los datos de entrenamiento son mundos simulados procedurales y lienzos renderizados, generados integramente por el propio autor (first-party), sin llamadas a APIs de pago, sin datos de jugadores externos y sin activos con derechos de autor. El pipeline declarado es de reinforcement learning, aunque la model card no detalla el algoritmo concreto (RLHF, DPO u otro) ni el volumen de tokens o episodios empleados. El sello de confirmacion se publica unicamente como digest criptografico, excluyendo explicitamente los mundos y etiquetas de confirmacion.

## Capacidades

- Aplicacion de un adaptador LoRA sobre el modelo base `basil-1b` para tareas de continuacion de entrenamiento.
- Procesamiento multimodal: el bundle incluye embeddings de texto e imagen de 512 dimensiones y caracteristicas espaciales de vision.
- Reanudacion determinista de entrenamiento con estado de optimizador, scheduler y RNG.
- Entrenamiento con reinforcement learning sobre entornos simulados procedurales.
- Integracion con el ecosistema Hugging Face mediante `adapter_config.json` y pesos en safetensors.
- Capacidades de generacion de texto, razonamiento, codigo o tool calling del modelo base: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Reproduccion de experimentos: el bundle permite reanudar exactamente el entrenamiento desde el punto guardado gracias al estado de AdamW, scheduler y RNG incluidos en `trainer_state.pt`.
- Investigacion en RL sobre entornos simulados: los mundos procedurales y las transiciones registradas en `transitions.jsonl` sirven para estudiar dinamicas de aprendizaje por refuerzo sin depender de datos externos.
- Desarrollo en hardware limitado: el diseno para una RTX 3050 de 4 GiB facilita probar adaptadores LoRA en equipos de gama de entrada sin infraestructura dedicada.
- Auditoria de procedencia de datos: los ficheros `dependencies_lock.json` y `manifest.json` con checksums SHA-256 permiten verificar la integridad de cada artefacto en pipelines de investigacion reproducibles.
- Experimentos multimodales de bajo coste: los caches de embeddings de texto e imagen de WeMM permiten entrenar componentes de vision-lenguaje sin recalcular representaciones en cada iteracion.
- Docencia y formacion: el bundle ilustra de forma completa el ciclo de vida de un adaptador LoRA, desde el checkpoint hasta el estado del entrenador, en un tamano manejable de 0,2 GB.
- Base para fine-tuning posterior: el adaptador congelado puede servir como punto de partida para nuevas campanas sobre `basil-1b` manteniendo la trazabilidad de la revision del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle esta disenado para una RTX 3050 con 4 GiB de VRAM; el adaptador y los caches en FP16 caben ampliamente en ese presupuesto.
- GPU recomendadas: RTX 3050 (objetivo declarado); cualquier GPU consumer con al menos 4 GiB deberia poder cargar el bundle.
- Cabe en GPU consumer: si, el propio nombre del repositorio lo indica (3050, 4 GiB).
- Opciones de despliegue: carga mediante Hugging Face `transformers` y `peft` para el adaptador; el estado del entrenador requiere el stack de PyTorch. No se documentan opciones de inferencia con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ludo-omni-01-3050-bundle | 14,3 M entrenables (LoRA) | no disponible | Apache-2.0 | safetensors, `.pt` | Bundle de continuacion de entrenamiento, no modelo autonomo |
| Rhine-AI/basil-1b (base) | ~1 B (segun nombre) | no disponible | no disponible | no disponible | Modelo base sobre el que se aplica el adaptador |
| tencent/WeMM-Embedding-Omni-0.9B | ~0,9 B | no disponible | no disponible | no disponible | Solo usado para generar embeddings, no es alternativa directa |

No se dispone de informacion suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo desplegable de forma autonoma: es un bundle de continuacion que requiere el modelo base `Rhine-AI/basil-1b` en la revision exacta indicada.
- La model card no documenta capacidades de inferencia, contexto, idiomas ni benchmarks, por lo que no puede evaluarse su calidad como modelo generativo.
- Los mundos y etiquetas de confirmacion estan excluidos deliberadamente, lo que impide reproducir la evaluacion final del campeon.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion externa.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- Licencia Apache-2.0 permite uso comercial del bundle, pero deben respetarse las condiciones del modelo base y del modelo de embeddings, cuyas licencias no se detallan.
- El pipeline declarado es reinforcement-learning, no text-generation, por lo que las herramientas estandar de inferencia pueden no funcionar directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlephFunk/ludo-omni-01-3050-bundle
- Proyecto LudoJinn: https://huggingface.co/MoralityLabAI/LudoJinn (referenciado en la model card)
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b
- Modelo de embeddings: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
