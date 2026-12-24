# AI-KSK/minimax-h3-voxcpm-digital-human-289

## Resumen

`AI-KSK/minimax-h3-voxcpm-digital-human-289` no es un modelo entrenado, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK dentro de su serie divulgativa AI-KSK (episodio 289). Contiene dos grafos JSON que montan una ruta de "humanos digitales" (digital human): uno para un presentador de un solo personaje y otro para un diálogo entre dos personajes, ambos construidos sobre el checkpoint `ref2va` de MiniMax H3 (reference-to-video) y con voz generada mediante VoxCPM como audio conductor bloqueado.

El interés del repositorio es de trazabilidad y reproductibilidad: documenta la configuración exacta (nodos `VAELoader`, `LoadImage`, `LoadAudio`, `AudioCrop`, `BasicScheduler`, `KSamplerSelect`, ensamblado MP4 con VideoHelperSuite) y los fallos encontrados, sin limpiar el JSON. No redistribuye pesos ni entrena modelos; los modelos referenciados (MiniMax H3 y Qwen3-VL 32B cuantizado) son de terceros y se cargan por nombre de fichero exacto.

Esta ficha describe el repositorio y el pipeline que documenta, porque el material proporcionado no contiene pesos ni datos de rendimiento propios del "modelo".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura propia; orquesta modelos de terceros: MiniMax H3 `ref2va` reference-to-video y Qwen3-VL 32B) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible como dato del modelo; los grafos referencian ficheros `int8_convrot` (MiniMax H3 `ref2va`, Qwen3-VL 32B), `fp16` (VAE de vídeo) y `fp32` (VAE de audio) |
| Idiomas soportados | inglés y chino (`en`, `zh` según la model card y los tags) |
| Licencia | Apache-2.0 para los contenidos del repositorio (grafos y notas); los pesos referenciados son de terceros bajo sus propios términos |
| Formato de pesos | safetensors; los grafos son JSON de ComfyUI |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Lo que aporta es la topología de dos grafos de ComfyUI: 25 nodos el de un personaje (`01_MiniMax H3 数字人_单人版.json`) y 32 nodos el de dos personajes (`02_MiniMax_H3_数字人_双人版.json`), 57 nodos en total según el recuento publicado. La composición de nodos documentada es `VAELoader` ×4, `LoadImage` ×4, `LoadAudio` ×3, `AudioCrop` ×3, `BasicScheduler` ×2 y `KSamplerSelect` ×2.

El pipeline de dos personajes recorta (trim), rellena (pad) y concatena dos pistas de audio generadas con VoxCPM, que quedan bloqueadas como audio conductor; la ruta de vídeo referencia los pesos de MiniMax H3 (`minimax_h3_ref2va_int8_convrot.safetensors`), con VAE de vídeo en fp16 y VAE de audio en fp32, y un modelo de visión-lenguaje `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`. No se documentan datos de entrenamiento, ni proceso de RLHF/DPO, ni innovaciones técnicas propias; el autor declara explícitamente que no ha entrenado los modelos ni redistribuye sus pesos.

## Capacidades

- Generación de vídeo de humanos digitales a partir de imágenes fijas (una o varias) y una pista de audio conductora, en modo reference-to-video.
- Dos variantes de este pista: presentador de un solo personaje y escena de diálogo sincronizado entre dos personajes.
- Conducción de voz mediante audio generado con VoxCPM, concatenando dos pistas en el grafo de dos personajes.
- Ensamblado y exportación a MP4 mediante `VHS_VideoCombine` (VideoHelperSuite).
- Carga y recorte de audio (`LoadAudio`, `AudioCrop`) y de imagen (`LoadImage`).
- Gestión de muestreo y programación en ComfyUI (`BasicScheduler`, `KSamplerSelect`) con seeds reproducibles.
- Soporte multilingüe documentado en inglés y chino.
- Referencia de modelos de visión-lenguaje (Qwen3-VL 32B) dentro del grafo para el conditioning.

## Casos de uso

