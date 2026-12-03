# FineEnvs/DesignWorld-35B-RL

## Resumen

DesignWorld-35B-RL es un modelo multimodal de tipo image-text-to-text especializado en computer use y automatizacion de interfaces graficas, concretamente en la recreacion de disenos graficos dentro de editores de diseno reales a partir de capturas de pantalla. Lo desarrolla el equipo FineEnvs de Hugging Face en colaboracion con Perpetual Research, y se distribuye bajo licencia Apache 2.0. El modelo parte de Qwen3.6-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, contexto de 262k tokens) y se obtiene mediante un fine-tune completo (DesignWorld-35B-SFT) seguido de 60 actualizaciones de GRPO con TRL y vLLM colocados.

El problema que aborda es la brecha entre los modelos generalistas y las tareas de operacion de software de escritorio: un agente debe observar la pantalla, decidir acciones de raton y teclado, y reconstruir un diseno de referencia en la aplicacion nativa, cuyo fichero final se evalua de forma determinista por capas. El modelo demuestra que el aprendizaje por refuerzo en entornos replicados en navegador transfiere a aplicaciones reales, con una mejora de +5.3 puntos (IC 95% +3.0 a +7.9) sobre el modelo SFT en 8 apps reales.

Es relevante ahora porque publica junto al modelo un ecosistema abierto: entornos RL sobre OpenEnv, el benchmark DesignWorld-Bench (420 tareas), el dataset DesignWorld-SFT (16.140 trayectorias verificadas, unas 1.170 horas) y el codigo de entrenamiento, lo que permite reproducir y extender el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35.107.181.936 (35B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262k tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 16 shards) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, con ventana de contexto de 262k tokens y capacidad multimodal de entrada (imagenes y texto). La salida es conversacional y esta orientada a la emision de acciones de raton y teclado sobre la interfaz observada.

El entrenamiento tiene dos fases. Primero, un fine-tune completo sobre DesignWorld-35B-SFT, entrenado con 16.140 trayectorias verificadas del dataset DesignWorld-SFT (unas 1.170 horas de interaccion), con el modo thinking desactivado. Despues, 60 actualizaciones de GRPO con TRL y generacion vLLM colocada, sobre 48 disenos faciles y medios jugados exclusivamente en las 6 replicas de navegador de los entornos. Cada actualizacion usa 128 rollouts (8 disenos, uno por GPU en 8 GPUs, por 16 rollouts cada uno). El adaptador es un LoRA de r=32, alpha=32 en fp32 aplicado a las proyecciones de atencion, atencion lineal y MLP denso/compartido de expertos, con learning rate 1e-4; el LoRA se fusiona en los pesos del modelo SFT y se publica el modelo completo en bf16.

## Capacidades

- Generacion de acciones de computer use: interpreta capturas de pantalla y emite movimientos de raton y pulsaciones de teclado sobre la GUI.
- Recreacion de disenos graficos en editores: reconstruye un diseno de referencia en un documento vacio de la aplicacion, trabajando solo con screenshots.
- Razonamiento multi-paso sobre historial visual: mantiene un historial de hasta 200 capturas de pantalla durante un episodio.
- Entrada multimodal image-text-to-text (pipeline oficial del modelo).
- Capacidad de transferencia de entornos replicados a aplicaciones reales de diseno.
- Modo thinking desactivado en el entrenamiento y la evaluacion publicados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Automatizacion de edicion grafica por lotes: el modelo recibe un diseno de referencia y un documento vacio en un editor y reconstruye el diseno capa por capa, lo que permite generar variantes de plantillas a escala sin intervencion manual.
- Migracion de disenos entre aplicaciones: dado que opera sobre la GUI y no sobre APIs, puede reproducir un diseno en distintas herramientas de diseno (Inkscape, Penpot u otras de las 14 evaluadas) a partir de la misma referencia visual.
- Generacion de datos de entrenamiento para agentes GUI: las trayectorias verificadas que produce el modelo pueden servir como datos de imitacion para entrenar agentes mas pequenos o especializados.
- Evaluacion de agentes de computer use en CI: el modelo y el benchmark DesignWorld-Bench permiten montar un pipeline de evaluacion determinista por capas para medir regresiones de agentes antes de desplegarlos.
- Asistencia a disenadores en tareas repetitivas: reconstruccion de maquetas, aplicacion de estilos consistentes o replicacion de componentes en documentos nuevos a partir de una captura.
- Investigacion en RL para agentes: el pipeline GRPO con vLLM colocado y entornos OpenEnv sirve de base reproducible para experimentar con recompensas deterministas sobre ficheros nativos.
- Auditoria de interfaces: el agente puede recorrer una aplicacion y verificar visualmente el estado de la UI comparandolo con un diseno de referencia.

