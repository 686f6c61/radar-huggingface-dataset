# MATLOWAI/ltx-2.5-turbo-shrink

## Resumen

LTX-2.5 Turbo Shrink es un conjunto de adaptadores LoRA y "basins" de espacio latente publicados por MATLOWAI sobre el modelo base LTX-2.5 (22B, audio-visual) de Lightricks. No es un modelo generativo independiente: son ficheros de pesos de pequeno tamano (4,78 MiB y 144,7 KiB) que modifican el comportamiento del modelo base en tareas de generacion de video a partir de texto, con enfasis en la coherencia audio-video.

El paquete incluye tres ficheros verificados: dos "atlas espaciales" (pre-cliff B10+16+22 y late B32+36+40) que actuan sobre las capas tempranas y tardias del transformer, y un "dial acustico" de 148 KB que permite controlar el timbre y la ambiencia del audio con una semilla fija. El autor reporta mejoras de +6,9 % en DINO sobre 12 clips OOD no vistos, CLIP 29,51 y una generacion HD 1280x768 en 14,8 s, unas 10 veces mas rapida que el DeRoPE HD de MiniMax-H3.

La relevancia actual es metodologica: el trabajo documenta un "pre-cliff" espectral (caida de rango efectivo de PR 117,8 a 17,6 a partir del bloque 26) y propone insertar los adaptadores antes de esa caida, ademas de ofrecer recetas listas para ComfyUI con nodos personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / adaptadores de espacio latente sobre LTX-2.5 (22B audio-visual, transformer de difusion) |
| Parametros totales | No disponible para los adaptadores (pesos de 4,78 MiB y 144,7 KiB); modelo base 22B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (inherits-upstream-base-and-adapter-license) |
| Formato de pesos | safetensors (basin.safetensors) y grafos JSON de ComfyUI |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre LTX-2.5, un modelo de difusion audio-visual de 22B parametros. El autor describe un fenomeno de "spectral plunge" en el que el rango efectivo (participation ratio) de la destilacion AV Rank-450/384 cae de 117,8 a 17,6 a partir del bloque 26, y de forma analoga en el flujo de audio en los bloques 42-47. Los basins espaciales se colocan antes de esa caida (bloques 10, 16 y 22) para preservar diversidad, y un segundo atlas se aplica en bloques tardios (32, 36, 40) para detalle e iluminacion.

