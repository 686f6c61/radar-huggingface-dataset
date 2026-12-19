# joshuaswarren/SelfForge-35B-Gen6-AppleSilicon-LoRA

## Resumen

SelfForge-35B-Gen6-AppleSilicon-LoRA es un adaptador LoRA especializado para el modelo base joshuaswarren/SelfForge-35B-Gen6-MLX-4bit, orientado a temas de laboratorio sobre Apple Silicon M5 y M6. Lo desarrolla el autor joshuaswarren y se distribuye bajo licencia Apache 2.0 en formato de pesos safetensors compatible con MLX, la libreria de Apple para ejecutar modelos en chips de la compania.

El adaptador se entrena con mlx_lm.lora sobre un corpus verificado denominado `applesilicon_m5m6` (semilla 10815, 8% de datos reservados para validacion y al menos un 30% de replay para mitigar el olvido catastrofico). El modelo base emplea pesos de tipo `qwen4_moe` cuantizados a 4 bits, lo que sugiere una arquitectura de mezcla de expertos, aunque el adaptador en si no aporta parametros adicionales mas alla de los rangos LoRA.

Su relevancia es acotada pero concreta: permite especializar un modelo de 35B en un dominio tecnico muy especifico (recetas y procedimientos de Apple Silicon) ejecutandolo en hardware de Apple con MLX, algo poco comun en el ecosistema open source, donde la mayoria de adaptadores se publican para CUDA y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de tipo MoE (`qwen4_moe`) |
| Parametros totales | No disponible (adaptador LoRA de ~522 MB; el modelo base tiene 35B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con secuencia de 512 tokens) |
| Tipos de cuantizacion | 4 bits en el modelo base (MLX); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors, ~522 MB) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre 8 capas del modelo base, entrenado con `mlx_lm.lora` con una tasa de aprendizaje de 5e-5, longitud de secuencia de 512 y gradient checkpointing. El plan de entrenamiento consistio en una etapa inicial de 30 iteraciones seguida de dos reanudaciones de 60 iteraciones (150 iteraciones en total) y una fase final de ajuste de 25 iteraciones a 2e-5 orientada a la promocion del adaptador. El corpus de entrenamiento es la receta verificada `applesilicon_m5m6` con semilla 10815, un 8% de datos reservados para validacion y al menos un 30% de replay, y paso la comprobacion `sft_overfit_guard`.

El modelo base utiliza pesos `qwen4_moe` y requiere cargarse con `qwen4_exp` mapeando `indexed_attention` a `full_attention` en `config.json`, segun indica la model card del modelo base Gen-6 MLX. No se documenta el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a instrucciones en el dominio de Apple Silicon M5/M6 (recetas de laboratorio, procedimientos tecnicos).
- Especializacion en palabras clave concretas de la receta publicada: `m5-g17c-decode-gap`, `m6-g18g-submit-wall`, `h18-parakeet-dual`, entre otras.
- Ejecucion nativa en Apple Silicon mediante MLX-LM.
- Soporte de chat template: las sondas de hardware en formato chat pasan de 0/6 en el modelo base a 6/6 con el adaptador.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente tecnico de laboratorio Apple Silicon: el adaptador responde a consultas sobre procedimientos M5/M6 con las palabras clave y recetas del corpus de entrenamiento, util para equipos que documentan experimentos en Mac Studio.
- Evaluacion de tecnicas de especializacion LoRA en MLX: sirve como caso de estudio reproducible de un pipeline de entrenamiento con semilla fija, conjunto de validacion reservado y guardas anti-sobreajuste.
- Prototipado local en Mac: al ejecutarse con MLX-LM sobre hardware Apple, permite probar un asistente especializado sin depender de GPUs NVIDIA ni de servicios en la nube.
- Generacion de documentacion interna: el modelo puede redactar notas y resumenes sobre configuraciones de M5/M6 usando el vocabulario tecnico del corpus.
- Filtrado y clasificacion de consultas: la mejora de 0/6 a 6/6 en sondas de chat sugiere que el adaptador puede usarse para enrutar preguntas hacia la receta correcta dentro de un sistema mayor.
- Base para adaptadores derivados: el rango 8 y el bajo coste de entrenamiento (150 iteraciones) lo convierten en punto de partida para especializaciones adicionales sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Base | Este adaptador |
|---|---:|---:|
| Perplejidad en held-out (`corpus/mlx/valid.jsonl`) | 13.4121 | 20.8731 |
| Sondas de hardware en chat (6 pruebas) | 0/6 | 6/6 |

El adaptador empeora la perplejidad en el conjunto reservado (de 13.41 a 20.87) mientras mejora drasticamente el cumplimiento de las sondas de chat. Este patron es coherente con una especializacion agresiva en un dominio estrecho: el modelo responde mejor a las tareas objetivo a costa de generalizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el adaptador ocupa ~522 MB; el modelo base de 35B en 4 bits requiere aproximadamente 18-20 GB de memoria unificada, aunque el dato exacto no esta disponible.
- GPU recomendadas: Apple Silicon M5 o M6 (el adaptador esta etiquetado para m5 y m6); el entrenamiento se realizo en un Mac Studio.
- Compatibilidad con GPU consumer: disenado para memoria unificada de Apple Silicon; no se documenta soporte en GPUs NVIDIA.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate` y `mlx_lm.load` con `adapter_path`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-Gen6-AppleSilicon-LoRA | LoRA sobre base 35B | No disponible | PPL held-out 20.87; sondas 6/6 | Apache 2.0 | Hugging Face (MLX) |
| SelfForge-35B-Gen6-MLX-4bit (base) | 35B (4 bits) | No disponible | PPL held-out 13.41; sondas 0/6 | No disponible | Hugging Face (MLX) |
| Adaptadores LoRA para Apple Silicon de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre adaptadores equivalentes en el ecosistema MLX para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- La perplejidad en held-out empeora respecto al modelo base (20.87 frente a 13.41), lo que indica perdida de generalizacion fuera del dominio Apple Silicon.
- Especializacion muy estrecha: el adaptador esta entrenado para la receta `applesilicon_m5m6` y puede fallar en consultas generales o de otros dominios.
- Riesgo de alucinacion en detalles tecnicos no cubiertos por el corpus de entrenamiento.
- No se documentan idiomas soportados; la model card esta en ingles y no hay evidencia de capacidades multilingues.
- Requiere mapear `indexed_attention` a `full_attention` en `config.json` del modelo base, un paso manual que puede provocar errores de carga si se omite.
- Dependencia del ecosistema MLX: no hay pesos GGUF ni soporte documentado para llama.cpp, vLLM u Ollama.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-AppleSilicon-LoRA
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-MLX-4bit
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
