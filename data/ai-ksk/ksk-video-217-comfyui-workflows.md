# AI-KSK/ksk-video-217-comfyui-workflows

## Resumen

AI-KSK/ksk-video-217-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados por AI-KSK como notas del episodio 217 de su serie de tutoriales. Contiene dos grafos JSON, uno de ellos con 208 nodos y otro con 57 (265 en total), que orquestan modelos de terceros para dos tareas de vídeo e imagen: repintado local guiado por referencia con LTX 2.3 R2V y sustitución de personaje con Qwen 2511 (Qwen-Image-Edit 2511) sobre imagen fija con máscara, más un IC-LoRA de intercambio "pseudo" de personaje con sincronización labial.

El interés del repositorio está en la configuración concreta: parámetros, cadenas de nodos, ajustes de carga de LoRA y documentación de lo que falló en la ejecución real, más una imagen de portada extraída de la propia tirada. No incluye pesos (tamaño del repo: 0,0 GB): los grafos referencian ficheros de terceros como LTX-2.3 (pila de vídeo de ~19-22B con codificador de texto Gemma-3), Qwen-Image-Edit-2511, Qwen 2.5 VL 7B, Qwen3.5 9B (GGUF Q8_0) y VAEs/upscalers asociados, todos bajo sus propias licencias.

Es relevante para desarrolladores que ya trabajan con ComfyUI y quieren reproducir o adaptar una tubería de edición de vídeo por regiones e intercambio de personajes sin reescribir el grafo desde cero. Toda la documentación está en inglés y el autor declara explícitamente que no ha entrenado ni redistribuye los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de grafos ComfyUI que orquestan modelos de terceros: pila de vídeo LTX-2 y Qwen-Image-Edit) |
| Parametros totales | no disponible (los grafos referencian pesos de terceros de ~19-22B para LTX-2.3, ~9B para Qwen3.5 GGUF y ~7B para Qwen 2.5 VL) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el repositorio; los grafos referencian pesos bf16, fp8 (fp8_e4m3fn, fp8_scaled, fp8mixed) y GGUF Q8_0 |
| Idiomas soportados | en |
| Licencia | other (los contenidos del repositorio: Apache-2.0 según la model card; los modelos referenciados, bajo sus propios términos) |
| Formato de pesos | no aplica al repositorio (0,0 GB); los ficheros referenciados son .safetensors y .gguf, más los grafos en JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos: es un conjunto de dos grafos de ComfyUI. El primero, `LTX 2.3 参考引导局部重绘工作流.json` (208 nodos), usa LTX 2.3 R2V con un LoRA de inpainting enmascarado (`ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors`, rank 32, 3000 pasos) y el transformer destilado `ltx-2.3-22b-distilled_transformer_only_fp8_input_scaled_v3.safetensors`, junto con VAE de audio y vídeo en bf16, upscaler espacial x2 y proyección de texto bf16. El segundo, `Qwen 2511 局部角色替换工作流.json` (57 nodos), usa Qwen-Image-Edit-2511 en fp8mixed con su VAE para reemplazar una región enmascarada de una imagen fija.

La composición de nodos documentada incluye 58 `GetNode`, 33 `SetNode`, 16 `PreviewImage`, 6 `Note`, 6 `VHS_VideoCombine`, 6 `LoadImage` y 3 nodos cargadores de LoRA. Entre las capacidades de la tubería figuran sincronización labial guiada por audio, una etapa dedicada de upscale y restauración, repintado enmascarado y ensamblado a MP4 mediante VideoHelperSuite. No hay información sobre datos de entrenamiento, RLHF/DPO ni sobre innovaciones de los modelos base, ya que el autor no los entrenó.

## Capacidades

