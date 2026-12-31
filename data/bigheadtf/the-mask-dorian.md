# bigheadtf/The-Mask-Dorian

## Resumen

The-Mask-Dorian es un LoRA de generacion de imagen (text-to-image) publicado por el usuario bigheadtf en Hugging Face. Reproduce al personaje Dorian Tyrell (de la pelicula *The Mask*) tras ponerse la mascara, con pelo engominado hacia atras y rostro verde. No es un modelo base, sino un adaptador de bajo rango (LoRA) que se aplica sobre checkpoints de Stable Diffusion XL o Z-Image para condicionar la generacion hacia ese personaje concreto.

El repositorio ocupa 2,0 GB e incluye varias versiones del adaptador (V3 HomoSimile, V3 Realistic NoobMix) junto con workflows de ComfyUI, prompts de ejemplo listos para usar y ajustes recomendados de muestreo. Su relevancia es acotada: se trata de un recurso creativo de nicho, orientado a generar imagenes fotorrealistas consistentes de un personaje especifico, no de un modelo de proposito general.

La informacion disponible es limitada: no se detallan parametros, arquitectura interna ni datos de entrenamiento, y la licencia figura como "other" sin texto de licencia incluido en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image (Stable Diffusion XL / Z-Image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | other (sin texto de licencia incluido en la model card) |
| Formato de pesos | safetensors (archivos `The_Mask_Dorian_V3_HomoSimile.safetensors` y `The_Mask_Dorian_V3_Realistic_NoobMix.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion de un modelo de difusion base. La model card indica que la version V3 HomoSimile fue entrenada para imagenes fotorrealistas con el checkpoint HomoSimile (Civitai), y que funciona mejor con ese checkpoint aunque tambien puede usarse con checkpoints fotorrealistas relacionados. La version V3 Realistic NoobMix apunta a otro checkpoint fotorrealista (NoobMix).

No se proporcionan datos sobre el dataset de entrenamiento, numero de imagenes, pasos de entrenamiento, learning rate, rango del LoRA ni si se aplicaron tecnicas como regularizacion o captions automaticos. La unica pista sobre el entrenamiento es el prompt de instancia (`drnmsk, 1boy, male focus, brown hair, hair slicked back, green face`), que actua como token disparador para activar el concepto aprendido.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto (Dorian Tyrell con mascara) condicionada por el token disparador `drnmsk`.
- Control de atributos mediante prompt: ropa, pose, expresion, localizacion e iluminacion, segun los ejemplos de la model card.
- Compatible con checkpoints fotorrealistas de SDXL y con Z-Image (se menciona la carpeta `ComfyUI/models/diffusion_models` para Z-Image).
- Integracion con pipelines de ComfyUI mediante workflows incluidos (simple y con pase de cara).
- Soporte para pase de refinado facial (ADetailer en A1111/Forge o FaceDetailer en ComfyUI con Impact Pack) para mejorar ojos en planos de cuerpo completo.
- No dispone de capacidades de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: usando el prompt de instancia y los ajustes recomendados (Euler a, 25 pasos, CFG 4.5, LoRA a 0.8) se obtienen retratos fotorrealistas consistentes del personaje, utiles para fan art, storyboards o concept art.
- Creacion de escenas tematicas consistentes: los prompts de ejemplo (tuxedo en club nocturno, primer plano con luz neon azul, abrigo largo de noche, perfil junto a ventana, cuerpo entero en escenario) sirven como plantillas para variar escena y vestuario manteniendo la identidad del personaje.
- Integracion en flujos ComfyUI: los workflows `The_Mask_Dorian_V3_HomoSimile_simple.json` y `..._face-pass.json` permiten arrastrar y ejecutar en ComfyUI, cambiando solo los campos Shot y Scene, lo que facilita la produccion repetible de imagenes.
- Refinado de planos de cuerpo completo: el workflow con pase de cara (FaceDetailer con `yolov11l-face.pt`, guide_size 448, denoise 0.4) redibuja el rostro cuando ocupa pocos pixeles, resolviendo el problema de ojos borrosos en tomas lejanas.
- Generacion de material para ilustracion narrativa: combinando el LoRA con prompts de vestuario libre ("Clothing is free") se pueden producir variaciones de personaje para comics o novelas graficas.
- Experimentacion con checkpoints fotorrealistas: el LoRA permite comparar el efecto de HomoSimile frente a NoobMix u otros checkpoints fotorrealistas relacionados sobre el mismo concepto, util para evaluar cual rinde mejor en un estilo dado.
- Uso en pipelines de A1111/Forge: con ADetailer configurado (confianza 0.3, mask max area ratio 0.15, dilation 4, mask blur 4, denoising 0.4, padding 32, 1024x1024) se automatiza el refinado facial en lotes de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL/Z-Image, los requisitos dependen del checkpoint base (tipicamente 8-12 GB en FP16 para SDXL, menos con cuantizacion u offloading).
- GPU recomendadas: no disponible en la model card; por el checkpoint base (SDXL/Z-Image) se asume compatibilidad con GPUs consumer de gama alta (RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, siempre que el checkpoint base quepa; el LoRA en si ocupa una fraccion del repositorio de 2,0 GB.
- Opciones de despliegue: ComfyUI (workflows incluidos), Automatic1111 / Forge (se mencionan ADetailer y ajustes de sampler), y por extension cualquier frontend que cargue LoRA en safetensors sobre SDXL/Z-Image.
- Latencia y throughput estimados: no disponible.
- Resoluciones recomendadas: 832x1216, 896x1152 y 1024x1024; tamanos mucho menores emborronan la cara. Hires fix: upscale 1.2, 10 pasos, denoising 0.49, upscaler `8x_NMKD-Superscale_150000_G`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The-Mask-Dorian (este) | LoRA text-to-image sobre SDXL/Z-Image | no disponible | no aplica | sin benchmarks | other | Hugging Face, 0 descargas, 1 like |
| LoRA de personaje en Civitai (generico) | LoRA text-to-image | no disponible | no aplica | no disponible | variable | Civitai |
| Checkpoint HomoSimile (base recomendado) | Checkpoint SDXL fotorrealista | no disponible | no aplica | no disponible | no disponible | Civitai (modelo 964011) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un LoRA de un personaje ficticio, hereda los sesgos del checkpoint base empleado.
- Riesgo de alucinacion: no aplica en el sentido de texto; en imagen, el riesgo es la deriva de identidad del personaje si el peso del LoRA es demasiado bajo o el checkpoint base no es compatible.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Restricciones de licencia: la licencia figura como "other" sin texto explicito en la model card; antes de uso comercial es necesario consultar al autor o la licencia del checkpoint base (HomoSimile / NoobMix / SDXL / Z-Image), que puede imponer restricciones adicionales.
- Caveat de produccion: el LoRA esta entrenado para un checkpoint concreto (HomoSimile) y puede degradarse con otros; la model card recomienda LoRA strength 0.8 y bajar de 0.1 en 0.1 si la pose o la ropa quedan rigidas.
- En planos de cuerpo completo el rostro ocupa pocos pixeles y requiere un segundo pase (ADetailer o FaceDetailer) para ojos nitidos.
- El repositorio tiene 0 descargas y 1 like, lo que indica que es un recurso muy reciente y sin validacion comunitaria amplia.
- La fecha de creacion (2026-12-30) y actualizacion (2026-12-30) figuran en el futuro respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bigheadtf/The-Mask-Dorian
- Checkpoint HomoSimile (Civitai): https://civitai.com/models/964011
- Upscaler 8x_NMKD-Superscale_150000_G: https://huggingface.co/uwg/upscaler/blob/main/ESRGAN/8x_NMKD-Superscale_150000_G.pth
- Modelo de deteccion facial yolov11l-face.pt: https://github.com/akanametov/yolo-face/releases/download/1.0.0/yolov11l-face.pt
- Workflow ComfyUI simple: `comfyui/The_Mask_Dorian_V3_HomoSimile_simple.json` (en el repositorio)
- Workflow ComfyUI con pase de cara: `comfyui/The_Mask_Dorian_V3_HomoSimile_face-pass.json` (en el repositorio)
