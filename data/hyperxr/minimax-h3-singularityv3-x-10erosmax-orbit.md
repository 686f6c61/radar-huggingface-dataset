# HyperXR/Minimax-H3-SingularityV3-x-10ErosMax-ORBIT

## Resumen

MiniMax-H3 Singularity V3 × 10Eros-Max (ORBIT) es un checkpoint fusionado de generación de vídeo con audio desarrollado por el usuario HyperXR a partir de tres modelos de la familia MiniMax-H3. Se construye mediante una fusión de pesos en espacio de vectores de tarea (ORBIT) entre `DataifyResearch/Minimax-h3_Singularity_V3` en BF16 y `TenStrip/10Eros-Max` en BF16, ambos derivados de la base oficial `Comfy-Org/MiniMax-H3`. El resultado es un modelo de doble modo (FL2VA, primer/último fotograma a vídeo con audio, y Ref2VA, referencia a vídeo con audio) en formato canónico de ComfyUI con bloques AdaLN de rango 8.

El checkpoint se publica en dos variantes: una referencia en BF16 con AdaLN en FP32 (unos 37,5 GiB) y una cuantización INT8 ConvRot con grupos de 256 (unos 21,2 GiB) pensada para GPUs de 16-24 GB. La arquitectura subyacente declara unos 20,1B parámetros efectivos en el formato podado de 50 bloques (el padre sin podar tiene 33,1B), con un schedule híbrido que sesga los bloques AdaLN tempranos hacia 10Eros-Max y los profundos hacia Singularity V3.

