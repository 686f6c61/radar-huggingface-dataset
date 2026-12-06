# HelloClyde/Qwen-Image-2.1-Turbo-RGBA-2x-V17B

## Resumen

V17B es un LoRA de superresolución 2× con canal alfa nativo para Qwen-Image-2.1-Turbo, desarrollado por el usuario HelloClyde. El adaptador toma una imagen PNG de baja resolución y genera una versión con el doble de ancho y alto, produciendo simultáneamente color y transparencia mediante el VAE RGBA del modelo base. Está orientado específicamente a activos de videojuego: personajes, objetos, copas de árboles y superficies de ladrillo o piedra.

El modelo se distribuye como un adaptador LoRA de rango 16, entrenado hasta el paso 100 sobre el checkpoint V17B (el V17A acumuló 200 pasos). El conjunto de entrenamiento contiene 362 registros deduplicados con pares de baja y alta resolución, anotaciones de alfa y objetivos de profesor. La relevancia práctica está en que evita el paso separado de matting o keying: la transparencia se genera en el mismo proceso de difusión a través del cuarto canal del VAE.

El repositorio ocupa 1,2 GB e incluye tres variantes del mismo checkpoint (fused y split para ComfyUI, y una para DiffSynth-Studio), además de scripts de ejemplo en Bash y Python para reproducir la inferencia en ComfyUI con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre un transformer de difusion Qwen-Image-2.1-Turbo con VAE RGBA |
| Parametros totales | no disponible (el LoRA modifica 192 capas objetivo del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; el codificador de texto es qwen3vl_8b) |
| Tipos de cuantizacion | no disponible para el LoRA; el base admite BF16 e INT8 ConvRot |
| Idiomas soportados | zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (tres variantes: fused, split y DiffSynth) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre el transformer de difusión de Qwen-Image-2.1-Turbo. La superresolución se plantea como un image-to-image: la entrada de baja resolución se reescala 2× con Lanczos, se usa como referencia de imagen y como entrada de codificación del VAE, y se somete a un único paso de repintado con sampler Euler, CFG 1.0 y secuencia de sigma `[0.414568, 0.0]`. La salida se decodifica con el VAE RGBA, de modo que el canal alfa procede directamente de la cuarta dimensión latente.

El entrenamiento se realizó con DiffSynth-Studio (commit `c6c916e42429bc278f952c93966a48e75db87e10`) sobre 362 registros deduplicados, con muestras de material y de transparencia por paso. El conjunto incluye pares de la misma copa de árbol con instrucciones de reparación distintas y muestras espacialmente alineadas de suelo de ladrillo (panorámica y recorte). El checkpoint publicado combina 200 pasos de V17A con los primeros 100 pasos de V17B. No se documenta el uso de RLHF o DPO.

## Capacidades

- Superresolución 2× de imágenes con generación simultánea de canal alfa.
- Repintado condicionado por prompt de texto (por ejemplo, instrucciones para reconstruir hojas y ramas o limpiar fondos residuales).
- Reconstrucción de bordes con antialiasing y transiciones semitransparentes en materiales como cristal.
- Generación de detalle inferido en texturas de personajes y superficies de piedra o ladrillo.
- Integración en ComfyUI mediante Load Diffusion Model y Load LoRA (Model Only) con intensidad 1.0.
- Ejecución en el pipeline original de DiffSynth-Studio.
- Capacidad limitada de lectura de texto pequeño en chino simplificado (12 de 18 anotaciones correctas en una prueba de OCR sobre 8 imágenes de interfaz).

## Casos de uso

- Superresolución de sprites y retratos de personajes: el LoRA duplica la resolución manteniendo el alfa original, útil para actualizar activos 2D de un juego sin rehacer el recorte.
- Reparación de copas de árboles con fondo transparente: con un prompt que distinga hojas que deben recuperarse, huecos que deben quedar totalmente transparentes y bordes con transición, se corrige el fondo residual entre ramas.
- Mejora de suelos de ladrillo y piedra en panorámicas: las muestras alineadas de panorámica y recorte del entrenamiento permiten ampliar tiles manteniendo coherencia espacial.
- Activos semitransparentes como vasos y cristales: el canal alfa generado por el VAE permite componer el resultado sobre fondos claros y oscuros para verificar la transmitancia.
- Preparación de assets para pipelines de ComfyUI: los scripts de ejemplo (`upscale.sh`, `comfy_upscale.py`) automatizan el proceso por lotes dentro de un flujo de producción de activos.
- Prototipado en DiffSynth-Studio: la variante de LoRA para DiffSynth permite reproducir el resultado del entrenamiento original antes de migrar a ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas (entrada Lanczos 2× frente a salida V17B) sobre cuatro materiales: rana, suelo de ladrillo de la Ciudad de la Luz, copa de árbol dispersa y vaso de base gruesa, pero sin métricas numéricas de PSNR, SSIM ni LPIPS.

## Requisitos de hardware

- El LoRA en sí ocupa una fracción del repositorio de 1,2 GB; el coste real lo determina el modelo base Qwen-Image-2.1-Turbo.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de si el base se carga en BF16 o INT8 ConvRot.
- GPU recomendadas: no disponible de forma explícita; el ejemplo validado usa CUDA y ComfyUI con el commit `b5a432157de6b8884f81104cd02926adf4d597e4`.
- Compatibilidad con GPU de consumo: no confirmada en la documentación.
- Opciones de despliegue: ComfyUI (variantes fused y split) y DiffSynth-Studio (variante dedicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros LoRA de superresolución RGBA ni con alternativas de upscaling con canal alfa.

## Limitaciones y advertencias

- Los materiales de personaje y piedra incorporan detalle inferido por el modelo, que puede no coincidir con el diseño original.
- Las copas de árbol dispersas pueden conservar restos del fondo antiguo entre las hojas.
- El texto pequeño en chino puede presentar trazos ausentes o fusionados: en la prueba de OCR solo se leyeron correctamente 12 de 18 anotaciones.
- El idioma declarado es únicamente chino (zh), lo que limita la eficacia de los prompts en otros idiomas.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial del adaptador ni las condiciones heredadas del modelo base.
- El adaptador está acoplado a la arquitectura del VAE RGBA de Qwen-Image-2.1-Turbo; no es portable a otros modelos base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelloClyde/Qwen-Image-2.1-Turbo-RGBA-2x-V17B
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Archivos base para ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main
- Script de inferencia: `examples/comfy_upscale.py` y `examples/upscale.sh` dentro del repositorio
- Documentación del conjunto de entrenamiento: `training-data/README.md` dentro del repositorio