El dial acustico opera sobre los bloques 36, 40 y 44 del flujo de audio y permite variar timbre y ambiencia (dispersion espectral de 3,52 dB, SpecDiv 11,85) manteniendo la semilla bloqueada y sin degradar la nitidez del video (TOP lap 11,96). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la aplicacion de adaptadores "zero-hook" (cargables en `LoraLoaderModelOnly` sin nodos personalizados) y el uso de `MAIDialBasinRack` / `MAIDialTurboUnclamp` para el control por pasos.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con salida audio-visual conjunta.
- Control de audio por "dial acustico": variacion de timbre y ambiencia con semilla fija.
- Generacion HD 2x (1280x768) con DeRoPE conjunto en 14,8 s segun el autor.
- Reduccion de shimmer en HD (tCos +0,075 reportado).
- Amplificacion de separacion de basins con la misma semilla (DINO 1,051x, PatD 1,125x).
- Integracion en ComfyUI mediante grafos JSON y nodos `MAIDialBasinRack`, `MAIDialTurboUnclamp` y `MAIDialTurboUnclamp`.
- Carga directa en `LoraLoaderModelOnly` de ComfyUI para los ficheros zero-hook.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips publicitarios audio-visuales: el dial acustico permite ajustar la ambiencia y el timbre de la pista de audio sin regenerar el video, manteniendo la semilla y por tanto la composicion visual.
- Prototipado rapido de storyboards en HD: la generacion 1280x768 en 14,8 s permite iterar sobre variantes de escena antes de renderizar en calidad final.
- Postproduccion de video con control de coherencia temporal: los basins pre-cliff (bloques 10, 16, 22) preservan diversidad espacial y reducen el colapso de rango observado tras el bloque 26.
- Integracion en pipelines de ComfyUI para artistas tecnicos: los grafos JSON incluidos y los nodos `MAIDialBasinRack` permiten montar flujos reproducibles sin escribir codigo.
- Investigacion sobre destilacion de modelos de difusion: el trabajo documenta el "spectral plunge" y ofrece una metodologia reproducible para insertar adaptadores antes de la caida de rango.
- Generacion de video con audio sincronizado para redes sociales: el modelo base LTX-2.5 produce audio y video conjuntamente, y el dial acustico ajusta el resultado sin reentrenar.
- Evaluacion comparativa de adaptadores LoRA: los ficheros son pequenos (4,78 MiB y 144,7 KiB) y cargables en vanilla `LoraLoaderModelOnly`, lo que facilita pruebas A/B en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor reportado | Contexto |
|---|---|---|
| OOD12 DINO | 26,06 (+6,9 %) | 12 clips OOD no vistos, basin pre-cliff B10/16/22 |
| TOP CLIP | 29,51 | Basin pre-cliff |
| tCos | 0,9250 | Basin pre-cliff |
| Tiempo por clip | 3,08 s | Basin pre-cliff |
| Dispersion espectral de audio | 3,52 dB | Dial acustico, semilla bloqueada |
| SpecDiv | 11,85 | Dial acustico |
| TOP lap (video) | 11,96 | Dial acustico |
| DeRoPE HD 1280x768 | 14,8 s | 10x mas rapido que MiniMax-H3 HD DeRoPE |
| tCos en HD | +0,075 | Reduccion de shimmer |
| Separacion de basins | DINO 1,051x, PatD 1,125x | Misma semilla, HD DeRoPE |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base LTX-2.5 (22B), no de los adaptadores (que suman menos de 10 MiB).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base se requiere GPU de gama alta (A100, H100 o similar), aunque no se confirma.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI (con `ComfyUI-Dials` y `ComfyUI-MAINodes` para los nodos personalizados; los ficheros zero-hook cargan en `LoraLoaderModelOnly` sin nodos extra).
- Latencia y throughput: 3,08 s/clip para el basin pre-cliff y 14,8 s para HD 1280x768 DeRoPE, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 Turbo Shrink (este) | Adaptadores sobre 22B | No disponible | OOD12 DINO 26,06; HD DeRoPE 14,8 s | other (hereda base y adaptador) | Hugging Face, 0 descargas, 0 likes |
| MiniMax-H3 Turbo Shrink | Adaptadores sobre 22B video+imagen | No disponible | HD DeRoPE ~10x mas lento que LTX-2.5 segun el autor | other (hereda) | Hugging Face (MATLOWAI) |
| Ideogram 4.6 Turbo Shrink | Adaptadores sobre 9,3B | No disponible | 0,76 s 2-step single-file | other (hereda) | Hugging Face (MATLOWAI) |
| Qwen-Image 2.1 Turbo Shrink | Adaptadores sobre 32 bloques | No disponible | TOP OOD CLIP 29,81 | other (hereda) | Hugging Face (MATLOWAI) |

La comparativa se limita a la familia Turbo Shrink del mismo autor; no se dispone de datos de modelos de terceros equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.
- Los benchmarks son autoinformados por el autor y no se acompanan de codigo de evaluacion publico en la informacion disponible.
- Licencia "other" que hereda las condiciones del modelo base LTX-2.5 y del adaptador; es necesario revisar la licencia upstream antes de uso comercial.
- Los adaptadores requieren el modelo base LTX-2.5 (22B), por lo que el coste real de despliegue es el del modelo base, no el de los ficheros de 4,78 MiB.
- Algunos ficheros requieren nodos personalizados (`ComfyUI-Dials`, `ComfyUI-MAINodes`); solo los zero-hook cargan en ComfyUI estandar.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos del modelo de video.
- No se documentan idiomas soportados ni limitaciones de contexto.
- El modelo base es de generacion de video y audio; no es adecuado para tareas de texto, codigo o razonamiento.
- La fecha de creacion del repositorio (2026-12-14) y el tamano del repo (0,0 GB) no son coherentes con los ficheros descritos en la model card; conviene verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodologia: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- DeTangle Research Code: https://github.com/matlowai/DeTangle
- Coleccion MiniMax-H3 Turbo Shrink: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Coleccion Ideogram 4.6 Turbo Shrink: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Coleccion Qwen-Image 2.1 Turbo Shrink: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Demos DeRoPE: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=ltx25hd y https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-derope&derope=ltx25
- Pareto OOD12: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ltx25_exp44b_ood12
- Grid 2D de profundidad: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ltx25_exp44a_2d_grid
