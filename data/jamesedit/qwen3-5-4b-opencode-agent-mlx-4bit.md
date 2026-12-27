# jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit

## Resumen

`jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit` es una conversion a 4 bits en formato MLX del modelo `jamesedit/qwen3.5-4b-opencode-agent`, un ajuste fino de Qwen3.5-4B orientado a agentes de programacion (OpenCode) y generacion de componentes Remotion en TSX, con capacidad de vision e interfaz bilingue ingles-tailandes. Lo publica el usuario `jamesedit` y esta pensado para ejecutarse en Macs con Apple Silicon (M1/M2/M3/M4) mediante `mlx-vlm`.

El modelo resuelve el problema de desplegar un agente de codigo multimodal de 4B parametros en memoria unificada de 8 GB o 16 GB, manteniendo intactas las capacidades de vision y texto. La cuantizacion es de 4 bits con `group_size=64` y cuantizacion afin, lo que da un peso medio de 5,347 bpw y un tamano de 2,83 GiB (3,0 GB en el repositorio), con 1.221 tensores y 249 capas cuantizadas.

Es relevante porque demuestra un flujo de destilacion y entrenamiento (destilado desde `meta-models/Muse-Glimmer-1.5-30B`, con correccion de errores on-policy, `LoRA+` y un ensamblado de checkpoints `r8-soup50`) que mejora de forma medible los resultados del Qwen3.5-4B original en tareas de agente: pasa de 11/12 a 12/12 en Hard-12 OpenCode y reduce el tiempo de ejecucion un 43%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-texto (Qwen3.5-4B) con cabeceras de imagen; no disponible el detalle interno completo |
| Parametros totales | No disponible de forma verificada (el ID indica 4B; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit, group_size=64, afin (5,347 bpw); existe variante MLX 6-bit (7,200 bpw) y GGUF Q4_K_M, Q6_K, UD-IQ4_XS en otros repositorios del mismo autor |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (2,83 GiB / 3,0 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-4B multimodal que admite pipelines `image-text-to-text`. Sobre ese checkpoint se aplico un ajuste fino de tipo agente denominado Round 8 Flagship `r8-soup50`: destilacion desde `meta-models/Muse-Glimmer-1.5-30B`, correccion de errores on-policy, entrenamiento con `LoRA+` y un ensamblado de pesos (soup) posterior. El modelo conserva la vision y el texto, y la model card menciona 1.221 tensores en la conversion, de los cuales 249 son capas cuantizadas.

La cuantizacion se realizo con `mlx-vlm` en 4 bits, grupo de 64 y esquema afin, logrando 5,347 bits por peso. El ajuste fino busca mejorar tareas concretas de agente con herramientas: ejecucion de pasos de OpenCode, edicion de TSX para Remotion y llamada a herramientas en JSON. La ficha del autor describe dos modos de inferencia: uno rapido con etiquetas think desactivadas (`enable_thinking=False`) para programacion diaria y otro con el modo de pensamiento de Qwen3.5-4B activado (`temperature=0.6, top_p=0.95`) para depuracion multipaso. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y tailandes.
- Capacidades multimodales: entrada de imagen y texto (`image-text-to-text`), descripcion y razonamiento sobre capturas o imagenes.
- Generacion de codigo orientada a agentes de programacion (OpenCode) y a componentes Remotion en TSX.
- Llamada a funciones y herramientas (tool calling) con salidas JSON segun la model card.
- Razonamiento multipaso con un modo de pensamiento opcional (etiquetas think) y un modo rapido sin pensamiento.
- Ejecucion de tareas de agente segun la model card, con resultados medidos sobre un conjunto Hard-12 propio.
- Soporte de despliegue en Apple Silicon via `mlx-vlm`.

## Casos de uso

- Asistente de programacion local en macOS: ejecutar el agente con `mlx-vlm` o LM Studio en un Mac de 16 GB para responder preguntas de codigo y proponer parches sin enviar datos a servicios en la nube.
- Generacion de componentes Remotion en TSX: el ajuste fino Round 8 reporta 0,867 de puntuacion en Remotion TSX (greedy) con 43,8 s, frente a 0,667 y 248,9 s del Qwen3.5-4B original, lo que lo hace util para iterar plantillas de video programatico.
- Agente de CI/CD para tareas acotadas: al soportar tool calling y pasos multipaso, puede invocarse desde scripts que necesiten analizar errores de build y proponer cambios concretos.
- Atencion al usuario en tailandes e ingles: la ventana bilingue permite responder en ambos idiomas en soporte tecnico de habla tailandesa.
- Analisis de capturas de pantalla: al conservar la vision, puede recibir imagenes de interfaces o errores y devolver explicaciones en texto o propuestas de correccion.
- Prototipado rapido de agentes locales: sirve como base para pruebas de integracion de agentes en Mac con 8 o 16 GB de memoria unificada antes de pasar a modelos mayores en servidor.
- Automatizacion de documentacion tecnica: combinar entrada de imagen (diagramas) y texto para generar resumenes o notas de codigo ejecutables en el portatil.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren al modelo base `r8-soup50` (segun la model card, la conversion MLX 4-bit parte de ese mismo checkpoint) y comparan frente a Qwen3.5-4B original y la ronda 7:

| Modelo | Hard-12 OpenCode | Tiempo Hard-12 | Remotion TSX (greedy) | Bucles en greedy | Remotion TSX (Preset B) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B original | 11/12 | 298,3 s | 0,667 (248,9 s) | truncado | 0,733 (214,1 s) |
| Round 7 (`r7-soup35`) | 12/12 | 176,4 s | 0,667 (82,4 s) | 1/5 | 0,867 (58,4 s) |
| Round 8 (`r8-soup50`) | 12/12 (100 %) | 171,0 s (-43 %) | 0,867 (43,8 s, 5,7x) | 0/5 | 0,867 (46,0 s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden a pruebas propias del autor y no equivalen a evaluaciones independientes.

## Requisitos de hardware

- VRAM/memoria: pesos MLX 4-bit de 2,83 GiB (3,0 GB en el repositorio); con contexto y KV cache se recomienda 8 GB de memoria unificada como minimo y 16 GB para mayor comodidad.
- GPU recomendadas: Apple Silicon M1/M2/M3/M4; el autor indica 8 GB y 16 GB de memoria unificada como perfiles objetivo.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 8 GB o mas; no esta orientado a GPU NVIDIA (para eso existe la version GGUF del mismo autor).
- Opciones de despliegue: `mlx-vlm` (linea de comandos y API Python), LM Studio en Mac; el autor menciona GGUF Q4_K_M/Q6_K para `llama.cpp`/LM Studio en PC y UD-IQ4_XS para movil en los repositorios hermanos.
- Latencia y throughput: la model card reporta 171,0 s para el conjunto Hard-12 frente a 298,3 s del modelo original, y 43,8 s en Remotion TSX frente a 248,9 s; no se especifica throughput en tokens por segundo ni el hardware exacto empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit` | no disponible | Agente de codigo y Remotion, multimodal, EN/TH | Apache-2.0 | MLX 4-bit (2,83 GiB) |
| `jamesedit/qwen3.5-4b-opencode-agent` (bf16) | no disponible | El mismo checkpoint base, pesos fuente | Apache-2.0 | Safetensors bf16 (9,32 GB) |
| `jamesedit/qwen3.5-4b-opencode-agent-GGUF` | no disponible | El mismo modelo en Q4_K_M, Q6_K y UD-IQ4_XS | Apache-2.0 | GGUF para `llama.cpp`/LM Studio y movil |
| `jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit` | no disponible | Mismo modelo a 6 bits (7,200 bpw) | Apache-2.0 | MLX 6-bit (3,80 GiB) |

Como alternativas externas en la misma categoria no se dispone de datos verificados en la informacion proporcionada; por tanto, la comparativa se limita a las variantes del propio autor y a Qwen3.5-4B original segun los benchmarks de su model card.

## Limitaciones y advertencias

- Los benchmarks son internos del autor (conjuntos Hard-12 y Remotion TSX propios), sin validacion independiente.
- El ajuste esta especializado en agentes OpenCode y Remotion; puede degradarse en tareas generales fuera de ese dominio.
- Solo se declaran idiomas ingles y tailandes; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion en generacion de codigo y comandos de shell: conviene revisar las salidas antes de ejecutarlas en entornos de produccion.
- Riesgo de sesgo por el dataset de destilacion y ajuste fino, no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio no documenta exenciones ni patentes del modelo base; revise las condiciones del checkpoint Qwen3.5-4B original.
- El modelo MLX solo es ejecutable en Apple Silicon; en otros entornos use las variantes GGUF o bf16.
- La cuantizacion a 4 bits reduce la precision en salidas JSON y TSX largas; el autor recomienda la variante 6-bit para mayor fidelidad.
- No se indica la longitud de contexto ni el numero de tokens de entrenamiento, datos relevantes para planificar integraciones en produccion.
- El repositorio tiene 0 descargas y 0 likes en la informacion disponible: no hay evidencia de uso en comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- Modelo base bf16: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Variante GGUF: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Variante MLX 6-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit
- Compania Remotion GGUF: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Libreria de ejecucion: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
