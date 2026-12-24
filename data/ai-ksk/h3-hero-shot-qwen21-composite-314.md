# AI-KSK/h3-hero-shot-qwen21-composite-314

## Resumen

AI-KSK/h3-hero-shot-qwen21-composite-314 no es un modelo de IA entrenado, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK dentro de su serie episodica "AI-KSK Episode 314". El contenido son dos grafos JSON exportados de ComfyUI, con 72 nodos y 108 enlaces en total, pensados para convertir composiciones de producto en imagenes "hero shot" mediante una combinacion de Qwen-Image-2.1 (edicion de imagen) y MiniMax H3 (referencia a video). El repositorio incluye ademas dos imagenes de portada extraidas de la ejecucion real y notas de instalacion.

La relevancia de este repositorio es practica: documenta una tuberia concreta de generacion de imagen y video publicitario, con los ajustes exactos que se ejecutaron, en lugar de presentar un modelo nuevo. No redistribuye pesos: los grafos hacen referencia por nombre de fichero a modelos de terceros (Qwen-Image, MiniMax H3, LoRAs, VAEs y codificadores como Qwen3-VL) que el usuario debe descargar por su cuenta. El repositorio ocupa 0.0 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

Al tratarse de un paquete de workflows y no de un modelo con pesos propios, no hay parametros, arquitectura ni contexto que reportar del repositorio en si; esos datos pertenecen a los modelos de terceros referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows ComfyUI (grafos JSON) que orquestan modelos de terceros Qwen-Image-2.1 y MiniMax H3 |
| Parametros totales | No disponible (el repositorio no contiene pesos; los modelos referenciados son de terceros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; los ficheros referenciados incluyen variantes bf16, fp16, fp32, int8 y nvfp4_awq de terceros |
| Idiomas soportados | Ingles (en) y chino (zh), segun las etiquetas y la model card |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | No contiene pesos; los grafos referencian ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye modelos. Lo que aporta es el cableado de dos grafos de ComfyUI: `H3｜VDN 12NFE高质量二采｜商品展示 Hero Shot.json` (40 nodos) y `Qwen-Image-2.1｜商品_主体任意溶图｜40步质量 + Viggle加速双路线.json` (32 nodos). La composicion de nodos parseada incluye `LoadImage` x6, `MarkdownNote` x3, `VAELoader` x3, `UNETLoader` x3, `KSamplerAdvanced` x3 y `LoraLoaderModelOnly` x3.

Los grafos se construyen sobre dos familias de modelos de terceros: Qwen-Image-2.1 (modelos de edicion de imagen de Qwen) y MiniMax H3 (referencia a video de MiniMax). El autor declara explicitamente que no ha entrenado esos modelos, que no redistribuye sus pesos y que no reclama autoria sobre ellos; lo que anade es la conexion entre nodos, los ajustes y el registro de lo que fallo. Los grafos resuelven los pesos por nombre de fichero exacto, entre ellos `qwen_image_2.1_bf16.safetensors`, `qwen_image_2.1_int8_convrot.safetensors`, `qwen_image_2.1_vae_bf16.safetensors`, `Qwen-Image-2.1-viggle-turbo-v0.2.1-6step-lora-r256.safetensors`, `Qwenimag21_c2-st2000.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_latent_upscaler_3d_fp16.safetensors`, `minimax_h3_fl_ref_hybrid_scheme_a_25-49_bf16.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `qwen3vl_8b_int8_convrot.safetensors` y `4x-UltraSharpV2.safetensors`.

## Capacidades

- Generacion y edicion de imagenes de producto a partir de imagenes de entrada y prompts de texto, mediante Qwen-Image-2.1.
- Etapa dedicada de reescalado y restauracion (upscale/restore) con el modelo `4x-UltraSharpV2`.
- Repintado enmascarado (masked repaint) para retocar regiones concretas del producto.
- Generacion de video de referencia a partir de una primera imagen fija seleccionada manualmente, mediante MiniMax H3.
- Carga de tres nodos LoRA independientes, de modo que los adaptadores pueden intercambiarse sin recablear el grafo.
- Dos rutas de calidad declaradas en los nombres de fichero: una de 40 pasos y otra con aceleracion Viggle en 6 pasos.
- Entradas admitidas: una o mas imagenes fijas, un video fuente y prompts de texto. Salidas: imagenes PNG.
- Soporte multilingue limitado a ingles y chino segun las etiquetas del repositorio.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso: no aplica a este tipo de artefacto.

## Casos de uso

- Fotografia de producto para e-commerce: se parte de una composicion de producto y se ejecuta el grafo Qwen-Image-2.1 para obtener una imagen limpia de catalogo; es adecuado porque la tuberia incluye reescalado y repintado enmascarado para corregir fondos y bordes.
- Generacion de "hero shot" publicitario en video: tras preparar la imagen fija con Qwen, se selecciona manualmente como primer fotograma del grafo MiniMax H3 para producir un plano de video del producto.
- Iteracion de estilo con LoRA: el grafo incluye tres nodos `LoraLoaderModelOnly`, por lo que se pueden probar distintos estilos o movimientos cargando el adaptador y relanzando sin tocar el cableado, aunque el autor advierte de que apilar varios LoRA multiplica su efecto.
- Retoque localizado de imagenes: el nodo de repintado enmascarado permite corregir zonas concretas de una imagen de producto sin regenerar la escena completa.
- Restauracion y ampliacion de material de baja resolucion: la etapa de upscale con `4x-UltraSharpV2` sirve para preparar imagenes de catalogo o fotogramas antes de pasarlos al modelo de video.
- Pruebas de reproducibilidad de una tuberia generativa: los JSON conservan la disposicion original de nodos y los ajustes tal como se ejecutaron, lo que permite comparar ejecuciones y localizar que etapa falla relanzando solo ese tramo.
- Prototipado rapido en plataforma gestionada: el autor enlaza cuatro copias ejecutables en RunningHub, utiles para validar el flujo sin montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que no publica mediciones de tiempo de reloj porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier cifra sin esos parametros seria carente de sentido.

## Requisitos de hardware

- No hay requisitos documentados en el repositorio. El repositorio ocupa 0.0 GB porque no incluye pesos.
- Los pesos referenciados son de terceros y de gran tamano: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` indica un codificador de 32B en formato nvfp4 AWQ, y `qwen_image_2.1_bf16.safetensors` / `qwen_image_2.1_int8_convrot.safetensors` apuntan a variantes bf16 e int8. La VRAM necesaria no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. No se especifica A100, H100 ni RTX 4090 en la documentacion.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-TTP tile tools, rgthree-comfy y Comfyroll. El autor menciona cuatro copias ejecutables en RunningHub como alternativa gestionada.
- Latencia y throughput: no disponibles. Solo se declara una ruta de 40 pasos y otra acelerada de 6 pasos con LoRA Viggle turbo, sin tiempos asociados.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos comparables, por lo que no existen alternativas de la misma categoria con las que contrastar parametros, contexto o licencia en la informacion proporcionada. Como referencia, los modelos que orquesta son Qwen-Image-2.1 (edicion de imagen) y MiniMax H3 (referencia a video), ambos de terceros.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto: si los ficheros locales se renombran o se mueven a otra subcarpeta, los cargadores fallan, con o sin mensaje de error segun el nodo. Es la causa mas comun de fallo documentada.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- No existe traspaso automatico entre los dos ficheros: la secuencia prevista es preparar la imagen fija con Qwen y seleccionar manualmente el primer fotograma para H3.
- El repositorio no redistribuye pesos y no reclama autoria sobre los modelos referenciados; el uso comercial depende de las licencias de cada modelo de terceros, no solo de la Apache-2.0 del repositorio.
- La licencia Apache-2.0 declarada aplica a los grafos y notas del autor; las condiciones de Qwen-Image, MiniMax H3, los LoRA y los VAEs son independientes.
- Los datos de idioma (en, zh) proceden de las etiquetas declaradas; no hay evaluacion de calidad multilingue publicada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada para este artefacto, al no incorporar pesos propios.
- El repositorio incluye un enlace de afiliado a 88API con disclosure de comisiones por parte del autor; conviene tenerlo en cuenta al evaluar su neutralidad.
- Las copias en RunningHub y el paquete en Quark drive son enlaces de terceros cuyo contenido y disponibilidad no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/h3-hero-shot-qwen21-composite-314
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/h3-hero-shot-qwen21-composite-314
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1AsHy6nEPR/
- Tutorial en YouTube: https://www.youtube.com/watch?v=K6HI-iuMXeg
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2107775767450046466?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2107777467430817794?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2107777471256297473?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2107778471853326337?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/44e9d42726f2
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
