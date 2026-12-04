# Kazzze/adetailer-hires-sync

## Resumen

`Kazzze/adetailer-hires-sync` no es un modelo de IA generativa, sino una extension ligera para SD WebUI Forge y reForge que automatiza la gestion del checkbox de ADetailer durante el proceso de hires fix. El repositorio de Hugging Face es un espejo del repositorio de GitHub `KazeKaze93/adetailer-hires-sync` (rama `master`), y su instalacion, actualizaciones e incidencias se gestionan en GitHub.

El problema que resuelve es concreto: ejecutar ADetailer en cada generacion anade una pasada completa de inpaint aunque no sea necesaria, pero desactivarlo manualmente implica que las caras no se corrijan en la resolucion final tras aplicar hires fix. La extension intercepta el boton de hires fix, activa ADetailer solo cuando hace falta, ejecuta la generacion y lo desactiva automaticamente al terminar, restaurando el estado previo.

Ademas incorpora una cola de procesamiento por lotes que permite seleccionar varias miniaturas de la galeria de txt2img mediante checkboxes inyectados y ejecutar hires fix de forma secuencial sobre cada una. Es relevante para usuarios de Forge/reForge que trabajan con flujos de upscaling iterativos y quieren eliminar el coste de una pasada de inpaint innecesaria sin perder calidad facial en la resolucion final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una extension de interfaz web en JavaScript ES5 y Python) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; distribucion como codigo fuente via repositorio Git) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual de un modelo de lenguaje o difusion: no hay pesos, dataset de entrenamiento ni proceso de ajuste. Tecnicamente se compone de dos capas. La capa frontend (`javascript/adetailer_hires_sync.js`, escrito en ES5) gestiona el checkbox de ADetailer alrededor del boton de hires fix (`#txt2img_upscale`), la seleccion multiple de miniaturas en la galeria y la deteccion de finalizacion de generacion mediante un `MutationObserver` sobre el atributo `style` del boton `#txt2img_interrupt`.

La capa backend (`scripts/adetailer_hires_sync.py` y `prompt_resolve.py`) parchea `modules.txt2img.txt2img_upscale_function` para que la segunda pasada utilice los prompts expandidos (`all_prompts[k]` / `all_negative_prompts[k]`) y las semillas del `generation_info` de la imagen seleccionada, en lugar de releer la plantilla con wildcards del campo de prompt. Si el `ad_prompt` de ADetailer esta vacio, hereda el `p.prompt` expandido. Si `generation_info` falta o esta vacio, o el indice de galeria esta fuera de rango, se mantiene el comportamiento original y se registra una advertencia en el log.

## Capacidades

- Activacion automatica de ADetailer al pulsar el boton de hires fix (✨) sobre una imagen ya generada, con seguimiento del estado mediante la variable `autoEnabledByScript`.
- Desactivacion automatica de ADetailer al finalizar la generacion, solo si la extension lo activo para esa ejecucion; si ya estaba activo antes, no se toca.
- Inyeccion de checkboxes circulares (clase `adhc-sel`) en las miniaturas de la galeria de txt2img, excluyendo los botones cuyo `id` o ancestro contenga `selected` o `preview` para evitar el visor principal.
- Procesamiento en cola: con una o mas miniaturas marcadas y dos o mas miniaturas en la tira, construye una cola ordenada de indices y ejecuta hires fix secuencialmente (seleccionar miniatura, activar ADetailer si hace falta, disparar ✨, esperar finalizacion, siguiente).
- Proteccion contra reentrada: los clics programaticos de ✨ estan guardados para que el handler no se re-dispare.
- Reinjeccion con debounce de los checkboxes tras actualizaciones del DOM de la galeria, con supresion de mutaciones mientras hay generacion activa (`#txt2img_interrupt` visible).
- Resolucion de prompts expandidos por indice de imagen para mantener coherencia entre la generacion original y la pasada de hires.
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente una utilidad de orquestacion de UI.

## Casos de uso

