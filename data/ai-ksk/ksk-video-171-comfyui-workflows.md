# AI-KSK/ksk-video-171-comfyui-workflows

## Resumen

AI-KSK/ksk-video-171-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 171 de la serie AI-KSK. Su contenido son tres grafos JSON (239 nodos en total) que implementan lip-sync audio-dirigido con InfiniteTalk (basado en Wan 2.1) y con el stack de vídeo LTX-2 de 19B con codificador de texto Gemma-3, incluyendo bucles de duración casi infinita para planos de una y dos personas.

El repositorio resuelve un problema práctico: documentar el cableado, los ajustes y los fallos observados de una combinación de modelos de vídeo y audio de terceros, de modo que otros usuarios puedan reproducir el pipeline sin partir de cero. No redistribuye pesos ni entrena modelos; solo aporta los grafos y notas de uso.

Es relevante ahora porque ComfyUI ha incorporado soporte nativo para InfiniteTalk, y el autor afirma que esta implementación es más rápida y con menor degradación en planos de dos personas que la implementación previa de KJNodes. El repo ocupa 0,0 GB y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; repositorio de workflows ComfyUI sobre LTX-2 (19B, Gemma-3 como text encoder) e InfiniteTalk (Wan 2.1) |
| Parametros totales | No disponible (los modelos referenciados incluyen LTX-2 19B, Wan 2.1 14B, Gemma-3 12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian fp8, fp16, bf16 y GGUF Q8_0) |
| Idiomas soportados | Ingles (tag de idioma: en) |
| Licencia | other (grafos y notas: Apache-2.0; pesos de terceros bajo sus propios terminos) |
| Formato de pesos | No aplica al repo; los grafos referencian safetensors, GGUF y .pth de terceros |

## Arquitectura y entrenamiento

El repositorio no contiene arquitectura ni entrenamiento propios. Los grafos se construyen sobre dos stacks de terceros: LTX-2 (stack de vídeo de 19B con codificador de texto Gemma-3) e InfiniteTalk (método de lip-sync basado en Wan 2.1). Los pesos se referencian por nombre de fichero dentro de los grafos y no se redistribuyen.

La composición de nodos de los grafos analizados incluye `GetNode` ×29, `SetNode` ×18, `Reroute` ×18, `LoraLoaderModelOnly` ×9, `easy showAnything` ×7 y `KSamplerSelect` ×6. Los tres workflows son: `Ltx 2蒸馏对口型.json` (106 nodos), `单人InfiniteTalk无限时长原生循环.json` (68 nodos) y `双人InfiniteTalk无限时长原生循环.json` (65 nodos). La innovación práctica del repo es el bucle de realimentación: el clip renderizado se reinyecta como primer fotograma del siguiente segmento para encadenar segmentos de duración casi ilimitada.

## Capacidades

- Sincronización labial (lip-sync) dirigida por audio, en modo de una o dos personas.
- Bucles de duración casi infinita mediante realimentación del clip renderizado como primer fotograma del segmento siguiente.
- Etapa dedicada de upscale y restauración.
- Repintado con máscara (masked repaint).
- Keyframing de primer y último fotograma.
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Carga de 9 nodos LoRA para intercambiar adaptadores sin recablear el grafo.
- Entradas: una o varias imágenes fijas, una pista de audio y prompts de texto.
- Salidas: vídeo MP4 y imágenes PNG.

## Casos de uso

- Producción de vídeos de avatares parlantes: cargar una imagen fija y una pista de audio y obtener un MP4 con sincronía labial, usando el grafo de una persona de 68 nodos.
- Planos de dos personas en entrevistas o diálogos: el grafo de dos personas de 65 nodos gestiona la sincronía de ambos hablantes con la degradación mínima que reporta el autor.
- Generación de clips de duración extendida: encadenar segmentos realimentando el clip renderizado como primer fotograma del siguiente para vídeos largos.
- Repintado selectivo de zonas con máscara: corregir regiones concretas de un clip sin re-renderizar todo el vídeo.
- Control de cámara y estilo mediante LoRA: los 9 nodos `LoraLoaderModelOnly` permiten aplicar adaptadores de cámara estática o estilos sin recablear.
- Prototipado de pipelines de vídeo generativo en ComfyUI: reutilizar los grafos como base para experimentar con LTX-2 e InfiniteTalk antes de llevarlos a producción.
- Reproducción de resultados: los grafos incluyen el seed y los ajustes reales de la ejecución registrada, útil para depurar y comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica tiempos de ejecución (wall-clock) porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que cualquier cifra sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de los modelos referenciados (LTX-2 19B, Wan 2.1 14B, Gemma-3 12B, VAE, upscaler, etc.) y de las cuantizaciones usadas (fp8, fp16, bf16, GGUF Q8_0).
- GPU recomendadas: no disponibles en la información del repo; el autor indica que los resultados dependen del hardware.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos nativos de LTX-2, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes y ComfyUI-Easy-Use.
- Latencia y throughput: no disponibles; el autor rechaza publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de workflows y no un modelo comparable; las alternativas serían otros repositorios de workflows de ComfyUI para lip-sync o vídeo, y no se dispone de datos de comparación en la información proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros locales se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo). Es la causa más común de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos y no reclama autoría sobre los modelos de terceros; los pesos referenciados están bajo sus propias licencias.
- Licencia del repo: grafos y notas bajo Apache-2.0; el campo `license` de la model card figura como `other`.
- Idioma declarado: inglés.
- Ocupa 0,0 GB; no hay descargas ni likes registrados.
- No hay benchmarks ni cifras de rendimiento publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-171-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1mwFLzTELL/
- Tutorial en YouTube: https://www.youtube.com/watch?v=OjsHOyPtF0s
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999261597638656?inviteCode=
