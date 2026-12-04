# Kazzze/sd-comfyui-style-organizer

## Resumen

Style Grid for ComfyUI (publicado en Hugging Face como `Kazzze/sd-comfyui-style-organizer`) es un nodo personalizado para ComfyUI que sustituye el desplegable plano de estilos de prompt por una cuadrícula visual, buscable y categorizada. Lo desarrolla Kazzze (KazeKaze93) y es un port del mismo autor de la extensión homónima para Automatic1111/WebUI. No es un modelo de IA generativa: es una herramienta de ingeniería de prompts que organiza, aplica y aleatoriza estilos y wildcards sobre nodos de ComfyUI que alimentan modelos de difusión (Stable Diffusion y derivados).

El problema que resuelve es la gestión de bibliotecas grandes de estilos de prompt: en lugar de un menú desplegable inmanejable, ofrece búsqueda, filtrado por categoría, favoritos persistidos en servidor, presets, vista de galería con miniaturas, importación/exportación JSON y copias de seguridad. Además incorpora un sistema de wildcards (`{sg:...}` y `{sgd:...}`) que selecciona estilos aleatoriamente en tiempo de ejecución del nodo, controlado por semilla, con soporte de slices por inclusión, exclusión y glob.

El repositorio de Hugging Face es únicamente un espejo del release `0.0.18` alojado en GitHub; el desarrollo activo, las incidencias y las actualizaciones se gestionan allí. El tamaño del repo es de 0,0 GB y no contiene pesos de modelo. Su relevancia es práctica para usuarios de ComfyUI con flujos de generación de imagen basados en estilos, no como componente de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un nodo/extensión para ComfyUI escrita en Python, TypeScript y React) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la interfaz no declara idiomas en la información disponible) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (no contiene pesos; distribución como código fuente y release `0.0.18`) |

## Arquitectura y entrenamiento

No es un modelo entrenado ni contiene parámetros. Se trata de una extensión de ComfyUI compuesta por un backend en Python (resolución de tokens de wildcard, persistencia de favoritos y presets en `user/style_grid/`, gestión de backups en zip) y una interfaz en TypeScript/React que se renderiza como panel dentro de ComfyUI. La lógica de wildcards resuelve tokens `{sg:categoria}` y `{sgd:categoria}` en hasta tres pasadas de anidamiento, con soporte de slices mediante sufijos separados por comas, exclusión con prefijo `-` y glob de prefijo con `*`.

La selección aleatoria se deriva de la entrada `seed` del nodo: misma semilla y mismo texto producen las mismas elecciones. Los wildcards de tipo shuffle (`{sgd:...}`) extraen estilos sin repetición entre ejecuciones de la cola. Cuando un wildcard está en el campo positivo, también incorpora el `negative_prompt` del estilo elegido a la salida negativa, fusionando duplicados y descartando etiquetas negativas que aparezcan en el positivo expandido. No hay datos de entrenamiento, RLHF ni dataset asociado.

## Capacidades

- Búsqueda y filtrado por categoría sobre bibliotecas de estilos de prompt.
- Vista de cuadrícula y vista de galería con imágenes de previsualización subidas manualmente (la extensión no genera previews).
- Selección múltiple con detección de conflictos y acciones por par (Remove / Keep both).
- Favoritos persistidos en el servidor en `user/style_grid/favorites.json`.
- Presets como tarjetas: guardar, aplicar, renombrar y eliminar grupos de estilos.
- Creación, edición, renombrado, duplicado, movimiento y borrado de estilos desde el panel.
- Importación y exportación de estilos y presets en JSON.
- Copia de seguridad y restauración mediante instantáneas zip en `user/style_grid/backups/`.
- Wildcards de categoría completa (`{sg:categoria}`) y con slice (`{sg:categoria:spec}`), con inclusión, exclusión y glob.
- Wildcards shuffle sin repetición (`{sgd:categoria}` y `{sgd:categoria:spec}`), un paso por ejecución de cola.
- Chips en el nodo que muestran cada estilo y wildcard aplicado, con tamaño de pool resuelto en el tooltip.
- Atajos de teclado: `/` enfoca la búsqueda, Escape cierra diálogos o limpia la búsqueda, flechas navegan la cuadrícula, Enter/Espacio alternan el estilo enfocado.
- Combos: estilos que listan nombres relacionados en su descripción (`Combos: ...`) generan chips clicables "Works with".