- Repintado local de vídeo guiado por imagen de referencia (LTX 2.3 R2V) sobre regiones delimitadas por máscara.
- Sustitución de personaje en imagen fija mediante Qwen-Image-Edit-2511 con máscara.
- Intercambio "pseudo" de personaje con IC-LoRA conservando la sincronización labial.
- Sincronización labial guiada por pista de audio.
- Etapa de upscale y restauración espacial (upscaler x2 de LTX-2.3).
- Ensamblado de vídeo MP4 a través de VideoHelperSuite (`VHS_VideoCombine`) y salida de imágenes PNG.
- Conmutación de adaptadores LoRA sin recablear el grafo (3 nodos cargadores de LoRA).
- Entradas: una o varias imágenes fijas, vídeo fuente, pista de audio y prompts de texto.
- Reproducción de resultados fijando la semilla y previsualización de nodos intermedios antes de tiradas largas.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Edición selectiva de vídeo en producción: repintar un objeto, ropa o fondo en una región concreta de un plano sin regenerar el metraje completo, usando el grafo LTX 2.3 R2V con máscara y referencia.
- Sustitución de personaje en material de archivo: reemplazar el rostro o el cuerpo de un actor en una imagen fija con máscara mediante Qwen-Image-Edit-2511 y después reinyectar la pista en la tubería de vídeo.
- Doblaje multilingüe con conservación de movimiento labial: combinar el IC-LoRA de intercambio con la sincronización labial guiada por audio para que la nueva voz mantenga la articulación.
- Restauración y mejora de resolución de clips: aplicar la etapa de upscale/restore y el ensamblado MP4 de VideoHelperSuite a material de baja resolución.
- Prototipado rápido de efectos en estudio: iterar sobre una sola etapa del grafo re-ejecutando únicamente el nodo que falla, aprovechando la estructura encadenada de los grafos.
- Base para equipos que migran a ComfyUI: usar los 265 nodos como plantilla de cableado y ajustes validados en una ejecución real, evitando reconstruir la cadena de VAEs, LoRA y proyección de texto.
- Generación reproducible de material: fijar la semilla y comparar resultados con la imagen de portada incluida, que es un fotograma de la tirada registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card indica que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, y que no publica tiempos de reloj.
- Los grafos cargan simultáneamente pesos de ~19-22B en fp8 (LTX-2.3 transformer destilado), un codificador de texto Gemma-3 de 12B en fp8_e4m3fn, Qwen-Image-Edit-2511 en fp8mixed y un GGUF Q8_0 de 9B, además de VAEs y upscaler, por lo que el espacio de memoria agregado es alto; no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (compilación reciente) con nodos nativos LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-TTP tile tools, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. No se mencionan vLLM, llama.cpp ni TGI, aunque los grafos referencian un GGUF de Qwen3.5-9B que sugiere carga por un nodo compatible con GGUF dentro de ComfyUI.
- Latencia y throughput: no disponibles.
- Existe una copia ejecutable en RunningHub (tres enlaces) para quien no quiera desplegar el entorno local.

## Comparativa con modelos similares

No disponible. El elemento publicado no es un modelo, sino un paquete de grafos de ComfyUI, por lo que no existen alternativas directamente comparables en la categoría de modelos. Como referencia de los modelos que orquesta:

| Componente | Rol en el grafo | Datos clave | Licencia |
|---|---|---|---|
| LTX 2.3 (pila de vídeo, transformer destilado ~22B) | Repintado y generación de vídeo | Entrada fp8, upscaler x2, VAE de audio y vídeo en bf16 | no disponible (términos del autor) |
| IC-LoRA de inpainting enmascarado R2V | Módulo de repintado | Rank 32, 3000 pasos | no disponible |
| Qwen-Image-Edit-2511 | Edición de imagen con máscara | 4 pasos (variante Lightning), fp8mixed | no disponible (términos del autor) |
| Gemma-3 12B IT | Codificador de texto | fp8_e4m3fn | no disponible |
| Qwen3.5-9B Uncensored (GGUF Q8_0) + mmproj BF16 | Eje de visión/lenguaje | Cuantización Q8_0, proyección multimodal BF16 | no disponible |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto: si los ficheros locales se renombran o se colocan en otro subdirectorio, los cargadores fallan de forma silenciosa o ruidosa según el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una compilación puede fallar en otra sin cambios en el JSON.
- Los modelos referenciados son de terceros y no se redistribuyen; cada uno tiene sus propios términos, que deben revisarse antes de cualquier uso comercial.
- El repositorio se publica bajo "other" en los metadatos de Hugging Face, aunque la model card indica Apache-2.0 para grafos y notas: conviene verificar qué cubre cada declaración.
- Sesgos conocidos y riesgo de alucinación: no disponibles para el repositorio; dependen íntegramente de los modelos base usados, que incluyen un GGUF etiquetado como "Uncensored".
- La documentación está únicamente en inglés y los nombres de los grafos están en chino, lo que puede dificultar el mantenimiento.
- El repositorio no aporta pesos (0,0 GB): sin descargar los modelos citados no es funcional.
- No hay benchmarks ni mediciones de tiempo; cualquier afirmación de rendimiento sin GPU, resolución y pasos es engañosa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-217-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1QrDzBsELY/
- Tutorial en YouTube: https://www.youtube.com/watch?v=W739JfP4RCI
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999142835920896?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999143364403200?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999144614305792?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo de los grafos en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-217-comfyui-workflows
- Plataforma 88API (enlace de afiliado, según la model card): https://88api.ai/sign-up?aff=usx3
