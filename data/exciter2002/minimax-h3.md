# Exciter2002/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generacion de video con difusion desarrollado originalmente por MiniMaxAI. El repositorio Exciter2002/MiniMax-H3 no es el modelo original, sino un repackaging de los pesos en formato de archivo unico (single-file) pensado para su uso directo en ComfyUI. Incluye los checkpoints de difusion, el text encoder Qwen3-VL-32B, los VAE de video y audio, LoRAs de aceleracion (Turbo) y ControlNet, ademas de una coleccion de embeddings de efectos visuales.

El modelo cubre varias modalidades de generacion de video: texto a video (t2v), imagen a video (i2v) y referencia a video (r2v), asi como variantes que incorporan audio (fl2va, ref2va). La relevancia de este repositorio radica en que empaqueta los pesos en cuantizaciones practicas (bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq) y en una version "pruned" (podada) para reducir los requisitos de memoria, facilitando su ejecucion en entornos de consumo mediante ComfyUI.

El repositorio ocupa 534,7 GB en total, lo que refleja que contiene multiples variantes de pesos (originales y podadas, en distintas cuantizaciones) junto con el text encoder de 32B y los LoRAs. La licencia es la MiniMax-H3 Community License Agreement, distinta de las licencias open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (con text encoder Qwen3-VL-32B y VAE de video y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La informacion disponible describe MiniMax-H3 como un modelo de difusion orientado a la generacion de video, con variantes funcionales que incluyen texto a video (t2v), imagen a video (i2v), referencia a video (r2v) y variantes con audio (fl2va y ref2va). El pipeline combina un text encoder basado en Qwen3-VL-32B (en cuantizaciones bf16, int8_convrot y nvfp4_awq), un VAE de video y un VAE de audio separado, lo que indica que el modelo puede generar video con pista de audio asociada en las variantes correspondientes.

El repositorio incluye LoRAs de aceleracion Turbo (4 y 8 pasos) para las variantes fl2v y ref2v, lo que sugiere que el modelo base requiere un numero mayor de pasos de muestreo y que estas LoRAs permiten reducir la latencia. Tambien incorpora un ControlNet Union (Fun-Controlnet-Union) para control estructural adicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos se consideran no disponibles.

## Capacidades

- Generacion de video a partir de texto (text to video).
- Generacion de video a partir de una imagen (image to video).
- Generacion de video a partir de referencias (reference to video).
- Generacion de video con audio en las variantes fl2va y ref2va.
- Control estructural mediante ControlNet Union (Fun-Controlnet-Union).
- Aceleracion del muestreo mediante LoRAs Turbo de 4 y 8 pasos.
- Aplicacion de efectos visuales predefinidos mediante embeddings (explosion artistica, flores, bullet time, magia oscura, aliento de fuego, cuatro estaciones, beso a camara, espiral ascendente, tormenta magica, efecto Truman Show).
- Integracion con ComfyUI mediante workflows oficiales de la organizacion Comfy-Org.
- Soporte de cuantizaciones para reducir requisitos de VRAM (int8_convrot, fp8_scaled, w6a8, nvfp4_awq).
- No se dispone de informacion sobre tool calling, function calling, agentes o razonamiento multi-paso, dado que es un modelo generativo de video y no un LLM de proposito general.

## Casos de uso

- Generacion de clips publicitarios: a partir de un prompt de texto se puede producir un video corto con audio integrado usando la variante fl2va, adecuado para prototipado rapido de creatividades.
- Animacion de imagenes fijas: la variante i2v permite convertir una fotografia o ilustracion en un clip animado, util para redes sociales o presentaciones.
- Creacion de video con personajes de referencia: la variante ref2v permite mantener la coherencia de un sujeto a lo largo del clip, util para series o contenido de marca recurrente.
- Efectos visuales en postproduccion: los embeddings incluidos (explosion, bullet time, tormenta magica, etc.) permiten aplicar transiciones y efectos estilizados sin herramientas externas.
- Control estructural de escenas: mediante el ControlNet Union se puede guiar la composicion del video a partir de mapas de profundidad, pose u otras condiciones, util en previsualizacion de animacion.
- Iteracion rapida en estudios pequenos: las LoRAs Turbo de 4 y 8 pasos reducen el coste computacional por muestra, permitiendo explorar variaciones en menos tiempo.
- Generacion de video con audio sincronizado: las variantes con audio permiten producir clips con pista sonora asociada, utiles para demos o contenido educativo breve.
- Prototipado en ComfyUI: los workflows oficiales de Comfy-Org permiten integrar el modelo en pipelines de nodos existentes sin desarrollo adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio incluye variantes podadas (pruned) y cuantizaciones int8_convrot, fp8_scaled y w6a8 precisamente para reducir el consumo de memoria respecto a los pesos bf16.
- El text encoder Qwen3-VL-32B en nvfp4_awq no requiere GPU Blackwell segun la model card; el autor indica que la cuantizacion nvfp4 es utilizable en GPUs no Blackwell.
- Para modelos de difusion, el autor recomienda int8_convrot si se dispone de PyTorch con CUDA 13.0; fp8_scaled solo si no es posible usar int8_convrot.
- GPU recomendadas: no disponible de forma concreta. Por el tamano del text encoder (32B) y el numero de variantes de pesos, se requiere hardware de gama alta o profesional; no se confirma que quepa en GPUs de consumo.
- Opciones de despliegue: ComfyUI (formato nativo del repositorio), con workflows oficiales de Comfy-Org para t2v, i2v y r2v.
- Latencia y throughput: no disponibles. Las LoRAs Turbo de 4 y 8 pasos estan pensadas para reducir el numero de pasos de muestreo y, con ello, el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 (este repo) | Difusion video (t2v, i2v, r2v, con audio) | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face (repackaging) |
| MiniMaxAI/MiniMax-H3 (original) | Difusion video | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face |
| lightx2v/Minimax-h3-Turbo | Variante acelerada | no disponible | no disponible | no disponible | Hugging Face |
| alibaba-pai/MiniMax-H3-Fun-Controlnet-Union | ControlNet | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un repackaging no oficial de los pesos originales; no debe considerarse la fuente canonica del modelo.
- La licencia MiniMax-H3 Community License Agreement no es una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion de video, especialmente en escenas complejas o con movimiento rapido.
- El repositorio ocupa 534,7 GB, lo que exige almacenamiento considerable y descarga de multiples variantes si se quiere probar cuantizaciones distintas.
- El uso de int8_convrot requiere PyTorch con CUDA 13.0; fp8_scaled es una alternativa pero el autor la considera inferior.
- No se dispone de informacion sobre idiomas soportados en los prompts.
- No se dispone de informacion sobre limites de duracion o resolucion de los videos generados.
- El modelo base es de noviembre de 2026 segun la fecha de creacion del repositorio; verificar la vigencia de los workflows y LoRAs enlazados.

## Enlaces

- Repositorio del repackaging: https://huggingface.co/Exciter2002/MiniMax-H3
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Repositorio experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder Qwen3-VL-32B NVFP4: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Workflow imagen a video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow referencia a video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow texto a video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex referencia a video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
