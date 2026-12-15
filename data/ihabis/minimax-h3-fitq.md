# IHaBiS/MiniMax-H3-FITQ

## Resumen

MiniMax-H3-FITQ es un conjunto de checkpoints cuantizados en formato single-file para ComfyUI derivados del modelo de difusion audio+video MiniMax-H3 (base MiniMaxAI/MiniMax-H3) y de los adaptadores destilados de pocos pasos Lakonik/pi-H3. Lo publica el usuario IHaBiS mediante su herramienta ComfyUI-FITQ, aplicando cuantizacion secuencial por bloques con LDLQ asimetrico por bloques (GPTAQ) en lugar de una cuantizacion post-entrenamiento convencional.

El paquete cubre los modelos de difusion de 19B parametros (variantes FL2VA y Ref2VA, incluidas las versiones pre-fusionadas con pi-H3 a 2 y 4 pasos) y el codificador de texto Qwen3-VL de 32B y 50 capas, lo que suma mas de 51B parametros en el pipeline completo. La propuesta principal es reducir el peso de 37,46 GiB en BF16 hasta 9,26-20,25 GiB segun preset, permitiendo ejecutar el pipeline completo de forma local en GPUs consumer, incluso con 4 GiB de VRAM en el caso mas agresivo, y con una aceleracion reportada de aproximadamente 2,0x frente a GGUF en GPUs Ampere, Ada y Blackwell.

Su relevancia actual es practica: demuestra que una tecnica de cuantizacion con propagacion de error entre bloques y proteccion de capas extremas puede hacer viable un modelo de generacion de video con audio de gran tamano en hardware de consumo, manteniendo SQNR medibles y drift final controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para audio+video, 19B parametros, mas codificador de texto Qwen3-VL 32B (50 capas) |
| Parametros totales | 51B+ en el pipeline completo (19B DiT + 32B TE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8-ConvRot GPTAQ (8 bits por fila, convrot=256), FITQ compact (Attn t4 / MLP t3p5), FITQ ultra (Attn t3p5 / MLP t2p5); capas extremas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors single-file para ComfyUI |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusion (DiT) para generacion conjunta de audio y video, con 19B parametros y 50 bloques transformer, acompanado de un codificador de texto Qwen3-VL de 32B y 50 capas. Los checkpoints derivan de las versiones pruned de Comfy-Org/MiniMax-H3, que conservan la curva AdaLN (`adaln_t_table`) y los islotes en FP32 originales (`video_patch_proj`, `audio_patch_proj`, `final_layer.*`, `rope.inv_freq`) junto con los metadatos de cabecera PDD (`config` / `pdd_steps`). Las variantes pi-H3 incorporan los adaptadores destilados de pocos pasos de Lakonik/pi-H3 v1.5 (2 y 4 pasos) ya fusionados en BF16 antes de cuantizar, de modo que no hace falta cargar un LoRA aparte en inferencia.

La innovacion tecnica esta en el proceso de cuantizacion, no en el entrenamiento: se aplica Asymmetric Block LDLQ (GPTAQ), que propaga trayectorias de activacion emparejadas en BF16 (`X`) y cuantizadas (`X_hat`) de forma secuencial por los 50 bloques, desplazando los pesos objetivo mediante `W* = W + alpha W C (H_hat + lambda I)^-1` antes de la codificacion en base rotada LDLQ / Trellis Viterbi, con el fin de cancelar el error acumulado aguas arriba. Los bloques primero y ultimo (`blocks.0`/`layers.0` y `blocks.49`/`layers.49`) se mantienen en BF16 exacto, igual que `embed_tokens` y `visual.*` en el codificador de texto. Los parametros de cuantizacion reportados son `alpha=0.5` (DiT base) o `alpha=1.0` (pi-H3), `damp=0.01`, `gptaq_damp=0.05`, `max_rel_shift=0.35`, `beam=32` y `protect_edges=True` con 192 capas cuantizadas, ejecutado sobre una NVIDIA GeForce RTX 5090.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video) con pista de audio asociada.
- Variantes FL2VA (first-last frame to video+audio) y Ref2VA (referencia a video+audio).
- Generacion en pocos pasos mediante adaptadores destilados pi-H3 v1.5 (2 y 4 pasos) ya integrados en los pesos.
- Codificacion de prompts con Qwen3-VL 32B, lo que aporta comprension multimodal de la entrada de texto e imagen.
- Inferencia acelerada con Tensor Cores INT8 mediante GEMM CUTLASS de comfy-kitchen, con soporte nativo en Linux y Windows (CUDA Driver + NVRTC, sin necesidad de Visual Studio, `cl.exe`, `g++` ni `ptxas`).
- Decodificacion Trellis 16x16 a bloques INT8 en tiempo de ejecucion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: el modelo es generativo de medios, no conversacional.

## Casos de uso

- Generacion de clips de video con audio en estaciones de trabajo con GPU consumer: los checkpoints FITQ compact (10,98 GiB) y ultra (9,26 GiB) permiten cargar el DiT en GPUs de 12-16 GiB de VRAM y producir video con audio sin salir de ComfyUI.
- Prototipado rapido de ideas creativas en portatiles: la variante pi-H3 2-step en preset ultra reduce el peso a 9,26 GiB y el numero de pasos a 2, lo que hace viable iterar en un portatil con 4 GiB de VRAM (pico reportado de 2,25 GiB).
- Animacion de imagen a video (FL2VA): fijando primer y ultimo fotograma se pueden generar transiciones con audio sincronizado para piezas de motion graphics o demostraciones de producto.
- Generacion condicionada por referencia (Ref2VA): util para mantener coherencia de estilo o identidad visual entre clips encadenados en una misma pieza.
- Pipelines de produccion en ComfyUI: al ser single-file safetensors con metadatos PDD y sin LoRA externo, se integran directamente en grafos de nodos y flujos automatizados de renderizado por lotes.
- Investigacion sobre cuantizacion de modelos de difusion: los checkpoints publicados incluyen SQNR medio y drift final por archivo, lo que permite reproducir y comparar tecnicas GPTAQ frente a GGUF u otras aproximaciones.
- Despliegue en entornos Windows sin toolchain de compilacion: el soporte nativo CUDA via NVRTC evita instalar compiladores, simplificando la puesta en marcha en equipos de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de cuantizacion (SQNR medio y drift final) y tiempos de cuantizacion, resumidas a continuacion:

