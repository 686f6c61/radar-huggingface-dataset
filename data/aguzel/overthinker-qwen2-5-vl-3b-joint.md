# aguzel/overthinker-qwen2.5-vl-3b-joint

## Resumen

Overthinker Qwen2.5-VL-3B (joint) es un ajuste fino de pleno parametro del modelo vision-lenguaje Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario aguzel en Hugging Face bajo licencia Apache 2.0. El objetivo declarado es el razonamiento encarnado (embodied reasoning) y la modelizacion de entornos tipo mundo, entrenado especificamente sobre dos tareas de planificacion con rejilla: FrozenLake y Sokoban. El checkpoint resultante se denomina SCoT-WM (structured_multicand_oracle) y corresponde a la etapa 1 de un pipeline de entrenamiento mas amplio.

El modelo parte de la arquitectura Qwen2.5-VL de 3B parametros (4.065.787.904 parametros reales segun safetensors, es decir, aproximadamente 4,07 mil millones), con encoder de vision y modulo merger, y una ventana de contexto que hereda del modelo base. La innovacion principal del trabajo no esta en la arquitectura sino en el procedimiento de entrenamiento: SFT multi-turno con preservacion de formato, GRPO con curriculo inverso y congelacion del encoder de vision, y un SFT conjunto de solo vision sobre trayectorias de Sokoban y FrozenLake con el LLM completamente congelado.

