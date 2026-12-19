# AI-KSK/ksk-video-221-comfyui-workflows

## Resumen

AI-KSK/ksk-video-221-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (grafos) para ComfyUI que orquestan la generación de vídeo con la pila LTX-2.3 de 22B parámetros. Lo publica AI-KSK como episodio 221 de su serie y su aportación concreta es el cableado, los ajustes y el registro de configuraciones que funcionaron, no el entrenamiento de los modelos subyacentes. El repositorio incluye tres grafos JSON (image-to-video, digital human con sincronía labial por audio y multi-imagen con primer y último fotograma), con 164 nodos parseados en total, más tres imágenes de portada extraídas de la ejecución real.

El interés técnico está en el uso de un LoRA de razonamiento VBVR (`Ltx2.3-Licon-VBVR-I2V-96000-R32.safetensors`) orientado a mejorar el seguimiento de instrucciones y la lógica de acciones en lugar de la calidad de imagen. La pila referencia pesos de terceros —LTX-2.3 22B en variantes dev y distilled, el codificador de texto Gemma-3 12B, un upscaler espacial x2, un LoRA de control de movimiento y el separador de audio MelBandRoFormer— que no se redistribuyen en el repositorio.

Es relevante ahora porque documenta un caso real de composición de adaptadores LoRA sobre un pipeline de vídeo de gran tamaño, con las advertencias prácticas correspondientes: resolución de pesos por nombre exacto de fichero, apilamiento de LoRA que multiplica efectos y dependencia fuerte de la versión de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo propio; el repositorio contiene grafos ComfyUI sobre la pila LTX-2.3 (vídeo) con codificador de texto Gemma-3 12B |
| Parametros totales | No disponible para el repositorio; los pesos referenciados incluyen `ltx-2.3-22b-dev.safetensors` y `gemma_3_12B_it.safetensors` |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en fp16, p. ej. `MelBandRoformer_fp16.safetensors`) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | `other` en los metadatos de Hugging Face; los contenidos del repositorio (grafos y notas) se declaran Apache-2.0 |
| Formato de pesos | No aplica al repositorio (0.0 GB, sin pesos); los grafos referencian ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye modelos. Su contenido son tres grafos de ComfyUI construidos sobre LTX-2, descrito en la model card como la pila de vídeo LTX-2 de 19B con codificador de texto Gemma-3; los nombres de fichero referenciados apuntan a variantes de 22B (`ltx-2.3-22b-dev`, `ltx-2.3-22b-distilled`). La composición de nodos de los grafos parseados es: `LoraLoaderModelOnly` ×7, `PrimitiveFloat` ×7, `CLIPTextEncode` ×6, `LoadImage` ×6, `KSamplerSelect` ×6 y `ManualSigmas` ×6, entre otros.

