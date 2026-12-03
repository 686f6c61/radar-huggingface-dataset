# jackzampolin/Inkling-2-Mini-Gents-v2-MLX-4bit

## Resumen

Inkling-2-Mini-Gents-v2-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo jackzampolin/Inkling-2-Mini-Gents-v2, un ajuste fino mediante GRPO on-policy del modelo base thinkingmachines/Inkling-2-Mini. El objetivo del ajuste es especializar el modelo en uso agente de horizonte largo: ingenieria de esquemas y control de acceso (ACP) en DefraDB, flujos de trabajo basados en eventos y construccion de aplicaciones multiagente dentro del runtime real Gents + DefraDB. Con 26.388.559.360 parametros totales y una arquitectura MoE con torre de vision, el modelo cubre tareas de imagen-texto-a-texto y conversacion con tool calling.

Esta version concreta la publica jackzampolin (autor del ajuste original) y esta pensada para ejecutarse en MacBook con 32 GB o mas de memoria unificada. La conversion se hizo directamente desde el checkpoint fusionado NVFP4+MXFP8 mediante mlx-lm, preservando la precision nativa de los expertos enrutados (NVFP4 en capas 0-19, MXFP8 en capas 20-23) y cuantizando atencion, embeddings y lm_head a 4 bits afines con group_size=64. La torre de vision se mantiene en BF16, el router en FP32 y las puertas de mensajes del bucle quedan sin cuantizar, resultando en 5,247 bits por peso y un pico de RAM de aproximadamente 17,4 GB.

La relevancia actual del modelo radica en su enfoque de entrenamiento: dos rondas de GRPO on-policy ejecutadas dentro de sandboxes Docker aislados con DefraDB y Gents embebidos, sin juez LLM, usando recompensas deterministas de estado y aserciones. Esto produce mejoras medibles en suites de evaluacion congeladas (de 88,9% a 90,2% en 460 slots) y reducciones notables de tokens en tareas de workflow e ingenieria de datastore.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de vision (image-text-to-text) |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en atencion, embeddings y lm_head; NVFP4 con escalas globales por experto en capas 0-19; MXFP8 en capas 20-23; vision tower en BF16; router en FP32; loop message gates sin cuantizar; 5,247 bits/peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora una torre de vision, lo que habilita la pipeline image-text-to-text. La version Gents-v2 se entreno en 8 GPUs NVIDIA RTX PRO 6000 Blackwell mediante dos rondas de GRPO on-policy dentro de sandboxes Docker aislados que ejecutaban DefraDB y Gents embebidos. No se empleo un juez LLM: cada recompensa proviene de graders deterministas de estado y aserciones del crate gents-eval. La ronda 1 cubrio 24 pasos GRPO sobre 30 grupos de entrenamiento cualificados (88,9% a 90,4%); la ronda 2, que corresponde a este checkpoint, se inicializo en caliente desde la ronda 1 con logprobs exactos y entreno 12 pasos GRPO sobre 48 grupos frontera verdaderamente on-policy (81,2% de tareas multi-entidad complejas, 88,9% de los tokens), incluyendo 31 flujos de trabajo de proceso de negocio V-Model de ingenieria de sistemas en 6 industrias (aeroespacial, salud/farma, energia/manufactura, cadena de suministro, servicios financieros, infraestructura) junto con composite-apps, workflows, automation-graphs, datastore y l2-agent. Se uso eff_weight=0.20 con clamping no negativo de ventaja en pases y sin relleno de casos al 100%.

La cuantizacion MLX preserva la precision nativa de los expertos enrutados y solo degrada atencion, embeddings y lm_head a 4 bits, lo que mantiene la calidad del conocimiento experto mientras reduce el peso a 17,3 GB de repositorio y un pico de RAM de aproximadamente 17,4 GB. El modelo reporta 45,75 tok/s nativos en Apple Silicon. La innovacion principal no es arquitectonica sino de entrenamiento: el ciclo de RL se ejecuta contra el runtime real de produccion (Gents + DefraDB), de modo que las recompensas reflejan estados verificables del sistema y no juicios subjetivos.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte de imagenes (pipeline image-text-to-text).
- Razonamiento agente de horizonte largo con modo de razonamiento de alta intensidad (reasoning_effort="high").
- Tool calling y function calling integrados en el runtime Gents.
- Ingenieria de esquemas DefraDB y control de acceso (ACP) con roles.
- Construccion de flujos de trabajo basados en eventos y grafos de automatizacion.
- Desarrollo de aplicaciones multiagente y aplicaciones compuestas full-stack.
- Recuperacion de contexto y configuracion de agentes de nivel 2 (l2-agent) con alcance de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ingenieria de esquemas DefraDB: el modelo puede disenar esquemas de tres colecciones con roles ACP para un escritorio de triaje de soporte, como muestra el ejemplo de quickstart; es adecuado porque fue entrenado especificamente en esta tarea con recompensas de estado verificables.
- Construccion de aplicaciones compuestas full-stack: la suite engineer-composite-apps paso de 56% a 72%, por lo que el modelo puede generar y ensamblar aplicaciones multiagente completas dentro de Gents, reduciendo el trabajo manual de integracion.
- Flujos de trabajo de procesos de negocio V-Model: con 31 workflows de 6 industrias en el entrenamiento, el modelo puede modelar procesos de ingenieria de sistemas (aeroespacial, salud, energia, cadena de suministro, servicios financieros, infraestructura) con pasos multi-entidad y verificaciones deterministas.
- Recuperacion de contexto en agentes: la suite engineer-context alcanzo 100% (16/16), lo que lo hace apto para agentes que deben recuperar y reconstruir contexto tras interrupciones o cambios de estado en el runtime.
- Configuracion de agentes y alcance de herramientas (l2-agent): con 92% (22/24), sirve para generar configuraciones de agentes con permisos y herramientas correctamente delimitadas, reduciendo riesgos de sobreprivilegio.
- Automatizacion de grafos y workflows con eficiencia de tokens: en engineer-workflows paso de 354k a 194k tokens (-45%) manteniendo 16/16, ideal para pipelines de automatizacion donde el coste por token es critico.
- Atencion al cliente automatizada con soporte de imagen: al ser image-text-to-text y conversacional, puede gestionar conversaciones multi-turno con capturas o documentos adjuntos en un escritorio de triaje, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

