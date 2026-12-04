# mlx-community/Qwen3.8-27B-pi-adapted-OptiQ-4bit

## Resumen

Qwen3.8-27B-pi-adapted-OptiQ-4bit es una cuantizacion de precision mixta en formato MLX del adaptador de aprendizaje por refuerzo harness-hub/Qwen3.8-27B-pi-adapted, que a su vez es un LoRA de rango 32 fusionado sobre Qwen/Qwen3.8-27B. El adaptador entrena al modelo base para operar como controlador del agente de programacion `pi` en tareas de ingenieria de software y terminal. La cuantizacion la publica mlx-community con la herramienta mlx-optiq, orientada a inferencia local nativa en Apple Silicon sin PyTorch ni servicios en la nube.

El modelo conserva la arquitectura completa de Qwen3.8-27B (26.895.993.856 parametros reales segun los safetensors), incluye la torre de vision en bf16 para entrada de imagenes y la cabeza de prediccion multi-token (MTP) para decodificacion especulativa. El repositorio ocupa 20,7 GB y el autor declara 19 GB en disco tras la cuantizacion OptiQ, que asigna 4 bits a 237 componentes y 8 bits a 261 con tamano de grupo 64.

Su relevancia es doble: por un lado demuestra que un adaptador de RL para agentica de codigo puede cuantizarse reutilizando el ranking de sensibilidad por capa del modelo base sin barrido especifico; por otro, ofrece un endpoint compatible con OpenAI y Anthropic mediante `optiq serve`, pensado para conectar arneses de agentes como pi o OptiQ Code en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8) con torre de vision y cabeza MTP; pesos cuantizados en MLX |
| Parametros totales | 26.895.993.856 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OptiQ mixed-precision per-layer 4/8 bits, group size 64; torre de vision en bf16; KV cache de precision mixta |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con sidecars `optiq/mtp.safetensors` y `optiq_vision.safetensors` |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B, un transformer multimodal con torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que actua como especulador en decodificacion. Sobre ese modelo se entreno un LoRA de rango 32 orientado a tareas de agente de codigo y terminal, con GRPO como algoritmo de aprendizaje por refuerzo segun las etiquetas del repositorio. El adaptador se fusiono en los pesos bf16 antes de cuantizar, por lo que este repositorio es un modelo autonomo y no requiere cargar el adaptador por separado.

La cuantizacion OptiQ reutiliza la asignacion de bits del recipe de Qwen3.8-27B-OptiQ-4bit: 237 componentes a 4 bits y 261 a 8 bits. El argumento del autor es que el adaptador modifica pesos, no arquitectura, por lo que el ranking de sensibilidad por capa del modelo base se transfiere sin necesidad de un barrido especifico por modelo. Se preservan la cabeza MTP y la torre de vision como sidecars independientes, y se incluye un `kv_config.json` de cache KV en precision mixta para `optiq serve`. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset del adaptador en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking desactivable mediante la plantilla de chat (`enable_thinking`).
- Generacion de codigo y resolucion de tareas de ingenieria de software, afinado especificamente para el agente `pi`.
- Ejecucion de tareas de terminal y flujos de agente multi-paso (agentic, harness-adapter).
- Function calling y tool use, con plantilla de chat Qwen3.8 completa que incluye llamadas a herramientas.
- Entrada de imagenes (image-text-to-text) mediante la torre de vision en bf16.
- Decodificacion especulativa con cabeza MTP para acelerar la generacion.
- Capacidades multilingues limitadas al ingles segun la model card.
- Servicio mediante endpoint compatible con OpenAI y Anthropic a traves de `optiq serve`.

## Casos de uso

