# ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge

## Resumen

DFlash2-Qwen4-35B-A3B-Agent-Merge es un modelo borrador (*draft model*) de decodificación especulativa para el modelo objetivo Qwen4-35B-A3B, publicado por el usuario ARRANCORE en Hugging Face. Se trata de un modelo de difusión por bloques (*block diffusion*) de pequeño tamaño que propone los siguientes tokens al modelo objetivo, acelerando la inferencia sin alterar la distribución de salida del modelo grande.

Lo relevante de esta versión es que no se ha entrenado desde cero: el autor ha fusionado, mediante TIES-Merging, tres borradores DFlash2 ya publicados y especializados en tareas de agente (RadixArk/Qwen4-35B-A3B-Dflash2 como cuerpo base, más los *fine-tunes* de dari-ai y quant-mind). El resultado es un borrador que cubre mejor las trayectorias de *tool calling* que cualquiera de sus padres por separado, a coste cero de entrenamiento y sin datos nuevos.

El repositorio contiene únicamente pesos GGUF cuantizados del borrador (1,4 GB en total), sin *embeddings* ni cabeza de salida propios: ambos se toman del modelo objetivo en ejecución. Está pensado para usarse con llama.cpp y un motor que admita `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion por bloques (block diffusion) para decodificacion especulativa, tipo DFlash2; sin embeddings ni cabeza de salida propios |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | IQ4_NL (con selectores y proyecciones conv en BF16, normas F32), Q2_K/Q3_K/Q4_K/Q5_K (variante q2kx), BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres variantes: iq4nl-bf16sel, q2kx, bf16) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión por bloques para el objetivo Qwen4-35B-A3B. En lugar de predecir token a token, propone bloques de varios tokens que el modelo objetivo verifica en una sola pasada; las propuestas aceptadas se incorporan a la salida. Al no tener *embedding* de tokens ni cabeza de salida propios, el coste adicional en memoria es solo el del fichero GGUF del borrador.

La construcción es completamente *training-free*. Los tres borradores publicados bajo Apache-2.0 (RadixArk, dari-ai y quant-mind) se convirtieron a un diseño GGUF común y se fusionaron con TIES-Merging (Yadav et al., 2023) sobre el cuerpo de RadixArk: por tensor se conserva el 25 % de elementos de mayor magnitud de cada vector de tarea (densidad 0,75), se elige el signo con mayor magnitud ponderada y se promedian solo las tareas que coinciden con ese signo. Los pesos de fusión son 0,55 para dari-ai y 0,25 para quant-mind. El cuerpo fusionado se cuantizó en tres variantes (IQ4_NL, q2kx y BF16).

## Capacidades

- Generación especulativa de tokens para el objetivo Qwen4-35B-A3B: propone bloques de hasta `n_max` 4 tokens por ronda de verificación.
- Especialización en trayectorias de agente: predicción de llamadas a herramientas (*tool calls*), argumentos y ediciones de ficheros, en lugar de prosa general.
- Compatibilidad con cuantizaciones del objetivo y del borrador en llama.cpp.
- Ejecución en GPU con todas las capas descargadas (`-ngl 99`, `--n-gpu-layers-draft 99`).
- No es un modelo autónomo: no genera texto por sí solo ni tiene capacidades multilingües o de razonamiento propias verificables; solo se usa acoplado al objetivo.

## Casos de uso

- Agentes de programación con llama.cpp: sirve como borrador en un *coding agent* que invoca herramientas sobre un repositorio lógico (listar directorios, leer ficheros, buscar, editar). El borrador predice precisamente tokens de llamada a herramienta y argumentos, que es donde se concentra la ganancia medida.
- Aceleración de servidores de inferencia con llama-server: se añade con `--model-draft` y `--spec-type draft-dflash2` a una instancia ya existente de Qwen4-35B-A3B sin tocar el modelo principal.
- Integración en pipelines de agentes multi-paso: al reducir las rondas de verificación por bloque, baja la latencia por llamada a herramienta en flujos con muchas invocaciones encadenadas.
- Despliegues con restricciones de memoria: la variante q2kx ocupa 173 MB y la iq4nl-bf16sel 417 MB, lo que permite añadir decodificación especulativa con un sobrecoste de memoria pequeño frente al modelo objetivo.
- Experimentación reproducida en entornos de investigación: el código de fusión (`q4c_merge.convert`, `q4c_merge.ties`) permite reproducir bit a bit el cuerpo BF16 desde los tres padres y estudiar el efecto de TIES-Merging sobre borradores.
- Evaluación de técnicas de fusión de modelos sin entrenamiento: sirve como caso de estudio de fusión de vectores de tarea en modelos de difusión por bloques.

## Benchmarks y rendimiento

Resultados de verificación obtenidos por el autor (greedy, `n_max` 4, dos conjuntos de tareas de agente con trayectorias de *tool call*):

| Metrica | Borrador base | Merge (Agent-Merge) | Mejor de los tres padres |
|---|---|---|---|
| Tokens verificados por ronda (conjunto 1) | 2,66 | 3,40 (+27,8 % tau, +27,6 % decode) | +1,1 % tau, +2,7 % decode |
| Tokens verificados por ronda (conjunto 2) | 2,71 | 3,33 (+22,5 % tau, +20,7 % decode) | +0,8 % tau, +1,5 % decode |

En texto general el rendimiento queda a la par del borrador base. En llama.cpp estándar, que alimenta al borrador con la media de los cuatro flujos (`hc_stream_mean`) en lugar del flujo de atención mixto (`attn_mix`) con el que fueron entrenados los padres, cada tarjeta pierde entre un 14 % y un 20 % de tau. El autor advierte que la mejora frente al mejor padre es pequeña («una pista, no un veredicto»). No hay benchmarks de MMLU, HumanEval, GSM8K ni similares porque el borrador no es un modelo generativo autónomo.

## Requisitos de hardware

- Los pesos del borrador ocupan 173 MB (q2kx), 417 MB (iq4nl-bf16sel) o 801 MB (bf16). No hay tabla de VRAM publicada por el autor.
- Recomendada la variante iq4nl-bf16sel, que es la medida en los benchmarks.
- El modelo objetivo Qwen4-35B-A3B (no disponible aquí su tamaño de pesos ni su VRAM) debe caber en GPU con todas las capas descargadas; el borrador añade una fracción mínima. Cabe en GPU de consumo junto con el objetivo si este entra en la tarjeta.
- Despliegue: llama-server o llama.cpp con soporte de `--spec-type draft-dflash2` (probado con Unsloth fork b12966 y mainline b13304). El ejemplo usa `-c 32768 -ngl 99 -fa on --temp 1.0 --spec-draft-n-max 4 --spec-draft-p-min 0 --n-gpu-layers-draft 99`.
- Para obtener la aceleración publicada hace falta un motor que exponga `--spec-draft-feature-source attn_mix` (fork de Unsloth con parche de *tap*); con llama.cpp estándar se pierde entre un 14 % y un 20 % de tau.
- El objetivo debe cargarse con su tabla de *embeddings* por capa (`--ple <shard 2>` en cuantizaciones ISTA GSQ-RCO).
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Funcion | Tamano fichero | Licencia | Disponibilidad |
|---|---|---|---|---|
| ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge | Borrador agentico fusionado | 173 MB / 417 MB / 801 MB | Apache-2.0 | GGUF en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador base (padre) | no disponible | Apache-2.0 | Safetensors |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | Fine-tune de agente (padre) | no disponible | Apache-2.0 | Safetensors |
| quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent | Fine-tune de agente (padre) | no disponible | Apache-2.0 | Safetensors |

Frente al base, el merge mejora entre un 22,5 % y un 27,8 % de tau en trayectorias de agente; frente al mejor de los padres la ventaja es de en torno a un 1 % de tau. Todos comparten modelo objetivo Qwen4-35B-A3B y licencia Apache-2.0.

## Limitaciones y advertencias

- Es un borrador: nunca debe usarse como modelo generativo por sí mismo; sin el objetivo no produce texto.
- La ganancia frente al mejor borrador padre es pequeña (+1,1 / +0,8 % de tau), según el propio autor «una pista, no un veredicto».
- En llama.cpp estándar, sin la fuente de características `attn_mix`, la aceleración cae entre un 14 % y un 20 % de tau.
- El borrador hereda de quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent, con pesos de fusión 0,25; aunque la licencia es Apache-2.0, conviene revisar el comportamiento del borrador sobre trayectorias sensibles.
- Riesgo de sesgos y alucinaciones: no se han publicado análisis; el borrador no altera la distribución de salida del objetivo, pero sí puede degradar la aceleración en dominios distintos de los de agente.
- Idiomas soportados y longitud de contexto no están documentados; el contexto depende enteramente del objetivo.
- Exige un motor llama.cpp parcheado para reproducir los números publicados; versiones sin `--spec-type draft-dflash2` o sin el *tap* `attn_mix` no funcionarán como se describe.
- El ejemplo de uso requiere que el objetivo esté cargado con su tabla de *embeddings* por capa (`--ple`), lo que puede añadir complejidad en la configuración.
- No se ofrecen garantías de compatibilidad con configuraciones de cuantización distintas de las mencionadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Código de construcción y mediciones: https://github.com/vmfu/DFlash2-Qwen4-35B-A3B-Agent-Merge
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Padre dari-ai: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Padre quant-mind: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-Uncensored-Agent
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
- Licencia: https://github.com/vmfu/DFlash2-Qwen4-35B-A3B-Agent-Merge/blob/main/LICENSE