Resultados sobre la suite congelada hardened-v2 (460 slots de validacion y held-out, 0 errores de infraestructura), comparando el modelo base stock con el ajuste Gents-v2 (del que esta version MLX 4-bit es una cuantizacion):

| Suite | Stock Inkling-2-Mini | Inkling-2-Mini-Gents-v2 | Delta |
|---|---:|---:|---:|
| Todas las 21 suites (460 slots) | 409/460 (88,9%) | 415/460 (90,2%) | +1,3 pp |
| engineer-composite-apps (Tier 3 full-stack) | 18/32 (56%) | 23/32 (72%) | +16 pp |
| engineer-context (recuperacion de contexto) | 12/16 (75%) | 16/16 (100%) | +25 pp |
| l2-agent (config de agente y alcance de herramientas) | 19/24 (79%) | 22/24 (92%) | +13 pp |
| engineer-workflows (workflows multi-paso) | 15/16 (354k tok) | 16/16 (194k tok) | +6 pp, -45% tok |
| engineer-datastore (esquemas DefraDB y ACP) | 27/32 (1.774k tok) | 28/32 (1.345k tok) | +4 pp, -24% tok |

Resultados adicionales en Tier 4 Unseen Capstone: en Ember Isles, 11/12 en 2 de 3 intentos con 24,3M tokens de media frente a 106,3M y timeouts de 90 minutos del stock (4,4 veces mas eficiente); en Helpdesk, 14/14 pases y 12/14 con un 37% menos de tokens que el stock. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 17,4 GB de pico en inferencia MLX 4-bit; se recomienda MacBook con 32 GB o mas de memoria unificada Apple Silicon.
- GPU: Apple Silicon (M-series) exclusivamente para esta build MLX; el entrenamiento original uso 8x NVIDIA RTX PRO 6000 Blackwell.
- Cabe en GPU consumer Apple Silicon de 32 GB o mas; no esta pensado para GPUs NVIDIA consumer en este formato.
- Despliegue: mlx-lm (requiere la rama del PR ml-explore/mlx-lm#2086), servidor compatible con OpenAI mediante mlx_lm.server en el puerto 8080, y CLI con mlx_lm.generate.
- Rendimiento: 45,75 tok/s nativos verificados en Apple Silicon.
- Parametros de muestreo recomendados: temperature=1.0, top_p=1.0, reasoning_effort="high".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gents-v2-MLX-4bit | 26,4B | no disponible | 90,2% en hardened-v2 (460 slots) | Apache 2.0 | Hugging Face, MLX |
| jackzampolin/Inkling-2-Mini-Gents-v2 (padre, sin cuantizar) | 26,4B | no disponible | 90,2% en hardened-v2 | Apache 2.0 | Hugging Face, safetensors NVFP4+MXFP8 |
| thinkingmachines/Inkling-2-Mini (stock) | no disponible | no disponible | 88,9% en hardened-v2 | Apache 2.0 | Hugging Face |
| mlx-community/Inkling-2-Mini-4bit | no disponible | no disponible | no disponible | no disponible | Hugging Face, MLX |

La comparativa se limita a la familia Inkling-2-Mini porque no se dispone de datos de benchmarks estandar que permitan contrastar con modelos de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; los benchmarks miden tareas de agente con graders deterministas, no fidelidad factual general.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base thinkingmachines/Inkling-2-Mini; conviene verificar los terminos del modelo base y del ajuste padre.
- Dependencia de una rama no fusionada de mlx-lm (PR #2086): la instalacion requiere git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2086/head, lo que puede romper la reproducibilidad si el PR cambia.
- La cuantizacion 4-bit degrada atencion, embeddings y lm_head; los expertos conservan su precision nativa, pero no se han publicado evaluaciones de la version MLX 4-bit frente al checkpoint sin cuantizar.
- Especializacion estrecha: el ajuste esta orientado a Gents/DefraDB y tareas de ingenieria de agentes; su rendimiento en dominios generales no esta documentado.
- Uso en produccion: requiere el runtime Gents + DefraDB para aprovechar las capacidades de tool calling y estados verificables; fuera de ese entorno las ventajas del ajuste pueden no materializarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackzampolin/Inkling-2-Mini-Gents-v2-MLX-4bit
- Modelo padre (ajuste Gents-v2): https://huggingface.co/jackzampolin/Inkling-2-Mini-Gents-v2
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Gents: https://github.com/gents-ai/gents
- Repositorio DefraDB: https://github.com/sourcenetwork/defradb.rs
- PR de mlx-lm para la conversion: https://github.com/ml-explore/mlx-lm/pull/2086
- Suite de evaluacion hardened-v2: https://github.com/gents-ai/gents/tree/a5aa4a0106/crates/gents/tests/fixtures/configurator_evals
- Crate gents-eval: https://github.com/gents-ai/gents/tree/a5aa4a0106/crates/gents-eval
- Build MLX de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