Es relevante para quienes trabajan con pipelines de generación de vídeo y audio en ComfyUI porque combina dos fine-tunes especializados sin pasar por descomposición desde fuentes cuantizadas, preserva la tabla `adaln_t_table` canónica y permite alternar entre modo de máxima fidelidad (20-29 pasos) y modo rápido de 6 pasos mediante adaptadores LoRA de Pika-H3-Flex. El repositorio tiene 0 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo y audio MiniMax-H3, 50 bloques con AdaLN de rango 8 (formato canónico ComfyUI), alimentada por modelo de flujo (flow matching) |
| Parametros totales | Aproximadamente 20,1B en el formato podado canónico; los modelos padre sin podar declaran 33,1B |
| Parametros activos | No disponible (no es un MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 con AdaLN en FP32; INT8 ConvRot con groupsize 256 (184 capas lineales internas cuantizadas, bloques frontera 0, 1, 48, 49 en BF16/FP32) |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax-H3 Community License Agreement (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (`Minimax-h3_SingularityV3_x_10ErosMaxRaw_ORBIT_pruned_bf16.safetensors` y `Minimax-h3_SingularityV3_x_10ErosMaxRaw_ORBIT_pruned_int8_convrot_hq.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento nuevo. Parte de la arquitectura MiniMax-H3 de Comfy-Org (modelo de difusión vídeo-audio con 50 bloques y modulación AdaLN) y aplica ORBIT (*Orthogonal Re-anchored Basis Interpolation of Task-vectors*): calcula los vectores de tarea respecto a la base oficial (`ΔA = W_A − W_0`, `ΔB = W_B − W_0`), interpola direcciones mediante SLERP geodésico ponderado por la energía de fila editada de cada padre, con protección antipodal, mezcla aritmética de normas y una envolvente de seguridad de norma de fila de 1,02× respecto a la envolvente convexa de los padres. También aplica una limpieza espectral ligera con SVD aleatorizada (`rank=64`, `tail_gamma=0,95`) y mediación de conflicto elemento a elemento (`sign_damp=0,15`) en ediciones de signo opuesto.

La receta de mezcla usa una curva S coseno para el backbone (`α = 0,48 → 0,42`, escalando `attn × 0,90` y `mlp × 1,12`) y los bloques AdaLN (`0,52 → 0,38`), con el AdaLN final en 0,45 y las proyecciones de audio fijadas en 0,25 para preservar la sincronización audio-vídeo de Singularity V3. El plegado afín de AdaLN se resuelve en FP64 evaluando `silu(time_embedder(t))` en 1.025 pasos de tiempo y almacenando los tensores AdaLN en FP32 para conservar el hash canónico de `adaln_t_table`. La cuantización INT8 ConvRot se realiza desde FP32 con `comfy_kitchen` (`TensorWiseINT8Layout`, `convrot=True`, `convrot_groupsize=256`), manteniendo los bloques de entrada y salida en BF16 para preservar bordes y el denoising final. Los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles porque no se documenta entrenamiento propio.

## Capacidades

- Generacion de video a partir de texto con pista de audio (T2VA), imagen a video con audio (I2VA) y condicionamiento por primer y ultimo fotograma (FL2VA) mediante el adaptador `fl2va/adapter.safetensors` de Pika-H3-Flex.
- Generacion de video y audio condicionada por referencias multiples (imagen, video o audio) en modo Ref2VA con el adaptador `ref2va/adapter.safetensors`.
- Generacion conjunta de video y audio con control separado de los flow shift de video y audio (12 y 3 respectivamente en la configuracion recomendada).
- Modo de maxima fidelidad sin LoRA en 20-29 pasos con sampler Euler o Beta, para textura de piel y claridad de rostros lejanos.
- Modo rapido de 6 pasos con sigmas manuales (`1.0, 0.972973, 0.923077, 0.8, 0.571429, 0.333333, 0.0`) y sampler LCM.
- Compatibilidad con ComfyUI y con el upscaler latente externo `LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler` hasta 1440×816.
- Capacidades multilingues no disponibles.

## Casos de uso

- Generacion de clips cortos con audio sincronizado en ComfyUI: el objetivo declarado del modelo es producir video con audio ambiente y SFX coherentes, aprovechando la doble condicion FL2VA y Ref2VA para controlar la composicion inicial y final de la escena.
- Creacion de planos de transicion con primer y ultimo fotograma (FL2VA): un flujo de trabajo de postproduccion puede fijar el fotograma de entrada y de salida y dejar que el modelo interpole el movimiento y el audio intermedio con el adaptador `fl2va/adapter.safetensors`.
- Animacion de material con referencias multiples (Ref2VA): cuando se necesita mantener la identidad de un personaje o un producto, el modo de referencia permite condicionar por imagenes, video o audio de referencia con fuerza de adaptador 0,85-1,0.
- Prototipado rapido de storyboards en 6 pasos: para iterar ideas sin gastar el presupuesto de 20-29 pasos, el modo LCM con sigmas manuales reduce a 6 pasos y permite descartar variantes antes de renderizar en calidad final.
- Generacion de b-roll con audio ambiente para piezas de contenido social: el modelo produce pista de audio junto al video, lo que reduce la dependencia de librerias de SFX externas en clips de relleno.
- Reelaboracion de texturas y detalle facial con upscaling latente: combinando el checkpoint BF16 con el upscaler latente a 1440×816, encaja en pipelines que priorizan textura de piel y claridad de rostros lejanos.
- Integracion en infraestructura de ComfyUI ya desplegada: al estar podado al formato canonico de 50 bloques con AdaLN de rango 8, se carga en nodos y flujos existentes de MiniMax-H3 sin cambios de grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara metricas internas con marcadores sin rellenar: residuo de plegado AdaLN en FP64 (`[paste adaln_resid from Cell 5]`) y calidad INT8 ConvRot en 184 capas (`[e.g. 0.99996]` de similitud coseno media y `[e.g. 0.89%]` de error L2 relativo medio), valores que no deben considerarse datos publicados.

## Requisitos de hardware

- VRAM recomendada: 48 GB o mas para la variante BF16 (37,5 GiB de pesos), o con offloading; 16-24 GB para la variante INT8 ConvRot (21,2 GiB de pesos).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin offloading; RTX 4090 (24 GB) para la variante INT8 ConvRot; en GPUs de 16 GB la variante INT8 requiere offloading parcial.
- Cabida en GPU de consumo: la variante INT8 ConvRot esta disenada explicitamente para GPUs de 16-24 GB, lo que incluye RTX 4090, RTX 4080 y RTX 3090.
- Opciones de despliegue: ComfyUI es la ruta canonica declarada (incluido el adaptador `ref2va` y el upscaler latente); no se documentan vLLM, llama.cpp, Ollama ni TGI. La model card recomienda mantener el Audio VAE en FP32.
- Latencia y throughput: no disponibles; solo se documenta el conteo de pasos (20-29 en modo fidelidad, 6 en modo rapido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3 Singularity V3 x 10Eros-Max (ORBIT) | ~20,1B podado (33,1B en padres sin podar) | No disponible | MiniMax-H3 Community License | Hugging Face, 0 descargas, 2 likes |
| Comfy-Org/MiniMax-H3 (base oficial) | No disponible | No disponible | MiniMax-H3 Community License | Hub de Hugging Face |
| DataifyResearch/Minimax-h3_Singularity_V3 | 33,1B sin podar (BF16) | No disponible | No disponible | Hub de Hugging Face |
| TenStrip/10Eros-Max (v1.0 raw BF16) | No disponible | No disponible | No disponible | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento ni de los terminos completos de las licencias de los dos fine-tunes padres en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una fusion de pesos y hereda los sesgos y limitaciones de ambos fine-tunes: la model card advierte que las fusiones ingenuas pueden difuminar texturas de piel finas y degradar audio no hablado/SFX, problemas que ORBIT intenta mitigar pero no elimina.
- Riesgo de alucinacion y artefactos de video/audio en generacion de escenas no vistas: no existen evaluaciones publicadas en la informacion disponible sobre calidad perceptual.
- Las metricas de calidad del proceso (residuo AdaLN, similitud coseno de INT8) aparecen como marcadores sin rellenar en la model card; no hay veracion publicada de que la cuantizacion sea equivalente al BF16.
- La licencia MiniMax-H3 Community License incluye restricciones territoriales y de uso que el autor remite a leer antes de descargar, usar o redistribuir; no se detallan en la informacion disponible, por lo que para uso comercial hay que verificar los terminos originales.
- La variante BF16 requiere 48 GB o mas de VRAM o bien offloading, lo que limita su despliegue en GPU de consumo.
- No se recomienda apilar multiples turbo LoRA; solo un adaptador segun tarea y con fuerza 0,85-1,0 en Ref2VA.
- El checkpoint es non-turbo: sin adaptador necesita 20-29 pasos, y el modo de 6 pasos depende de LoRA externos de Pika-Labs.
- Idiomas soportados y contexto no disponibles; el repositorio no documenta el comportamiento multilingue.
- El estado del repositorio (0 descargas, 2 likes, creado el 30 de diciembre de 2026) indica un uso practicamente nulo, sin comunidad que haya reportado fallos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HyperXR/Minimax-H3-SingularityV3-x-10ErosMax-ORBIT
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo padre A: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo padre B: https://huggingface.co/TenStrip/10Eros-Max
- Adapters LoRA LCM: https://huggingface.co/Pika-Labs/Pika-H3-Flex (`fl2va/adapter.safetensors` y `ref2va/adapter.safetensors`)
- Upscaler latente para ComfyUI: https://huggingface.co/LBH-123-AI/Comfyui_Minimax_h3_latent_Upscaler
- Libreria de cuantizacion: `comfy-kitchen` (`TensorWiseINT8Layout` ConvRot); enlace no disponible
