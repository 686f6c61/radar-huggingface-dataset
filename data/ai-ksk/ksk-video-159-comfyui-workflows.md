# AI-KSK/ksk-video-159-comfyui-workflows

## Resumen

AI-KSK/ksk-video-159-comfyui-workflows es un repositorio de grafos de ComfyUI publicado por AI-KSK, no un modelo de pesos. Corresponde al episodio 159 de su serie y agrupa tres tareas independientes de generacion y edicion de video e imagen: sincronizacion labial (lip sync) guiada por audio sobre LTX-2, repaint y text-to-image con Z-Image Turbo y ControlNet Union 2.1 (2601), y una comparativa de tres rutas de escalado sobre el mismo recorte.

El repositorio contiene 20 archivos, de los cuales cuatro son grafos documentados y el resto son variantes y utilidades de segmentacion de subtitulos en JSON que no son grafos de ComfyUI. El tamano del repositorio es de 0,0 GB: no redistribuye pesos, solo referencias a modelos de terceros que el usuario debe descargar por separado.

Su relevancia es practica para quienes construyen pipelines de video generativo en ComfyUI: documenta una ruta concreta de sincronizacion labial con separacion vocal previa y muestreo conjunto de latentes de audio y video, y fija ajustes concretos (8 pasos, CFG 1, Union ControlNet) para Z-Image Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos de ComfyUI, no de pesos. Los grafos orquestan LTX-2 (video con condicionamiento de audio), Z-Image Turbo (difusion de imagen) y modelos de escalado |
| Parametros totales | No disponible (los pesos referenciados van desde 4B del codificador de texto Qwen-3 hasta 19B de LTX-2 y 7B del escalador SeedVR2) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian fp8, bf16, fp16 y GGUF Q4_K_M en sus modelos de terceros) |
| Idiomas soportados | Ingles y chino (segun la model card); los prompts de los grafos estan en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio (0,0 GB). Los pesos referenciados son safetensors, GGUF, .pth y .pt |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos orquestan modelos de terceros con dos arquitecturas principales. Por un lado, LTX-2 en su ruta de lip sync: generacion de video condicionada por audio en la que el latente de audio se concatena con el latente de video mediante el nodo `LTXVConcatAVLatent`, se muestrea de forma conjunta y se separa despues con `LTXVSeparateAVLatent`. Antes de llegar a ese punto, el audio se procesa con MelBandRoFormer para separar la voz de la musica de fondo, de modo que el ritmo no contamine la senal de movimiento bucal. El grafo de lip sync tiene 83 nodos, dos pasadas de sampler y decodificacion VAE por teselas.

Por otro lado, Z-Image Turbo, un modelo de difusion de imagen de 8 pasos con codificador de texto Qwen-3 4B, combinado con ControlNet Union 2.1 (2601), que unifica las guias canny, depth y pose en un unico checkpoint. Los grafos de repaint y text-to-image comparten la misma pila (51 y 50 nodos respectivamente), con tres `SamplerCustomAdvanced`, `SamplerEulerAncestral` y DetailDaemon; el de repaint anade la rama de inpainting con imagen fuente y mascara, y usa `yolo11x-train28-best.pt` para la deteccion. El grafo de escalado (49 nodos, 8 pasos, CFG 1, sampler `euler`/`simple`, tile batch x2) compara tres rutas sobre el mismo recorte: SeedVR2 7B en GGUF Q4_K_M, el modelo 4x NMKD Siax y un paso de difusion con ControlNet Tile de Z-Image.

## Capacidades

- Sincronizacion labial guiada por audio sobre una imagen fija: genera un clip MP4 con el audio original.
- Separacion vocal previa al lip sync con MelBandRoFormer, para evitar que la musica de fondo conduzca el movimiento de la boca.
- Muestreo conjunto de latentes de audio y video en lugar de un mux posterior.
- Repaint (edicion local) de imagen con mascara y guia de control, y text-to-image con la misma pila de pesos.
- ControlNet Union con un unico checkpoint para canny, depth y pose.
- Generacion de imagen en 8 pasos con Z-Image Turbo y CFG 1.
- Escalado de imagen con tres rutas alternativas y nodo `Image Comparer` para comparacion lado a lado.
- Nodos de previsualizacion por etapa en todos los grafos, de modo que un fallo intermedio se detecta antes de ejecutar la siguiente.
- Utilidades de segmentacion de subtitulos en JSON (no son grafos de ComfyUI).

