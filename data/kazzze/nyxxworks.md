# Kazzze/nyxxworks

## Resumen

NyxxWorks no es un modelo de IA, sino una extension y una interfaz de usuario para la generacion de imagenes con Stable Diffusion. La publica el usuario Kazzze (KazeKaze93) bajo licencia AGPL-3.0 y se distribuye como repositorio de codigo, no como pesos de modelo. El repositorio de Hugging Face es un espejo del proyecto alojado en GitHub y ocupa 0.0 GB, es decir, no contiene checkpoints ni ficheros de pesos.

El proyecto propone un flujo de trabajo centrado en el recorrido de una imagen en lugar de en un formulario de prompt: se genera una hoja de bocetos baratos, se seleccionan los mejores y solo sobre esos se gastan las pasadas caras de ampliacion, retoque de caras y manos, correccion y rotulado. Funciona como extension para AUTOMATIC1111, Forge y reForge, y como pagina propia dentro de ComfyUI, con las mismas estaciones en ambos anfitriones.

Es relevante para desarrolladores y artistas que trabajan con SD y SDXL porque automatiza la organizacion del proceso creativo (hojas de variaciones, recetas reproducibles, estadisticas de que tarjetas y ajustes se eligen) y porque unifica en una sola biblioteca de PNGs con parametros de generacion los resultados de ambos anfitriones. El proyecto se declara en desarrollo activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es una extension e interfaz para Stable Diffusion (no es un modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica; el repositorio contiene codigo (Python, TypeScript, React) |

## Arquitectura y entrenamiento

NyxxWorks es una capa de software sobre motores de difusion existentes. Se compone de un backend en Python y una interfaz en TypeScript y React que se distribuye ya compilada (no requiere Node.js). Se integra con AUTOMATIC1111, Forge y reForge como extension, y con ComfyUI como custom node que no anade nodos al grafo, sino una pagina independiente junto a el.

No hay entrenamiento de modelo ni dataset propio. El proyecto orquesta checkpoints de SD y SDXL en ambos anfitriones y, en ComfyUI, tambien Anima, Z-Image y FLUX.2 klein 4B. Depende de paquetes ya presentes en los anfitriones (`numpy`, `scipy`, `opencv-python`, `Pillow` 9.2 o superior) y de forma opcional de `ultralytics` con modelos detectores para el retoque de detalles, que llega con ADetailer en la familia A1111 y con el Impact Pack en ComfyUI. Tambien usa `onnxruntime` de forma opcional para el detector de la herramienta de texto.

## Capacidades

- Generacion por hojas de bocetos: una peticion produce una hoja de borradores; clic para elegir, `X` para rechazar y `M` para generar mas como uno de ellos.
- Acabado selectivo: solo los bocetos elegidos se amplian con upscaler y se repasan con el modelo; despues se detectan y repintan caras y manos a mayor tamano.
- Composicion del prompt a partir de tarjetas: cada tarjeta es un estilo de un pack CSV y se combinan con las palabras del usuario segun las reglas de Style Grid.
- Imagenes de referencia: el modelo puede seguir una imagen para la pose, para la identidad de los personajes o para el estilo.
- Correccion en tres herramientas: anatomia (sd-anatomy-fix), texto dentro de la imagen (sd-text-fix) y repintado de cualquier zona.
- Rotulado: bocadillos, cartelas y efectos de sonido dibujados sin modelo (sd-comic-lettering).
- Hojas con ejes: un seed fijo y una variable cada vez (por ejemplo, tres vestuarios por tres tipos de luz).
- Recetas: palabras, tarjetas, ajustes y acabado guardados en un fichero `.nyxx.json` reproducible por terceros sin sus packs.
- Estadisticas: registro de que tarjetas y ajustes se eligen y cuales nunca se eligen.
- Biblioteca unica: cada imagen es un PNG con sus parametros de generacion; las selecciones sobreviven a un reinicio y ambos anfitriones comparten biblioteca.

## Casos de uso

- Produccion de comics: el flujo de hojas de bocetos, seleccion, ampliacion selectiva y rotulado con bocadillos y efectos encaja directamente en la creacion de paginas de comic con SD o SDXL.
- Exploracion de estilos con control de coste: generar una hoja de ocho borradores baratos y gastar las pasadas caras solo en los tres elegidos reduce el tiempo de GPU frente a iterar sobre imagenes completas.
- Reproducibilidad de encargos: guardar una receta `.nyxx.json` permite entregar a otro artista o a otro equipo el mismo flujo sin depender de sus packs de estilos.
- Correccion de anatomia en produccion: usar sd-anatomy-fix sobre caras y manos detectadas con ADetailer o el Impact Pack para reducir el retoque manual en lotes de ilustracion.
- Edicion de texto en imagen: con sd-text-fix se corrigen rotulos o texto generado dentro de la imagen, util en carteleria y portadas.
- Comparacion sistematica de parametros: las hojas con ejes permiten aislar una variable (vestuario, iluminacion, seed) y evaluar su efecto sin ruido de seeds aleatorios.
- Analisis de preferencias: las estadisticas de tarjetas y ajustes elegidos sirven para depurar packs de estilos y descartar los que nunca se seleccionan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible como cifra propia; depende del checkpoint de SD o SDXL cargado en el anfitrion y de la resolucion de las hojas de bocetos.
- GPU recomendadas: no disponible; el limite lo impone el motor de difusion subyacente, no NyxxWorks.
- GPU de consumo: no disponible como dato especifico; SDXL en cuantizaciones habituales cabe en GPUs de consumo, pero el proyecto no publica cifras.
- Despliegue: como extension en AUTOMATIC1111, Forge o reForge (instalacion por URL o `git clone` en `extensions`), o como custom node en ComfyUI (`git clone` en `ComfyUI/custom_nodes`). La interfaz se sirve tambien en `/nyxxworks/ui`, disponible incluso con `--nowebui`.
- Latencia y throughput: no disponibles; dependen del checkpoint, del upscaler y del numero de bocetos por hoja.

## Comparativa con modelos similares

| Herramienta | Tipo | Anfitriones | Modelos soportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyxxWorks | Extension e interfaz de flujo | A1111, Forge, reForge, ComfyUI | SD, SDXL; en ComfyUI tambien Anima, Z-Image, FLUX.2 klein 4B | AGPL-3.0 | GitHub y espejo en Hugging Face |
| ADetailer | Extension de retoque de detalles | A1111, Forge | SD, SDXL | No disponible en la informacion | Ecosistema A1111 |
| Impact Pack | Paquete de nodos para ComfyUI | ComfyUI | SD, SDXL y otros | No disponible en la informacion | Ecosistema ComfyUI |
| Style Grid (sd-webui-style-organizer) | Extension de organizacion de estilos | A1111 | SD, SDXL | No disponible en la informacion | GitHub |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto se declara explicitamente en desarrollo; cada estacion funciona hoy en ambos anfitriones, pero pueden producirse cambios e incompatibilidades.
- No es un modelo: no genera nada por si mismo sin un checkpoint de difusion cargado en el anfitrion.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el codigo derivado y sobre el uso en red; conviene revisarla antes de integrarlo en productos comerciales cerrados.
- El repositorio de Hugging Face es solo un espejo; las incidencias, actualizaciones e instalacion se gestionan en GitHub, por lo que el espejo puede quedar desactualizado.
- Depende de terceros: ADetailer o Impact Pack para el retoque de detalles y `onnxruntime` para el detector de texto; sin ellos, algunas funciones operan de forma degradada.
- El rotulado se dibuja sin modelo, por lo que su calidad tipografica y de composicion no depende de IA y requiere revision manual.
- No se han publicado datos de sesgos, alucinacion ni rendimiento multilingue, ya que no aplican a un modelo de lenguaje ni a pesos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kazzze/nyxxworks
- Repositorio en GitHub: https://github.com/KazeKaze93/nyxxworks
- Style Grid (sd-webui-style-organizer): https://github.com/KazeKaze93/sd-webui-style-organizer
- sd-anatomy-fix: https://github.com/KazeKaze93/sd-anatomy-fix
- sd-text-fix: https://github.com/KazeKaze93/sd-text-fix
- sd-comic-lettering: https://github.com/KazeKaze93/sd-comic-lettering