- **Presentador virtual de un solo personaje**: usar el grafo `01` cargando una imagen fija y una pista VoxCPM para obtener un vídeo hablado sincronizado; adecuado para contenidos formativos o avatares de marca.
- **Diálogos entre dos personajes**: usar el grafo `02`, que recorta, rellena y concatena las dos pistas de audio, para tutoriales o escenas de entrevista generadas íntegramente en local.
- **Doblaje y locución sintética**: sustituir la pista de audio de entrada por una voz nueva y re-renderizar solo la etapa de vídeo para actualizar el idioma de una pieza existente.
- **Prototipado rápido de avatares en ComfyUI**: reutilizar los nodos de carga y muestreo como plantilla para experimentar con el checkpoint `ref2va` antes de invertir en un render largo.
- **Reproducción de resultados ajenos**: los grafos se dejan tal como se ejecutaron, lo que sirve para auditar configuraciones y depurar fallos reproducibles en entornos de ComfyUI.
- **Formación técnica**: los grafos, junto con los tutoriales en vídeo, funcionan como ejemplo didáctico de cableado de un pipeline reference-to-video con audio conductor.
- **Integración con VideoHelperSuite**: el ensamblado MP4 con `VHS_VideoCombine` permite encadenar la salida con post-proceso o automatizaciones de publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios. El autor indica explícitamente que no publica tiempos de pared porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que cualquier cifra sin esos parámetros carecería de sentido. Tampoco se publican resultados de MMLU, HumanEval o similares, ni sobre MiniMax H3 ni sobre los grafos.

## Requisitos de hardware

- **VRAM estimada**: no disponible. Los grafos cargan simultáneamente un checkpoint reference-to-video cuantizado a int8, un VAE de vídeo fp16, un VAE de audio fp32 y un Qwen3-VL 32B int8, por lo que la demanda es elevada; no se publica cifra concreta.
- **GPU recomendadas**: no disponible (el autor no las indica).
- **GPU de consumo**: no confirmado; con un Qwen3-VL 32B en int8 más los VAE, no es esperable que quepa en tarjetas de consumo con menos de 24-32 GB sin offload agresivo, aunque el dato no está en la información disponible.
- **Opciones de despliegue**: ComfyUI (requisito principal), VideoHelperSuite, ComfyUI-KJNodes, ComfyMath / nodos de extracción JSON; copias ejecutables alojadas en RunningHub (4 enlaces publicados).
- **Latencia y throughput**: no disponible; el autor descarta publicar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

| Repositorio / modelo | Tipo | Modelos base | Licencia | Notas |
|---|---|---|---|---|
| AI-KSK/minimax-h3-voxcpm-digital-human-289 | Grafos ComfyUI (digital human, 1 y 2 personajes) | MiniMax H3 `ref2va`, Qwen3-VL 32B, VoxCPM | Apache-2.0 (contenidos); pesos de terceros | 2 grafos, 57 nodos, 2 imágenes de portada |
| Sunjian520/minimax-h3-voxcpm-digital-human-289 (ModelScope) | Espejo del mismo episodio | Los mismos | No disponible | Mirror del workflow |
| Otros episodios de la serie AI-KSK | Grafos ComfyUI | Variables | Apache-2.0 según este repositorio | No disponible en la información proporcionada |

No se dispone en el material de modelos comparables alternativos de referencia con los que medir parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por **nombre de fichero exacto**; si se renombran o se colocan en otra subcarpeta, los loaders fallan silenciosa o ruidosamente según el nodo. Es el fallo más habitual según la model card.
- El resultado depende del **hardware y de la versión** de ComfyUI: un grafo válido en una build puede fallar en otra sin cambios en el JSON.
- No hay pesos en el repositorio: el tamaño del repo es 0.0 GB y el autor no redistribuye los modelos de terceros.
- La licencia Apache-2.0 cubre únicamente grafos y notas; el uso de los pesos de MiniMax H3, Qwen3-VL 32B y VoxCPM queda sujeto a los términos de sus respectivos autores.
- Los idiomas declarados son inglés y chino; el soporte de otros idiomas no está documentado.
- No hay datos de rendimiento ni de calidad de vídeo (identidad, artefactos, sincronía labial) más allá de las dos imágenes de portada, que son fotogramas de la ejecución grabada.
- El repositorio incluye enlaces de afiliado (88API) y enlaces a RunningHub con código de invitación: señalados por el propio autor como tales.
- El nombre `289` y el número del episodio son la misma referencia; no indica una versión del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-voxcpm-digital-human-289
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-voxcpm-digital-human-289
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1kUuW6FEVs/
- Tutorial en YouTube: https://www.youtube.com/watch?v=mw3JTMK0ZmA
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2085223953907404802?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2085223972794355714?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2085293371178201089?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2085408407900762114?inviteCode=rh-v1111
- Paquete en Quark: https://pan.quark.cn/s/07bdc81784ce
- Plataforma API 88API (enlace de afiliado declarado por el autor): https://88api.ai/sign-up?aff=usx3
