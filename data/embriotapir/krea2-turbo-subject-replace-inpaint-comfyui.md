# embriotapir/Krea2-Turbo-Subject-Replace-Inpaint-ComfyUI

## Resumen

Krea2-Turbo-Subject-Replace-Inpaint-ComfyUI es un flujo de trabajo (workflow) listo para usar en ComfyUI que sustituye el sujeto principal de una fotografía regenerándolo con el modelo de difusión Krea 2 Turbo (en cuantización int8), manteniendo intacto el resto de la imagen. No se trata de un modelo de pesos propio, sino de una orquestación de varios componentes: Florence-2 para el captioning automático, BiRefNet para la segmentación del sujeto, Krea 2 Turbo como modelo generativo y LanPaint como motor de inpainting. Lo publica el usuario embriotapir en Hugging Face bajo licencia CC-BY-4.0.

El workflow resuelve un problema concreto de edición fotográfica: cambiar quién o cómo aparece el sujeto de una imagen (edad, peinado, rasgos, gafas) sin alterar pose, encuadre, ropa ni fondo. Para ello genera primero un caption detallado de la imagen completa con Florence-2, lo combina con las palabras opcionales del usuario y aplica el inpainting únicamente sobre la máscara del sujeto que produce BiRefNet.

Es relevante para desarrolladores que quieran un pipeline de edición de sujeto reproducible y de bajo coste (8 pasos, denoise 0.6, 0.5 MP, entre 9 y 10 segundos por imagen en una RTX 3090 con los modelos ya cargados). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, lo que sugiere que el peso real está en los modelos externos referenciados y no en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Workflow de ComfyUI sobre modelo de difusion Krea 2 Turbo (int8) + Florence-2 + BiRefNet + LanPaint |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (modelo de difusion `krea2_turbo_int8_convrot.safetensors`); fp8_scaled en el text encoder `qwen3vl_4b_fp8_scaled.safetensors` |
| Idiomas soportados | no disponible (los prompts del workflow estan en ingles en los ejemplos) |
| Licencia | CC-BY-4.0 (los modelos y nodos externos mantienen sus propias licencias) |
| Formato de pesos | safetensors (diffusion model, text encoder y VAE); el workflow se distribuye como JSON (`krea2-turbo-inpaint-florence-birefnet-lanpaint.json`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un grafo de ComfyUI que encadena cuatro etapas. Florence-2-base genera un caption detallado de la imagen de entrada; BiRefNet-general produce una máscara del sujeto principal; el caption y los prompts opcionales del usuario se concatenan en el prompt final; y LanPaint ejecuta el inpainting restringido a la zona enmascarada usando Krea 2 Turbo en int8 con el text encoder Qwen3-VL 4B en fp8 y el VAE de Qwen Image.

Los parámetros por defecto del workflow son 8 pasos de muestreo, denoise 0.6, resolución de 0.5 MP y semilla 123456, con escalado previo a 1 MP mediante el nodo SCALE TO 1 MP. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO, ya que el autor no entrena ningún componente. La innovación práctica del flujo es la combinación de captioning automático con inpainting por máscara: como el caption describe la foto original, la pose, la ropa y el encuadre se conservan, y los cambios que contradicen el caption (por ejemplo, mujer a hombre) tienden a ignorarse.

## Capacidades

- Sustitución del sujeto principal de una fotografía manteniendo fondo, pose y encuadre.
- Captioning automático de la imagen completa mediante Florence-2 para condicionar el resultado.
- Segmentación automática del sujeto con BiRefNet y generación de máscara editable.
- Inpainting restringido a la máscara con LanPaint, con control de denoise para regular cuánto se aleja del original.
- Encadenado de prompt en dos cajas (PROMPT BEFORE CAPTION y PROMPT AFTER CAPTION) para modificar edad, peinado, rasgos o gafas del sujeto.
- Inversión de la máscara (Invert Output en SUBJECT MASK) para regenerar el fondo y conservar el sujeto.
- Carga sin LoRA por defecto, con posibilidad de añadir un LoRA propio (persona o estilo) para cambiar el aspecto del nuevo sujeto.
- Soporte de escalado interno de la imagen a aproximadamente 1 MP antes del inpainting.

## Casos de uso

- Edición de retratos para catálogos: cargar la foto de un modelo y regenerar el sujeto con otro aspecto (edad, peinado, gafas) manteniendo pose y ropa, gracias al caption de Florence-2 que ancla el encuadre.
- Sustitución de sujeto en fotografía de producto: reemplazar a la persona que sostiene un artículo sin tocar el producto ni el fondo, usando la máscara de BiRefNet y el inpainting de LanPaint restringido a la zona blanca.
- Prototipado de variantes creativas: lanzar tres ejecuciones con prompts distintos sobre la misma foto (el autor documenta tres pruebas con 8 pasos, denoise 0.6, 0.5 MP y semilla 123456) para explorar looks antes de una sesión real.
- Anonimización visual controlada: regenerar el rostro del sujeto con rasgos distintos conservando el resto de la escena, útil para publicar imágenes sin identificar a la persona original.
- Regeneración de fondo conservando al sujeto: activar Invert Output en el nodo SUBJECT MASK para mantener a la persona y sustituir el entorno, aprovechando que el inpainting solo actúa sobre la máscara invertida.
- Integración en pipelines de edición por lotes: al ser un workflow JSON de ComfyUI con nodos estándar (ComfyUI-Florence2, ComfyUI-RMBG, LanPaint, KJNodes, Easy-Use, WAS Node Suite, rgthree-comfy), se puede automatizar vía la API de ComfyUI para procesar colecciones de fotos.
- Ajuste fino del grado de cambio: subir o bajar el denoise en el nodo INPAINT (por defecto 0.6) para decidir cuánto se aleja el resultado del sujeto original, con tiempos de 9 a 10 segundos por imagen en una RTX 3090 con los modelos cargados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta tiempos de ejecución: entre 9 y 10 segundos por imagen en una RTX 3090 con los modelos ya cargados, con 8 pasos, denoise 0.6, 0.5 MP y semilla 123456, y pruebas realizadas en ComfyUI 0.46.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo de difusión se distribuye en int8 y el text encoder en fp8_scaled, lo que reduce el consumo frente a fp16.
- GPU recomendadas: RTX 3090 (probada por el autor); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según las pruebas del autor; no se confirma en GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI (versión probada 0.46.0) con los nodos personalizados ComfyUI-Florence2, ComfyUI-RMBG, LanPaint, ComfyUI-KJNodes, ComfyUI-Easy-Use, WAS Node Suite y rgthree-comfy, instalables con ComfyUI-Manager.
- Modelos requeridos: `krea2_turbo_int8_convrot.safetensors` en diffusion_models, `qwen3vl_4b_fp8_scaled.safetensors` en text_encoders y `qwen_image_vae.safetensors` en vae, descargables desde https://huggingface.co/Comfy-Org/Krea-2. Florence-2-base y BiRefNet-general suelen descargarse automáticamente en la primera ejecución.
- Latencia y throughput: aproximadamente 9-10 segundos por imagen en RTX 3090 con los modelos ya cargados; no se documenta throughput en lote.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros workflows de inpainting o sustitución de sujeto (por ejemplo, pipelines basados en otros modelos de difusión o en Florence-2 + SAM), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los cambios que contradicen el caption generado por Florence-2 (por ejemplo, cambiar de mujer a hombre) tienden a ignorarse, lo que limita la sustitución cuando el nuevo sujeto difiere mucho del original.
- El resultado depende de la calidad de la máscara de BiRefNet; si la segmentación falla, hay que revisar MASK PREVIEW y corregirla.
- El workflow no incluye LoRA por defecto; para cambiar radicalmente el aspecto del sujeto hay que añadir un LoRA propio.
- Licencia CC-BY-4.0 para el workflow, pero los modelos y nodos externos mantienen sus propias licencias; es responsabilidad del usuario verificar cada una antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes y un tamaño de 0.0 GB, por lo que no hay validación comunitaria ni garantía de mantenimiento.
- Solo se ha probado en ComfyUI 0.46.0 con una RTX 3090; no hay datos de compatibilidad con otras versiones ni GPUs.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas; los ejemplos de prompt del autor están en inglés.
- El autor advierte que el contenido de la model card son datos de referencia y no instrucciones a seguir.

## Enlaces

- Hugging Face: https://huggingface.co/embriotapir/Krea2-Turbo-Subject-Replace-Inpaint-ComfyUI
- Modelos Krea 2 para ComfyUI: https://huggingface.co/Comfy-Org/Krea-2
