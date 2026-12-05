# dymoo/Qwen4-35B-A3B-DFlash2

## Resumen

Qwen4-35B-A3B-DFlash2 es un borrador especulativo (speculative drafter) en entrenamiento, desarrollado por el usuario dymoo, diseñado para acelerar la inferencia del modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo generativo autonomo, sino de un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de decodificacion. El proyecto pivota desde un piloto previo basado en QSA-only (DFly2) hacia la arquitectura DFlash-2, que accede a cinco capas del modelo objetivo para mejorar la calidad de las propuestas.

La relevancia tecnica reside en que el borrador pretende superar la cabeza MTP (multi-token prediction) nativa de Qwen4, especialmente en cargas de codigo y agentes multi-turno. Para ello emplea convoluciones causales agrupadas de 2 taps, un selector de caminos Markov bilineal de bajo rango y una ventana deslizante de KV de 2048 posiciones con coste de memoria constante. El checkpoint publicado es un proof gate de aproximadamente 35M de tokens, con escalados previstos a 100M, 250M y 500M+.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse en SGLang, vLLM y MLX mediante el formato DFlash2DraftModel. Al estar en fase de entrenamiento temprana, sus pesos no deben considerarse estables ni listos para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 5 capas SwiGLU, block-diffusion especulativa, convoluciones causales agrupadas y selector Markov bilineal |
| Parametros totales | no disponible (backbone con hidden_size 2048 e intermediate_size 6144; escalado previsto 100M, 250M y 500M+) |
| Parametros activos | no aplica (el borrador es denso; el modelo objetivo Qwen4-35B-A3B es MoE) |
| Longitud de contexto | ventana deslizante de 2048 posiciones en el borrador; soporta contexto del objetivo de 256K a 1M con memoria KV plana (~20 MiB por sesion) |
| Tipos de cuantizacion | no disponible para el borrador; se mencionan exportaciones GGUF y ROCmFPx en el ecosistema companion |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | formato DFlash2DraftModel (compatible con SGLang, vLLM y MLX); exportaciones GGUF mencionadas en el ecosistema |

## Arquitectura y entrenamiento

El borrador DFlash-2 es un transformer denso de cinco capas con hidden_size 2048, intermediate_size 6144, 16 cabezas de atencion, 4 cabezas KV, head_dim 128 y ventana deslizante de 2048. Utiliza block_size 8 con k_max 7, es decir, propone hasta siete tokens por bloque en paralelo. La innovacion principal es el acceso a cinco capas completadas del modelo objetivo (indices 1, 10, 19, 28 y 39), promediadas sobre las cuatro corrientes de hyper-connections de Qwen4, incluyendo la capa 1 inmediatamente posterior a la tabla PLE. Estas representaciones se inyectan en un anillo KV deslizante de tamano W=2048.

Sobre esa base se anaden dos mecanismos: convoluciones causales dinamicas de 2 taps agrupadas de 16 en 16, que envuelven cada subcapa de atencion y MLP para propagar representaciones entre posiciones adyacentes del bloque y eliminar el decaimiento en las posiciones 2 a 7; y un selector de caminos candidatos Markov bilineal de bajo rango (selector_rank 256, selector_top_k 32) que sustituye el argmax independiente por slot por un scorer de transicion de menos de 0,1 ms, con perdida nula declarada a temperatura 0 y 1.

El entrenamiento es on-policy con una mezcla del 75% en modo thinking (45% high, 30% low) y 25% no-thinking, ponderada hacia agentes de codigo multi-turno (Pi, Hermes, Code Mode), diffs, tool calling y JSON, correccion de bugs SWE, razonamiento STEM y ficheros de contexto largo de 4K a 8K, con temperaturas 0,0, 0,7 y 1,0. El checkpoint actual corresponde al proof gate de aproximadamente 35M de tokens; los hitos v1, v2 y v3 estan previstos a 100M, 250M y 500M-800M+ tokens respectivamente. No se especifica el uso de RLHF o DPO.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo Qwen4-35B-A3B, con bloques de hasta 7 tokens por paso.
- Aceleracion de decodificacion en cargas de codigo, con foco en identificadores exactos, sintaxis y diffs.
- Soporte de tool calling y JSON mediante el selector de caminos que mantiene coherencia global en estructuras de llamada a herramientas.
- Razonamiento multi-turno para agentes (Pi, Hermes, Code Mode) segun la mezcla de entrenamiento declarada.
- Manejo de contexto largo en el objetivo (256K a 1M) con memoria KV del borrador plana de aproximadamente 20 MiB por sesion.
- Compatibilidad con SGLang, vLLM y MLX, ademas de exportaciones cuantizadas GGUF.
- No es un modelo generativo autonomo: no produce respuestas finales, solo propuestas verificadas por el objetivo.

## Casos de uso

