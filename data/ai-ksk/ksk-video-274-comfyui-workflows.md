# AI-KSK/ksk-video-274-comfyui-workflows

## Resumen

AI-KSK Episode 274 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos entrenado por su autor. Publicado por AI-KSK el 8 de noviembre de 2026 y actualizado el 14 de diciembre del mismo ano, el repositorio contiene cinco grafos en formato JSON correspondientes al episodio 274 de la serie dedicada al ecosistema Krea 2: transferencia de estilo con una referencia, transferencia de estilo con dos referencias, edicion de imagen con multiples referencias, un pase de storyboard en rejilla generado desde JSON y un motor de acabado de detalle 4K que combina PID con Krea 2.

El interes practico esta en que los grafos se construyen sobre modelos de imagen de terceros, principalmente Qwen-Image y Qwen-Image-Edit, y documentan el cableado exacto de nodos, los archivos de pesos esperados por nombre y los ajustes que se usaron realmente. El autor indica explicitamente que no ha entrenado estos modelos ni redistribuye sus pesos, y que el valor anadido del repositorio es la configuracion y el registro de lo que fallo. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y se distribuye bajo licencia "other" segun los metadatos de Hugging Face, con el contenido propio (grafos y notas) declarado como Apache-2.0 en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos ComfyUI sobre modelos de imagen de terceros (Qwen-Image y Qwen-Image-Edit); no disponible la arquitectura del propio repositorio porque no contiene pesos |
| Parametros totales | No disponible (el repositorio no incluye pesos; los modelos referenciados son `gemma_2_2b_fp16` de ~2B, `qwen3vl_4b_fp8_scaled` de ~4B y `pid_qwenimage_1024_to_4096_4step_bf16`, sin parametraje declarado) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como soporte del repositorio; los grafos referencian pesos en FP16, BF16 y FP8 escalado (`gemma_2_2b_fp16`, `krea2_turbo_bf16`, `krea2_turbo_fp8`, `qwen3vl_4b_fp8_scaled`, `qwen_image_HDR_vae_fp32_comfy`) |
| Idiomas soportados | Ingles (segun metadatos `language: [en]`); los nombres de archivo de los grafos estan en chino |
| Licencia | "other" en los metadatos de Hugging Face; la model card declara Apache-2.0 para los grafos y notas propios, y los modelos referenciados tienen sus propias condiciones de terceros |
| Formato de pesos | JSON para los grafos de ComfyUI; los pesos referenciados son safetensors (`*.safetensors`) y no se redistribuyen |

## Arquitectura y entrenamiento

Este repositorio no es un modelo entrenado, sino un conjunto de cinco grafos JSON de ComfyUI que orquestan modelos de terceros. Los grafos se construyen sobre Qwen-Image y Qwen-Image-Edit y se acompanan de cargadores de VAE, CLIP y UNET. En total, los cinco grafos parseados suman 125 nodos, con la siguiente composicion por tipo de nodo: `VAELoader` x9, `CLIPTextEncode` x8, `UNETLoader` x8, `CLIPLoader` x8, `VAEDecode` x8 y `LoadImage` x8. Los grafos se conservan tal como se exportaron, con el diseno de nodos original en lugar de una reconstruccion limpia, y cada archivo es la version que se ejecuto realmente, incluyendo los ajustes que resultaron problematicos.

Los pesos referenciados por nombre de archivo son `gemma_2_2b_fp16.safetensors`, `krea2_turbo_bf16.safetensors`, `krea2_turbo_fp8.safetensors`, `pid_qwenimage_1024_to_4096_4step_bf16.safetensors`, `qwen3vl_4b_fp8_scaled.safetensors`, `qwen_image_HDR_vae_fp32_comfy.safetensors` y `qwen_image_vae.safetensors`. No hay informacion sobre datos de entrenamiento, tokens, composicion del dataset, tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas propias: el autor declara no haber entrenado los modelos ni reclamar autoria sobre ellos. El PID referenciado en el nombre del archivo sugiere un modelo de superresolucion de 1024 a 4096 en 4 pasos y precision BF16, pero no se detalla su arquitectura ni su entrenamiento en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de prompts de texto y una o varias imagenes de referencia (entrada: imagenes fijas y prompts; salida: imagenes PNG).
- Transferencia de estilo con una sola referencia, mediante el grafo `Krea2 单图风格迁移.json` (25 nodos).
- Transferencia de estilo con dos referencias simultaneas, mediante `Krea2 双参考风格迁移.json` (18 nodos).
- Edicion de imagen con multiples imagenes de referencia, mediante `Krea2 多图参考图像编辑.json` (37 nodos).
- Generacion de storyboard en rejilla a partir de JSON, mediante `Krea2 JSON多宫格分镜.json` (12 nodos).
- Acabado de detalle y superresolucion 4K combinando PID con Krea 2, mediante `PID × Krea2 细节增强引擎.json` (33 nodos), con un modelo PID que opera de 1024 a 4096 en 4 pasos.
- Soporte de imagenes HDR mediante el VAE `qwen_image_HDR_vae_fp32_comfy.safetensors` referenciado en los grafos.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, ni capacidades de audio o vision en el sentido de comprension de documentos; el alcance es generacion y edicion de imagen en ComfyUI.

## Casos de uso