Los pesos referenciados por nombre exacto de fichero son: `Ltx2.3-Licon-VBVR-I2V-96000-R32.safetensors` (LoRA de razonamiento VBVR, rango 32), `MelBandRoformer_fp16.safetensors` (separación de audio), `gemma_3_12B_it.safetensors` (codificador de texto), `ltx-2.3-22b-dev.safetensors`, `ltx-2.3-22b-distilled.safetensors`, `ltx-2.3-22b-distilled-lora-384.safetensors`, `ltx-2.3-22b-ic-lora-motion-track-control-ref0.5.safetensors` (control de seguimiento de movimiento) y `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` (upscaler espacial x2). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) mediante grafos de ComfyUI.
- Sincronía labial guiada por audio (audio-driven lip sync) en el grafo de "digital human".
- Generación con múltiples imágenes de entrada y control de primer y último fotograma.
- Etapa dedicada de upscale y restauración mediante `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`.
- Repintado enmascarado (masked repaint) dentro de los grafos.
- Montaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`) y salida de imágenes PNG.
- Mejora del seguimiento de instrucciones y de la lógica de acciones mediante el LoRA de razonamiento VBVR, en lugar de mejora de calidad de imagen.
- Siete nodos `LoraLoaderModelOnly` que permiten intercambiar adaptadores sin recablear el grafo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de texto.

## Casos de uso

- Producción de vídeo publicitario a partir de una fotografía de producto: el grafo image-to-video permite animar una imagen fija con un prompt de movimiento, y el LoRA VBVR mejora que la acción descrita en el prompt se ejecute en lugar de generar un movimiento genérico.
- Avatares digitales con locución: el grafo `VBVR数字人.json` (71 nodos) combina una imagen de persona, una pista de audio y el LoRA de razonamiento para producir un vídeo con sincronía labial, útil para formación interna o vídeos corporativos sin rodaje.
- Transiciones entre dos fotogramas clave: el grafo multi-imagen de primer y último fotograma (78 nodos) sirve para interpolar movimiento entre dos estados visuales definidos, por ejemplo en animación de storyboard o demostraciones de producto.
- Restauración y reescalado de material generado: la etapa de upscale espacial x2 integrada permite entregar clips a mayor resolución sin salir del grafo, evitando un pipeline externo.
- Repintado selectivo de regiones: el repintado enmascarado permite corregir un elemento concreto de un plano sin regenerar la secuencia completa, lo que reduce el coste de iteración.
- Reproducción de experimentos en un entorno controlado: los grafos se guardan tal como se ejecutaron, con los ajustes incómodos incluidos, lo que permite a un equipo auditar qué configuración produjo qué resultado y reejecutar solo la etapa que falla.
- Evaluación comparativa de adaptadores LoRA: los siete nodos de carga de LoRA permiten cambiar entre el LoRA VBVR, el de control de movimiento y el distilled sin recablear, útil para comparar el efecto de cada adaptador sobre el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ningún benchmark de tiempo de reloj y que el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Los grafos referencian pesos de 22B en precisión completa o fp16 más un codificador Gemma-3 de 12B, lo que sitúa el requisito muy por encima de una GPU de consumo, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible en la documentación. Por el tamaño de los pesos referenciados, el despliegue realista requiere GPUs de centro de datos o GPUs de consumo de gama alta con offload agresivo; no se especifica ningún modelo concreto.
- Cabe en GPU de consumo: no disponible; la model card no lo confirma ni lo descarta.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos de LTX-2, más las extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyUI-LayerStyle.
- Latencia y throughput: no disponibles. La model card descarta explícitamente publicar números sin los parámetros de resolución, pasos y offload.
- Existen copias ejecutables en RunningHub (tres enlaces) para probar los grafos sin montar el entorno local.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con pesos propios y la información proporcionada no incluye comparativas con otras pilas de vídeo ni con otros repositorios de flujos de trabajo.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: si los ficheros locales se renombran o se colocan en otra subcarpeta, los nodos de carga fallan, de forma silenciosa o ruidosa según el nodo. Es la causa más frecuente de fallo documentada.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la recomendación del autor es cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Los pesos son de terceros y se rigen por sus propios términos; el repositorio no los redistribuye ni reclama autoría sobre ellos. La licencia `other` de los metadatos exige revisar las condiciones de cada peso referenciado antes de un uso comercial.
- El repositorio tiene 0.0 GB y no contiene pesos: sin descargar los ocho ficheros de modelos listados, los grafos no son ejecutables.
- El idioma declarado es únicamente inglés; no se documenta soporte multilingüe.
- No hay datos de sesgos, tasas de alucinación visual ni evaluaciones de calidad publicadas.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe considerarse contenido promocional y no una recomendación técnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-221-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1PQQuBcEd5/
- Tutorial en YouTube: https://www.youtube.com/watch?v=joHrYWYSpf8
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999067787239424?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999105233985536?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999106865569792?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-221-comfyui-workflows
- Civitai, multi-imagen primer y último fotograma: https://civitai.com/models/2618077
- Civitai, LTX 2.3 VBVR 96K, avatar digital con audio (ComfyUI): https://civitai.com/models/3068276
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
