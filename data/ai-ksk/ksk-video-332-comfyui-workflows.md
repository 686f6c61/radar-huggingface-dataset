# AI-KSK/ksk-video-332-comfyui-workflows

## Resumen

AI-KSK/ksk-video-332-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados por el autor AI-KSK como parte del episodio 332 de su serie. El repositorio contiene un unico grafo JSON de 34 nodos, tres imagenes de portada y notas de uso; no incluye pesos de ningun modelo.

Los grafos estan construidos sobre MiniMax H3 (referencia a video/imagen) y modelos auxiliares de terceros (VAE, codificadores de texto y un modelo Qwen). El proposito declarado es la reconstruccion de imagenes borrosas con ampliacion a 16 megapixeles en 6 pasos, mediante repintado enmascarado (masked repaint).

Su relevancia es practica y documental: reproduce una configuracion concreta que el autor ejecuto realmente, incluyendo los ajustes incomodos y los fallos conocidos, y sirve como punto de partida reproducible para quien ya dispone de los pesos de terceros referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows de ComfyUI, no de un modelo) |
| Parametros totales | No disponible (los pesos son de terceros y no se redistribuyen) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los grafos referencian pesos int8 (`int8_convrot`), w4a8 GPTQ y fp16 |
| Idiomas soportados | Ingles y chino (segun etiquetas del repositorio) |
| Licencia | Apache-2.0 (contenido del repositorio: grafos y notas) |
| Formato de pesos | No aplica al repositorio; los grafos esperan archivos `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Contiene un grafo de ComfyUI de 34 nodos cuya composicion incluye `PrimitiveStringMultiline` x5, `MarkdownNote` x5, `ComfySwitchNode` x3, `PrimitiveBoolean` x3, `CLIPLoader` x2 y `ResizeImageMaskNode` x2, entre otros. El grafo esta construido sobre MiniMax H3, un modelo de terceros de referencia a video/imagen, y resuelve los pesos por nombre exacto de archivo: `minimax_h3_image_pruned_int8_convrot.safetensors`, `minimax_h3_image_vae_fp16.safetensors`, `qwen3.5_9b_w4a8_gptq.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`.

La innovacion tecnica del flujo es la reconstruccion de imagen borrosa en 6 pasos con salida de 16 megapixeles y repintado enmascarado. El autor declara explicitamente que no ha entrenado ni redistribuye los modelos, y que su aportacion consiste en el cableado de nodos, los ajustes y el registro de lo que fallo. No se documenta numero de tokens, composicion del dataset ni proceso de RLHF/DPO, porque no hay entrenamiento propio.

## Capacidades

- Generacion y reconstruccion de imagenes a partir de una o mas imagenes fijas de entrada.
- Ampliacion (upscaling) hasta 16 megapixeles en 6 pasos.
- Repintado enmascarado (masked repaint) sobre regiones seleccionadas.
- Flujo de referencia a imagen/video basado en MiniMax H3.
- Resolucion de pesos por nombre exacto de archivo mediante nodos `CLIPLoader`.
- Control de semilla para reproducir ejecuciones registradas.
- Inspeccion de nodos de vista previa intermedios antes de lanzar el render completo.
- Reejecucion selectiva de etapas fallidas en grafos encadenados.
- Interfaz en ComfyUI con nodos auxiliares de rgthree-comfy y ComfyMath / JSON extract.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla de las etiquetas en/zh.

## Casos de uso

- Restauracion de fotografia antigua o danada: el grafo aplica repintado enmascarado y ampliacion a 16 MP en 6 pasos, adecuado para recuperar detalle en imagenes escaneadas de baja resolucion.
- Ampliacion de material grafico para impresion: la salida a 16 megapixeles permite generar PNG de alta resolucion a partir de originales pequenos sin reentrenar nada.
- Reproduccion de resultados de un tutorial: el repositorio incluye la configuracion exacta ejecutada en el episodio 332, util para verificar paso a paso el flujo publicado en Bilibili y YouTube.
- Depuracion de pipelines ComfyUI: al conservar el layout original de nodos y los ajustes incomodos, sirve como caso de referencia para diagnosticar fallos de carga de pesos por nombre de archivo.
- Prototipado de flujos imagen-a-imagen con modelos MiniMax H3: los nodos `ComfySwitchNode` y `PrimitiveBoolean` permiten alternar rutas del grafo sin reescribir el JSON.
- Base para adaptar el flujo a otros modelos: la estructura de 34 nodos con `CLIPLoader` y `ResizeImageMaskNode` se puede reutilizar cambiando los pesos referenciados.
- Documentacion de fallos conocidos en produccion: las notas `MarkdownNote` del grafo registran que ajustes fallaron, lo que ayuda a evitar errores repetidos en despliegues de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no publica mediciones de tiempo de reloj porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier cifra sin esos parametros seria carente de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica requisitos; depende de los pesos de terceros referenciados (un modelo de imagen int8, un VAE fp16, un Qwen de 9B en w4a8 GPTQ y un QwenVL de 32B en int8).
- GPU recomendadas: no disponible. El autor no indica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el uso de un modelo de 32B en int8 sugiere requisitos altos, pero no hay dato confirmado.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones rgthree-comfy y ComfyMath / JSON extract.
- Latencia y throughput: no disponibles; el autor descarta publicar cifras sin parametros de ejecucion.
- Dependencias adicionales: los archivos de pesos deben colocarse donde los loaders los esperan y conservar el nombre exacto.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado alternativas comparables en la informacion recibida.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; renombrarlos o moverlos de subcarpeta rompe los loaders, de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos: los modelos referenciados son de terceros y se rigen por sus propios terminos, no por la Apache-2.0 del repositorio.
- El autor no reclama autoria sobre MiniMax H3 ni sobre los modelos auxiliares.
- No hay benchmarks ni mediciones de rendimiento publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que indica que solo contiene JSON e imagenes.
- La licencia Apache-2.0 cubre unicamente los grafos y notas del autor; el uso comercial de los modelos de terceros requiere revisar sus licencias respectivas.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API); el autor declara que puede recibir comision por registros.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de las etiquetas en/zh.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-332-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1bSs76FEVm/
- Tutorial en YouTube: https://www.youtube.com/watch?v=gnz22jMIK0Q
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-332-comfyui-workflows
- Civitai (MiniMax H3 Image: 6-Step 16MP Blur Reconstruction, ComfyUI): https://civitai.com/models/3059577
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
