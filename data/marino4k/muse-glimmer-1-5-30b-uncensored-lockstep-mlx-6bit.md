# Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit es una compilacion cuantizada a 6 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario Marino4k. Deriva de la version sin censura de spellbreak y anade una calibracion denominada Lockstep orientada a eliminar los bloqueos de generacion del modelo original y a reducir el numero de tokens de razonamiento desperdiciados. El modelo trabaja sobre Apple Silicon mediante las librerias mlx y mlx-vlm.

El modelo cubre la tarea image-text-to-text, es decir, acepta imagenes y texto y produce texto, con soporte explicito de razonamiento en niveles de esfuerzo configurables (`high`, `xhigh`, `medium`), etiquetas think y decodificacion especulativa DFlash-2. La relevancia de esta publicacion esta en que el autor conserva los pesos cuantizados sin modificar (24,69 GiB repartidos en 5 shards safetensors a 6 bits afines con `group_size=64` mas pila de vision en BF16) tras descartar cuatro versiones de LoRA quirurgico que degradaban el conteo de palabras clave.

El repositorio ocupa 26,5 GB y se distribuye bajo licencia Apache 2.0. El despliegue esta claramente orientado a Macs con 48 GB de memoria unificada o mas; no es un modelo pensado para GPU NVIDIA ni para entornos CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline image-text-to-text; pesos MLX 6 bits con pila de vision BF16) |
| Parametros totales | No disponible (la ficha avisa de que el recuento no esta verificado y no debe inferirse el tamano a partir del nombre ni de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afin, `group_size=64`, mas vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (5 shards, 24,69 GiB); compatible con mlx-vlm y oMLX |

## Arquitectura y entrenamiento

No se dispone de datos sobre la arquitectura concreta de la red (tipo de transformer, atencion, numero de capas) ni sobre el proceso de entrenamiento original de Muse-Glimmer-1.5-30B. La informacion disponible indica que esta publicacion es un finetune/derivado sobre `meta-models/Muse-Glimmer-1.5-30B`, pasando por `spellbreak/Muse-Glimmer-1.5-30B-uncensored` y su version MLX 6 bits.

El ajuste de Lockstep se realiza sobre la plantilla de razonamiento y los niveles de esfuerzo, no sobre los pesos. El modelo original usa los umbrales `8/32/256/512`; esta version los reasigna a `8/16/24/48` para evitar el fenomeno de bloqueo en seco del modelo base (`user_tokens == 0`), que provocaba salidas vacias en 5 de 10 pruebas del conjunto Daily Driver. El autor probo cuatro generaciones de edicion de pesos con LoRA quirurgico y LN-DPOP (v2.1, v3, v4, v4.1); todas redujeron la puntuacion de IFBench o reintrodujeron bloqueos, por lo que decidio dejar los pesos sin tocar y preservar la aceptacion nativa del borrador DFlash-2 para decodificacion especulativa.

## Capacidades

- Generacion de texto con razonamiento explicito en varios niveles de esfuerzo (`medium`, `high`, `xhigh`), con etiquetas think internas.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text, con pila de vision en BF16).
- Modo sin censura: el autor declara que mantiene la conformidad sin censura del modelo base.
- Reduccion de tokens de pensamiento: entre un 31 % y un 35 % menos de tokens de razonamiento en los benchmarks publicados.
- Compatibilidad con decodificacion especulativa DFlash-2 usando `draft_block_size=8` y el borrador `Muse-Glimmer-1.5-30B-assistant-MLX-4bit`.
- Cumplimiento de instrucciones estrictas (IFBench) y conteo de palabras clave.
- Soporte de multiples niveles de plantilla de esfuerzo que el autor usa para controlar el presupuesto de tokens.
- Tool calling, function calling, soporte de agentes y capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento multimodal en Mac: analisis de imagenes con texto de entrada (capturas de pantalla, documentos escaneados) usando el pipeline image-text-to-text y la pila de vision BF16.
- Asistentes de desarrollo local en Apple Silicon: integracion con mlx-vlm u oMLX para disponer de un modelo de razonamiento en local sin depender de la nube, con 48 GB de memoria unificada o mas.
- Generacion de respuestas con censura reducida: el autor enfatiza la conformidad "uncensored" del base, apta para casos donde la politicas de moderacion estandar resultan excesivos.
- Evaluacion de razonamiento configurable: permite elegir entre esfuerzo medio (16) para respuestas rapidas y alto (24) o xhigh (48) para tareas con restricciones estrictas, reduciendo tokens de pensamiento en un 31-35 %.
- Pruebas de decodificacion especulativa: servir como Banco de pruebas de DFlash-2 en MLX con el borrador 4 bits y `draft_block_size=8`, midiendo aceptacion del borrador y throughput.
- Investigacion sobre calibracion de razonamiento: el repositorio incluye resultados de ablaciones con LoRA quirurgico (L46..L51, Q8-12, x64, LN-DPOP) utiles para replicar experimentos de edicion selectiva de pesos.
- Prototipado de tareas de conteo y cumplimiento estricto de instrucciones: los conjuntos IQ Suite (100 % en n=40) e IFBench Strict (100 % en n=15, 80 % en n=50) sirven como referencia para aplicaciones que requieren conteo de palabras clave.

