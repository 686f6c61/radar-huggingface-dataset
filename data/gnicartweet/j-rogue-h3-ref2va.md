# gnicartweet/J-Rogue-H3-ref2va

## Resumen

J-Rogue-H3-ref2va es un LoRA de generacion de video "reference-to-video" entrenado sobre el modelo base MiniMax H3 (arquitectura `minimax_h3_ref2va`), publicado por el usuario gnicartweet. Su proposito es fijar la identidad visual de un personaje ficticio, J-Rogue, de modo que cualquier generacion que use la palabra clave `j-rogue` mantenga de forma consistente su rostro, paleta de colores y tatuajes a partir de una o varias imagenes de referencia.

El repositorio pesa 0,6 GB e incluye tres checkpoints safetensors de dos ejecuciones de entrenamiento (`v4` y `v6c`), todos ellos LoRA de rango 16 (linear) y 16 (conv) en BF16, entrenados con Ostris AI Toolkit sobre ComfyUI. No es un modelo autonomo: requiere el modelo base MiniMax H3 y el flujo de trabajo "Reference to Video" de ComfyUI para funcionar.

Es relevante para desarrolladores de contenido generativo que necesiten coherencia de personaje en video sin reentrenar el modelo completo, porque un LoRA de ~0,6 GB se aplica en tiempo de carga con una fuerza de 1.0 y permite iterar caracterizaciones sin tocar los pesos del DiT base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax H3 (DiT con bloques token-refiner; arch `minimax_h3_ref2va`) |
| Parametros totales | No disponible (el LoRA es de rango 16 en 416 tensores; no se indica numero de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | BF16 para los adaptadores; el modelo base usa cuantizacion nvfp4 en el text encoder Qwen3VL-32B |
| Idiomas soportados | No disponible (no se declaran; el prompt de la model card esta en ingles) |
| Licencia | other (licencia "other", no se detallan terminos) |
| Formato de pesos | safetensors (3 checkpoints: v4, v6c_step250, v6c_step500) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el modelo MiniMax H3, un modelo de difusion de video con arquitectura DiT (Diffusion Transformer). Segun la model card, la cobertura del adaptador es de 416 tensores: capas `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1` y `mlp.fc2` en los 50 bloques DiT, mas los 2 bloques token-refiner. Queda excluida la proyeccion `adaln_proj`. No hay LoRA sobre el text encoder, que es Qwen3VL-32B cuantizado a nvfp4 y se mantiene congelado durante el entrenamiento.

El entrenamiento se hizo con Ostris AI Toolkit (RunComfy) en versiones 0.13.19 (v4) y 0.14.3 (v6c). Hiperparametros: rango 16 lineal + 16 conv, learning rate 1e-4, optimizador AdamW8bit, scheduler `flowmatch` y guidance loss activada con objetivo 3.5. Se uso el adaptador auxiliar `ostris/minimax_h3_training_adapter` (ref2va v1). El dataset de v4 constaba de 12 clips y 10 imagenes de referencia en una rejilla de 39 frames a 768p; el de v6c es mayor (3 epocas en 500 pasos frente a 41 epocas en v4), aunque la model card no detalla su composicion exacta.

## Capacidades

- Generacion de video "reference-to-video" con identidad de personaje fija a partir de imagenes de referencia.
- Trigger word exacto `j-rogue` (minusculas, con guion) que debe preceder al prompt.
- Estilo visual de personaje J-Rogue: pelo rubio miel a la altura de la barbilla y hombros, ojos marrones, paleta blanco/negro/oro y seis tatuajes fijos (ancla, camara, nudo celta, circulo solar, cabeza alien, mandala).
- Prompts en ingles (ejemplo de la model card: `j-rogue, walking through the club entrance, confident stride, purple club lighting`).
- Clips a aproximadamente 768p y 24 fps, con longitudes sobre las rejillas de 22/39/56/73/90/107/124 frames.
- Compatible con el pipeline OpenH3-IR para lip-sync, segun se cita en el historial de versiones (clip de muestra con linea sincronizada).
- No se documentan capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- **Series de video con personaje recurrente:** aplicar el LoRA con fuerza 1.0 en el nodo LoRA Loader del workflow "Reference to Video" para mantener rostro, paleta y tatuajes entre clips, evitando derivas de identidad que obligarian a reentrenar.
- **Prototipado de personajes ficcionales:** los tres checkpoints (v4 final, v6c paso 250 y v6c paso 500) permiten comparar dos ejecuciones de entrenamiento y elegir la que mejor fije el personaje antes de encargar produccion.
- **Recuperacion de identidad en planos complejos:** usar la rama de referencia con una o varias imagenes de J-Rogue para planos en entornos oscuros como un club, donde la consistencia facial suele degradarse.
- **Lip-sync sobre el personaje:** combinar el LoRA con el pipeline OpenH3-IR para generar clips con frase sincronizada, como la linea de prueba "You will get used to it. Everybody does.".
- **Produccion de contenido vertical en ComfyUI:** generar clips de 22 o 39 frames a 24 fps y 768p aptos para redes sociales, con el personaje bloqueado y sin coste de reentrenamiento.
- **Alineacion de assets previos:** los modelos hermanos del mismo autor (`J-Rogue_v2`, `j-rogue-merged-v1`) producen imagenes estaticas; el LoRA se aplica sobre imagenes de referencia generadas con esos modelos para llevar la misma estetica a video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible para el LoRA; el gasto dominante es el del modelo base MiniMax H3 mas el text encoder Qwen3VL-32B, cuantizado a nvfp4. No se publican cifras totales.
- GPU recomendadas: no disponible. El uso de Qwen3VL-32B indica GPUs con VRAM alto (clase A100/H100/RTX 5090), aunque la model card no lo especifica.
- Ejecucion en GPU consumer: no disponible; el peso del LoRA es de 0,6 GB, pero el requisito real depende del modelo base.
- Despliegue: ComfyUI (workflow "MiniMax H3: Reference to Video" oficial), con el nodo LoRA Loader entre el model loader y el sampler a fuerza 1.0. Otros backends (vLLM, llama.cpp, Ollama, TGI) no son aplicables a un LoRA de video.
- Latencia y throughput: no disponible. La model card solo indica resolucion ~768p, 24 fps y rejillas de frames.
- Entrenamiento: trainers ai-toolkit 0.13.19 y 0.14.3 sobre RunComfy; el v4 completo hizo 41 epocas en 500 pasos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA de character lock sobre MiniMax H3). Como referencias del mismo autor se listan `gnicartweet/J-Rogue_v2` y `gnicartweet/j-rogue-merged-v1`, pero corresponden a familias SD/Flux y no son equivalentes en tarea.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita el modelo base `Comfy-Org/MiniMax-H3` y arquitectura `minimax_h3_ref2va`; no funciona con otros modelos.
- El trigger word es estricto: `j-rogue` en minusculas con guion; el dataset se etiqueto con ese literal (nombre interno `jamie`).
- Excluye el LoRA del text encoder, por lo que el control textual depende del prompt y del adaptador congelado Qwen3VL-32B.
- La model card no detalla la composicion del dataset v6c, lo que limita la reproducibilidad del checkpoint mas reciente.
- No se declaran idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no aplica de forma directa por ser un modelo de video, pero no hay evaluacion de coherencia temporal publicada.
- La licencia es "other" sin terminos explicitos; debe consultarse antes de uso comercial.
- El personaje se presenta como ficticio y adulto (29 anos), con la caveat de contenido tematico de club nocturno; conviene revisar la politica del pipeline antes de publicar.
- Los checkpoints son estaticos (v4 de octubre de 2026; v6c de diciembre de 2026) y no hay indicios de mantenimiento mas alla del autor.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/gnicartweet/J-Rogue-H3-ref2va
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo hermano (stills LoRA): https://huggingface.co/gnicartweet/J-Rogue_v2
- Modelo hermano (merge Flux/SD): https://huggingface.co/gnicartweet/j-rogue-merged-v1
- Adaptador de entrenamiento referenciado: `ostris/minimax_h3_training_adapter`
