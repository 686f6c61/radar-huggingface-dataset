# Ggabc/saif-2b-r3-mlx-4bit

## Resumen

Saif 2B r3 MLX 4-bit es una conversion cuantizada en 4 bits, en formato MLX y para Apple Silicon, del modelo `GyrTech/saif-2b-r3`, un modelo de decision tipada en texto puro con backbone `Qwen3_5ForCausalLM` de 24 capas. La publica el usuario Ggabc en Hugging Face y no esta afiliada a los autores originales. Su proposito no es generar texto, sino leer un estado y una pregunta con opciones y devolver exactamente una clave de opcion en un unico forward pass.

La arquitectura es hibrida: 18 capas de atencion lineal `GatedDeltaNet` intercaladas con 6 capas de atencion completa, con `hidden_size=2048` y embeddings compartidos. El checkpoint pesa 1.06 GB en safetensors (1.059.405.200 bytes) y aplica una cuantizacion hibrida AWQ de 96 grupos seguida de cuantizacion afin uniforme de 4 bits con `group_size=64`.

Es relevante porque permite ejecutar un clasificador de decisiones offline en equipos con memoria unificada Apple Silicon, como backend de bajo consumo para el proyecto OpenDecision, sin dependencias de Python personalizado (`trust_remote_code=False`). Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` hibrida: 18 capas `GatedDeltaNet` (atencion lineal) + 6 capas de atencion completa, `hidden_size=2048`, embeddings compartidos |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, cuantizacion afin, `group_size=64`, `head_dtype=float32`; previamente AWQ hibrida de 96 grupos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1.06 GB (1.059.405.200 bytes) |

## Arquitectura y entrenamiento

El modelo es puro texto y no incluye torre de vision. Combina 18 capas de `GatedDeltaNet`, que aplican una recurrencia causal de atencion lineal, con 6 capas de atencion completa que operan en modo bidireccional (no causal), intercaladas entre las anteriores. Sobre esa columna se anaden capas `SwiGLU` y embeddings compartidos. La inferencia no genera tokens: se calculan las log-probabilidades de los codigos de opcion de un solo token en la ultima posicion del prompt y se selecciona la opcion correspondiente.

La cuantizacion se realizo offline con `mlx-lm 0.32.2`: primero una AWQ hibrida activacion-consciente de 96 grupos sobre las 24 capas, y despues una cuantizacion afin uniforme de 4 bits con tamano de grupo 64. El tokenizador se copia literalmente del checkpoint original (`sha256: 5f9e4d4901a92b997e463c1f46055088b6cca5ca61a6522d1b9f64c4bb81cb42`) y la configuracion es solo JSON/Jinja, sin ficheros Python. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Clasificacion de decisiones tipadas: dado un estado, una pregunta y una lista de opciones etiquetadas (A, B, C...), devuelve una unica clave de opcion.
- Preguntas booleanas: las afirmaciones booleanas se mapean a `A: No / false` y `B: Yes / true`.
- Evaluacion en un solo forward pass, sin generacion de texto libre.
- Modo de lectura bidireccional en las capas de atencion completa, combinado con recurrencia causal en las capas `GatedDeltaNet`.
- Sin modo thinking activo (`enable_thinking=False`; el prompt incluye etiquetas think vacias).
- No dispone de tool calling, capacidades de agente, vision, audio ni multiturno documentadas en la informacion disponible.

## Casos de uso

- Toma de decisiones automatizada en aplicaciones Apple Silicon: el modelo se usa como backend de decision offline en OpenDecision, consumiendo estado, pregunta y opciones y devolviendo una clave de opcion en 4 bits de memoria reducida.
- Politicas de enrutamiento en aplicaciones locales: clasificar una peticion de usuario entre varias categorias predefinidas (A, B, C) en un unico paso, util en asistentes de escritorio con memoria unificada.
- Validaciones booleanas en pipelines de datos: comprobar condiciones tipo si/no sobre registros estructurados, mapeando la respuesta a un codigo de opcion determinista.
- Clasificacion de texto en macOS con MLX: tarea declarada en el pipeline `text-classification`, con salida restringida a un conjunto cerrado de etiquetas.
- Sistemas de apoyo a la decision de baja latencia: al no requerir generacion autoregresiva, la inferencia se reduce a un forward pass, adecuado para ciclos de decision repetidos.
- Prototipado de agentes simbolicos: usar el modelo como componente de decision determinista dentro de un bucle mayor, donde cada paso se formula como estado, pregunta y opciones.
- Investigacion en cuantizacion AWQ hibrida sobre arquitecturas lineales y de atencion completa intercaladas en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanio de checkpoint en disco: 1.06 GB en safetensors cuantizados a 4 bits.
- Memoria de inferencia estimada: no disponible de forma verificada; el formato 4 bits y el checkpoint de 1.06 GB indican un perfil de memoria bajo para Apple Silicon, pero no se ha publicado una cifra oficial de VRAM o de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (Apple M1, M2, M3, M4 o superiores).
- GPU NVIDIA o AMD: no soportadas de forma nativa por este formato; se requiere el modelo base en otro formato.
- Opciones de despliegue: libreria `mlx` y `mlx-lm 0.32.2` (version documentada para la cuantizacion); no hay informacion de integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ggabc/saif-2b-r3-mlx-4bit | no disponible (4 bits, 1.06 GB) | no disponible | MLX safetensors | Apache-2.0 | Hugging Face |
| GyrTech/saif-2b-r3 (base) | no disponible | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (backbone declarado) | no disponible | no disponible | no disponible | no disponible | no disponible |
| t-tech/T-Decision-1-2B (citado en NOTICE) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- El modelo responde solo con una clave de opcion; no esta disenado para generar explicaciones ni texto libre.
- Evaluacion en un solo paso con opciones prefijadas: la calidad depende de la formulacion del prompt y de que las opciones sean mutuamente excluyentes.
- Soporte de idioma limitado al ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion o de seleccion de una opcion incorrecta: no se han publicado evaluaciones ni calibracion de las probabilidades.
- Cuantizacion a 4 bits: puede degradar la precision respecto al checkpoint original `GyrTech/saif-2b-r3`; no se han publicado comparativas de precision entre ambos.
- Dependencia de Apple Silicon y MLX; no es portable directamente a entornos CUDA sin usar otro formato del modelo base.
- Uso comercial permitido por Apache-2.0, sujeto a las obligaciones de atribucion del `LICENSE` y `NOTICE` heredados del upstream y de los modelos acreditados en el `NOTICE`.
- El proyecto no esta afiliado a los autores originales; las actualizaciones del modelo base no se propagaran automaticamente.
- No se documenta longitud de contexto maxima ni regimen de multiturno.

## Enlaces

- Hugging Face: https://huggingface.co/Ggabc/saif-2b-r3-mlx-4bit
- Modelo base: https://huggingface.co/GyrTech/saif-2b-r3
- Commit del checkpoint base: https://huggingface.co/GyrTech/saif-2b-r3/tree/7ba150ddefb31046a7449d64793497e28cfede99
- OpenDecision: https://github.com/GuilhermeBianeck/OpenDecision
- Backbone Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- t-tech/T-Decision-1-2B: https://huggingface.co/t-tech/T-Decision-1-2B
- vllm-sr/d3.1-nano: https://huggingface.co/vllm-sr/d3.1-nano
- apertixai/cerno-2b-v1.0: https://huggingface.co/apertixai/cerno-2b-v1.0
- Valen-Team/Valen-Decision-1.5-2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- yabel/stealth-sheep-2b-release: https://huggingface.co/yabel/stealth-sheep-2b-release