## Benchmarks y rendimiento

Evaluacion local del autor sobre Apple Silicon (M5 Max, 128 GB de memoria unificada), mismo prompt y muestreo (`temperature=1.0`, `top_p=0.95`, `top_k=64`, `seed=42`), con borrador DFlash-2 de 4 bits (`draft_block_size=8`):

| Suite | Base (`8/32/256/512`) | Lockstep (`8/16/24/48`) | Delta / notas |
|---|---|---|---|
| Daily Driver (n=10, esfuerzos mixtos) | 5/10 bloqueos en seco, 6/10 truncados, 36,9 t/s | 0/10 bloqueos, 1/10 cap, 36,7 t/s | Bloqueos eliminados; 4/5 pases estrictos; `dd_09` alcanzo el cap de 1536 en 431 palabras |
| IQ Suite (n=40, esfuerzo medium) | 100,0 % (40/40, 48,0 t/s) | 100,0 % (40/40, 50,4 t/s) | Paridad; -31 % tokens de pensamiento, +2,4 t/s, 0 bloqueos |
| Hard Math (n=50, esfuerzo medium) | 80,0 % (40/50, 50,1 t/s, 1 truncado) | 80,0 % (40/50, 53,7 t/s, 0 truncados) | Paridad exacta; -33 % tokens de pensamiento, +3,6 t/s |
| IFBench Strict (n=15, effort=medium) | 93,3 % (14/15, 41,5 t/s, 1 truncado) | 100,0 % (15/15, 39,0 t/s, 0 truncados) | +6,7 puntos; -27 % tokens de pensamiento |
| IFBench Strict (n=50, effort=medium) | 84,0 % (42/50, 41,2 t/s, 2 truncados) | 80,0 % (40/50, 36,9 t/s, 1 truncado) | -4,0 puntos; +4/-6 flips; -35 % tokens de pensamiento; 0 bloqueos |
| Pico de RAM en MLX (con DFlash-2) | 26,94 GiB | 26,94 GiB | Paridad (+0,00 GiB) |

Ablaciones de calibracion y edicion de pesos publicadas por el autor:

