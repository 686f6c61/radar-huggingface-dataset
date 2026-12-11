# AI-KSK/minimax-h3-action-director-9-presets-318

## Resumen

Este repositorio no contiene un modelo de IA en el sentido estricto, sino un paquete de flujo de trabajo (workflow) para ComfyUI orientado a la generación de vídeo con MiniMax H3. Lo publica el usuario AI-KSK bajo el identificador `AI-KSK/minimax-h3-action-director-9-presets-318`. El grafo incluye 95 nodos y 160 enlaces, con tres rutas de entrada previstas (texto a vídeo, primer/último fotograma y generación por referencia), nueve recetas aritméticas de LoRA y un refinado latente opcional.

El propósito declarado es servir como "director de acción": un único grafo que aplica distintas combinaciones de pesos de LoRA especializadas en combate, armas, GunFu, reparación de movimiento y flujo de pelea, seleccionables mediante un preset numérico. No es una publicación de pesos ni nueve flujos separados; es un JSON de workflow que depende de archivos de pesos externos que no se incluyen en el repositorio.

La relevancia es limitada y muy específica: sirve a quien ya disponga del ecosistema MiniMax H3 en ComfyUI y quiera una plantilla con recetas de LoRA preconfiguradas. El repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB y carece de licencia, idiomas o pipeline declarados, lo que limita seriamente su evaluación y su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un workflow de ComfyUI, no un modelo; los pesos referenciados pertenecen a MiniMax H3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible como especificación del modelo; los nombres de archivo referencian variantes int8, nvfp4_awq, fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene un JSON de workflow y una imagen de portada, no pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo. Su contenido es un grafo de ComfyUI que orquesta nodos de carga de pesos, condicionamiento, muestreo y decodificación de vídeo y audio. Los cargadores hacen referencia a archivos externos: `minimax_h3_fl2va_pruned_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, un LoRA de referencia `minimax_h3_ref_lora_layer20-49adaln_proj_rank_256_bf16.safetensors`, los LoRA de acción `H3_Combat_V2`, `Bunny_weapon_combatV1`, `GunFu`, `Motion_Repair_V2` y `H3_Fight_Flow_V1`, y un upscaler latente 3D `minimax_h3_latent_upscaler_3d_fp16.safetensors`. La propia model card advierte de que no debe inferirse arquitectura, mecánica de cuantización, compatibilidad de GPU ni derechos a partir de los nombres de archivo.

En cuanto a la mecánica del grafo, el muestreo usa `res_multistep`; el selector de pasos enruta 20 pasos por las rutas ordinarias y 25 por la ruta de referencia. El programador de primera etapa almacena `simple/denoise 1` y el de refinado `simple/denoise 0.3`. La expresión de fotogramas evalúa a 124 para una petición de cinco segundos y 243 para diez segundos, ajustándose a la forma 17n+5. Con el refinado activo, la primera etapa recibe 896×512 y el nodo de refinado apunta a 1344×768. No se incluye ningún resultado de inferencia verificado, ni pruebas de rendimiento, memoria o compatibilidad.

## Capacidades

- Generación de vídeo a partir de texto: ruta disponible desactivando ambos controles de modo y editando el prompt 17.
- Generación de vídeo a partir de primer y último fotograma: ruta disponible con el modo principal en falso y el secundario en verdadero, reemplazando las imágenes 97/98 y editando el prompt 96.
- Generación por referencia: ruta con el modo principal en verdadero, reemplazando las imágenes 26/27 y editando el prompt 25, con un LoRA de referencia adicional.
- Aplicación de recetas de LoRA de acción: nueve presets (A0 a A8) que combinan coeficientes de Combat, Weapon, GunFu, Motion y Fight Flow.
- Refinado latente opcional mediante upscaler 3D, con objetivo de 1344×768.
- Salida de vídeo y audio a través de los decodificadores correspondientes y los nodos CreateVideo y SaveVideo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Prototipado de escenas de acción en ComfyUI: el preset A2 combina Combat y Fight Flow al 0.65 en primera etapa, útil para generar peleas cuerpo a cuerpo con continuidad de movimiento.
- Generación de secuencias con armas de fuego: el preset A5 aplica GunFu al 0.9 en primera etapa y 0.65 en refinado, pensado para coreografías de disparo.
- Interacción entre dos personajes: el preset A0, valor por defecto (preset 39 = 2), está descrito como la receta de interacción de dos personajes.
- Reparación de movimiento en tomas con artefactos: el preset A8 aplica Motion al 0.9 y 0.3 en refinado para corregir continuidad.
- Generación condicionada por referencia visual: la ruta de referencia con el LoRA `minimax_h3_ref_lora_layer20-49adaln_proj_rank_256_bf16` permite mantener la identidad de un personaje entre tomas.
- Iteración rápida texto a vídeo: con el refinado desactivado y 20 pasos, el grafo produce clips de cinco o diez segundos a 896×512 sin la etapa adicional.
- Integración en pipelines de postproducción: la salida a SaveVideo con prefijo de guardado permite encadenar el resultado con herramientas de montaje, siempre que se sustituya el prefijo heredado "Veda".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se incluye ninguna prueba nueva de inferencia, rendimiento, memoria o compatibilidad, y que las recetas de LoRA son evaluaciones aritméticas de las expresiones guardadas, no mediciones de efectos renderizados.

## Requisitos de hardware

- VRAM estimada: no disponible. Los nombres de archivo sugieren un UNet podado en int8 y un codificador Qwen3-VL de 32B en nvfp4 AWQ, pero la model card prohíbe inferir requisitos de memoria a partir de ellos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se ha verificado.
- Opciones de despliegue: ComfyUI con los nodos de condicionamiento y decodificación de MiniMax H3, ComfyMathExpression, ResolutionSelector, switches y la implementación de handoff de refinado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada paquetes de workflow comparables de MiniMax H3 con recetas de LoRA de acción, ni se dispone de datos de parámetros, contexto o rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye los pesos ni las imágenes o audios de entrada; solo el JSON del workflow y una portada promocional.
- La portada es arte promocional, no un resultado de vídeo verificado ni una imagen de referencia incluida.
- La licencia no está declarada, lo que impide evaluar el uso comercial y los derechos sobre el flujo.
- Los nombres de archivo no deben usarse para inferir arquitectura, cuantización, compatibilidad de GPU ni derechos.
- La ausencia de una extensión de refinado puede impedir la importación o validación del grafo aunque el refinado esté desactivado; no se suministra una alternativa verificada de una sola etapa.
- Las selecciones de LoRA con peso cero no garantizan que se acepten archivos ausentes.
- El cargador de audio 109 está guardado en modo 4 con selección None pese a su conexión con el nodo de referencia; debe revisarse el manejo de audio antes de ejecutar.
- El prefijo de guardado conserva la denominación "Veda" aunque las notas de origen indican que las rutas de aceleración Turbo/Veda fueron eliminadas; no debe publicitarse una ruta de ocho pasos.
- Cambiar el preset altera los coeficientes conectados, no las tres cadenas de prompt separadas; hay que ajustar manualmente el prompt a la escena deseada.
- Riesgo de alucinación y sesgos: no aplica como modelo de lenguaje, pero no hay evidencia de calidad o consistencia de los resultados generados.
- El repositorio registra 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-action-director-9-presets-318
- Workflow JSON: https://huggingface.co/AI-KSK/minimax-h3-action-director-9-presets-318/blob/main/workflows/MiniMax+H3｜武打导演工作流+9组预设.json
- Portada promocional: https://huggingface.co/AI-KSK/minimax-h3-action-director-9-presets-318/blob/main/covers/MiniMax+H3｜武打导演工作流+9组预设.png
- Tutorial en YouTube: https://www.youtube.com/watch?v=t7pv8YAzpzY
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1oFJ16BEH5
