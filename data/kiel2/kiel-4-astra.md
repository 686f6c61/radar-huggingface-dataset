# kiel2/kiel-4-Astra

## Resumen

kiel-4-Astra es un sistema multimodal modular de doble ruta publicado por KielTech bajo el identificador `kiel2/kiel-4-Astra`. No es un unico modelo de pesos completos, sino una composicion de dos backends especializados coordinados por un enrutador de intenciones (`SmartHybridRouter`): una ruta de razonamiento construida como adaptador LoRA PEFT sobre el modelo base `Qwen/Qwen3-Omni-30B-A3B-Instruct` (cabeza thinker) y una ruta de generacion de imagen que utiliza `stabilityai/stable-diffusion-xl-base-1.0`.

El objetivo declarado es cubrir flujos any-to-any en un mismo repositorio: razonamiento, codigo, matematicas y automatizacion robotica con ROS 2 Humble por un lado, y sintesis de imagenes de hasta 1024x1024 por otro. La arquitectura heredada del backbone es un transformer MoE de 30.000 millones de parametros totales con 3.000 millones activos, mas un adaptador LoRA de aproximadamente 66 MB y los pesos de SDXL.

Su relevancia practica radica en el diseno de despliegue: el adaptador se distribuye sin fusionar con el modelo base, de modo que el usuario controla precision, `device_map` y offload a disco, y puede descargar o liberar cada ruta de forma independiente segun su presupuesto de VRAM. El repositorio ocupa 7,0 GB y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen3-Omni-30B-A3B) + adaptador LoRA PEFT + pipeline difusion SDXL |
| Parametros totales | 30B en el backbone MoE; adaptador LoRA ~66 MB; SDXL segun modelo base |
| Parametros activos | 3B (configuracion A3B del backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se carga en bfloat16 en los ejemplos; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y pesos SDXL); configuracion Diffusers y Transformers |

## Arquitectura y entrenamiento

El sistema se organiza en tres piezas. La primera es `SmartHybridRouter`, un enrutador por niveles que combina reglas deterministas con enrutado opcional basado en LLM para decidir si una peticion va a la ruta de razonamiento o a la ruta visual. La segunda es la ruta thinker: un adaptador LoRA PEFT (`adapter_config.json` + `adapter_model.safetensors`) acoplado a `base_model.thinker` de `Qwen/Qwen3-Omni-30B-A3B-Instruct`, con la cabeza talker desactivada para inferencia de texto y razonamiento mas ligera. La tercera es `sdxl/`, un pipeline Diffusers compatible con Stable Diffusion XL para generacion de imagenes a 1024x1024.