## Casos de uso

- Sincronizacion labial de retratos para contenido corto: a partir de una sola imagen fija y una pista de voz separada, el grafo produce un MP4 con el audio original; es adecuado porque la rama de audio y la de video se mantienen alineadas en cada pasada del sampler.
- Doblaje o locucion sobre material existente: el usuario separa la voz con MelBandRoFormer y alimenta el grafo con la vocal limpia, evitando que el ritmo de la musica de fondo mueva la boca.
- Edicion local de imagen (repaint) en produccion grafica: con imagen fuente, mascara y guia de control, el grafo reemplaza una region concreta manteniendo el resto; util para retoques sin regenerar la imagen completa.
- Generacion de imagenes de referencia en 8 pasos: el grafo text-to-image reutiliza la misma pila que el de repaint, lo que reduce el numero de checkpoints a descargar y mantener.
- Comparativa de escaladores antes de fijar un pipeline: el grafo de tres escaladores aplica las tres rutas al mismo recorte y entrega una imagen de comparacion, lo que permite decidir con evidencia sobre el mismo contenido.
- Restauracion y aumento de resolucion de fotogramas de video: SeedVR2 7B en GGUF Q4_K_M permite ejecutar un restaurador de 7B en equipos con VRAM limitada gracias a la cuantizacion.
- Auditoria de fallos en pipelines generativos: los nodos de previsualizacion por etapa permiten localizar que fase (separacion, muestreo o decodificacion) produce el artefacto antes de encadenar el escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no publica numeros de tiempo de reloj (wall-clock) y que la unica senal de coste relativo es la comparativa de los tres escaladores sobre el mismo recorte, cuya ratio de coste depende del hardware y no se reclama.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de los pesos referenciados, el grafo de lip sync carga LTX-2 19B en fp8, un codificador de texto Gemma 3 12B en fp8 y MelBandRoFormer en fp16, lo que implica un requisito de VRAM alto; el grafo de Z-Image carga un modelo Turbo bf16, un ControlNet Union y un codificador Qwen-3 4B; el de escalado usa SeedVR2 7B en GGUF Q4_K_M.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible. El uso de GGUF Q4_K_M para SeedVR2 7B sugiere que esa ruta concreta esta pensada para equipos con VRAM limitada, pero no se especifican cifras.
- Opciones de despliegue: ComfyUI con nodos de LTX-2, nodos de MelBandRoFormer, decodificacion VAE por teselas, soporte de cargador GGUF y los nodos `TTP_Image_Tile_Batch` / `TTP_Image_Assy` para la comparativa de escalado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un conjunto de grafos de ComfyUI; no se han proporcionado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- El lip sync sobre una pista con musica mezclada produce movimiento bucal guiado por el ritmo; la model card insiste en separar la voz primero.
- En el grafo de repaint, las entradas de control y de inpaint son faciles de intercambiar y el resultado sigue pareciendo una imagen valida, lo que dificulta detectar el error.
- Z-Image Turbo a 8 pasos tiene poco margen: subir los pasos no mejora la calidad y solo incrementa el tiempo de ejecucion.
- SeedVR2 7B en GGUF agudiza de forma agresiva; la piel puede verse con aspecto plastico (la model card se corta en este punto).
- El escalado debe aplicarse en ultimo lugar, porque oculta errores de lip sync y de mascara.
- El repositorio no redistribuye pesos: AI-KSK no entreno los modelos de terceros y el usuario debe obtenerlos por su cuenta, con las licencias que correspondan a cada uno.
- La licencia Apache 2.0 del repositorio cubre los grafos y archivos JSON, no los pesos de terceros referenciados.
- No hay datos de rendimiento medido, por lo que no se puede estimar coste ni latencia a partir de la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-159-comfyui-workflows
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
