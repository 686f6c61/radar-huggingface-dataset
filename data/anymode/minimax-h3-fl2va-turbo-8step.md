# anyMODE/minimax-h3-fl2va-turbo-8step

## Resumen

`anyMODE/minimax-h3-fl2va-turbo-8step` es una coleccion de LoRAs de destilacion de pasos y CFG para MiniMax-H3 en su variante `fl2va` (generacion de video con audio a partir de texto), publicada por el usuario anyMODE el 21 de diciembre de 2026. El objetivo es reducir la inferencia del modelo base a 8 pasos de muestreo con `CFG=1.0`, lo que elimina la necesidad de clasificador libre de guia y recorta de forma notable el coste computacional por clip.

No es un modelo autonomo: se aplica sobre los pesos de MiniMax-H3-FL2VA (en `bf16` o en la variante podada `int8_convrot`) dentro de ComfyUI. El repo incluye, ademas de los LoRA turbo, una VAE de video degrid (`minimax_h3_video_vae_degrid_r4_fp16.safetensors`, 5,0 GB) que el autor recomienda como pieza del pipeline.

Su relevancia es practica: la generacion de video con audio sincronizado consume mucha VRAM y tiempos de muestreo largos, y este tipo de destilaciones permiten pasar de decenas de pasos a 8 sin cambiar la arquitectura subyacente. La recomendacion por defecto del autor es `minimax_h3_8step_turbo_v3.6_soup3_r64.safetensors` (677 MB, rango 64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilacion de pasos y CFG sobre MiniMax-H3-FL2VA (text-to-video con audio) |
| Parametros totales | No disponible (LoRA de 321 MB a 677 MB segun version; rango 64 en la version recomendada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en safetensors; el modelo base se ofrece en `bf16` y en una variante podada `int8_convrot` |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (LoRA y VAE) |

## Arquitectura y entrenamiento

La ficha corresponde a LoRAs de adaptacion de bajo rango, no a un modelo independiente. El autor describe el proceso como destilacion conjunta de pasos y de CFG: los adaptadores se entrenan sobre MiniMax-H3 `fl2va` para que el modelo produzca video (y audio asociado) en 8 pasos de muestreo con `CFG=1.0`, evitando las dos pasadas por paso que exige el CFG clasico. Las versiones se nombran con sufijos que indican la tecnica empleada: `soup` y `soup3` (media de pesos de varios checkpoints), `fro999`/`fro9999` (variantes de entrenamiento de precision/retencion), `self_distill`, `longmot` (enfasis en movimiento largo), `sharp` y `balanced`.

El linaje es incremental: v1.0a (stacking de LoRA, 321 MB), v2.x (full quality, self-distill, motion soup compact), v3.0 (s3b_cont_120, dcb2, 594-663 MB) y v3.5/v3.6 (663 y 677 MB). No se indica en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO sobre el modelo base. La VAE incluida, `minimax_h3_video_vae_degrid_r4_fp16.safetensors` (5,0 GB), aplica un paso de eliminacion de rejilla ("degrid") en fp16 para el decodificado del video.

## Capacidades

- Generacion de video a partir de texto con pista de audio integrada (`fl2va`), incluyendo sincronizacion de audio y video en el mismo muestreo.
- Reduccion de 8 pasos y `CFG=1.0`, compatible con los samplers `res_multistep`, `euler` y `er_sde` con scheduler `simple`.
- Control de desplazamiento de sigmas mediante el nodo `MiniMaxH3SigmaShift` (`shift_video = 6.0`, `shift_audio = 3.0`).
- Resoluciones probadas por el autor: 480p, 1152x640 y 1344x768, con entre 73 y 124 fotogramas.
- Encadenamiento con LoRA de sujeto o estilo colocados antes del LoRA turbo en la cadena del modelo, a fuerza 1.0.
- Integracion en ComfyUI mediante la libreria `minimax-h3`.
- No se documentan capacidades de vision, texto, codigo, tool calling, agentes ni razonamiento multi-paso: es un pipeline generativo de video.

## Casos de uso

- Prototipado rapido de planos para videoclips o piezas musicales: un prompt de estilo con audio generado en 8 pasos y `CFG=1.0` permite iterar variantes a coste reducido antes de fijar un plano definitivo.
- Generacion de clips cortos con audio para redes sociales: resoluciones de 1152x640 y 1344x768 en formato 16:9 o 3:4, con longitud de 73 a 124 fotogramas, encajan con piezas breves.
- Explotacion en estudios independientes con presupuesto de GPU limitado: al reducir a 8 pasos y eliminar la doble pasada de CFG, el tiempo por clip baja respecto al muestreo estandar del base, lo que hace viable trabajar en una sola GPU de gama alta de consumo.
- Previsualizacion de storyboards: la combinacion de LoRA de sujeto o estilo con el LoRA turbo permite fijar un personaje consistente y revisar el plano antes de un render final con mas pasos.
- Aumento de material de archivo con audio sincronizado: para productos como escenas de ambiente (por ejemplo, puestos de ramen o faros costeros, mostrados en los ejemplos del autor) se puede generar el plano y su sonido en un unico paso de pipeline.
- Integracion en flujos ComfyUI existentes: al ser safetensors con la libreria `minimax-h3`, se inserta en nodos ya operativos, aplicando primero los LoRA de sujeto y despues el turbo a fuerza 1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el LoRA turbo: los archivos pesan entre 321 MB y 677 MB, pero la VRAM real la determina el modelo base MiniMax-H3-FL2VA, cuyo requisito no se detalla en la informacion disponible.
- Los pesos base se ofrecen en `bf16` y en una variante podada `int8_convrot`; esta ultima reduce la huella, sin cifras oficiales publicadas.
- La VAE recomendada ocupa 5,0 GB en fp16 y se carga ademas del modelo y del LoRA.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090 u otras) ni si el pipeline cabe en una GPU de consumo.
- Despliegue: ComfyUI con la libreria `minimax-h3`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) al no tratarse de un modelo de texto.
- Latencia y throughput: no disponibles; el autor solo indica que el muestreo se realiza en 8 pasos con `CFG=1.0` y sampler `res_multistep`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anyMODE/minimax-h3-fl2va-turbo-8step` | LoRA turbo para MiniMax-H3-FL2VA | 321-677 MB por adaptador | No disponible | No publicado | minimax-h3-community-license-agreement | Hugging Face (2262 descargas) |
| `minimax_h3_8step_turbo_v1.0a_lora_stacking.safetensors` | Version temprana del mismo autor | 321 MB | No disponible | No publicado | minimax-h3-community-license-agreement | Incluida en el mismo repo |
| `minimax_h3_8step_turbo_v2.5_longmot_full.safetensors` | Version anterior orientada a movimiento largo | 668 MB | No disponible | No publicado | minimax-h3-community-license-agreement | Incluida en el mismo repo |

No se dispone de informacion sobre LoRAs o destilaciones turbo equivalentes de otros autores para MiniMax-H3, ni de comparativas de rendimiento entre las versiones listadas.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` no es una licencia abierta estandar: hay que revisar en el enlace oficial las condiciones de uso comercial y las obligaciones de atribucion antes de cualquier despliegue en produccion.
- Solo debe aplicarse un LoRA turbo a la vez, a fuerza 1.0; combinar varios puede degradar el resultado.
- El autor advierte de posible parpadeo cada 4 fotogramas ("4-frame strobing") cuando se apilan LoRA de sujeto con mucha fuerza; como mitigacion propone usar `minimax_h3_8step_turbo_v1.0a_lora_stacking.safetensors` o bajar la fuerza del LoRA de sujeto.
- Los LoRA de sujeto o estilo deben ir antes del LoRA turbo en la cadena del modelo; invertir el orden no esta soportado.
- La destilacion a 8 pasos con `CFG=1.0` implica un compromiso entre fidelidad al prompt y calidad; no se han publicado metricas objetivas que cuantifiquen esa perdida.
- Las resoluciones y longitudes de fotogramas validadas por el autor se limitan a 480p, 1152x640 y 1344x768 con 73-124 fotogramas; fuera de ese rango el comportamiento no esta documentado.
- No hay informacion sobre sesgos, cobertura de idiomas ni riesgo de alucinacion visual.
- El autor no publica detalles del dataset de destilacion ni del modelo base, por lo que la trazabilidad de los datos de entrenamiento es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- MiniMaxAI/MiniMax-H3 (modelo base referenciado): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Muestras de video del autor (v3.6):
  - https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step/resolve/main/assets/v36_jazz_sax.mp4
  - https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step/resolve/main/assets/v36_neon_ramen.mp4
  - https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step/resolve/main/assets/v36_lighthouse_storm.mp4
