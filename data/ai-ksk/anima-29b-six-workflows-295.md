# AI-KSK/anima-29b-six-workflows-295

## Resumen

Anima 2.9B es un checkpoint de difusion para generacion de imagenes (text-to-image) desarrollado por AI-KSK, distribuido en este repositorio unicamente como un paquete de seis flujos de trabajo (workflows) exportados para ComfyUI. El modelo base se denomina `Anima-2.9B-preview-v1.safetensors` y se utiliza junto con el codificador de texto `qwen_3_06b_base` y el VAE `qwen_image_vae`. El repositorio no contiene los pesos del modelo, el VAE, el codificador ni los upscalers: solo los grafos JSON, las portadas promocionales y un manifiesto SHA256.

El paquete cubre el ciclo completo de uso del checkpoint mediante seis grafos: la linea base oficial de texto a imagen, una pasada de ampliacion 1,5x, un renderizado en tres etapas, un redibujado por mosaicos en alta resolucion, reparacion de caras y manos, e image-to-image con subtitulado automatico mediante Qwen3-VL. Todos los flujos comparten los mismos valores de muestreo de referencia (28 pasos, CFG 5, `res_multistep` + `linear_quadratic`).

La relevancia de este repositorio es limitada como artefacto de modelo: al no incluir pesos ni haberse ejecutado inferencia alguna durante su publicacion, no aporta datos de rendimiento, consumo de VRAM ni comparativas visuales. Su utilidad practica es la de material de referencia reproducible para configurar pipelines de ComfyUI en torno al checkpoint Anima 2.9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image); detalles de la red no disponibles |
| Parametros totales | 2,9B (segun el nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en el ejemplo en chino e ingles) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`Anima-2.9B-preview-v1.safetensors`); los workflows se distribuyen como JSON de ComfyUI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del checkpoint Anima 2.9B, los datos de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. El nombre del checkpoint indica un tamano de 2,9 mil millones de parametros, y su integracion con el codificador de texto Qwen 3 0.6B base y el VAE de Qwen Image sugiere una arquitectura de difusion latente compatible con el ecosistema de ComfyUI.

La innovacion tecnica documentada en el repositorio no reside en el modelo sino en los grafos de trabajo: se incluyen estrategias de ampliacion latente escalonada (1,5x y dos pasos de 1,25x), redibujado por mosaicos con solapamiento de 0,35 y deteccion de caras y manos mediante modelos YOLO y SAM para refinamiento localizado. El flujo de image-to-image incorpora subtitulado automatico con Qwen3-VL, lo que permite generar prompts a partir de la imagen de entrada.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el checkpoint Anima 2.9B.
- Ampliacion de alta resolucion en una pasada (1,5x) y en tres etapas con dos escalados de 1,25x.
- Redibujado por mosaicos (tiled redraw) para resoluciones altas con solapamiento controlado.
- Reparacion localizada de caras y manos mediante detectores YOLO y SAM integrados en ComfyUI.
- Image-to-image con subtitulado automatico mediante Qwen3-VL.
- Etiquetado automatico de imagenes con WD14 tagger (wd-eva02-large-tagger-v3) en el flujo de mosaicos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Generacion de ilustraciones base: el flujo 01 permite producir imagenes en lienzos de 1216x832 o 1152x1536 con 50 pasos y CFG 8, adecuado para bocetos y pruebas de concepto.
- Produccion de imagenes en alta resolucion: el flujo 02 aplica una ampliacion latente de 1,5x con una segunda pasada de denoise 0,35, util para material grafico destinado a impresion o pantallas de alta densidad.
- Renderizado final de calidad: el flujo 03 encadena tres muestreadores con denoise 1, 0,35 y 0,3 y dos escalados de 1,25x, pensado para piezas finales donde prima la nitidez.
- Restauracion y ampliacion de imagenes existentes: el flujo 04 combina un upscaler 4x NMKD-Siax con redibujado por mosaicos 2x2 y denoise 0,20, apropiado para recuperar material de baja resolucion.
- Retrato y figura humana: el flujo 05 integra dos nodos FaceDetailer con detectores de caras y manos y denoise de 0,30 y 0,35, indicado para corregir defectos anatomicos en retratos generados.
- Variaciones a partir de una imagen de referencia: el flujo 06 usa Qwen3-VL para describir la imagen de entrada y regenerarla con denoise 0,7, util para explorar variaciones estilisticas manteniendo la composicion.
- Integracion en pipelines de ComfyUI: los grafos pueden importarse directamente y adaptarse a otros checkpoints o resoluciones, sirviendo como plantilla de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto inferencia para este paquete: no hay tiempos, cifras de VRAM ni comparativas de calidad visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no proporciona cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un checkpoint de 2,9B en safetensors es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ComfyUI (los seis grafos estan exportados para este entorno); no se documentan otros motores como vLLM, llama.cpp u Ollama, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Recursos adicionales requeridos: upscaler `4x_NMKD-Siax_200k.pth` (flujo 04), detectores `bbox/face_yolov8n.pt`, `bbox/hand_yolov8s.pt`, `segm/PitHandDetailer-v2-Test-v9c.pt` y `sam_vit_b_01ec64.pth` (flujo 05), WD14 tagger (flujo 04) y procesador Qwen3-VL (flujo 06); ninguno esta incluido en el repositorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo, el VAE, el codificador de texto, los upscalers, los detectores ni los taggers; solo los flujos JSON, las portadas y el manifiesto SHA256.
- No se ejecuto inferencia durante la publicacion del paquete: no hay evidencia de calidad visual, tiempos ni consumo de recursos.
- La licencia no esta disponible, por lo que se desconoce si se permite el uso comercial del checkpoint o de los flujos.
- Los prompts guardados en los grafos son ejemplos del autor (escena de dos personajes estilo Genshin, o la palabra "dog" en el flujo 06) y deben sustituirse antes de usarlos.
- El flujo 01 contiene un nodo de referencia con valores de muestreo distintos (28 pasos, CFG 5) que no forma parte de la ruta activa; puede inducir a confusion.
- La model card advierte de una discrepancia en el identificador de publicacion del flujo 03 respecto al archivo de origen del episodio.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni limitaciones de idioma en los prompts.
- El tamano del repositorio es de 0,0 GB, coherente con la ausencia de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/anima-29b-six-workflows-295
- Tutorial original en YouTube: https://youtu.be/EqhYXn8oDqk
- Video en Bilibili: https://www.bilibili.com/video/BV1wG8G62Epx/
- Publicaciones en RunningHub (internacional y China) y Civitai: mencionadas en la model card, sin URL completa disponible en la informacion proporcionada.