| Checkpoint | Preset | Tamano | Reduccion vs BF16 | SQNR medio | Drift final | Tiempo de cuantizacion |
|---|---|---:|---:|---:|---:|---:|
| FL2VA pruned INT8-ConvRot | INT8 per-row | 20,25 GiB | -46,0% | 37,90 dB | 0,0186 | 11m 46s |
| FL2VA pruned FITQ compact | Attn t4 / MLP t3p5 | 10,98 GiB | -70,7% | 17,89 dB | 0,0644 | 11m 38s |
| Ref2VA pruned INT8-ConvRot | INT8 per-row | 20,25 GiB | -46,0% | 37,92 dB | 0,0183 | 11m 05s |
| Ref2VA pruned FITQ compact | Attn t4 / MLP t3p5 | 10,98 GiB | -70,7% | 17,90 dB | 0,0813 | 11m 19s |
| FL2VA pi-H3 1.5 2-step compact | Attn t4 / MLP t3p5 | 10,98 GiB | -70,7% | 17,89 dB | 0,0734 | 16m 58s |
| FL2VA pi-H3 1.5 2-step ultra | Attn t3p5 / MLP t2p5 | 9,26 GiB | -75,3% | 13,68 dB | 0,1175 | 34m 23s |
| FL2VA pi-H3 1.5 4-step compact | Attn t4 / MLP t3p5 | 10,98 GiB | -70,7% | 17,86 dB | 0,0755 | 17m 17s |
| FL2VA pi-H3 1.5 4-step ultra | Attn t3p5 / MLP t2p5 | 9,26 GiB | -75,3% | 13,65 dB | 0,1105 | 34m 24s |

El autor reporta ademas una velocidad de inferencia de aproximadamente 2,0x frente a GGUF en GPUs Ampere, Ada y Blackwell, y un pico de VRAM de 2,25 GiB en el escenario de 4 GiB de VRAM.

## Requisitos de hardware

- VRAM estimada: el pipeline completo (DiT + TE) puede ejecutarse con un pico de 2,25 GiB segun la model card; el checkpoint DiT mas pequeno pesa 9,26 GiB en disco y el mayor 20,25 GiB, por lo que el espacio en disco ronda los 10-21 GiB por archivo.
- GPUs recomendadas: NVIDIA Ampere, Ada o Blackwell para aprovechar los Tensor Cores INT8 mediante CUTLASS; el autor cuantizo sobre RTX 5090.
- GPU consumer: si, el pipeline se presenta como ejecutable en un portatil con 4 GiB de VRAM; los presets compact y ultra estan pensados para GPUs de gama media.
- Opciones de despliegue: ComfyUI con el nodo/extension ComfyUI-FITQ (repositorio github.com/IHaBiS02/ComfyUI-FITQ), en Linux y Windows nativos con CUDA Driver y NVRTC. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible de forma numerica; solo se indica la comparacion cualitativa de ~2,0x frente a GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-FITQ (este) | 19B DiT + 32B TE (51B+) | no disponible | SQNR 13,65-37,92 dB segun preset; ~2,0x vs GGUF | minimax-h3-community-license-agreement | Hugging Face, 1301 descargas, 2 likes |
| MiniMax-H3 (BF16 original) | 19B DiT + 32B TE | no disponible | Referencia sin cuantizar (37,46 GiB el DiT) | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Comfy-Org/MiniMax-H3 pruned | 19B DiT | no disponible | BF16 pruned, base de esta cuantizacion | no disponible | Hugging Face (Comfy-Org/MiniMax-H3) |
| Lakonik/pi-H3 | adaptadores LoRA destilados | no disponible | 2 y 4 pasos, requiere cargador LoRA | no disponible | Hugging Face (Lakonik/pi-H3) |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de video de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Los presets FITQ compact y ultra degradan la fidelidad numerica de forma notable (SQNR de 17,89 dB y 13,68 dB frente a 37,90 dB en INT8-ConvRot), con drift final de hasta 0,1175; pueden aparecer artefactos visuales o de audio en funcion del preset elegido.
- El preset ultra tarda mas del doble en cuantizarse (34m frente a 11m) y su calidad no esta validada con benchmarks publicos de generacion.
- No se documentan sesgos, cobertura de idiomas ni evaluaciones de seguridad del modelo base; la model card no aporta informacion al respecto.
- La inferencia acelerada depende de comfy-kitchen y de Tensor Cores INT8 en GPUs Ampere o superiores; en hardware anterior el rendimiento puede degradarse o no ser compatible.
- El repositorio ocupa 142,9 GB en total, por lo que conviene descargar solo los archivos necesarios.
- Al ser un modelo de generacion de video y audio, existe riesgo de producir contenido sintetico realista; no se mencionan mecanismos de marca de agua o filtrado en la informacion disponible.
- Los checkpoints son single-file para ComfyUI; no se garantiza compatibilidad con otros runtimes de difusion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IHaBiS/MiniMax-H3-FITQ
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo pruned de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Adaptadores pi-H3: https://huggingface.co/Lakonik/pi-H3
- Extension ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
