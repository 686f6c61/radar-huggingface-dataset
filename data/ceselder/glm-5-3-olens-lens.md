# ceselder/glm-5.3-olens-lens

## Resumen

`ceselder/glm-5.3-olens-lens` es un conjunto de adaptadores LoRA de interpretabilidad entrenados sobre el modelo base congelado `nvidia/GLM-5.3-NVFP4`, un MoE de 754 000 millones de parametros con 78 bloques y expertos enrutados en formato NVFP4. El adaptador convierte una unica activacion residual del bloque 51 en una linea de texto (con formato `* ...`) que describe lo que el modelo esta a punto de generar. Es, por tanto, una herramienta de verbalizacion de activaciones, no un modelo generativo autonomo.

Lo desarrolla el usuario `ceselder` dentro de la coleccion `glm5.3-olens`, que incluye tambien un reconstructor texto-a-activacion (`ceselder/glm-5.3-olens-reconstructor`). El entrenamiento combina SFT sobre 598 016 pares (activacion, continuacion) y un posterior refinamiento por RL con CISPO contra el reconstructor, usando una recompensa puramente de reconstruccion (FVE centrada).

Su relevancia es metodologica: traslada la receta de lentes de activacion, ya aplicada a modelos mas pequenos como Qwen3.6-27B, a un MoE abierto de escala frontera, y publica la trayectoria completa de checkpoints SFT y RL junto con las metricas de WorkspaceBench, lo que permite auditar el proceso de entrenamiento paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer MoE con expertos enrutados en NVFP4; el adaptador verbaliza la activacion residual del bloque 51 del modelo base |
| Parametros totales | No disponible para el adaptador (el modelo base tiene 754 000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos del adaptador guardados en bf16 (fp32 LoRA); el modelo base usa NVFP4 en los expertos enrutados |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT), 2,17 GB por adaptador |
| Tamano del repositorio | 67,3 GB |
| Modelo base | `nvidia/GLM-5.3-NVFP4` |
| Libreria | `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre el modelo base congelado. Su entrada es la activacion residual del bloque 51 (con un token sumidero, `sink16`) y su salida es una unica linea de texto que verbaliza el contenido de esa activacion. La receta consta de dos fases. Primero, un SFT de una pasada sobre 598 016 filas (activacion, continuacion), con 7,1 millones de tokens objetivo, entre 3 y 11 veces menos que los SFT de las lentes equivalentes sobre Qwen3.6-27B. Despues, un RL con CISPO contra un reconstructor texto-a-activacion, con recompensa de FVE centrada: `clamp(cos(AR(bullet), h51 - mu), 0)^2`, promediada sobre 2048 rollouts por paso.

Se publican todos los checkpoints intermedios: la trayectoria SFT cada 25 pasos (con la perdida de entropia cruzada en validacion cayendo de 2,962 en el paso 25 a 2,509 en el 175) y los checkpoints RL de cada brazo (`rl1b_2` con lr 1e-5 y `rl1b_3` con lr 3e-6). El checkpoint `sft_one_bullet_step0292` es la lente SFT final y el punto de arranque del RL; los directorios `rl1b_*_step_0000` son byte a byte identicos a el (mismo sha256 en LFS). La innovacion tecnica central es el uso de un reconstructor independiente como recompensa del RL, lo que evita depender de un juez de texto para optimizar la fidelidad de la verbalizacion.

## Capacidades

- Verbalizacion de activaciones: traduce la activacion residual del bloque 51 del modelo base en una linea de texto que anticipa la continuacion.
- Interpretabilidad mecanistica: permite inspeccionar el "espacio de trabajo" del modelo en un punto concreto de su computo interno.
- Entrenamiento por RL verificable: la recompensa de reconstruccion (FVE) es objetiva y medible, sin juez humano ni LLM evaluador en el bucle de optimizacion.
- Evaluacion con WorkspaceBench: la card reporta resultados sobre 24 familias de tareas, con desglose de familias solo-workspace y tasa de alucinacion.
- Portabilidad de receta: la misma metodologia se ha aplicado a Qwen3.6-27B (capa 42) y a Kimi-K3 (capa 59), lo que permite comparaciones entre modelos.
- No es un modelo de chat, codigo, vision ni tool calling: no hereda las capacidades generativas del modelo base como interfaz de uso.

## Casos de uso

- Auditoria de interpretabilidad en modelos frontera: cargar el adaptador sobre GLM-5.3-NVFP4 y extraer la verbalizacion del bloque 51 para estudiar que informacion esta disponible en ese punto del computo antes de generar el siguiente token.
- Investigacion en seguridad de IA: detectar representaciones latentes de contenido sensible o no deseado antes de que se materialicen en la salida, usando la linea verbalizada como senal temprana.
- Comparacion entre arquitecturas: replicar el analisis con las lentes de Qwen3.6-27B y Kimi-K3 para contrastar como se organiza el espacio de activaciones en modelos densos frente a MoE.
- Validacion de metodos de verbalizacion: usar los checkpoints SFT y RL publicados para reproducir las curvas de FVE y WorkspaceBench y evaluar la contribucion del RL frente al SFT puro.
- Desarrollo de reconstructores: el adaptador y el reconstructor `glm-5.3-olens-reconstructor` forman un par que permite experimentar con bucles de reconstruccion texto-activacion y con funciones de recompensa alternativas.
- Docencia y divulgacion: ilustrar con un caso real y reproducible como se entrena una lente de activacion, incluyendo la seleccion de capa, el uso de token sumidero y el diseno de la recompensa.

## Benchmarks y rendimiento

| Metrica | SFT (paso 0) | RL paso 25 | RL paso 275 |
|---|---|---|---|
| WorkspaceBench mean_24 | 0,271 | 0,478 (mejor juzgado hasta ahora) | 0,466 |
| FVE de reconstruccion | No disponible en la informacion | No disponible | No disponible |
| Tasa de alucinacion | No disponible | No disponible | No disponible |

La card indica que la lente alcanza 0,44-0,48 en WorkspaceBench en 25 pasos de RL y se mantiene ahi, mientras que la lente de Qwen3.6-27B llega a 0,41 con el mismo presupuesto (300 x 256 x 8, 24 familias comunes). La evaluacion usa 4 muestras unicas de un solo bullet por celda y un juez Sonnet-5, solo para evaluacion, sin seleccion de checkpoint. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el adaptador no es un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- El adaptador pesa 2,17 GB por checkpoint, pero requiere cargar el modelo base completo `nvidia/GLM-5.3-NVFP4` (754 000 millones de parametros) para funcionar.
- VRAM estimada: no disponible en la informacion proporcionada; depende del despliegue del modelo base en NVFP4, que no cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la informacion; por el tamano del modelo base se requiere hardware de centro de datos (A100, H100 o superior), sin confirmacion en la card.
- No cabe en GPU de consumo.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ceselder/glm-5.3-olens-lens` (este) | Adaptador sobre MoE de 754 000 M | No disponible | WorkspaceBench mean_24 0,466-0,478 | NVIDIA Open Model License | Hugging Face |
| `ceselder/olens-qwen3.6-27b-l42` | Adaptador sobre modelo de 27 000 M (capa 42) | No disponible | WorkspaceBench 0,41 con el mismo presupuesto | No disponible | Hugging Face |
| Lentes nativas de Kimi-K3 (capa 59) | Adaptador sobre Kimi-K3 | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo de proposito general: solo produce una linea de texto a partir de una activacion concreta del bloque 51; no responde prompts ni genera contenido libre.
- Dependencia estricta del modelo base: el adaptador solo funciona con `nvidia/GLM-5.3-NVFP4` y en la capa 51; no es transferible a otras capas ni a otros modelos sin reentrenamiento.
- La evaluacion con WorkspaceBench usa un juez LLM (Sonnet-5) y solo 4 muestras por celda, lo que limita la precision de las diferencias reportadas.
- La tasa de alucinacion de la verbalizacion no se detalla en la informacion disponible, aunque la card menciona la metrica.
- Licencia NVIDIA Open Model License: conviene revisar las condiciones de uso comercial del modelo base antes de desplegar el conjunto en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue de la verbalizacion no esta caracterizado.
- El repositorio ocupa 67,3 GB por la acumulacion de checkpoints, lo que exige almacenamiento considerable para reproducir la trayectoria completa.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ceselder/glm-5.3-olens-lens
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Reconstructor texto-a-activacion: https://huggingface.co/ceselder/glm-5.3-olens-reconstructor
- Lente equivalente en Qwen3.6-27B: https://huggingface.co/ceselder/olens-qwen3.6-27b-l42
- Coleccion `glm5.3-olens`: https://huggingface.co/collections/ceselder/glm53-olens-6adaf9d544d3645a7fb96eb9
