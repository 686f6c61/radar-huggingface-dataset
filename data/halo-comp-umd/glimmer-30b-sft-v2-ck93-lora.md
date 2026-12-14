# halo-comp-umd/glimmer-30b-sft-v2-ck93-lora

## Resumen

Glimmer 30B SFT v2 ck93 LoRA es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base multimodal Muse-Glimmer-30B, desarrollado por el equipo halo-comp-umd para la White Circle Halo Competition (pista ft-meta). El adaptador se entrena sobre trazas de agente en un entorno de programacion de videojuegos tipo dungeon, es decir, el modelo aprende a resolver tareas de generacion de codigo dentro de un bucle de agente con herramientas y entorno aislado.

Tecnicamente se trata de un adaptador de rango 16 con alpha 32 aplicado a las proyecciones de atencion y MLP del modelo de lenguaje, lo que supone un coste de almacenamiento minimo (0,2 GB) frente a los pesos completos del modelo base de 30B parametros. La relevancia practica esta en el salto de rendimiento reportado: el modelo base resuelve el 8,0% de las tareas de evaluacion retenidas, mientras que el checkpoint 93 del SFT alcanza el 39,7%, casi cinco veces mas.

El adaptador se publica con licencia Apache 2.0 y se integra directamente con la libreria PEFT, lo que permite cargarlo sobre el modelo base del Hub y fusionarlo para servir un modelo plano. No se dispone de informacion publica sobre la arquitectura interna, la longitud de contexto o los idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (r 16, alpha 32) sobre transformer multimodal Muse-Glimmer-30B; arquitectura interna del base no disponible |
| Parametros totales | modelo base de 30B; tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion y de las capas MLP del modelo de lenguaje del base Muse-Glimmer-30B. El base es un modelo multimodal (la model card emplea `AutoModelForMultimodalLM` y `AutoProcessor`), aunque no se detalla en la informacion disponible su arquitectura interna, su ventana de contexto ni el volumen de datos con el que fue preentrenado.

El entrenamiento consiste en un ajuste supervisado (SFT) sobre trazas de agente recogidas en el entorno de programacion de videojuegos tipo dungeon, usando el framework Halo del organizador de la competicion. Se trata del checkpoint 93 de la ejecucion sft-v2. La evaluacion se realizo sobre 100 tareas retenidas (50 monstruos y 50 armas nuevos), con una rollout por tarea y semillas 0, 1 y 2, en 2x H200 y con sandbox landlock. No se especifica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo en el contexto de un entorno de juego tipo dungeon: el adaptador esta especializado en producir codigo que resuelve tareas del entorno de la competicion.
- Razonamiento de agente multi-paso: el entrenamiento se basa en trazas de agente, por lo que el modelo aprende a encadenar acciones dentro de un bucle con herramientas.
- Capacidades multimodales heredadas del base Muse-Glimmer-30B, segun indica el uso de `AutoModelForMultimodalLM` y `AutoProcessor` en la model card; el alcance concreto no esta detallado.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo para entornos de juego: el adaptador produce soluciones de codigo para tareas tipo dungeon, lo que lo hace adecuado para prototipar mecanicas de juego o sistemas de misiones generadas por el modelo.
- Agentes autonomos en sandbox: al haberse entrenado sobre trazas de agente con sandbox landlock, encaja en pipelines donde el modelo ejecuta acciones en un entorno aislado y recibe retroalimentacion.
- Investigacion en fine-tuning con LoRA: sirve como referencia reproducible de un SFT sobre un base de 30B con PEFT, util para estudiar el efecto del ajuste en tareas de codigo.
- Evaluacion comparativa de checkpoints: el checkpoint 93 y su variante con GRPO (checkpoint 22) permiten analizar como evoluciona el rendimiento con el entrenamiento y el RL en la misma tarea.
- Despliegue ligero sobre el base: al ser un adaptador de 0,2 GB, permite servir el modelo fusionado con `merge_and_unload` en infraestructura existente sin duplicar el coste de almacenamiento del base.
- Reproduccion de competiciones de agentes: el adaptador documenta el flujo completo (entrenamiento, evaluacion con semillas y sandbox) y sirve como punto de partida para participantes en la White Circle Halo Competition.

## Benchmarks y rendimiento

Evaluacion retenida de 100 tareas de dungeon (50 monstruos y 50 armas nuevos, 1 rollout por tarea, semillas 0/1/2, 2x H200, sandbox landlock):

| Modelo | Tasa de resolucion |
|---|---|
| Muse Glimmer 30B (base) | 8,0% |
| SFT checkpoint 93 (este adaptador) | 39,7% |
| SFT + GRPO checkpoint 22 | 36,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base de 30B y de la cuantizacion elegida.
- GPU recomendadas: la evaluacion se realizo en 2x H200; no se detallan otros perfiles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`), tal como indica la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer 30B SFT v2 ck93 LoRA | base de 30B + adaptador LoRA | no disponible | 39,7% en 100 tareas de dungeon | Apache 2.0 | Hugging Face |
| Glimmer 30B SFT + GRPO ck22 | base de 30B + adaptador LoRA | no disponible | 36,0% en la misma evaluacion | no disponible | no disponible |
| Muse-Glimmer-30B (base) | 30B | no disponible | 8,0% en la misma evaluacion | no disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente sobre trazas de agente del entorno dungeon de la competicion; su rendimiento fuera de ese dominio no esta evaluado.
- Rendimiento absoluto limitado: resuelve el 39,7% de las tareas retenidas, por lo que mas de la mitad de las tareas quedan sin resolver en la evaluacion reportada.
- Sin datos sobre sesgos, alucinacion o comportamiento multilingue: no disponibles en la informacion proporcionada.
- Dependencia del base: requiere cargar Muse-Glimmer-30B con la revision `1297fd7dfeac4598948a5d15886968435c81c2b7`; cambios en el base pueden romper la compatibilidad del adaptador.
- Licencia: Apache 2.0 para el adaptador; la licencia del modelo base no se detalla en la informacion disponible y debe verificarse antes de un uso comercial.
- Sin adopcion publica: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.
- Reproducibilidad de la evaluacion: los resultados se obtuvieron con una sola rollout por tarea y tres semillas, lo que limita la precision estadistica de la tasa reportada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-ck93-lora
- Copia fusionada: halo-comp-umd/glimmer-30b-sft-v2-merged (referenciada en la model card, sin URL verificada)
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card, sin URL verificada)
- Framework de entrenamiento Halo: https://github.com/whitecircle/halo