- Agente de programacion local: el modelo esta afinado para manejar el arnes `pi` en tareas de edicion de repositorios, ejecucion de comandos y correccion de errores; se usaria como backend del agente en un Mac con Apple Silicon, con thinking desactivado y temperatura 0,8.
- Automatizacion de tareas de terminal: dado su entrenamiento en tareas de terminal, puede encadenar comandos, interpretar salidas y decidir el siguiente paso en un bucle de agente, conectado via `optiq serve` a un orquestador compatible con OpenAI.
- Asistente de codigo en IDE o CLI: con HumanEval pass@1 del 92,1 % en el quant equivalente del modelo base, es adecuado para autocompletado y generacion de funciones en pipelines de desarrollo locales.
- Integracion en pipelines de CI/CD como revisor automatico: el soporte de tool calling permite consultar el estado de un build, leer logs y proponer parches dentro de un flujo automatizado.
- Procesamiento de capturas y diagramas: la torre de vision permite pasar imagenes de pantallas de terminal, errores o diagramas de arquitectura junto con instrucciones de texto para diagnosticar problemas.
- Despliegue de un endpoint privado en estacion de trabajo Apple: `optiq serve` expone una API compatible con OpenAI y Anthropic con cache KV de precision mixta, util para entornos donde no se permite enviar codigo a la nube.
- Evaluacion de agentes de codigo en local: al conservar la cabeza MTP y el formato MLX, sirve para reproducir experimentos de agentica sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados corresponden al quant del modelo base (mlx-community/Qwen3.8-27B-OptiQ-4bit), no a este fine-tune; el autor lo indica explicitamente.

| Metrica (modelo base cuantizado) | Resultado |
|---|---|
| MMLU (5-shot, 1000) | 84,1 % |
| GSM8K (3-shot CoT) | 96,1 % |
| IFEval (prompt-level, strict) | 77,1 % |
| BFCL-V3 simple (AST) | 93,5 % |
| HumanEval (pass@1) | 92,1 % |
| HashHop (long-context retrieval) | 85,0 % |
| Capability Score (media de 6) | 87,98 |

Para los resultados del adaptador bajo el arnes `pi` hay que consultar la model card de harness-hub/Qwen3.8-27B-pi-adapted; no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 20,7 GB y el autor declara 19 GB en disco; se necesita al menos esa cantidad de memoria unificada mas el margen para cache KV y contexto.
- Hardware objetivo: Apple Silicon con MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos Apple con 32 GB de memoria unificada o superior; con 24 GB el margen para contexto y cache KV es muy ajustado.
- Despliegue: `mlx_lm` con `import optiq` previo, o `optiq serve` para endpoint compatible con OpenAI y Anthropic. Requiere `mlx-optiq>=0.8.4`.
- LM Studio: su descargador aplana la carpeta `optiq/`; hay que mover `mtp.safetensors` de vuelta a `optiq/` para que se encuentre la cabeza de especulacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-OptiQ-4bit (este) | 26,9 B | no disponible | apache-2.0 | MLX safetensors 4/8 bits | Afinado para agente `pi`, vision y MTP incluidos |
| mlx-community/Qwen3.8-27B-OptiQ-4bit | 26,9 B | no disponible | apache-2.0 | MLX safetensors 4/8 bits | Mismo recipe de cuantizacion, sin adaptador de agente; base de los benchmarks citados |
| harness-hub/Qwen3.8-27B-pi-adapted | 26,9 B | no disponible | no disponible | bf16 | Adaptador sin cuantizar; mayor huella de memoria |
| Qwen/Qwen3.8-27B | 26,9 B | no disponible | no disponible | safetensors | Modelo base sin adaptacion agentica |

No se dispone de datos de benchmarks del adaptador frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Es un fine-tune con RL para un arnes concreto (`pi`); fuera de ese contexto puede degradarse frente al modelo base.
- Los benchmarks publicados son del quant del modelo base, no de este fine-tune, por lo que no garantizan el rendimiento del adaptador.
- Riesgo de alucinacion inherente a modelos de 27 B en tareas de codigo y terminal; conviene validar comandos destructivos antes de ejecutarlos.
- Sesgos no documentados en la model card; no hay evaluacion de sesgo disponible.
- La longitud de contexto no se especifica, lo que impide planificar cargas de trabajo de contexto largo con precision.
- Dependencia de `mlx-optiq>=0.8.4` y de `import optiq` para registrar arquitectura y sidecars; sin ese paso la carga falla.
- La cabeza MTP usa siete pesos RMSNorm centrados en cero (aplicados como 1 + w); al cargarla en otro runtime hay que sumar 1.0 a esos siete tensores.
- Uso comercial permitido por licencia apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador.
- No es compatible con CUDA, vLLM ni llama.cpp; el despliegue esta limitado a MLX en Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen3.8-27B-pi-adapted-OptiQ-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Quant de referencia del modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-OptiQ-4bit
- Web del proyecto mlx-optiq: https://mlx-optiq.com/
- Catalogo de quants OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
- Repositorio del agente pi: https://github.com/earendil-works/pi