## Casos de uso

- Organización de bibliotecas grandes de estilos en ComfyUI: cuando un usuario acumula cientos de estilos de prompt, la búsqueda, el filtrado por categoría y la vista de galería permiten localizar y aplicar el estilo adecuado sin recorrer un desplegable interminable.
- Exploración visual de estilos con previsualización: la vista de galería muestra la imagen subida de cada estilo, lo que facilita comparar resultados antes de aplicarlos en un flujo de generación de imagen.
- Reproducibilidad de experimentos: al fijar la semilla del nodo en modo `fixed`, los wildcards `{sg:...}` producen las mismas elecciones, lo que permite repetir exactamente una generación concreta para documentación o comparación.
- Variación controlada en lotes de generación: los wildcards shuffle `{sgd:...}` recorren todos los estilos de una categoría sin repetir antes de agotar el pool, útil para generar series de imágenes que cubran sistemáticamente un conjunto de estilos.
- Curaduría y mantenimiento de estilos compartidos en equipo: la importación/exportación JSON y las copias de seguridad zip permiten versionar la biblioteca, moverla entre máquinas y restaurar estados anteriores desde el panel.
- Flujos con prompts negativos dependientes del estilo: al aplicar un wildcard en el campo positivo, el `negative_prompt` del estilo elegido se añade automáticamente a la salida negativa, lo que simplifica plantillas donde cada estilo requiere su propio conjunto de negativos.
- Integración en pipelines de ComfyUI existentes: al ser un nodo nativo, se conecta a los nodos de condicionamiento y muestreo sin cambios en el grafo, y los flujos guardados antes de existir la entrada `seed` cargan con `randomize` por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere VRAM propia: es una extensión de ComfyUI, no un modelo; el consumo de recursos corresponde al modelo de difusión que alimente el flujo.
- GPU recomendadas: no aplica a la extensión; depende del modelo de difusión usado en ComfyUI.
- Cabe en cualquier GPU de consumo en la medida en que lo haga el modelo de difusión subyacente; la extensión en sí no impone requisitos de GPU.
- Despliegue: se instala como nodo personalizado de ComfyUI desde el repositorio de GitHub (release `0.0.18`); no se distribuye como servicio independiente.
- Latencia y throughput: no disponibles; el coste añadido es el de la resolución de wildcards y la carga del panel, no cuantificado en la información proporcionada.

## Comparativa con modelos similares

| Herramienta | Tipo | Funcionalidad principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Style Grid for ComfyUI (este proyecto) | Nodo para ComfyUI | Cuadrícula visual de estilos, wildcards con semilla, presets, favoritos, backups | AGPL-3.0 | Hugging Face (espejo) y GitHub |
| sd-webui-style-organizer | Extensión para WebUI | Misma idea de organización de estilos para Automatic1111/WebUI | no disponible en la información | GitHub |
| Desplegable nativo de estilos en ComfyUI | Funcionalidad integrada | Selección plana de estilos sin búsqueda ni previsualización | la de ComfyUI | Incluido en ComfyUI |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, código ni imágenes por sí mismo; cualquier expectativa de inferencia es incorrecta.
- El repositorio de Hugging Face es un espejo del release `0.0.18`; el desarrollo, las incidencias y las actualizaciones se gestionan en GitHub, por lo que el espejo puede quedar desactualizado.
- La extensión no genera imágenes de previsualización: las miniaturas deben subirse manualmente.
- Los wildcards se resuelven en un máximo de tres pasadas de anidamiento; los tokens restantes se eliminan con una advertencia.
- Un slice que no coincide con ningún estilo resuelve a cadena vacía y el nodo muestra una advertencia; una categoría desconocida o vacía deja el token sin resolver hasta las pasadas anidadas y luego lo elimina con aviso.
- Las etiquetas negativas que aparecen también en el positivo expandido se descartan y se registran en el log, lo que puede alterar prompts negativos definidos manualmente.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el código derivado y su distribución en red; conviene revisarla antes de uso comercial o integración en productos propietarios.
- No se dispone de información sobre sesgos, alucinación o cobertura de idiomas porque no aplica a una herramienta de organización de prompts.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/Kazzze/sd-comfyui-style-organizer
- Repositorio GitHub: https://github.com/KazeKaze93/sd-comfyui-style-organizer
- Extensión para WebUI: https://github.com/KazeKaze93/sd-webui-style-organizer
