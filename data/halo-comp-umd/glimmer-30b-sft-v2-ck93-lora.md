# halo-comp-umd/glimmer-30b-sft-v2-ck93-lora

## Resumen

`glimmer-30b-sft-v2-ck93-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `halo-comp-umd` sobre el modelo base `meta-models/Muse-Glimmer-30B`, un modelo multimodal de 30.000 millones de parametros. El adaptador se entrena para trazar tareas de agente en un entorno de programacion de videojuegos tipo "dungeon" y se distribuye como checkpoint 93 de una campana de competicion (White Circle Halo Competition, track ft-meta), entrenada con la herramienta Halo.

El problema que aborda es la brecha de rendimiento del modelo base en tareas de resolucion de problemas de codigo con interaccion de agente: segun la model card, el modelo base resuelve el 8,0 % de las tareas de evaluacion, mientras que el adaptador SFT ck93 alcanza el 39,7 %. Se trata, por tanto, de una pieza de investigacion orientada a demostrar la eficacia del ajuste fino con LoRA (r=16, alpha=32) sobre las proyecciones de atencion y MLP del modelo de lenguaje.

El adaptador ocupa 0,2 GB en el repositorio y se carga directamente sobre el modelo base en Hugging Face. La licencia declarada es Apache 2.0. No se dispone de informacion sobre arquitectura interna del modelo base, idiomas soportados ni capacidades detalladas mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32) sobre proyecciones de atencion y MLP del modelo de lenguaje; arquitectura del modelo base no disponible |
| Parametros totales | No disponible para el adaptador; modelo base de 30B (30.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Libreria | peft |
| Modelo base | `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion y MLP del modelo de lenguaje del backbone `Muse-Glimmer-30B`. El modelo base es multimodal (se carga con `AutoModelForMultimodalLM` y `AutoProcessor`) y tiene 30.000 millones de parametros, aunque la model card no detalla su arquitectura interna (transformer, MoE, hibrido, etc.).

El entrenamiento consistio en SFT supervisado sobre trazas de agente del entorno de programacion de videojuegos "dungeon", realizado con la herramienta Halo para la White Circle Halo Competition (track ft-meta). No se indica el numero de tokens de entrenamiento ni la composicion del dataset. Existe tambien una variante posterior con refuerzo (SFT + GRPO ck22) y una copia fusionada del adaptador (`halo-comp-umd/glimmer-30b-sft-v2-merged`). El adaptador puede fusionarse con `merge_and_unload()` para obtener un modelo plano.

## Capacidades

- Generacion de codigo en el dominio de programacion de videojuegos (entorno dungeon).
- Trazas de agente multi-paso para resolver tareas de codigo interactivo.
- Capacidad multimodal heredada del modelo base (el adaptador se carga con `AutoModelForMultimodalLM` y `AutoProcessor`), aunque no se detallan modalidades concretas.
- Integracion directa con el ecosistema Hugging Face Transformers + PEFT.
- No se documenta soporte especifico de tool calling, function calling, modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Evaluacion de investigacion en agentes de codigo: el adaptador sirve como referencia reproducible para medir el efecto del SFT sobre un modelo base de 30B en tareas de resolucion de problemas de programacion, con una mejora documentada de 8,0 % a 39,7 % en el conjunto de evaluacion.
- Programacion de mecanicas de juego en entornos tipo dungeon: el modelo puede generar y depurar codigo para monstruos y armas nuevos, que es precisamente la tarea sobre la que se entreno y evaluo.
- Generacion de trazas de agente para imitacion: las trazas producidas pueden usarse como datos de entrenamiento para otros adaptadores o para destilar comportamiento en modelos menores.
- Prototipado de pipelines de RL sobre agentes de codigo: la variante SFT + GRPO ck22 muestra la ruta para combinar SFT con refuerzo, y el adaptador SFT ck93 puede servir como inicializacion.
- Investigacion en eficiencia de ajuste fino: el adaptador (0,2 GB, r=16) permite estudiar el impacto de LoRA sobre un modelo de 30B sin necesidad de reentrenar el backbone completo.
- Comparacion de checkpoints en una campana de competicion: util para analizar la curva de aprendizaje entre checkpoints (ck93 frente a ck22 con GRPO) y validar configuraciones de evaluacion con semillas multiples.

## Benchmarks y rendimiento

Evaluacion held-out sobre 100 tareas dungeon (50 monstruos nuevos, 50 armas nuevas), 1 rollout por tarea, semillas 0, 1 y 2, sobre 2x H200 con sandbox landlock. Tasa de resolucion media de las 3 semillas (tareas resueltas por semilla entre parentesis):

| Modelo | Monstruos nuevos (50) | Armas nuevas (50) | Global (100) |
|---|---|---|---|
| Base Muse Glimmer 30B | 0,0 % (0 / 0 / 0) | 16,0 % (10 / 5 / 9) | 8,0 % (10 / 5 / 9) |
| SFT ck93 | 45,3 % (21 / 23 / 24) | 34,0 % (12 / 20 / 19) | 39,7 % (33 / 43 / 43) |
| SFT + GRPO ck22 | 39,3 % (21 / 19 / 19) | 32,7 % (17 / 16 / 16) | 36,0 % (38 / 35 / 35) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 30B debe cargarse ademas en precision bfloat16 (la model card usa `dtype=torch.bfloat16`), lo que implica del orden de 60 GB de VRAM solo para los pesos del backbone, mas overhead de activaciones y contexto.
- La evaluacion publicada se realizo sobre 2x H200 con sandbox landlock, lo que sugiere un despliegue multi-GPU para inferencia de agente con contexto largo.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en bfloat16 sin cuantizacion; no se documentan opciones de cuantizacion del backbone.
- Opciones de despliegue: Transformers + PEFT (carga directa del adaptador), fusion con `merge_and_unload()` para servir como modelo plano; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea dungeon (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Muse Glimmer 30B | 30B | No disponible | 8,0 % | No disponible | Hugging Face (meta-models) |
| SFT ck93 (este adaptador) | 30B base + LoRA r=16 | No disponible | 39,7 % | Apache 2.0 | Hugging Face |
| SFT + GRPO ck22 | 30B base + LoRA | No disponible | 36,0 % | Apache 2.0 | Hugging Face (mismo autor) |
| SFT v2 merged | 30B (fusionado) | No disponible | No disponible | Apache 2.0 | Hugging Face (`halo-comp-umd/glimmer-30b-sft-v2-merged`) |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: el adaptador esta entrenado exclusivamente sobre trazas de agente del entorno dungeon y su rendimiento fuera de ese dominio no esta documentado.
- El modelo base resuelve el 0 % de las tareas de monstruos nuevos; el adaptador mejora hasta el 45,3 %, pero aun falla mas de la mitad de las tareas.
- Riesgo de alucinacion no evaluado en la model card.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 se declara para el adaptador; las condiciones del modelo base `meta-models/Muse-Glimmer-30B` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Requiere cargar el backbone de 30B completo (del orden de 60 GB en bfloat16), lo que limita su despliegue a infraestructura multi-GPU o servidores con VRAM elevada.
- El adaptador depende de una revision concreta del modelo base (`1297fd7dfeac4598948a5d15886968435c81c2b7`); usar otra revision puede romper la compatibilidad.
- No se documentan opciones de cuantizacion ni soporte en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-ck93-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Copia fusionada: https://huggingface.co/halo-comp-umd/glimmer-30b-sft-v2-merged
- Herramienta Halo: https://github.com/whitecircle/halo
