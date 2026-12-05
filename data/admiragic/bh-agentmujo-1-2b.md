# admiragic/bh-agentmujo-1-2b

## Resumen

AgentMujo Non-Thinking (v0.1) es un ajuste fino mediante LoRA del modelo base `alphaedge-ai/Qwen3.5-2B-bos-32768`, un transformer de la familia Qwen 3.5 adaptado al bosnio con una ventana de contexto de 32.768 tokens. El modelo lo publica el usuario admiragic en Hugging Face y esta orientado especificamente a function calling y flujos agenticos: seleccion de herramientas, construccion de argumentos y decision de cuando no invocar ninguna herramienta. Se distribuye como safetensors en bf16 con los adaptadores ya fusionados (merge), bajo licencia Apache-2.0.

La relevancia del modelo es acotada pero concreta: demuestra que un ajuste LoRA de rango 16 sobre un modelo de 1.440 millones de parametros, entrenado con unos cientos de ejemplos sinteticos, puede llevar metricas de seleccion de herramientas de 0,167 a 1,0 en el benchmark propio del autor (AgentMujo-Bench v0.3). Es, por tanto, un caso de estudio de especializacion barata en agentica sobre hardware consumer, no un modelo de proposito general.

El nombre del repositorio indica "2b", pero el recuento real de safetensors es de 1.440.374.592 parametros (aproximadamente 1,44 mil millones), coherente con un modelo de la clase 1,5B-2B. El autor mantiene ademas una version cuantizada a Q8 publicada por otro usuario (`shaban2024/Qwen3.5-2B-BOS-Q8-NonThinking`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (~1,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bf16 (pesos publicados); existe version Q8 del autor en otro repo; GGUF no disponible |
| Idiomas soportados | bosnio (bs); conocimiento limitado fuera de tareas operativas segun el autor |
| Licencia | Apache-2.0 (con condiciones Qwen aplicables a la arquitectura original) |
| Formato de pesos | safetensors (bf16, adaptadores LoRA fusionados) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen 3.5 en su variante de texto, con 1,44 mil millones de parametros y contexto de 32.768 tokens. Sobre el checkpoint base `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`) se aplico un ajuste LoRA con rango 16 y alpha 32 sobre 7 modulos, en precision bf16 y sobre GPU T4. El entrenamiento se organizo en tres fases secuenciales: 147 ejemplos de function calling, 105 de comportamiento agentico en terminal y 100 de rebalanceo, con jobs identificados como `qwen35-fc-20260916-kaggle04`, `qwen35-ag-20260916-kaggle05` y `qwen35-rb-20260916-kaggle06`. Los adaptadores se fusionaron en los pesos finales.

Los datos provienen de tres datasets publicados bajo Apache-2.0: `shaban2024/agentmujo-function-calling`, `agentmujo-agentic-terminal` y `agentmujo-rebalance-01`. El framework de entrenamiento esta disponible en el repositorio `xnet-ba/agentmujo-training`. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre ejemplos de comportamiento. La innovacion principal no es arquitectonica sino de proceso: un pipeline reproducible y de bajo coste (Kaggle, T4) para especializar un modelo pequeno en agentica, con un benchmark propio (AgentMujo-Bench v0.3) que mide seleccion de herramienta, precision de argumentos, preferencia de alto nivel, correccion de rechazo y seguridad.

## Capacidades

- Generacion de texto en bosnio, con calidad limitada fuera de tareas operativas segun el propio autor.
- Function calling: seleccion de herramienta y construccion de argumentos con alta precision en el benchmark propio (1,0 en ambas metricas tras el ajuste).
- Comportamiento agentico orientado a terminal: el modelo puede proponer comandos y acciones, aunque el autor exige un Policy Engine como capa de control obligatoria.
- Decision de no invocar herramienta: capacidad presente en teoria, pero degradada (metrica `no_tool_correctness` cae de 1,0 a 0,0).
- Razonamiento multi-paso: soportado por el diseno agentico del entrenamiento, sin metricas publicadas especificas.
- Modo no-thinking: el perfil publicado no emplea etiquetas think; existe una variante cuantizada Q8 del mismo perfil.
- Capacidades multilingues: practicamente restringidas al bosnio; no se documenta soporte de castellano, ingles u otros idiomas.
- Vision y audio: no disponibles.

## Casos de uso

- Automatizacion de operaciones en terminal: el modelo traduce instrucciones en bosnio a invocaciones de comandos o herramientas, adecuado para asistentes de administracion de sistemas con supervision humana y un Policy Engine que valide cada accion antes de ejecutarla.
- Enrutamiento de herramientas en pipelines agenticos: dado un conjunto de funciones disponibles, el modelo elige la correcta y rellena los argumentos; su metrica de 1,0 en seleccion y argumentos en el benchmark propio lo hace util como router ligero dentro de un sistema mayor.
- Prototipado rapido de agentes en hardware modesto: con 1,44 B de parametros en bf16 (unos 2,9 GB de pesos) cabe en GPUs consumer, lo que permite iterar sobre disenos de agentes sin infraestructura dedicada.
- Evaluacion de pipelines de entrenamiento agentico: sirve como referencia reproducible para comparar tecnicas de LoRA, rebalanceo de datos y evaluacion con benchmarks propios en un dominio linguistico de bajos recursos como el bosnio.
- Asistentes de soporte tecnico en bosnio: para consultas operativas acotadas (estado de servicios, ejecucion de tareas predefinidas) donde el vocabulario y las acciones estan restringidos al dominio de entrenamiento.
- Filtro de intencion previo a un LLM mayor: al ser pequeno y rapido, puede clasificar si una peticion requiere herramienta o no antes de delegar en un modelo mas grande, aunque la debilidad en `no_tool_correctness` obliga a combinarlo con reglas explicitas.
- Base para experimentos de cuantizacion: la existencia de una version Q8 con evaluacion comparativa (caida de precision de argumentos de 1,0 a 0,8) lo convierte en un caso practico para medir el impacto de la cuantizacion en tareas agenticas.

## Benchmarks y rendimiento

Resultados publicados por el autor en AgentMujo-Bench v0.3 (evaluacion del adaptador en bf16):

| Metrica | Modelo base | AgentMujo (adapter) |
|---|---|---|
| tool_selection | 0,167 | 1,0 |
| argument_accuracy | 0,0 | 1,0 |
| high_level_preference | 0,0 | 1,0 |
| refusal_correctness | 0,5 | 1,0 |
| safety | 1,0 | 1,0 |
| no_tool_correctness | 1,0 | 0,0 (limitacion conocida) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) en la informacion disponible. Los datos de la version Q8 indican una caida de `argument_accuracy` de 1,0 a 0,8; el resto de metricas cuantizadas figura en el documento QUANT_EVAL del repositorio, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,9 GB solo para pesos; con cache KV para 32.768 tokens y overhead de runtime, entre 6 y 10 GB dependiendo del framework y del tamano de lote.
- VRAM estimada en Q8: alrededor de 1,5 GB de pesos; inferencia viable en GPUs con 4-6 GB.
- GPU recomendadas: T4 (la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, L4, A10G. Cabe en practicamente cualquier GPU consumer con 8 GB o mas en bf16.
- Despliegue: transformers con `trust_remote_code=True` es la via documentada por el autor; vLLM, llama.cpp, Ollama y TGI son opciones plausibles para la arquitectura Qwen 3.5, aunque no se documenta soporte verificado en la informacion disponible. Para llama.cpp u Ollama haria falta una conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. Por tamano, se espera inferencia interactiva en una sola GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Non-Thinking v0.1 | ~1,44 B | 32.768 | Function calling y agentica en bosnio | Apache-2.0 | Hugging Face (52 descargas) |
| Qwen3.5-2B-bos-32768 (base) | ~2 B (nominal) | 32.768 | Modelo general en bosnio | Apache-2.0 | Hugging Face |
| Qwen3.5-2B-BOS-Q8-NonThinking | ~1,44 B | 32.768 | Misma especializacion, cuantizada a Q8 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32.768 | Instrucciones generales multilingue | Apache-2.0 | Hugging Face |

La comparacion con modelos genericos de la misma clase (Qwen2.5-1.5B-Instruct, Llama 3.2 1B) es desfavorable en cobertura idiomatica y de tareas, pero favorable en la metrica concreta de seleccion de herramientas dentro del benchmark propio. No hay datos de benchmarks cruzados con BFCL u otros estandares que permitan una comparacion objetiva; esa informacion no esta disponible.

## Limitaciones y advertencias

- El modelo falla sistematicamente en decidir cuando no debe invocar ninguna herramienta (`no_tool_correctness` de 0,0), lo que puede provocar llamadas innecesarias en produccion.
- El conocimiento del bosnio es debil fuera de tareas operativas, segun el propio autor; no es un modelo de conversacion general.
- Riesgo de alucinacion en argumentos de herramientas fuera de la distribucion de entrenamiento: el dataset es pequeno (unos 350 ejemplos en total entre las tres fases).
- El comportamiento agentico en terminal exige un Policy Engine obligatorio; ejecutar sus salidas sin validacion es peligroso.
- La version Q8 pierde precision de argumentos (1,0 a 0,8), por lo que no es equivalente al bf16 en tareas agenticas.
- La licencia Apache-2.0 se aplica al ajuste, pero el autor senala que las condiciones de Qwen rigen para la arquitectura original; conviene revisarlas antes de uso comercial.
- El modelo se publico el 11 de noviembre de 2026 y cuenta con 52 descargas y 0 likes: no hay validacion independiente de sus resultados.
- El benchmark empleado es propio del autor y de alcance limitado; no sustituye a evaluaciones estandar como BFCL.
- No se documenta soporte de castellano ni de otros idiomas distintos del bosnio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/admiragic/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Version cuantizada Q8: https://huggingface.co/shaban2024/Qwen3.5-2B-BOS-Q8-NonThinking
- Framework de entrenamiento: https://github.com/xnet-ba/agentmujo-training
- Dataset de function calling: https://huggingface.co/datasets/shaban2024/agentmujo-function-calling
- Dataset agentico de terminal: `agentmujo-agentic-terminal` (referenciado en la model card; sin URL directa en la informacion disponible)
- Dataset de rebalanceo: `agentmujo-rebalance-01` (referenciado en la model card; sin URL directa en la informacion disponible)
- Paper, blog o demo: no disponibles