El backbone Qwen3-Omni-30B-A3B es un modelo MoE multimodal de la familia Qwen3-Omni, con 30B totales y 3B activos por token. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si el adaptador se entreno con RLHF, DPO o SFT supervisado. Tampoco se detallan innovaciones de decodificacion especulativa ni mecanismos de atencion lineal. La innovacion principal del sistema es de ingenieria de despliegue: `KielAstraEngine` y `AstraConfig` implementan un gestor de offload a VRAM/disco con un parametro `min_thinker_free_gib` y un metodo `unload_sdxl()` para liberar memoria de GPU antes de cargar el MoE de 30B en equipos con VRAM ajustada.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante la ruta thinker sobre Qwen3-Omni.
- Generacion de codigo y resolucion de problemas matematicos, segun la model card.
- Flujos de robotica con ROS 2 Humble: depuracion de TF2, lookups de frames y asistencia en ingenieria.
- Generacion de imagenes de alta resolucion (1024x1024) con SDXL para prompts visuales, render, diseno e ilustracion.
- Enrutado hibrido de intenciones: deteccion determinista y opcionalmente asistida por LLM para separar peticiones visuales de peticiones de razonamiento.
- Capacidad multimodal any-to-any heredada del pipeline declarado (`any-to-any`), aunque la model card solo documenta texto y vision generativa.
- Carga modular: el adaptador LoRA y SDXL se pueden cargar, intercambiar o descargar de forma independiente.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistente de ingenieria robotica en ROS 2 Humble: el modelo responde consultas sobre depuracion de TF2, arboles de frames y configuracion de nodos, aprovechando el adaptador entrenado especificamente para ese dominio.
- Generacion de activos visuales para documentacion tecnica: prompts de render o ilustracion se enrutan automaticamente a SDXL y producen imagenes de 1024x1024 que se guardan en disco con `save_image_path`.
- Prototipado de interfaces any-to-any: un unico punto de entrada (`engine.ask`) despacha texto o imagen segun la intencion detectada, util para demos y validacion de producto.
- Automatizacion de pipelines de diseno: combinacion de razonamiento textual (descripcion de especificaciones) y generacion de bocetos en una misma sesion, liberando SDXL con `unload_sdxl()` antes de cargar el MoE.
- Entornos con VRAM limitada: el gestor de offload a disco permite ejecutar el MoE de 30B con `offload_folder` y `offload_state_dict`, a costa de latencia, en estaciones de trabajo con menos de 24 GB.
- Investigacion en enrutado hibrido: `SmartHybridRouter` sirve como banco de pruebas para comparar enrutado determinista frente a enrutado asistido por LLM en tareas mixtas.
- Formacion y evaluacion de adaptadores PEFT: el diseno adapter-only facilita experimentar con LoRA sobre Qwen3-Omni sin duplicar decenas de gigabytes de pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la ruta thinker: el backbone MoE tiene 30B parametros totales y 3B activos; en bfloat16 los pesos completos rondan los 60 GB, por lo que se requiere offload a CPU/disco o cuantizacion para GPUs de consumo. El repositorio incluye `offload_folder` y `min_thinker_free_gib` (8,0 GiB en el ejemplo) para gestionar ese escenario.
- VRAM para la ruta SDXL: SDXL a 1024x1024 con 25 pasos requiere del orden de 8-12 GB en fp16, segun el pipeline Diffusers empleado; el ejemplo libera SDXL con `unload_sdxl()` antes de cargar el thinker.
- GPU recomendadas: A100 80GB o H100 para cargar el MoE completo en GPU; RTX 4090 (24 GB) es viable solo con offload o cuantizacion del backbone.
- Cabe en GPU de consumo: si, con cuantizacion u offload; no en bfloat16 completo.
- Opciones de despliegue: Transformers + PEFT + Diffusers (flujo documentado), `device_map="auto"`, `offload_folder`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-4-Astra | 30B MoE (3B activos) + LoRA + SDXL | no disponible | Texto, razonamiento, imagen | Apache 2.0 | Hugging Face (`kiel2/kiel-4-Astra`) |
| Qwen3-Omni-30B-A3B-Instruct | 30B MoE (3B activos) | no disponible | Omni (texto, audio, vision) | segun model card del base | Hugging Face (`Qwen/Qwen3-Omni-30B-A3B-Instruct`) |
| Stable Diffusion XL base 1.0 | no disponible | no aplica | Texto a imagen | CreativeML Open RAIL++-M | Hugging Face (`stabilityai/stable-diffusion-xl-base-1.0`) |

kiel-4-Astra no compite como modelo aislado, sino como capa de orquestacion sobre Qwen3-Omni y SDXL: aporta el adaptador de robotica/razonamiento, el enrutador y el gestor de memoria, pero hereda las capacidades y limitaciones de sus dos modelos base.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de alucinacion.
- La model card no especifica longitud de contexto ni idiomas soportados; no se debe asumir cobertura multilingue sin verificacion.
- El adaptador LoRA depende de la version exacta de `Qwen/Qwen3-Omni-30B-A3B-Instruct`; cambios en el base pueden degradar el comportamiento.
- El ejemplo de carga usa `trust_remote_code=True`, lo que implica ejecutar codigo remoto del modelo base.
- La licencia Apache 2.0 cubre el repositorio, pero SDXL se distribuye bajo CreativeML Open RAIL++-M, con restricciones de uso adicionales que deben revisarse para uso comercial.
- El rendimiento en produccion depende criticamente del offload: con pesos en disco la latencia puede aumentar de forma significativa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.
- No se documentan integraciones con servidores de inferencia estandar (vLLM, TGI), lo que limita el despliegue escalado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kiel2/kiel-4-Astra
- Modelo base thinker: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base visual: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
