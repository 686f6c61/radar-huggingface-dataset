# AI-KSK/ksk-video-155-comfyui-workflows

## Resumen

KSK-video-155-comfyui-workflows es un repositorio de flujos de trabajo (workflows) para ComfyUI publicado por AI-KSK como parte del episodio 155 de su serie sobre generación de vídeo con IA. No contiene pesos de modelo: recopila 22 ficheros (grafos JSON, variantes y utilidades) que orquestan la pila LTX-2 de 19B parámetros para generación de vídeo texto-a-vídeo e imagen-a-vídeo con control de movimiento de cámara mediante LoRAs independientes.

El valor del repositorio reside en mostrar cómo dirigir movimientos de cámara (dolly in/out/left/right, jib up/down y static) cargando adaptadores LoRA específicos en nodos `LoraLoaderModelOnly` separados (17 en el grafo de dos/tres imágenes y 23 en el de texto-a-vídeo), en lugar de intentar describirlos en el prompt. Cubre dos variantes de checkpoint, bf16 (`ltx-2-19b-dev`) y NVFP4 (`ltx-2-19b-dev-fp4`), junto con el LoRA destilado de 384 pasos, el LoRA detailer y un upscaler espacial x2.

Es relevante para quienes ya trabajan con LTX-2 en ComfyUI y buscan plantillas probadas de control de cámara y composición por keyframes (primera/última imagen), así como una comparación explícita del compromiso calidad/VRAM entre bf16 y NVFP4. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB al no incluir pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: conjunto de grafos ComfyUI para LTX-2 (modelo de vídeo de 19B con codificador de texto Gemma-3 12B y upscaler espacial) |
| Parametros totales | No disponible (los workflows orquestan LTX-2 19B; el repositorio no distribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Variantes de checkpoint bf16 y NVFP4 (fp4) referenciadas en los grafos |
| Idiomas soportados | en, zh (según etiquetas de la model card) |
| Licencia | apache-2.0 (ficheros de workflow y notas; los pesos de terceros se rigen por sus propios términos) |
| Formato de pesos | No aplica (el repositorio contiene JSON de ComfyUI; los grafos referencian `.safetensors` de terceros) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su arquitectura es la de los grafos de ComfyUI que conectan la pila LTX-2: una ruta de modelo compartida que se ramifica en un abanico de cargadores LoRA (`LoraLoaderModelOnly`), seguida de `CFGGuider` y `SamplerCustomAdvanced` con `KSamplerSelect`, y decodificación con `LTXVSpatioTemporalTiledVAEDecode` para acotar el uso de memoria. Los grafos de primera/última imagen añaden `LTXVImgToVideoInplace` y `LTXVPreprocess` por keyframe, con `ResizeImagesByLongerEdge` para normalizar las entradas.

Según la documentación del autor, el control de cámara en LTX-2 no es un truco de prompt: cada movimiento es un LoRA entrenado por separado que sesga la trayectoria latente, de modo que cargar el adaptador equivocado produce un movimiento en la dirección incorrecta en lugar de un movimiento más débil. Los grafos cubren cinco ficheros principales: dos de keyframes (75 y 74 nodos, bf16 y NVFP4), un grafo imagen-a-vídeo con LoRAs de cámara (62 nodos), un grafo texto-a-vídeo con LoRAs de cámara y control canny/depth/pose (67 nodos) y una utilidad de segmentos de subtítulos (`merge_segments.json`, que no es un grafo de ComfyUI).

## Capacidades

- Generación de vídeo texto-a-vídeo con selección de movimiento de cámara mediante LoRA (dolly in/out/left/right, jib up/down y static).
- Generación de vídeo imagen-a-vídeo a partir de una imagen fija, con opción de frame final (grafo de dos imágenes) o dos frames adicionales (grafo de tres imágenes).
- Control condicional por imagen en el grafo texto-a-vídeo mediante LoRAs de control canny, depth y pose.
- Composición por keyframes de primera/última imagen con normalización de entradas (`ResizeImagesByLongerEdge`).
- Pipeline de refinado con LoRA destilado de 384 pasos y LoRA detailer en la misma ruta del grafo.
- Escalado espacial x2 como etapa separada (`ltx-2-spatial-upscaler-x2-1.0.safetensors`).
- Salida en MP4 con la ruta latente de audio preservada; los fps y la duración dependen de los ajustes latentes del grafo, no del prompt.
- Intercambio de calidad frente a VRAM entre el checkpoint bf16 y el NVFP4 sin recablear los grafos.
- Soporte de idiomas en y zh según las etiquetas del repositorio.

## Casos de uso

- Planificación de planos comerciales con movimiento de cámara reproducible: cargar un único LoRA de cámara (por ejemplo `dolly-in`) permite repetir el mismo movimiento con el mismo prompt y comparar resultados entre tomas sin reescribir el texto.
- Generación de vídeo a partir de un storyboard: el grafo de dos/tres imágenes admite frame inicial y final (o dos frames intermedios extra) para controlar la composición de principio a fin, útil en animáticas y previsionado.
- Transiciones entre keyframes en piezas cortas: los grafos de primera/última imagen permiten interpolar entre dos imágenes dadas, aplicable a transiciones de producto o cambios de escena.
- Control estructural del movimiento mediante depth/canny/pose: el grafo texto-a-vídeo carga LoRAs de control para guiar la geometría de la escena mientras el LoRA de cámara dirige el desplazamiento, útil en previsualización de VFX.
- Evaluación de compromiso calidad/VRAM en pipelines de producción: los mismos grafos están cableados para bf16 y NVFP4, de modo que un equipo puede medir tiempo por iteración y consumo de VRAM en ambas variantes con la misma configuración.
- Refinado en dos pasadas para vídeo generativo: el LoRA detailer y el upscaler espacial x2 como etapa separada permiten descartar tomas defectuosas antes de invertir cómputo en el escalado, reduciendo coste en lotes grandes.
- Integración en flujos de postproducción con subtítulos: la utilidad `merge_segments.json` sirve para fusionar segmentos de subtítulos asociados a clips generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay cifras de benchmark publicadas y que únicamente se hace explícito el compromiso de coste entre el checkpoint NVFP4 y el bf16 sobre grafos idénticos. Señala además que cualquier afirmación de tiempos sin GPU, resolución y número de pasos carece de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Los grafos cubren dos checkpoints (bf16 y NVFP4) y usan decodificación VAE con modo tileado (`LTXVSpatioTemporalTiledVAEDecode`) para acotar el uso de memoria, lo que indica que el consumo completo excede el de una inferencia estándar.
- GPU recomendadas: no disponible. El autor advierte que cualquier dato de tiempos debe acompañarse de GPU, resolución y número de pasos, y no aporta esa información.
- Compatibilidad con GPU de consumo: no confirmada. La existencia de la variante NVFP4 sugiere uso en GPUs recientes con soporte FP4, pero no se publican umbrales de VRAM.
- Opciones de despliegue: ComfyUI con nodos nativos de LTX-2 (`LTXVPreprocess`, `LTXVImgToVideoInplace`, `LTXVSeparateAVLatent`, `LTXVConcatAVLatent`, `LTXVSpatioTemporalTiledVAEDecode`). Requiere además `gemma_3_12B_it` como codificador de texto (LTX-2 no carga sin él), el checkpoint de 19B (bf16 o fp4) y los LoRAs destilado y detailer. El checkpoint fp4 exige una versión reciente de ComfyUI con soporte NVFP4; versiones antiguas fallan al cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de generación de vídeo ni resultados cuantitativos que permitan comparar parámetros, contexto, rendimiento o licencia entre alternativas.

## Limitaciones y advertencias

- Cargar dos LoRAs de cámara a la vez produce un movimiento que no es ninguno de los dos: el efecto es aditivo, no una mezcla. Salvo apilado deliberado con el detailer, debe cargarse exactamente un LoRA de cámara.
- Los ficheros `merge_segments*.json` no son grafos de ComfyUI; cargarlos da como resultado un lienzo vacío.
- El checkpoint fp4 requiere una versión reciente de ComfyUI con soporte NVFP4; builds anteriores fallan al cargar.
- Los grafos de keyframes recortan al borde más largo, por lo que no pueden conservarse a la vez un frame inicial en vertical y un frame final en horizontal.
- El repositorio no redistribuye pesos: LTX-2, Gemma-3 y los LoRAs de control de cámara son lanzamientos de terceros sujetos a sus propios términos. La licencia apache-2.0 declarada aplica a los ficheros de workflow y notas de AI-KSK, no a los pesos, que el autor no reclama como propios ni entrena.
- No hay información sobre sesgos, tasas de alucinación (en el sentido de fidelidad semántica de vídeo) ni límites de contexto o idioma más allá de las etiquetas en/zh.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y 0.0 GB de tamaño; no incluye comprobaciones de reproducibilidad más allá de la descripción cualitativa de los resultados del episodio.
- Cualquier afirmación de rendimiento sin GPU, resolución y número de pasos se considera carente de sentido según el propio autor, por lo que no deben extrapolarse tiempos de los grafos.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-155-comfyui-workflows
- Model card (README del repositorio): https://huggingface.co/AI-KSK/ksk-video-155-comfyui-workflows/blob/main/README.md
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos enlazados desde la información proporcionada.
