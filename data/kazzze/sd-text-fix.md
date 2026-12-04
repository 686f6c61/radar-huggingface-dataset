# Kazzze/sd-text-fix

## Resumen

Text Fix es una extensión para AUTOMATIC1111, Forge y reForge, y a la vez un nodo personalizado para ComfyUI, desarrollada por Kazzze (KazeKaze93). No es un modelo de IA generativa en sí, sino una herramienta de posprocesado que detecta el texto ilegible que los modelos de difusión dibujan sobre ropa, carteles y equipamiento, lo borra y lo sustituye por el texto que indique el usuario, respetando posición, tamaño, inclinación, curvatura y color originales. El resultado se integra después con una pasada ligera de inpainting usando el checkpoint que el usuario tenga cargado.

La relevancia de la herramienta radica en que resuelve un problema endémico de los modelos de difusión: la tipografía corrupta en imágenes generadas. Hasta ahora exigía abrir un editor externo y reconstruir manualmente la perspectiva y la iluminación de la superficie. Text Fix automatiza ese flujo dentro del propio host, con un editor visual superpuesto a la interfaz web y soporte para múltiples líneas, trayectorias curvas y materiales tipográficos como bordado, estarcido desgastado, neón o grabado.

El proyecto se encuentra en estado MVP (versión `v0.9.0`) y en desarrollo activo. El repositorio de Hugging Face es únicamente un espejo del repositorio de GitHub, donde se gestionan instalación, actualizaciones e incidencias. El tamaño del repo en Hugging Face es de 0.0 GB, lo que confirma que no aloja pesos de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de posprocesado, no modelo neuronal propio) |
| Parámetros totales | No disponible (no es un modelo de pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica (extensión Python/TypeScript/React; detector OCR opcional en ONNX) |

## Arquitectura y entrenamiento

Text Fix no entrena ni distribuye pesos de un modelo generativo. Su arquitectura es la de un complemento de dos hosts: una extensión para la familia WebUI (AUTOMATIC1111, Forge, reForge) y un nodo para ComfyUI, ambos compartiendo el mismo núcleo. El editor visual está construido en React y TypeScript y se sirve ya compilado, por lo que no requiere Node.js en el lado del usuario. La manipulación de imagen se apoya en `numpy`, `opencv-python` y `Pillow` (9.2 o superior), dependencias que ambos hosts ya incluyen.

La detección y lectura de texto es opcional y se delega en PaddleOCR PP-OCR en formato ONNX (licencia Apache-2.0), descargado bajo demanda desde un botón del editor: 12,6 MB para el detector ligero más el lector, y 88 MB adicionales para el detector completo. La inferencia de ese OCR corre sobre `onnxruntime`, también presente en ambos hosts. La pasada de integración final ("Blend in with the model") no usa un modelo propio: reutiliza el checkpoint cargado por el usuario para aplicar un inpainting ligero sobre la zona del texto, de modo que las letras nuevas adopten la textura de la superficie.

## Capacidades

- Detección automática de líneas de texto en la imagen al cargarla, con contorno en amarillo y búsqueda adicional por clic para texto no detectado.
- Borrado del texto original pintando sobre él la superficie subyacente.
- Reescritura de texto respetando posición, tamaño, inclinación, curvatura, grosor de trazo, color, luz y sombra de la superficie.
- Editor visual superpuesto a la página de WebUI o abierto desde el nodo de ComfyUI, con vista previa instantánea sin intervención del modelo.
- Integración final mediante una pasada ligera de inpainting con el checkpoint cargado.
- Soporte de varias líneas simultáneas, cada una con su propio texto.
- Estilos tipográficos: contorno, sombra, dos colores y materiales como bordado, estarcido desgastado, neón y grabado.
- Función `Match` para localizar las fuentes más parecidas a las letras originales.
- Texto sobre trayectoria dibujada a mano, deformado por rejilla o siguiendo los pliegues de la tela.
- 30 fuentes disponibles: 16 incluidas, algunas del sistema y cualquier fuente añadida a la carpeta `fonts/`.
- Modos de comparación `Original`, `Result` y `Compare` con divisor, zoom con rueda y desplazamiento por arrastre.
- Flujo sin editor mediante ajustes, para automatizar el reemplazo de texto.

## Casos de uso

- Corrección de tipografía en imágenes generadas para publicaciones: sustituir carteles corruptos de una escena generada por texto legible y coherente con la perspectiva de la pared o el cartel, sin salir de WebUI ni ComfyUI.
- Diseño de mockups de ropa y merchandising: reemplazar el texto de una camiseta o una chaqueta generada por el eslogan real del cliente, conservando el bordado y la iluminación de la prenda.
- Producción de material para señalética y cartelería: corregir letreros en imágenes de entornos urbanos o interiores generados, ajustando el texto a la curvatura del soporte.
- Localización de creatividades: cambiar el idioma del texto visible en una imagen generada sin regenerar la escena completa, útil para adaptar campañas a varios mercados.
- Integración en pipelines de ComfyUI: usar el nodo `Text Fix` dentro de un grafo para aplicar el reemplazo de texto de forma encadenada tras la generación y antes de la exportación final.
- Iteración rápida en estudios de diseño: comparar variantes de texto y estilo con el editor visual antes de fijar una versión, gracias a la vista previa instantánea sin coste de inferencia.
- Limpieza de imágenes de referencia: borrar texto no deseado de una imagen antes de reutilizarla como base para img2img o inpainting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere VRAM adicional propia: la pasada de integración utiliza el checkpoint que el usuario ya tiene cargado en el host.
- El OCR opcional (PP-OCR en ONNX) corre en CPU mediante `onnxruntime`; su huella es de 12,6 MB (detector ligero y lector) o 100,6 MB en total con el detector completo.
- GPU recomendadas: las mismas que exija el checkpoint de difusión cargado en el host; la herramienta no impone requisitos propios.
- Cabe en cualquier GPU de consumo que ya ejecute Stable Diffusion en AUTOMATIC1111, Forge, reForge o ComfyUI.
- Opciones de despliegue: extensión en AUTOMATIC1111, Forge y reForge; nodo personalizado en ComfyUI (categoría `image/postprocessing`).
- Latencia y throughput: no disponible; el coste dominante es la pasada de inpainting del checkpoint del usuario, no la herramienta.

## Comparativa con modelos similares

| Herramienta | Tipo | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| Text Fix (Kazzze) | Extensión WebUI + nodo ComfyUI | Detección, borrado y reescritura de texto con inpainting | AGPL-3.0 | GitHub y espejo en Hugging Face |
| Edición manual en Photoshop o GIMP | Editor de imagen | Reemplazo manual de texto | Propietaria / GPL | Comercial / libre |
| Inpainting nativo del host | Función de WebUI/ComfyUI | Repintado de zona seleccionada a mano | Según host | Incluido en el host |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otras herramientas en la información proporcionada.

## Limitaciones y advertencias

- Estado MVP en desarrollo activo: la búsqueda de texto aún falla en algunos casos y produce falsos positivos, según reconoce el propio autor.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el código derivado y su distribución en red; conviene revisarla antes de un uso comercial cerrado.
- El repositorio de Hugging Face es solo un espejo: instalación, actualizaciones e incidencias se gestionan en GitHub, por lo que el espejo puede quedar desactualizado.
- No incluye pesos de modelo: la calidad del blend final depende del checkpoint de difusión cargado por el usuario.
- El OCR opcional requiere descargar componentes adicionales (PaddleOCR PP-OCR en ONNX) desde el editor; sin ellos, la detección automática se limita a la búsqueda integrada.
- No se han publicado datos sobre sesgos, alucinación o cobertura idiomática del OCR en la información disponible.
- El tamaño del repo en Hugging Face (0.0 GB) confirma que no hay artefactos pesados alojados allí.

## Enlaces

- Hugging Face: https://huggingface.co/Kazzze/sd-text-fix
- GitHub (repositorio principal): https://github.com/KazeKaze93/sd-text-fix
- Roadmap: https://github.com/KazeKaze93/sd-text-fix/blob/main/ROADMAP.md