- Transferencia de estilo en produccion grafica: cargar `Krea2 单图风格迁移.json` en ComfyUI, apuntar los cargadores a los pesos locales y aplicar un estilo de referencia a una imagen fija, util para estandarizar la estetica de ilustraciones o fotografia de catálogo.
- Combinacion de dos estilos en una sola imagen: el grafo de doble referencia permite mezclar dos fuentes de estilo sobre una misma imagen, adecuado para exploracion de direccion de arte antes de fijar una guia visual.
- Edicion de imagen por multiples referencias: el grafo de edicion con varias imagenes de referencia sirve para componer o reemplazar elementos manteniendo coherencia entre las referencias, por ejemplo en variaciones de producto con distintas vistas o colores.
- Generacion de storyboards para prevision de video o comic: el grafo `Krea2 JSON多宫格分镜.json` toma una descripcion en JSON y produce una rejilla de viñetas, util para previsualizar escenas antes de encargar el render final.
- Superresolucion y acabadodetalle 4K: el grafo `PID × Krea2 细节增强引擎.json` aplica el PID de 1024 a 4096 en 4 pasos sobre la salida de Krea 2, pensado para llevar imagenes generadas a resolucion de impresion o pantalla de alta densidad.
- Automatizacion en plataforma gestionada: los cinco grafos tienen copias ejecutables en RunningHub enlazadas en la model card, lo que permite probar el pipeline sin montar un entorno local con los pesos.
- Pruebas reproducibles con semilla fija: los grafos permiten fijar la semilla y conservan los ajustes originales de la ejecucion registrada, util para auditar por que una variante concreta funciono o fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo real (wall-clock) con el repositorio y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, de modo que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato medido. Como referencia indirecta, los grafos cargan pesos de 2B (`gemma_2_2b_fp16`), 4B en FP8 (`qwen3vl_4b_fp8_scaled`), Krea 2 en BF16 y FP8, un PID 1024 a 4096 en BF16 y VAE FP32/FP16, lo que implica un consumo elevado en precision completa.
- GPU recomendadas: no disponibles como lista oficial. La model card solo indica que el rendimiento depende de la GPU.
- Capacidad en GPU de consumo: no disponible; no se confirma que quepa en tarjetas de gama consumer.
- Opciones de despliegue: ComfyUI con una build reciente y la extension rgthree-comfy, que son las dos dependencias declaradas. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de repositorio. Tambien existen copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card descarta publicar cifras sin contexto de hardware y ajustes.
- Almacenamiento: el repositorio ocupa 0,0 GB porque no incluye pesos; el almacenamiento real depende de los safetensors de terceros que se descarguen.

## Comparativa con modelos similares

| Repositorio / modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK Episode 274 (este repositorio) | No aplica (sin pesos) | No disponible | Sin benchmarks publicados | "other" en HF; Apache-2.0 para grafos y notas | Hugging Face, ModelScope, Civitai, RunningHub |
| AI-KSK Episode 274 en ModelScope (espejo) | No aplica (sin pesos) | No disponible | No disponible | No disponible | https://modelscope.cn/models/Sunjian520/ksk-video-274-comfyui-workflows |
| AI-KSK Episode 274 en Civitai: Krea2 Dual-Reference Style Transfer | No aplica (sin pesos) | No disponible | No disponible | No disponible | https://civitai.com/models/3051755 |
| AI-KSK Episode 274 en Civitai: PID × Krea2 Detail Enhancement Engine | No aplica (sin pesos) | No disponible | No disponible | No disponible | https://civitai.com/models/3051759 |
| Modelos subyacentes (Qwen-Image, Qwen-Image-Edit, Krea 2, PID) | 2B a 4B en los auxiliares referenciados; Krea 2 y PID sin parametraje declarado | No disponible | No disponible | Licencias de terceros | Distribuidos por sus autores; no se redistribuyen aqui |

No se conocen en la informacion disponible otros repositorios comparables de grafos ComfyUI aparte de los espejos del mismo episodio.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa segun el nodo. El autor senala este como el motivo mas habitual de fallo de un grafo por lo demas correcto.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Requiere cargar manualmente los modelos auxiliares referenciados (gemma, qwen3vl, vaes, krea2 y pid) antes de ejecutar; sin ellos los grafos no operan.
- Los grafos se conservan tal como se exportaron, con ajustes sin depurar, por lo que su revision es mas costosa que la de una reconstruccion limpia.
- Licencia "other" en los metadatos de Hugging Face y Apache-2.0 solo para el contenido propio: los pesos de terceros referenciados tienen sus propios terminos, que deben revisarse antes de uso comercial.
- No hay informacion sobre sesgos, tasa de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo de linguistica.
- El autor incluye un enlace de afiliado a la plataforma 88API y declara que puede recibir comision; conviene tenerlo en cuenta al consultar los recursos enlazados.
- Este repositorio no redistribuye pesos, por lo que no se puede usar directamente sin descargar los modelos referenciados por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-274-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-274-comfyui-workflows
- Civitai, Krea2 Dual-Reference Style Transfer (Episode 274): https://civitai.com/models/3051755
- Civitai, PID × Krea2 Detail Enhancement Engine (Episode 274): https://civitai.com/models/3051759
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1U1TS6gEVe/
- Tutorial en YouTube: https://www.youtube.com/watch?v=r-5DdHyyFZM
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2073792708866560001?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2073792854534746114?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2073792866551422978?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2073792874776457218?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (5): https://www.runninghub.ai/post/2073792884876333058?inviteCode=rh-v1111
- Paquete en Quark Drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