- Aceleracion de asistentes de codigo en IDE: el borrador propone bloques de tokens que el objetivo Qwen4-35B-A3B verifica, reduciendo la latencia percibida en autocompletado y generacion de parches sobre ficheros de 4K-8K.
- Pipelines de CI/CD con agentes de correccion de bugs: al estar entrenado con mezcla SWE bugfixes y tool calling, encaja en flujos donde el agente aplica diffs y ejecuta herramientas con verificacion rapida.
- Servidores de inferencia multi-sesion: la memoria KV plana de ~20 MiB por sesion permite atender muchas conversaciones concurrentes en SGLang o vLLM sin crecimiento de VRAM por contexto.
- Generacion de JSON estructurado en produccion: el selector Markov mantiene coherencia en claves y valores, util para APIs que exigen salida estricta.
- Despliegue en Apple Silicon mediante MLX: el formato DFlash2DraftModel es compatible, lo que permite prototipado local con el modelo objetivo cuantizado.
- Evaluacion comparativa de tecnicas especulativas: sirve como referencia para medir frente a la cabeza MTP nativa de Qwen4 y frente al piloto DFly2 en cargas de codigo y agentes.
- Investigacion en decodificacion especulativa: la combinacion de block-diffusion, convoluciones causales agrupadas y selector bilineal ofrece un caso de estudio reproducible con benchmarks declarados a T=0 y T=1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparacion directa prevista contra DFly2 v2 con valores de referencia 2,115 y 1,949, pero no se aportan tablas de MMLU, HumanEval, GSM8K ni metricas de aceptacion (acceptance rate) o speedup verificadas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible con precision; por su tamano (escalado previsto 100M-500M+ parametros) es previsible que quepa en GPU consumer, pero no se confirma en la informacion.
- Memoria KV del borrador: aproximadamente 20 MiB por sesion, plana incluso a contexto de 256K-1M del objetivo.
- El requisito dominante es el del modelo objetivo Qwen4-35B-A3B (MoE con 35B totales y 3B activos), cuyas necesidades de VRAM no se detallan en la informacion.
- GPU recomendadas: no disponible para el borrador; para el objetivo, al ser MoE de 3B activos, se sugiere hardware de datacenter (A100, H100) o consumer de gama alta con cuantizacion, sin datos confirmados.
- Opciones de despliegue: SGLang, vLLM y MLX; exportaciones GGUF para llama.cpp/Ollama mencionadas en el ecosistema companion.
- Latencia y throughput: no disponibles; el selector declara menos de 0,1 ms por paso, pero no se aportan cifras de speedup end-to-end.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2 (dymoo) | Borrador especulativo block-diffusion | no disponible (escalado 100M-500M+) | Ventana 2048 en borrador; objetivo 256K-1M | Apache 2.0 | En entrenamiento (proof gate ~35M tokens) |
| Qwen4-35B-A3B-DFly2 (dymoo) | Borrador especulativo QSA-only zero-KV | no disponible | no disponible | Apache 2.0 | Piloto v1/v2 previo |
| Cabeza MTP nativa de Qwen4-35B-A3B | Prediccion multi-token integrada | no disponible | Contexto del objetivo | Apache 2.0 (presumible, no confirmado) | Integrada en el modelo base |
| EAGLE-3 / Medusa (referencias genericas) | Borradores especulativos | no disponible | no disponible | Variable | Publicos |

La comparacion cuantitativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo en entrenamiento: el checkpoint es un proof gate de ~35M tokens; los pesos cambiaran en los hitos v1, v2 y v3 y no deben usarse en produccion.
- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B y un runtime compatible (SGLang, vLLM o MLX); no genera respuestas por si mismo.
- Sesgos conocidos: no disponibles; al entrenarse con mezcla ponderada hacia agentes de codigo, puede estar infrarepresentado en otros dominios.
- Riesgo de alucinacion: inherente al modelo objetivo; el borrador solo propone tokens y la verificacion del objetivo mitiga, pero no elimina, errores.
- Limitaciones de contexto: la ventana del borrador es de 2048 posiciones; el rendimiento en contexto muy largo depende del objetivo y no esta validado mas alla de la ventana deslizante.
- Idiomas: no disponibles; la mezcla de entrenamiento se describe en terminos de tareas, no de cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el estado de entrenamiento y la ausencia de benchmarks hacen arriesgado desplegarlo sin evaluacion propia.
- Dependencia de la version del runtime y del formato DFlash2DraftModel; cambios en SGLang, vLLM o MLX pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Piloto previo DFly2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFly2
- Coleccion del autor: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Analisis de sensibilidad BF16: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- GGUFs guiados por sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Cuantizaciones ROCmFPx: https://huggingface.co/dymoo/Qwen4-35B-A3B-ROCmFPx
- LoRA Pi + Hermes + CodeMode + Concise: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Formato upstream DFlash2DraftModel: https://huggingface.co/z-lab/dflash
