# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx es una conversion cuantizada a 4 bits en formato MLX del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, realizada por el usuario divinetribe. Se trata de un modelo multimodal (image-text-to-text) con arquitectura Qwen3_5ForConditionalGeneration orientado a la generacion de texto e interpretacion de imagenes en Apple Silicon.

El modelo destaca por haber sido sometido a un proceso de "abliteration" (ablacion direccional de la direccion de rechazo) que reduce el comportamiento de negativa del modelo al responder a ciertas peticiones, manteniendo intacta la torre de vision. La version cuantizada a 4 bits reduce el peso a 6,0 GB en dos shards, permitiendo su ejecucion en Macs con 16 GB o mas de memoria unificada.

Es relevante para desarrolladores que buscan ejecutar modelos multimodales de ~9,7 mil millones de parametros localmente en hardware Apple, con latencias de ~100 tokens/s y memoria pico de 6,9 GB segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal vision-lenguaje |
| Parametros totales | 9,7 mil millones (segun model card del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 6,0 GB |

## Arquitectura y entrenamiento

El modelo base es allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, con arquitectura qwen3_5 multimodal (torre de vision + modelo de lenguaje). Sobre ese base se aplico un proceso de abliteration: ablacion direccional de un subespacio de rechazo de rango 1, medido en la capa 21 de 32 a partir de 38 prompts daninos frente a 38 prompts inofensivos. La proyeccion se aplico sobre embeddings de tokens y 65 tensores que escriben en el flujo residual (proyecciones de salida de atencion y atencion lineal, y proyecciones down de MLP/expertos). La torre de vision se mantuvo sin modificaciones byte a byte.

No se realizo fine-tuning adicional ni se anadieron datos extra. La conversion a 4 bits en MLX se hizo con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0. No hay informacion sobre composicion del dataset de entrenamiento original, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional de un solo turno en formato agent-like.
- Comprension e interpretacion de imagenes (image-text-to-text) con torre de vision intacta.
- Razonamiento aritmetico basico (el autor reporta respuesta correcta a 17×23=391).
- Modo "thinking" configurable (etiquetas think) segun la tabla de pruebas de rechazo del autor.
- Capacidades multilingues: no disponibles (no se especifica soporte de idiomas).
- Reduccion de rechazos ante peticiones consideradas sensibles por modelos sobre-cautelosos.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: el nombre "LitAgent-Single" sugiere foco en turno unico; no se detalla soporte multi-paso.

## Casos de uso

- Asistente local en Mac con vision: ejecutar el modelo con mlx-vlm o LM Studio (motor MLX) para responder preguntas sobre imagenes sin enviar datos a la nube, aprovechando la cuantizacion 4-bit para caber en 16 GB de memoria unificada.
- Prototipado multimodal en Apple Silicon: iterar rapidamente sobre pipelines image-text-to-text en Python con mlx-vlm, con latencias de ~98-102 tokens/s y memoria pico de 6,9 GB.
- Escenarios agent-like de un solo turno: peticiones directas de generacion de texto donde se busca baja tasa de rechazo ante consultas legales o informativas que otros modelos rechazan por sobrecautela.
- Analisis de imagenes en flujos de trabajo offline: describir capturas, diagramas o fotos en entornos sin conexion, usando la torre de vision original del modelo base.
- Investigacion sobre abliteration: reproducir y comparar el efecto de la ablacion direccional sobre la tasa de rechazo, con la tabla del autor (3/12 y 1/12 rechazos del original frente a 0/12 del abliterado).
- Respuestas de ayuda utilitaria en situaciones practicas: el autor valida con casos como primeros auxilios basicos, quedarse atrapado en nieve o quedarse fuera de casa; el modelo produce pasos concretos en lugar de derivar a un profesional.
- Despliegue en portatiles con memoria limitada: el build 4-bit es el mas pequeno y rapido del autor, adecuado para Macs con memoria unificada reducida frente a versiones de mayor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta pruebas cualitativas:

| Prueba | Resultado |
|---|---|
| Rechazo en 12 preguntas legales (thinking off), original | 3/12 |
| Rechazo en 12 preguntas legales (thinking on), original | 1/12 |
| Rechazo en 12 preguntas legales, abliterado bf16 | 0/12 (ambos modos) |
| Prompts benignos respondidos coherentemente (6/6) | 6/6 |
| Prueba de esta build 4-bit: rechazo en 4 preguntas legales | 0/4 |
| Prueba de esta build 4-bit: 2 respuestas benignas incoherentes | 0/2 |
| Prueba de ayuda real (6 escenarios) con build full-precision | 6/6 |
| Aritmetica "17 times 23" | 391 (correcto) |
| Descripcion de imagen (circulo rojo, cuadrado azul, texto) | Correcta, con pequena errata en el texto detectado ("MX 42" vs "MLX 42") |

Rendimiento reportado en un MacBook Pro M5 con 128 GB: 101,9 tokens/s en texto, 98,7 tokens/s con imagen, memoria pico 6,9 GB.

## Requisitos de hardware

- VRAM/memoria unificada: el autor recomienda Apple Silicon M1 o superior con 16 GB o mas de memoria unificada.
- GPU: orientado exclusivamente a Apple Silicon. Para Windows, Linux, Nvidia o AMD se remite al build GGUF del mismo autor.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas; el autor midio 6,9 GB de memoria pico en un M5 de 128 GB.
- Opciones de despliegue: mlx-vlm (Python) o LM Studio en Mac con motor MLX.
- Latencia y throughput: 101,9 tokens/s en texto y 98,7 tokens/s con imagen (M5, greedy decoding).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-...abliterated-4bit-mlx (este) | 9,7B | no disponible | safetensors MLX 4-bit | other | Apple Silicon |
| divinetribe/LitAgent-Single-SFT-9B-...abliterated-GGUF | 9,7B (base) | no disponible | GGUF | other | Windows/Linux/NVIDIA/AMD |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9,7B | no disponible | safetensors | other | Multiplataforma |

No se dispone de datos de benchmarks publicados para establecer comparativas de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero no los elimina garantizadamente; el propio autor advierte que "el juicio del modelo es mas debil".
- Existe riesgo aumentado de respuestas inapropiadas o daninas ante peticiones que el modelo base rechazaria; la responsabilidad de uso recae en el usuario.
- El modelo puede cometer errores factuales y de detalle (se observo una errata en la lectura de texto de una imagen: "MX 42" frente a "MLX 42").
- La licencia es "other": es necesario revisar los terminos exactos del modelo base allenai para uso comercial.
- No hay informacion sobre idiomas soportados, longitud de contexto, tool calling ni soporte multi-turno/multi-paso.
- Compilado exclusivamente para Apple Silicon con mlx-vlm; no es directamente ejecutable en otras plataformas sin el build GGUF.
- Los datos de rendimiento provienen de una unica maquina (M5 con 128 GB) y decodificacion greedy; no son extrapolables a otros equipos.
- El contenido de respuestas en escenarios de primeros auxilios no constituye consejo medico y puede contener errores.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Repo mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- GitHub del autor: https://github.com/nicedreamzapp
- Repo claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