## Benchmarks y rendimiento

| DesignWorld-Bench (420 tareas) | Puntuacion media |
|---|---:|
| Qwen3.6-35B-A3B (base) | 4.1 |
| DesignWorld-35B-SFT | 35.6 |
| DesignWorld-35B-RL (este modelo) | 41.7 |

Protocolo: DesignWorld-Bench, 30 disenos reservados por 14 apps = 420 tareas; historial de 200 capturas, hasta 30 minutos por intento, thinking desactivado, una ejecucion de evaluacion por modelo. Ademas, el RL en replicas de navegador mejoro +5.3 puntos (IC 95% +3.0 a +7.9) sobre el SFT en 8 apps reales con 30 disenos reservados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 70 GB solo para pesos, mas cache KV para contexto de hasta 262k tokens; en la practica requiere multiples GPU o cuantizacion.
- GPU recomendadas: H100 80GB, A100 80GB; para bf16 completo se necesitan al menos 2 GPU de 80GB o configuraciones multi-GPU.
- Cabe en GPU consumer: no en bf16; no se dispone de datos publicados sobre cuantizaciones GGUF o AWQ para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en entrenamiento con generacion colocada); llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DesignWorld-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DesignWorld-35B-RL | 35B totales / 3B activos | 262k | 41.7 | Apache 2.0 | Hugging Face |
| DesignWorld-35B-SFT | 35B totales / 3B activos | 262k | 35.6 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | 262k | 4.1 | no disponible en la informacion | Hugging Face |
| Modelos frontera (sin identificar) | no disponible | no disponible | ver leaderboard del blog | no disponible | evaluacion en DesignWorld-Bench |

La model card menciona una comparativa con modelos frontera en modo de bajo esfuerzo de razonamiento y con el mismo historial de 200 capturas en el leaderboard del blog, pero no detalla nombres ni puntuaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta documentado.
- Dominio estrecho: entrenado y evaluado en tareas de recreacion de disenos graficos; su utilidad fuera de computer use en editores no esta validada.
- Thinking desactivado: el modelo se entrena y evalua sin modo de razonamiento explicito, lo que puede limitar tareas que requieran planificacion larga.
- Transferencia parcial: el RL se hizo solo en 6 replicas de navegador; 6 de las 14 apps reales no estan disponibles abiertamente y su evaluacion alojada se licencia aparte.
- Riesgo de alucinacion visual y de acciones erroneas sobre la GUI: no se documentan tasas de fallo por accion.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial del modelo, pero el acceso a las 6 apps reales restantes, la evaluacion alojada y las trayectorias adicionales requiere contacto comercial con Perpetual Research / Vibemotion.
- Coste de despliegue elevado: 70 GB de pesos en bf16 y contexto de 262k implican infraestructura multi-GPU para produccion.
- Datos de cuantizacion y de latencia no publicados, lo que complica la planificacion de costes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FineEnvs/DesignWorld-35B-RL
- Modelo SFT: https://huggingface.co/FineEnvs/DesignWorld-35B-SFT
- Blog: https://perpetualresearch.si/designworld/
- Coleccion: https://huggingface.co/collections/FineEnvs/designworld-6b0d2eaea75522cac763304d
- Entorno: https://huggingface.co/spaces/FineEnvs/designworld-env
- Benchmark: https://huggingface.co/datasets/perpetual-research/designworld-bench
- Dataset SFT: https://huggingface.co/datasets/perpetual-research/designworld-sft
- Explorer: https://huggingface.co/spaces/FineEnvs/designworld-explorer
- Task pack: https://huggingface.co/datasets/FineEnvs/designworld-tasks
- Codigo: https://github.com/adithya-s-k/FineEnvs/tree/main/10-design-world
- Leaderboard: https://perpetualresearch.si/designworld/#leaderboard
- Contacto comercial: founders@vibemotion.ai
