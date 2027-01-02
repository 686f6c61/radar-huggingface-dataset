# Kazzze/sd-text-fix

## Resumen
Text Fix es una extensión para AUTOMATIC1111, Forge y reForge, además de un nodo personalizado para ComfyUI, desarrollada por Kazzze (con espejo del repositorio original de KazeKaze93). No se trata de un modelo de lenguaje ni de un modelo generativo en sentido estricto: es una herramienta de postprocesado de imágenes que detecta el texto ilegible que los modelos de difusión dibujan sobre ropa, carteles y equipamiento, lo elimina y lo sustituye por el texto que indique el usuario manteniendo posición, tamaño, inclinación, curvatura, color e iluminación de la superficie.

El flujo combina visión por computador con OpenCV, un editor visual superpuesto en la interfaz del host y una pasada final de inpainting ligera usando el checkpoint que el usuario ya tenga cargado, de modo que no requiere modelos adicionales obligatorios. Opcionalmente puede descargar un detector y un lector de texto basados en PaddleOCR PP-OCR en formato ONNX (Apache-2.0, 12,6 MB para el detector ligero y lector, 88 MB extra para el detector completo) que se ejecutan sobre `onnxruntime`, ya presente en ambos hosts.

En el momento de la ficha, el repositorio de Hugging Face tiene 0 descargas, 0 likes y un tamaño de 0 GB, lo que concuerda con que su función es servir de espejo de código y distribución, no de pesos. El estado declarado es MVP en desarrollo activo: funciona y es utilizable, pero el buscador de texto todavía falla en algunos casos (omite textos presentes y marca regiones que no son texto). Licencia AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de redes neuronales propio; es una extensión de software (Python + TypeScript/React) sobre OpenCV y `onnxruntime`, con una pasada de inpainting mediante el checkpoint de difusión cargado en el host |
| Parámetros totales | No disponible (distribución de código, repo de 0 GB sin pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (no declarados) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica (instalación vía repositorio Git; los modelos opcionales PP-OCR se descargan en ONNX) |

## Arquitectura y entrenamiento
Text Fix no publica un modelo entrenado propio. Su arquitectura es la de un plugin con dos implementaciones de interfaz: una extensión para AUTOMATIC1111/Forge/reForge y un nodo personalizado de ComfyUI (`Text Fix`, categoría `image/postprocessing`). El editor se sirve ya compilado (React/TypeScript según los tags), por lo que no requiere Node.js, y se apoya en `numpy`, `opencv-python` y `Pillow` 9.2 o superior, dependencias que ambos hosts ya incluyen.

La detección inicial de texto se realiza por heurísticas de visión con OpenCV al cargar la imagen, con un clic adicional para buscar regiones no detectadas. La sustitución se compone localmente sin intervención de modelo alguno: se reproduce la caja de texto con tamaño, inclinación, curvatura, grosores, color y luz de la superficie. Solo en la fase final, el usuario lanza la pasada de blending: un inpainting ligero sobre la zona concreta usando el checkpoint que ya tenga cargado el host. La detección y lectura opcionales usan PaddleOCR PP-OCR en ONNX, descargado manualmente desde un botón del editor. No hay datos sobre entrenamiento de ningún componente propio, ni tokens, ni dataset, ni técnicas de RLHF/DPO.

## Capacidades
- Detección de líneas de texto sobre la imagen generada, con resaltado y búsqueda adicional mediante clic.
- Borrado del texto antiguo rellenando con la textura de la superficie subyacente.
- Reescritura de texto nuevo con igual posición, tamaño, inclinación, curvatura, grosor de trazo y color.
- Editor visual superpuesto en la WebUI o abierto desde el nodo de ComfyUI, con previsualización inmediata sin implicar al modelo.
- Blending mediante una pasada de inpainting ligera con el checkpoint cargado para integrar la tipografía con la textura.
- Edición de varias líneas simultáneas, cada una con su texto.
- Ajuste de forma del texto: a lo largo de una trayectoria dibujada a mano, deformado por una rejilla o siguiendo pliegues del tejido.
- Estilos tipográficos: contorno, sombra, dos colores y materiales como bordado, estarcido desgastado, neón o grabado.
- Función `Match` que busca las fuentes más parecidas a las letras originales.
- Catálogo de 30 fuentes (16 incluidas, algunas del sistema y otras añadidas por el usuario en `fonts/`).
- Funcionamiento sin abrir el editor: invocación directa del procesado.
- Detección y lectura OCR opcionales mediante PP-OCR (ONNX) descargado bajo demanda.
- Herramientas de edición de imagen: zoom con rueda, arrastre, comparación con divisor (`Compare`), alternancia `Original`/`Result` con la tecla `O`, deshacer, guardado con metadatos de generación preservados y envío a galería (`To gallery`).

## Casos de uso
- Corrección de rótulos en cartelería generada: cuando el modelo escribe texto ilegible en el letrero de una tienda, se selecciona la línea y se escribe el nombre real, manteniendo la perspectiva y la iluminación de la fachada.
- Sustitución de marcas y textos en ropa o uniformes: en imágenes de personajes con vestuario o equipamiento, se reemplaza el texto garabateado por etiquetas legibles sin salir de la WebUI.
- Producción de variantes de una misma imagen: con `Use as the image` se encadenan sustituciones sucesivas de varias líneas sobre la misma imagen, lo que permite generar un catálogo de versiones con distintos textos.
- Integración en pipelines de ComfyUI: el nodo `Text Fix` encaja en un flujo automatizado tras la generación para corregir las dos o tres líneas tipográficas aparecidas antes de entregar el lote final.
- Revisión de lotes en img2img: el botón del editor bajo la galería permite abrir directamente resultados anteriores y reparar el texto sin regenerar la imagen.
- Texto con forma realista en superficies no planas: siguen trazos dibujados a mano o deformaciones por rejilla para curvar el texto según pliegues de tela o la curvatura de un objeto.
- Estilizado tipográfico: aplicación de materiales como bordado o neón sobre el texto nuevo sin necesidad de un segundo modelo generativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara únicamente un estado de MVP en desarrollo activo, sin métricas cuantitativas de detección, precisión tipográfica ni latencia.

## Requisitos de hardware
- VRAM: no aplica al propio plugin, que es código sobre CPU; la pasada de blending reutiliza el checkpoint de difusión ya cargado en el host y consume la VRAM que ese checkpoint requiera.
- GPU recomendadas: las que ya utilice el host (AUTOMATIC1111, Forge o reForge, o ComfyUI) para sus checkpoints de SD.
- Consumer GPU: compatible con cualquier GPU en la que ya quepa el checkpoint de difusión, dado que no añade modelos pesados propios.
- Modelos auxiliares opcionales: PP-OCR ONNX de 12,6 MB (detector ligero más lector) o 100,6 MB con el detector completo; pueden ejecutarse en CPU con `onnxruntime`.
- Despliegue: instalación como extensión en `extensions/` de AUTOMATIC1111/Forge/reForge, o clonado en `ComfyUI/custom_nodes`. Se actualiza con `git pull` y reinicio del host.
- Node.js: no necesario, el editor ya viene compilado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de modelos comparables en la información proporcionada. Se trata de una utilidad de postprocesado y edición tipográfica sobre imágenes de difusión, no de un modelo de lenguaje: las comparaciones habituales (LLM, MoE o incluso modelos de difusión de igual tamaño) no aplican.

## Limitaciones y advertencias
- Estado MVP: el propio autor advierte de que la búsqueda de texto todavía omite algunos textos presentes y detecta alguno que no lo es.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; cualquier derivado distribuido o servicio en red debe liberar su código fuente, lo que condiciona el uso comercial cerrado.
- No es un modelo de texto: no interpreta el contenido, ni traduce, ni inventa tipografías a partir de descripciones; la fidelidad visual depende del pulido y del ajuste manual en el editor.
- La calidad final del blending depende del checkpoint de difusión cargado y del inpainting local; no está garantizada.
- Los modelos OCR opcionales se descargan manualmente y suman dependencia de `onnxruntime`.
- No se declaran idiomas soportados ni se han confirmado prestaciones multilingües; el funcionamiento es independiente del idioma en tanto que se actúa sobre píxeles, pero no hay pruebas publicadas.
- Tamaño de repositorio de 0 GB y 0 descargas: el espejo en Hugging Face no reemplaza al repositorio GitHub de referencia (instalación, incidencias y actualizaciones).
- No se han publicado benchmarks; no conviene asumir rendimientos cuantitativos en producción sin validación propia.

## Enlaces
- Hugging Face: https://huggingface.co/Kazzze/sd-text-fix
- Repositorio GitHub (origen y gestión de instalación e incidencias): https://github.com/KazeKaze93/sd-text-fix
- Roadmap: https://github.com/KazeKaze93/sd-text-fix/blob/main/ROADMAP.md
- PaddleOCR PP-OCR (componente OCR opcional, Apache-2.0): integrado en el repositorio; sin enlace específico en la información disponible.
