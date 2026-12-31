# beycanai/Depth-Anything

## Resumen

`beycanai/Depth-Anything` no es un modelo entrenado desde cero, sino un repositorio de distribucion que empaqueta en formato safetensors los pesos de la familia Depth Anything de estimacion de profundidad monocular: un archivo por variante, listo para el nodo de profundidad de la extension ComfyUI-BCNodes y, en el caso de Depth Anything 3, tambien para el nodo nativo de ComfyUI. El autor publica las copias sin modificar de los originales (Depth Anything V2 Small y los modelos DA3-Small, DA3-Base, DA3Mono-Large y DA3Metric-Large), con versiones adicionales en fp16 para reducir el espacio en disco y la VRAM.

La relevancia practica es de integracion: el nodo descarga automaticamente solo el modelo seleccionado en el primer uso, dentro de `ComfyUI/models/geometry_estimation/`, de modo que un flujo de img2img, ControlNet de profundidad o generacion condicionada por mapa de profundidad funciona sin gestionar manualmente checkpoints. El repo ocupa 5,2 GB en total y agrupa nueve archivos, desde los 0,07 GB de la variante fp16 de DA3-Small hasta los 1,34 GB de DA3Mono-Large y DA3Metric-Large sin cuantizar.

La licencia Apache-2.0 cubre todos los archivos incluidos, una seleccion deliberada: V2 Small es el unico tamano de V2 con esa licencia y DA3-Small, DA3-Base, DA3Mono-Large y DA3Metric-Large son los unicos Depth Anything 3 bajo Apache-2.0, quedando fuera DA3-Large, DA3-Giant y DA3Nested, que son CC-BY-NC-4.0. El repositorio tiene 170 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Depth Anything: red de estimacion de profundidad monocular; se desconoce el detalle interno en la informacion proporcionada) |
| Parametros totales | no disponible (no se publican recuentos; el tamano en disco por archivo oscila entre 0,07 GB y 1,34 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32/original y fp16 (variantes `_fp16`) |
| Idiomas soportados | no disponible (modelo de imagen, sin idioma asociado) |
| Licencia | apache-2.0 (todos los archivos) |
| Formato de pesos | safetensors (archivo unico por modelo) |

Archivos incluidos en el repositorio:

| Archivo | Nodo | Tamano | Origen |
|---|---|---|---|
| `depth_anything_v2_vits.safetensors` | `v2-small` | 0,10 GB | depth-anything/Depth-Anything-V2-Small (.pth convertido, tensores sin cambios) |
| `depth_anything_3_small.safetensors` | `v3-small` | 0,14 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_small_fp16.safetensors` | `v3-small` | 0,07 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_base.safetensors` | `v3-base` | 0,54 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_base_fp16.safetensors` | `v3-base` | 0,27 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_mono_large.safetensors` | `v3-mono-large` | 1,34 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_mono_large_fp16.safetensors` | `v3-mono-large` | 0,67 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_metric_large.safetensors` | `v3-metric-large` | 1,34 GB | Comfy-Org/Depth-Anything-3 |
| `depth_anything_3_metric_large_fp16.safetensors` | `v3-metric-large` | 0,67 GB | Comfy-Org/Depth-Anything-3 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el conjunto de datos de entrenamiento, el numero de imagenes o la existencia de fases de ajuste fino en la informacion proporcionada. Lo unico documentado es que los pesos son copias sin modificar de los checkpoints publicados por el equipo de Depth Anything (V2 Small) y por Comfy-Org en el caso de Depth Anything 3, que a su vez es un reempaquetado de los checkpoints de los autores en el layout que lee el cargador nativo de ComfyUI.

La unica transformacion tecnica documentada es la conversion del `.pth` de Depth Anything V2 Small a safetensors con todos los tensores intactos, y la generacion de variantes `_fp16` con los pesos en precision de 16 bits. No hay indicacion de cuantizacion a 8 o 4 bits, ni de destilacion, poda o ajuste adicional por parte del autor del repositorio.

## Capacidades

- Estimacion de profundidad monocular a partir de una unica imagen RGB: el pipeline declarado es `depth-estimation`.
- Dos tipos de salida segun la variante: modelos mono (profundidad relativa o afín) y modelos metric (profundidad metrica, es decir, con escala absoluta en el caso de `v3-metric-large`).
- Ejecucion como nodo de ComfyUI: integracion directa con el nodo Load Depth Anything 3 del nucleo de ComfyUI y con la extension ComfyUI-BCNodes, que descarga el archivo elegido en el primer uso.
- Carga selectiva de un solo archivo por variante, sin necesidad de descargar el repositorio completo de 5,2 GB.
- Soporte de dos precisions (original y fp16) para intercambiar fidelidad y consumo de memoria.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision multimodal, audio ni thinking mode: es un modelo puramente de vision para profundidad.

## Casos de uso

- ControlNet de profundidad en img2img: se genera el mapa de profundidad con `v3-small` o `v3-base` y se alimenta al ControlNet correspondiente para condicionar la estructura de la imagen generada, manteniendo la composicion geometrica de la referencia.
- Reconstruccion y composicion de escenas en flujos de video o animacion: usar `v3-mono-large` para obtener un mapa de profundidad rico en detalle por fotograma y usarlo como guia de paralaje o como mascara de separacion entre primer plano y fondo.
- Medicion aproximada de distancias en aplicaciones de vision por computador: `v3-metric-large` es la variante adecuada cuando se necesita profundidad con escala metrica, por ejemplo para estimar distancias a objetos en una escena captada por una camara fija.
- Preprocesado de datos para entrenamiento de percepción 3D: generar mapas de profundidad a partir de un corpus de imagenes como pseudoetiquetas o como entrada de una etapa de reentrenamiento de un modelo de profundidad propio.
- Efectos de desplazamiento de enfoque y desenfoque selectivo: el mapa de profundidad alimenta una mascara de desenfoque progresivo por distancia, un recurso habitual en postprocesado de imagen y en generacion con profundidad de campo controlada.
- Prototipado rapido en ComfyUI sin infraestructura propia: la descarga automatica del archivo seleccionado en `ComfyUI/models/geometry_estimation/` permite probar variantes pequenas (`v3-small`, 0,07 GB en fp16) en equipos de consumo y escalar despues a `v3-base` o `v3-large`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni ordenes superiores como δ1, ni error absoluto relativo, ni comparativas frente a otros estimadores de profundidad), y la busqueda web no ha devuelto informacion relevante sobre esta familia de modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras oficiales. Como referencia por tamano de archivo, `v3-small_fp16` (0,07 GB) y `v3-small` (0,14 GB) son las variantes mas ligeras; `v3-base_fp16` (0,27 GB) y `v3-base` (0,54 GB) ocupan un escalon intermedio; `v3-mono-large_fp16` y `v3-metric-large_fp16` (0,67 GB cada uno) y sus versiones sin cuantizar (1,34 GB) son las mas exigentes. A esos tamanos hay que sumar la memoria de activaciones y del propio ComfyUI, que no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las variantes small y base son las candidatas para GPU de consumo y para ejecucion en el mismo equipo que el flujo de ComfyUI; las variantes large requieren mas VRAM libre.
- Cabe en GPU de consumo: si, al menos en las variantes small y base por su tamano de pesos (0,07-0,54 GB); no hay datos de consumo real por modelo concreto.
- Opciones de despliegue: ComfyUI mediante la extension ComfyUI-BCNodes o el nodo nativo Load Depth Anything 3; descarga manual con `hf download beycanai/Depth-Anything <archivo>.safetensors --local-dir ComfyUI/models/geometry_estimation`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles. No se publican tiempos por imagen ni resoluciones de entrada soportadas.