- Flujo de retrato con upscaling: un usuario que genera retratos en Forge y aplica hires fix sobre una imagen concreta puede dejar que la extension active ADetailer solo en esa pasada, evitando la pasada de inpaint en las generaciones base y reduciendo el tiempo total por imagen.
- Correccion facial en resolucion final: al aplicar hires fix sobre una imagen ya generada, la extension garantiza que ADetailer se ejecute en la pasada final, donde las caras necesitan correccion a mayor resolucion, sin intervencion manual.
- Procesamiento por lotes de una sesion: tras generar un batch de txt2img, el usuario marca varias miniaturas en la galeria y la extension encola hires fix con ADetailer para cada una de forma secuencial, sin tener que seleccionar y lanzar una por una.
- Preservacion de prompts con wildcards: en flujos que usan plantillas con wildcards, el parche de `txt2img_upscale_function` reutiliza el prompt expandido de cada imagen concreta en lugar de releer la plantilla, lo que evita inconsistencias entre la generacion original y el hires.
- Integracion en entornos reForge de Panchovix: usuarios que ya trabajan con reForge y ADetailer pueden instalar la extension via URL desde el gestor de extensiones y mantener su flujo actual sin cambiar de UI.
- Automatizacion de pruebas de calidad: investigadores que comparan resultados con y sin ADetailer en la pasada de hires pueden alternar el comportamiento sin tocar el checkbox manualmente, ya que la extension restaura el estado previo al terminar.
- Depuracion de selectores en builds personalizados: la seccion de troubleshooting permite verificar con `gradioApp().querySelector(...)` si los selectores (`[id*="adetailer"] input[type="checkbox"]`, `#txt2img_upscale`, `#txt2img_interrupt`, `#txt2img_gallery`) existen en la build concreta y ajustarlos en el JS si devuelven `null`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el consumo depende del modelo de difusion que cargue SD WebUI Forge o reForge, no de la extension.
- GPU recomendadas: las que soporte la instalacion de Forge/reForge subyacente; la extension no impone requisitos adicionales de GPU.
- Cabe en GPU de consumo: si, en la medida en que lo haga el modelo de difusion que se este ejecutando; la extension solo anade logica de UI y un parche de funcion Python.
- Opciones de despliegue: SD WebUI Forge o reForge (probado en reForge de Panchovix) con la extension ADetailer de Bing-su instalada y configurada.
- Latencia y throughput: no disponible; el impacto en tiempo es indirecto (evita una pasada de inpaint cuando ADetailer no es necesario) y depende del modelo y la resolucion.

## Comparativa con modelos similares

| Herramienta | Tipo | Funcion | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adetailer-hires-sync | Extension de UI | Activa/desactiva ADetailer automaticamente en hires fix y encola batches | Forge/reForge + ADetailer | MIT | Hugging Face (espejo) y GitHub |
| ADetailer (Bing-su) | Extension de UI | Inpaint automatico de caras y manos en cada generacion | WebUI / Forge | no disponible en la informacion | GitHub |
| SD WebUI Forge / reForge | Interfaz de inferencia | Entorno de generacion de imagenes con difusion | Modelos de difusion | no disponible en la informacion | GitHub |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una extension de UI, no un modelo: no genera imagenes por si misma y su utilidad depende por completo de Forge/reForge y de ADetailer.
- Requiere que ADetailer este instalado y configurado; sin el, la extension no tiene efecto funcional.
- Depende de selectores DOM concretos (`#txt2img_upscale`, `#txt2img_interrupt`, `#txt2img_gallery`, `[id*="adetailer"] input[type="checkbox"]`); si una build cambia los identificadores, la extension deja de funcionar hasta actualizar los selectores.
- Si `generation_info` falta o esta vacio, o el indice de galeria esta fuera de rango, se recurre al comportamiento original y se registra una advertencia, lo que puede producir prompts no expandidos en la pasada de hires.
- El procesamiento en cola solo se activa con dos o mas miniaturas y al menos una marcada; con una sola miniatura se comporta como el modo simple.
- No se han publicado resultados de benchmarks ni metricas de rendimiento; no hay datos objetivos de ahorro de tiempo.
- La licencia MIT permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el software.
- Solo se ha probado en reForge de Panchovix segun la model card; la compatibilidad con otras builds de Forge no esta verificada.
- El repositorio de Hugging Face es un espejo; las incidencias y actualizaciones deben gestionarse en GitHub, y el espejo puede quedar desincronizado.

## Enlaces

- Hugging Face: https://huggingface.co/Kazzze/adetailer-hires-sync
- GitHub (repositorio principal): https://github.com/KazeKaze93/adetailer-hires-sync
- ADetailer (dependencia): https://github.com/Bing-su/adetailer