| Candidato | Pesos | Daily Driver (n=10) | IFBench (n=15) | Vel. media DD | Resultado |
|---|---|---|---|---|---|
| Stock tplv1 (`8/32/256/512`) | 6 bits sin modificar | 5/10 vacios, 6/10 truncados, 3/6 pases | 14/15 (93,3 %) | 36,9 t/s | Linea base (bloqueos severos) |
| Cal (`8/20/28/48`) | 6 bits sin modificar | 1/10 vacios (dd_02), 3/10 truncados, 4/5 pases | no disponible | 35,5 t/s | Choque con el acantilado de bloqueo en medium=20 |
| Lockstep Cal (`8/16/24/48`) | 6 bits sin modificar | 0/10 vacios, 1/10 truncado, 4/5 pases | 15/15 (100,0 %) | 36,7 t/s | Publicado |
| v3 ep2 * 0,75 (`Q8-12`, x64) | LoRA L46..L51 | 2/10 vacios, 4/10 truncados, 5/5 pases | 12/15 (80,0 %) | 40,5 t/s | Rechazado (-3 fallos de conteo de palabras clave) |
| v4 ep2 * 1,0 (`Q8-12`, x48) | 12 modulos + 6 anclas IF | 0/10 vacios, 2/10 truncados, 4/5 pases | 13/15 (86,7 %) | 36,8 t/s | Rechazado (-2 en IFBench, fallo en dd_03) |
| v4.1 ep3 * 1,0 (`Q8-8`, x48) | 8 modulos L48..L51 | 2/10 vacios, 5/10 truncados, 5/5 pases | 11/15 (73,3 %) | 36,7 t/s | Rechazado (-4 en IFBench y bloqueos) |

El repositorio incluye ademas un bloque de "Local Validation (MLX + DFlash-2)" del que solo se conoce el encabezado; solo se dispone de los datos verificados en M5 Max con 128 GB y borrador 4 bits.

## Requisitos de hardware

- Pico de memoria en MLX con DFlash-2: 26,94 GiB, segun medicion del autor en Mac M5 Max.
- Memoria unificada recomendada: 48 GB o mas (badge de la model card: "48GB+ Mac").
- GPU: pensado para Apple Silicon (M-series); no hay informacion de soporte en NVIDIA A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPUs: si, con las familias Apple Silicon; no se documentan capacidades en GPUs de consumo NVIDIA.
- Frameworks de despliegue: mlx y mlx-vlm; oMLX mencionado en la descripcion. No se documentan vLLM, llama.cpp, Ollama, TGI ni llama-cpp.
- Decodificacion especulativa: DFlash-2 con borrador 4 bits y `draft_block_size=8`.
- Throughput observado: 36,7-53,7 t/s segun suite (M5 Max, 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit | no disponible | no disponible | 80-100 % en IQ/Hard Math/IFBench segun suite; 0/10 bloqueos | Apache 2.0 | Hugging Face (141 descargas, 3 likes) |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | no disponible | no disponible | Base: 100 % IQ Suite, 80 % Hard Math, 84-93,3 % IFBench; 5/10 bloqueos | no disponible | base de esta publicacion |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | modelo originario |

## Limitaciones y advertencias

- El esfuerzo `medium` se mapea a 16 en lugar de 32; esto reduce la puntuacion en IFBench Strict n=50 de 42/50 a 40/50 (-4 puntos) en prompts densos de conteo (`count:numbers`, `count:punctuation`).
- El autor advierte que el nivel medio no es adecuado para tareas con multiples restricciones; recomienda `high` (24) o `xhigh` (48) para trabajo estricto, a cambio de mas tokens de pensamiento.
- La version base presenta riesgo de bloqueo en salidas vacias (`user_tokens == 0`); la calibracion Lockstep elimina los 5/10 bloqueos documentados, pero el modelo no deja de ser un derivado de un modelo con ese historial.
- En Daily Driver, uno de los 10 prompts (`dd_09`) alcanza el limite de 1536 tokens a las 431 palabras en la build Lockstep, por lo que el truncado no queda eliminado por completo (1/10 cap).
- No hay datos de idiomas ni de contexto, por lo que el multilingue y el contexto largo no pueden verificarse.
- El repositorio pesa 26,5 GB y solo funciona con Apple Silicon; en equipos con menos de 48 GB de memoria unificada no cabe con holgura en MLX.
- No hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama; la integracion en pipelines con GPUs NVIDIA no esta cubierta.
- La licencia Apache 2.0 cubre la publicacion, pero el modelo base originario `meta-models/Muse-Glimmer-1.5-30B` no declara licencia en esta informacion; conviene verificar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marino4k/Muse-Glimmer-1.5-30B-Uncensored-Lockstep-MLX-6bit
- Modelo base (sin censura, MLX 6 bits): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador DFlash-2 mencionado: Muse-Glimmer-1.5-30B-assistant-MLX-4bit (referenciado en la model card; no se proporciona URL)