## Comparativa con modelos similares

| Modelo | Tipo de tarea | Tamano en disco | Licencia | Formato | Disponibilidad en este repo |
|---|---|---|---|---|---|
| Depth Anything V2 Small | Profundidad monocular | 0,10 GB | Apache-2.0 | safetensors | si (`v2-small`) |
| DA3-Small | Profundidad monocular (DA3) | 0,14 GB / 0,07 GB fp16 | Apache-2.0 | safetensors | si (`v3-small`) |
| DA3-Base | Profundidad monocular (DA3) | 0,54 GB / 0,27 GB fp16 | Apache-2.0 | safetensors | si (`v3-base`) |
| DA3Mono-Large | Profundidad monocular (DA3) | 1,34 GB / 0,67 GB fp16 | Apache-2.0 | safetensors | si (`v3-mono-large`) |
| DA3Metric-Large | Profundidad metrica (DA3) | 1,34 GB / 0,67 GB fp16 | Apache-2.0 | safetensors | si (`v3-metric-large`) |
| DA3-Large, DA3-Giant, DA3Nested | Profundidad monocular (DA3) | no disponible | CC-BY-NC-4.0 | no disponible | no (fuera del repo) |

El dato diferencial de esta distribucion frente a los repositorios originales no es el rendimiento, sino la disponibilidad en safetensors de archivo unico y la inclusion exclusiva de variantes Apache-2.0. No hay cifras de rendimiento comparadas en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros: los pesos son copias de depth-anything y Comfy-Org, por lo que cualquier correccion o actualizacion de los originales no llega automaticamente aqui.
- No es un modelo de lenguaje ni tiene capacidades de texto: su unico pipeline es `depth-estimation`. No debe evaluarse con benchmarks de MMLU, HumanEval o GSM8K.
- La tabla de comparativas no incluye precision: sin benchmarks publicados en la informacion disponible, no es posible justificar la eleccion entre small, base y large mas alla del coste de memoria y del tipo de salida (mono frente a metric).
- Riesgo de resultados erroneos en escenas no representadas: al no haber informacion sobre el dataset de entrenamiento, no se conocen las condiciones de dominio (iluminacion, interiores frente a exteriores, imagenes sinteticas) en las que el modelo puede degradarse.
- Licencia: Apache-2.0 en los nueve archivos, con uso comercial permitido. Los modelos DA3-Large, DA3-Giant y DA3Nested quedan explicitamente fuera por ser CC-BY-NC-4.0, de modo que no se pueden usar comercialmente ni estan disponibles en este repo.
- Requisito de infraestructura: la descarga automatica y la lectura del layout dependen de las versiones de ComfyUI-BCNodes y del nucleo de ComfyUI, que pueden cambiar la ruta `ComfyUI/models/geometry_estimation/` o el nombre de los archivos esperados.
- El repositorio tiene 170 descargas y ningun like; no hay evidencia de uso comunitario extensivo que sirva de validacion adicional.
- No hay informacion sobre resolucion de entrada soportada, comportamiento con imagenes muy grandes ni sobre los terminos de redistribucion de los pesos de Comfy-Org mas alla de la licencia declarada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/Depth-Anything
- Extension ComfyUI-BCNodes (nodo que consume estos archivos): https://github.com/0xBeycan/ComfyUI-BCNodes
- Repositorio base Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Repositorio de referencia de Depth Anything 3 en Comfy-Org: https://huggingface.co/Comfy-Org/Depth-Anything-3
- Discord del autor: https://discord.com/invite/9NN4MPxacZ
- Documentacion del nodo nativo Load Depth Anything 3 en ComfyUI: no disponible en la informacion proporcionada
- Paper original de Depth Anything: no disponible en la informacion proporcionada