Es relevante ahora porque explora una via poco habitual: aplicar RL (GRPO) a un VLM pequeno para tareas de planificacion con estado visual, y publicar resultados auditados con win rate sobre mapas retenidos. Con 0 descargas y 0 likes en el momento de la consulta, es un checkpoint de investigacion mas que un modelo listo para produccion, pero resulta util como referencia para quien trabaje en agentes visuales, world models o RL sobre modelos multimodales pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje Qwen2.5-VL (encoder de vision + merger + LLM decoder) |
| Parametros totales | 4.065.787.904 (aprox. 4,07 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen2.5-VL-3B-Instruct, un transformer multimodal con encoder de vision, un modulo merger que proyecta las representaciones visuales al espacio del LLM y un decoder de lenguaje. Sobre esta base, el autor aplica un entrenamiento de pleno parametro en tres fases: primero, SFT multi-turno con preservacion de formato sobre 100 trayectorias disjuntas de FrozenLake; segundo, GRPO con curriculo inverso sobre FrozenLake (variante Vis-Frozen, con el encoder de vision congelado durante el RL y sin RL sobre Sokoban); tercero, un SFT conjunto de solo vision (Joint Replay Vision-Only SFT) sobre 100 trayectorias de Sokoban y 100 de FrozenLake, con el LLM congelado al 100 % y actualizando unicamente el encoder de vision y el merger.

El checkpoint se etiqueta como SCoT-WM (structured_multicand_oracle), lo que sugiere un formato de cadena de pensamiento estructurada con multiples candidatos y un componente tipo oraculo. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de las trayectorias citadas, ni si hubo etapas de DPO o RLHF adicionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la innovacion declarada es el esquema de entrenamiento (curriculo inverso, congelacion selectiva de modulos y replay conjunto).

## Capacidades

- Razonamiento visual sobre estados de juego en rejilla: interpreta mapas de FrozenLake y Sokoban a partir de imagenes y produce acciones.
- Planificacion multi-turno con protocolo estructurado: la evaluacion mide errores de protocolo (0 en FrozenLake, 5 en Sokoban sobre 128 mapas), lo que indica que el modelo respeta un formato de salida definido.
- Localizacion exacta de agentes y objetos en el primer turno: 99,2 % en agente para FrozenLake y 35,2 % para el jugador en Sokoban.
- Generacion de texto e imagen-a-texto: pipeline image-text-to-text declarado, compatible con text-generation-inference y endpoints.
- Razonamiento encarnado y modelizacion de mundo: tags explicitos del autor (embodied-reasoning, world-models).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, orientado a tareas de planificacion con estado visual y multiples turnos (15 turnos compartidos en la evaluacion).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento explicitos, vision mas alla de la heredada de Qwen2.5-VL, ni audio.

## Casos de uso

- Investigacion en razonamiento encarnado: usar el checkpoint como linea base para experimentar con GRPO y SFT conjunto sobre tareas de planificacion visual, comparando el efecto de congelar el encoder de vision frente a entrenarlo.
- Evaluacion de world models en rejilla: emplear FrozenLake y Sokoban como bancos de prueba controlados para medir la coherencia entre percepcion visual y accion a lo largo de 15 turnos.
- Prototipado de agentes visuales de bajo coste: al ser un modelo de ~4 B parametros, permite iterar en una sola GPU consumer o en una A100 compartida sin grandes infraestructuras.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones etiquetadas sobre mapas, utiles para aumentar datasets de entrenamiento de otros agentes.
- Analisis de errores de protocolo: sirve para estudiar como un VLM pequeno mantiene formatos estructurados bajo RL, con metricas auditadas de errores de protocolo y desajustes de replay.
- Docencia y divulgacion: ejemplo reproducible de pipeline SFT + GRPO + SFT conjunto sobre un VLM open source, con resultados auditados y codigo de carga en transformers.
- Verificacion de robustez perceptual: medir la localizacion exacta de objetos en el primer turno (99,2 % frente a 35,2 %) para diagnosticar donde falla la percepcion frente al razonamiento.

## Benchmarks y rendimiento

Resultados auditados publicados en la model card (N = 128 mapas retenidos por juego, T = 0, 15 turnos compartidos):

| Benchmark | Win rate | Localizacion exacta turno 1 | Errores de protocolo | Desajustes de replay |
|---|---:|---:|---:|---:|
| FrozenLake | 84,4 % (108/128) | 99,2 % agente (97,7 % ambos) | 0 | 0/128 |
| Sokoban (0 RL) | 68,8 % (88/128) | 35,2 % jugador | 5 | 0/128 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los unicos datos son los de las dos tareas de planificacion citadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB solo para pesos (4,07 B parametros), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizacion, y potencialmente en GPUs de 12 GB con 8 bits.
- Opciones de despliegue: transformers (referencia oficial en la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp si se generan conversiones GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Overthinker Qwen2.5-VL-3B joint | ~4,07 B | no disponible | VLM + GRPO para embodied reasoning | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3,75 B (3B nominal) | 32k (segun documentacion del base) | VLM generalista instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | ~8 B | 32k | VLM generalista de mayor tamano | Apache 2.0 | Hugging Face |

La comparacion con el modelo base es la mas directa: Overthinker anade entrenamiento especifico para FrozenLake y Sokoban a costa de especializacion, mientras que Qwen2.5-VL-3B-Instruct conserva capacidades generales. No se dispone de benchmarks comparativos directos entre ambos en la informacion proporcionada, por lo que no es posible cuantificar la ganancia o la perdida fuera de las dos tareas evaluadas.

## Limitaciones y advertencias

- Especializacion estrecha: el entrenamiento se limita a FrozenLake y Sokoban; el rendimiento en tareas generales de vision-lenguaje puede degradarse respecto al modelo base, algo no cuantificado en la model card.
- Percepcion limitada en Sokoban: solo 35,2 % de localizacion exacta del jugador en el primer turno, lo que sugiere fallos de grounding visual que arrastran errores de planificacion.
- Errores de protocolo: 5 sobre 128 en Sokoban, lo que implica que el formato de salida no es perfectamente estable fuera de FrozenLake.
- Riesgo de alucinacion: no evaluado; en tareas de planificacion visual, una percepcion erronea puede producir acciones plausibles pero incorrectas.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-VL, hereda los sesgos del modelo base, no auditados aqui.
- Idiomas: no se especifican; la evaluacion es puramente visual y de accion, sin metricas linguisticas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el checkpoint tiene 0 descargas y 0 likes, sin validacion externa.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste fino; la evaluacion usa 15 turnos compartidos, un regimen corto.
- Produccion: no hay datos de latencia, throughput ni cuantizaciones oficiales; no se recomienda su despliegue en produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aguzel/overthinker-qwen2.5-vl-3b-joint
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio de Qwen2.5-VL (GitHub): https://github.com/QwenLM/Qwen2.5-VL
- Paper de Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Documentacion de transformers para Qwen2.5-VL: https://huggingface.co/docs/transformers/model_doc/qwen2_5_vl
- Perfil del autor: https://huggingface.co/aguzel
