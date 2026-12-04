# embriotapir/ZImage-Turbo-Subject-Replace-Inpaint-ComfyUI

## Resumen

Z-Image Turbo Subject Replace Inpaint es un workflow para ComfyUI, no un modelo con pesos propios. Lo publica el usuario embriotapir y su funcion es sustituir el sujeto principal de una fotografia regenerandolo con el modelo de difusion Z-Image Turbo, manteniendo intacto el resto de la imagen. El repositorio no contiene pesos: es un fichero JSON de workflow que orquesta varios componentes externos (Florence-2, BiRefNet, LanPaint y los pesos de Z-Image Turbo).

El flujo resuelve un problema concreto de edicion de imagen: cambiar a la persona u objeto protagonista de una foto sin rehacer la escena. Para ello segmenta el sujeto con BiRefNet, describe la imagen completa con Florence-2 y usa esa descripcion como base del prompt de inpainting, de modo que pose, ropa y encuadre se conservan. La regeneracion la ejecuta Z-Image Turbo en cuantizacion int8 mediante LanPaint, que restringe la difusion a la mascara.

Es relevante ahora porque empaqueta en un solo grafo una tarea que normalmente exige encadenar varios nodos y modelos a mano, y porque Z-Image Turbo permite resultados en torno a 9-10 segundos por imagen en una RTX 3090. El repositorio esta vacio de pesos (0.0 GB), tiene 0 descargas y 0 likes, y se publico el 2 de diciembre de 2026, por lo que se trata de un artefacto muy reciente y sin validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Workflow de ComfyUI (no es un modelo); usa difusion Z-Image Turbo + Florence-2-base + BiRefNet-general + LanPaint |
| Parametros totales | no disponible (depende de los modelos externos; el text encoder es Qwen 3 de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 para el modelo de difusion (`z_image_turbo_int8_convrot.safetensors`); fp8 mixed o bf16 para el text encoder |
| Idiomas soportados | no disponible (los prompts del workflow estan en ingles) |
| Licencia | cc-by-4.0 (el workflow; los modelos y nodos externos conservan sus propias licencias) |
| Formato de pesos | no aplica al workflow (JSON); los modelos externos son safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Es un fichero de workflow (`zimage-turbo-inpaint-florence-birefnet-lanpaint.json`) que encadena cuatro etapas: Florence-2-base genera un caption detallado de la imagen completa; BiRefNet-general produce la mascara del sujeto principal; el caption se combina con las palabras opcionales del usuario en dos cajas de prompt ("PROMPT BEFORE CAPTION" y "PROMPT AFTER CAPTION"); y LanPaint ejecuta el inpainting unicamente sobre la zona enmascarada con Z-Image Turbo en int8.

La innovacion practica es el uso del caption como ancla de consistencia: al describir la foto original, el prompt resultante preserva pose, ropa y encuadre, y los cambios que contradicen el caption (por ejemplo, mujer a hombre) tienden a ignorarse. El workflow no carga LoRA por defecto, aunque permite anadir una propia para modificar el aspecto del nuevo sujeto. Los parametros por defecto son 10 pasos, denoise 0.6, 0.5 MP y semilla 123456, con escalado a aproximadamente 1 MP antes del inpainting mediante el nodo SCALE TO 1 MP.

## Capacidades

- Sustitucion del sujeto principal de una fotografia manteniendo el fondo y el resto de la escena.
- Inpainting restringido a mascara mediante LanPaint, sin regenerar zonas no enmascaradas.
- Segmentacion automatica del sujeto con BiRefNet-general y generacion de mascara con previsualizacion (MASK PREVIEW).
- Descripcion automatica de la imagen con Florence-2-base para construir el prompt de forma consistente.
- Inversion de la mascara (Invert Output en el nodo SUBJECT MASK) para regenerar el fondo y conservar al sujeto.
- Control del grado de cambio mediante el parametro denoise del nodo INPAINT.
- Extension con LoRA externa (persona o estilo) para cambiar el aspecto del nuevo sujeto.
- No incluye tool calling, capacidades de agente, vision general ni audio: es exclusivamente un pipeline de edicion de imagen.

## Casos de uso

- Sustitucion de retratos en catalogo: reemplazar la persona de una foto de producto por otra manteniendo fondo, iluminacion y encuadre, gracias al caption de Florence-2 que fija la composicion.
- Variaciones de personaje para preproduccion audiovisual: generar distintas versiones del protagonista de una escena (edad, pelo, rasgos, gafas) sin alterar el decorado, usando las dos cajas de prompt.
- Anonimizacion de sujetos en imagenes: sustituir una persona identificable por otra generada, conservando el resto de la imagen, util en publicacion de material grafico.
- Iteracion de estilo sobre un mismo sujeto: cargar un LoRA de estilo y regenerar solo la figura enmascarada para explorar variantes sin rehacer la foto.
- Edicion de fondo con el sujeto fijo: activar Invert Output en el nodo SUBJECT MASK para regenerar el entorno y mantener a la persona, util para cambiar localizaciones.
- Prototipado rapido en estudios pequenos: con 9-10 segundos por imagen en una RTX 3090 y los modelos ya cargados, permite probar decenas de variantes en una sesion.
- Integracion en pipelines ComfyUI existentes: al ser un JSON, se puede importar y encadenar con otros nodos del ecosistema (KJNodes, Easy-Use, WAS, rgthree).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es empirico: aproximadamente 9-10 segundos por imagen en una RTX 3090 con los modelos ya cargados, con los ajustes por defecto (10 pasos, denoise 0.6, 0.5 MP, semilla 123456).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el workflow combina Z-Image Turbo int8, un text encoder Qwen 3 de 4B (fp8 mixed o bf16), el VAE, Florence-2-base y BiRefNet-general, por lo que se recomienda una GPU con al menos 24 GB para mantener todos los modelos cargados.
- GPU recomendadas: RTX 3090 es la unica verificada por el autor; modelos con VRAM similar o superior (RTX 4090, A100, H100) son opciones razonables pero no estan validadas en la model card.
- Cabe en GPU consumer: si, al menos en RTX 3090 segun las pruebas del autor; en GPUs con menos VRAM no hay datos.
- Despliegue: exclusivamente ComfyUI (probado en la version 0.46.0). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 9-10 segundos por imagen en RTX 3090 con modelos precargados; no hay datos de throughput en lote.
- Nodos personalizados necesarios: ComfyUI-Florence2, ComfyUI-RMBG, LanPaint, ComfyUI-KJNodes, ComfyUI-Easy-Use, WAS Node Suite y rgthree-comfy.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye workflows o herramientas comparables con datos verificables de parametros, contexto o rendimiento. Como referencia estructural, el workflow depende de Z-Image Turbo (pesos oficiales en Comfy-Org/z_image_turbo), pero no se aportan cifras de otros pipelines de sustitucion de sujeto para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo: es un workflow JSON sin pesos (0.0 GB); requiere descargar Z-Image Turbo, Qwen 3 4B, el VAE, Florence-2-base y BiRefNet-general por separado.
- Los cambios que contradicen el caption generado por Florence-2 (por ejemplo, cambiar el sexo del sujeto) tienden a ignorarse, lo que limita la libertad de edicion.
- El resultado depende de la calidad de la mascara de BiRefNet; el autor recomienda revisar MASK PREVIEW cuando el resultado no es correcto.
- Solo se ha probado en ComfyUI 0.46.0 con una RTX 3090; no hay validacion en otras versiones ni hardware.
- Los prompts del workflow estan en ingles y no se documentan capacidades multilingues.
- La licencia cc-by-4.0 cubre el workflow, pero los modelos y nodos externos conservan sus propias licencias, que deben revisarse por separado antes de un uso comercial.
- Repositorio sin descargas ni likes y con fecha de creacion muy reciente: no hay evidencia de uso en produccion ni de mantenimiento.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de resolucion mas alla del escalado a aproximadamente 1 MP.

## Enlaces

- Repositorio del workflow: https://huggingface.co/embriotapir/ZImage-Turbo-Subject-Replace-Inpaint-ComfyUI
- Pesos de Z-Image Turbo (Comfy-Org): https://huggingface.co/Comfy-Org/z_image_turbo
- Nodo ComfyUI-Florence2: no disponible (enlace no incluido en la informacion)
- Nodo ComfyUI-RMBG (BiRefNet): no disponible (enlace no incluido en la informacion)
- Nodo LanPaint: no disponible (enlace no incluido en la informacion)
- ComfyUI-KJNodes, ComfyUI-Easy-Use, WAS Node Suite, rgthree-comfy: no disponible (enlaces no incluidos en la informacion)
