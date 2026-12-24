# AI-KSK/minimax-h3-action-director-9-presets-318

## Resumen

Este repositorio no contiene un modelo de pesos, sino un paquete de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK dentro de su serie "Episode 318". El paquete incluye un unico grafo de ComfyUI con 95 nodos y 160 enlaces, disenado para orquestar la generacion de video de accion con MiniMax H3 (referencia-a-video), un modelo de terceros que el autor no entrena ni redistribuye.

El grafo implementa nueve "presets" o recetas de LoRA combinadas mediante nodos aritmeticos (`ComfyMathExpression`, `ComfySwitchNode`), junto con etapas opcionales de refinamiento latente y un escalado/restauracion dedicado. La relevancia practica reside en la ingenieria de cableado: 21 nodos `LoraLoaderModelOnly` permiten intercambiar adaptadores sin rehacer el grafo, y se documentan las rutas de entrada (imagen fija y pista de audio) y los fallos conocidos.

Al tratarse de un paquete de flujos y no de un modelo entrenado, el repositorio no tiene parametros propios, contexto, cuantizaciones ni benchmarks de inferencia; los datos tecnicos relevantes son los ficheros de pesos de terceros a los que el grafo hace referencia por nombre exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de workflows de ComfyUI sobre MiniMax H3, modelo de terceros) |
| Parametros totales | No disponible (no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros int8, fp16, fp32, bf16 y nvfp4_awq de terceros) |
| Idiomas soportados | Ingles (en) y chino (zh), segun las etiquetas de la model card |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados tienen sus propios terminos |
| Formato de pesos | No aplica (el repositorio contiene un fichero JSON de workflow; los pesos referenciados son `.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningun modelo. Su contenido es un grafo de ComfyUI exportado (`MiniMax+H3｜武打导演工作流+9组预设.json`) con 95 nodos y 160 enlaces, construido sobre MiniMax H3 (referencia-a-video), un modelo de generacion de video de terceros. La composicion de nodos del grafo parseado es: `LoraLoaderModelOnly` x21, `PrimitiveFloat` x11, `ComfyMathExpression` x11, `ComfySwitchNode` x10, `PrimitiveInt` x5 y `PrimitiveBoolean` x5.

El grafo referencia por nombre exacto once ficheros de pesos de terceros, entre ellos `minimax_h3_fl2va_pruned_int8_convrot.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `minimax_h3_latent_upscaler_3d_fp16.safetensors`, `minimax_h3_ref_lora_layer20-49adaln_proj_rank_256_bf16.safetensors` y `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (un codificador de texto Qwen3-VL de 32B en formato nvfp4_awq). Tambien incluye adaptadores LoRA de accion y combate como `Bunny_weapon_combatV1.safetensors`, `GunFu.safetensors`, `H3_Combat_V2.safetensors`, `H3_Fight_Flow_V1.safetensors` y `Motion_Repair_V2.safetensors`. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque el autor no entreno los modelos base.

## Capacidades

- Generacion de video de accion a partir de imagen(es) fija(s) y pista de audio, usando MiniMax H3 como modelo base de referencia-a-video.
- Orquestacion de nueve recetas LoRA aritmeticas en un unico grafo, seleccionables mediante nodos de conmutacion (`ComfySwitchNode`).
- Intercambio de adaptadores sin recablear el grafo gracias a los 21 nodos `LoraLoaderModelOnly`.
- Etapa dedicada de escalado y restauracion (`minimax_h3_latent_upscaler_3d_fp16`).
- Refinamiento latente opcional.
- Soporte de tres rutas de entrada previstas (imagen, video, audio o prompt, segun declara el grafo).
- Capacidades multilingues limitadas a ingles y chino en las etiquetas del repositorio.
- No se documentan tool calling, function calling, modo de razonamiento ni soporte de agentes.

## Casos de uso

- Coreografia de escenas de combate para cortometrajes: el grafo permite cargar una imagen de referencia y una pista de audio y aplicar uno de los nueve presets de accion (por ejemplo `H3_Combat_V2` o `GunFu`) para generar planos de lucha con coherencia temporal.
- Prototipado rapido de secuencias de accion en produccion audiovisual: al mantener los 21 loaders de LoRA, un estudio puede alternar entre estilos de movimiento (combate cuerpo a cuerpo, gun-fu, reparacion de movimiento) sin rehacer el grafo, reduciendo el tiempo de iteracion.
- Restauracion y reescalado de video generado: la etapa de upscale/restore con `minimax_h3_latent_upscaler_3d_fp16` permite llevar a resolucion final clips generados a baja resolucion sin salir del mismo pipeline.
- Generacion de video con audio sincronizado: el grafo incluye `minimax_h3_audio_vae_fp32`, lo que permite condicionar el movimiento a una pista de audio, util para videoclips o doblaje de escenas de accion.
- Integracion en pipelines de ComfyUI existentes: al ser un JSON exportado con layout original, se puede importar en instalaciones de ComfyUI recientes y ejecutar en local o en servicios como RunningHub, que ofrece copias ejecutables del mismo grafo.
- Reproduccion de experimentos fallidos y depuracion: el autor documenta los ajustes incomodos y los fallos conocidos, lo que convierte el repositorio en una referencia para diagnosticar por que un grafo de MiniMax H3 deja de funcionar al cambiar de version de ComfyUI o al renombrar ficheros de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ningun benchmark de tiempo de reloj ("wall-clock") porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos de terceros referenciados (MiniMax H3, VAE de audio y video, codificador Qwen3-VL de 32B en nvfp4_awq, upscaler latente 3D y LoRAs), cuyos requisitos no se detallan en el repositorio.
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; solo senala que los resultados dependen del hardware y de la version de ComfyUI.
- Compatibilidad con GPU de consumo: no disponible. La presencia de un codificador Qwen3-VL de 32B en nvfp4_awq y de un upscaler 3D en fp16 sugiere requisitos elevados, pero no se confirma.
- Opciones de despliegue: ComfyUI (build reciente) con nodos ComfyMath/JSON extract; tambien existen copias ejecutables en RunningHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios, por lo que no existe una comparativa directa con otros modelos de la misma categoria. Como referencia cualitativa, se trata de un paquete de workflows para MiniMax H3, comparable en funcion a otros grafos de ComfyUI para generacion de video de accion, pero no se dispone de datos de rendimiento ni de alternativas equivalentes documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo de un grafo por lo demas correcto.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El repositorio no redistribuye pesos: los modelos de terceros (MiniMax H3, Qwen3-VL, LoRAs) estan sujetos a sus propios terminos, que deben revisarse antes de uso comercial.
- La licencia Apache-2.0 cubre solo los grafos y notas del autor, no los modelos referenciados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que confirma que no contiene pesos.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de las etiquetas en ingles y chino.
- El autor incluye un enlace de afiliado a la plataforma 88API y declara que puede recibir comisiones por registro.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-action-director-9-presets-318
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1oFJ16BEH5/
- Tutorial en YouTube: https://www.youtube.com/watch?v=t7pv8YAzpzY
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109867240077217794?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2110642838903279617?inviteCode=rh-v1111
- Paquete en Quark: https://pan.quark.cn/s/9ec095b95838
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-action-director-9-presets-318
- Espejo en Civitai: https://civitai.com/models/3003606
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
