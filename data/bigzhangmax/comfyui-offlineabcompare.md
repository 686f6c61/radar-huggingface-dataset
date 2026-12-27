# BigZhangmax/ComfyUI-OfflineABCompare

## Resumen

ComfyUI-OfflineABCompare no es un modelo de IA, sino un nodo personalizado para ComfyUI desarrollado por el usuario BigZhangmax. Su funcion es comparar visualmente un par de imagenes A/B dentro del propio nodo de ComfyUI y, ademas, exportar esa comparacion como un unico fichero HTML autocontenido que puede abrirse en cualquier equipo sin ComfyUI ni conexion a red.

El nodo reutiliza los controles de previsualizacion del nodo "Image Comparer (rgthree)" de rgthree-comfy (modos Slide y Click) sin modificar los ficheros originales, y anade la exportacion offline: las imagenes `image_a` e `image_b` se incrustan como data URI JPEG dentro de un `.html` que permite alternar entre cuatro modos de observacion, hacer zoom con la rueda, desplazar con el boton central y restaurar con el boton derecho.

Es relevante para flujos de trabajo de generacion de imagenes en ComfyUI en los que se necesita revisar variaciones (por ejemplo, dos checkpoints, dos seed o dos pipelines) y compartir el resultado con terceros de forma reproducible y trazable, ya que el nodo devuelve la ruta del HTML generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (plugin de ComfyUI, no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (interfaz y documentacion en chino e ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No aplica: se trata de codigo de nodo personalizado para ComfyUI escrito en Python (backend) y JavaScript/HTML (frontend de previsualizacion y visor offline), con dependencias de `numpy` y `Pillow` incluidas en ComfyUI. No hay entrenamiento, dataset ni proceso de ajuste asociado.

Tecnicamente, el nodo delega la previsualizacion interactiva en los controles frontend de `rgthree-comfy` (modos Slide y Click del Image Comparer) y, en la exportacion, codifica las dos imagenes de entrada en JPEG como data URI y las incrusta en una plantilla HTML unica con logica de cambio de modo, zoom, paneo y soporte tactil. El guardado sigue las reglas de `SaveImage`: `filename_prefix` admite subdirectorios y variables como `%year%`, `%month%` y `%day%`, con numeracion automatica `_00001_` y extension `.html`.

## Capacidades

- Exportacion de un HTML autocontenido con las imagenes A y B incrustadas como data URI JPEG, sin dependencias externas ni red.
- Cuatro modos de observacion en el visor offline: mantener pulsado para ver B, solo A, solo B y comparacion deslizante (B a la izquierda, A a la derecha).
- Zoom con rueda del raton, paneo con boton central tras ampliar y restauracion a ajuste de ventana con boton derecho.
- Conservacion del nivel de zoom y de la posicion de paneo al cambiar de modo de observacion.
- Soporte de teclado (espacio y enter para mantener pulsado y ver B) y de pantallas tactiles.
- Previsualizacion A/B dentro del nodo de ComfyUI mediante `rgthree-comfy`, con modos Slide y Click seleccionables desde la propiedad `comparer_mode` o el menu contextual.
- Salida `html_path` (cadena) para trazabilidad y encadenamiento con nodos de registro.
- Generacion completamente local: no se suben imagenes ni datos a ningun servidor.

## Casos de uso

- Revision de variaciones de una misma generacion: conectar dos salidas de imagen (por ejemplo, dos seed o dos prompts) a `image_a` e `image_b` y obtener un HTML con comparacion deslizante para inspeccionar diferencias de detalle sin abrir dos visores.
- Ajuste de checkpoints o LoRA: comparar la salida del modelo base frente a la version ajustada en el mismo prompt y compartir el HTML con el equipo para decidir que version promover.
- Control de calidad en pipelines por lotes: usar la numeracion automatica `_00001_` y las variables de fecha para archivar comparaciones por lote y revisarlas posteriormente sin depender de ComfyUI.
- Entrega de resultados a terceros: enviar un unico fichero HTML, sin imagenes sueltas ni enlaces, que el cliente o revisor puede abrir en cualquier equipo sin instalar nada.
- Documentacion de experimentos: registrar la ruta `html_path` mediante un nodo de log para vincular cada experimento con su comparacion visual reproducible.
- Comparacion de pipelines de preprocesado o postprocesado: confrontar la imagen antes y despues de un paso de upscaling, correccion de color o inpainting para validar que la transformacion produce el efecto esperado.
- Revision en movil o tableta: el visor admite interaccion tactil, lo que permite evaluar comparaciones en dispositivos sin ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no aplican metricas como MMLU, HumanEval o GSM8K. El coste computacional se limita a la codificacion JPEG de dos imagenes y a la escritura de un fichero HTML; no se han publicado cifras de latencia o throughput, aunque el proceso es local y proporcional al tamano de las imagenes de entrada.

## Requisitos de hardware

- VRAM: no aplica; el nodo no ejecuta inferencia ni carga pesos. El consumo de memoria depende de las imagenes procesadas (dos imagenes en memoria para la codificacion JPEG y el HTML resultante).
- GPU: no se requiere GPU especifica; funciona sobre el mismo entorno en el que corre ComfyUI, incluidas configuraciones solo con CPU.
- Cabe en cualquier equipo capaz de ejecutar ComfyUI; no hay requisitos de consumer GPU asociados al nodo en si.
- Despliegue: se instala como nodo personalizado en `ComfyUI/custom_nodes/ComfyUI-OfflineABCompare`; requiere ComfyUI (con `numpy` y `Pillow`) y, de forma opcional pero recomendada, `rgthree-comfy` para la previsualizacion dentro del nodo. Tambien puede instalarse mediante ComfyUI Manager.
- Latencia y throughput: no disponibles. El visor HTML resultante funciona en cualquier navegador moderno de escritorio o movil, sin red.

## Comparativa con modelos similares

| Herramienta | Tipo | Previsualizacion en nodo | Exportacion offline | Dependencias | Licencia |
|---|---|---|---|---|---|
| ComfyUI-OfflineABCompare | Nodo de ComfyUI | Si (via rgthree-comfy) | Si (HTML unico) | ComfyUI, numpy, Pillow; rgthree-comfy opcional | No disponible |
| Image Comparer (rgthree-comfy) | Nodo de ComfyUI | Si | No (solo previsualizacion en la interfaz) | ComfyUI, rgthree-comfy | No disponible en la informacion |
| SaveImage nativo de ComfyUI | Nodo de ComfyUI | No (guarda imagenes sueltas) | No | ComfyUI | No disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo de IA: no genera, evalua ni puntua imagenes; solo las compara visualmente y las empaqueta en HTML.
- El repositorio no contiene modelos, workflows, imagenes de ejemplo ni rutas locales, por lo que no sirve como punto de partida completo para un flujo de trabajo.
- La previsualizacion dentro del nodo depende de `rgthree-comfy`; sin esa extension solo estara disponible la exportacion HTML.
- El HTML incrusta las imagenes como data URI JPEG, de modo que el fichero resultante puede ser considerablemente mas grande que las imagenes originales y el visor no muestra los datos EXIF originales de forma directa.
- La licencia no esta indicada en la informacion disponible: antes de redistribuir o integrar el nodo en productos comerciales conviene consultar al autor.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, por lo que no hay evidencia publica de uso en produccion ni de mantenimiento continuado.
- La documentacion de la model card esta en chino e ingles; no consta documentacion en castellano.
- El visor offline esta pensado para inspeccion visual; no ofrece medicion de diferencias (PSNR, SSIM ni mapas de diff cuantitativos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BigZhangmax/ComfyUI-OfflineABCompare
- Dependencia rgthree-comfy (repositorio citado en la model card): https://github.com/rgthree/rgthree-comfy
- ComfyUI (entorno de ejecucion requerido): no se incluye enlace en la informacion disponible
