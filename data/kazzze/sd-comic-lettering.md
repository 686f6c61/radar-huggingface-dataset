# Kazzze/sd-comic-lettering

## Resumen

Comic Lettering es una extensión para AUTOMATIC1111, Forge, reForge y ComfyUI que resuelve un problema muy concreto del flujo de trabajo con Stable Diffusion: los modelos de imagen generan bocadillos de diálogo (speech bubbles) llenos de texto ilegible. Esta herramienta detecta esas burbujas, las borra y coloca el texto del usuario encima, sin necesidad de abrir un editor de imágenes externo. También dibuja rótulos (captions) y efectos de sonido directamente sobre la ilustración y permite añadir bocadillos propios donde el modelo no generó ninguno.

No se trata de un modelo de IA en el sentido estricto: es un complemento de software (Python, TypeScript, React) que se integra en los hosts de generación de imágenes. Su relevancia radica en que automatiza el lettering de cómics y manga generados por IA, un paso que hasta ahora requería intervención manual en Photoshop, GIMP o Clip Studio Paint. El repositorio de Hugging Face es un espejo del proyecto original alojado en GitHub, en su versión v1.10.0.

La herramienta está pensada para ilustradores, creadores de webcómics y desarrolladores que construyen pipelines de generación de viñetas. Ofrece un editor visual superpuesto con detección automática de burbujas, colocación de texto con ajuste de tamaño por línea, 37 marcas decorativas y un modo automático que rotula cada imagen durante la generación sin clics adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Extensión de software (Python + TypeScript + React) para hosts de difusión; no es un modelo neuronal |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene código, no pesos) |

## Arquitectura y entrenamiento

El proyecto no entrena ningún modelo. Se compone de una extensión para AUTOMATIC1111, Forge y reForge, y de un nodo personalizado para ComfyUI (`Comic Lettering`, categoría `image/postprocessing`). El editor se distribuye ya compilado, por lo que no requiere Node.js en el host. Las dependencias son `numpy`, `scipy` y `Pillow` 9.2 o superior, que ambos hosts ya incluyen.

La detección de burbujas y la eliminación de su contenido se realizan mediante procesamiento de imagen clásico (segmentación y limpieza), no mediante un modelo generativo. Opcionalmente, si se instala `ultralytics` con un modelo de segmentación de personas, la colocación automática evita situar texto sobre los personajes. El editor permite deshacer hasta cincuenta pasos y aplica los cambios automáticamente (listas y casillas al cambiar, deslizadores al soltar, campos de texto al salir o con Ctrl+Enter), sin botón de "Aplicar".

## Capacidades

- Detección y borrado de bocadillos de diálogo generados por el modelo de imagen, con relleno de texto ajustado al tamaño máximo que cabe en cada línea.
- Colocación de rótulos (captions) sobre la ilustración con contorno y sombra, o dentro de una burbuja dibujada para ellos, eligiendo automáticamente una zona libre.
- Efectos de sonido (`STOMP`, `THUD x3`) con palabras grandes, inclinadas y con contorno, situadas en zonas vacías de la imagen.
- Creación de bocadillos propios: cinco formas predefinidas con cola, o cualquier forma pintada con pincel.
- Texto a lo largo de una línea: un trazo de pincel define la curva que siguen las palabras.
- 37 marcas decorativas (corazones, estrellas, chispas, notas, marcas de enfado) dibujadas como formas vectoriales, independientes de la fuente.
- Colocación manual de rótulos, efectos y áreas propias mediante arrastre, redimensionado y rotación.
- Estilo independiente por tipo de texto: fuente, preajuste de color, tono y decoración separados para burbujas, rótulos y efectos.
- Modo automático para rotular cada imagen durante la generación, sin interacción.
- Compatibilidad con AUTOMATIC1111, Forge, reForge y ComfyUI con el mismo editor en ambos hosts.

## Casos de uso

- Producción de webcómics generados por IA: el flujo genera viñetas con Stable Diffusion y la extensión rellena los bocadillos con el guion en una sola pasada, eliminando el paso por un editor de imágenes externo.
- Serialización de tiras cómicas: el modo automático rotula cada imagen durante la generación, lo que permite producir decenas de viñetas con diálogo coherente sin intervención manual.
- Localización de cómics: al poder sustituir el texto de las burbujas detectadas, se puede reescribir el diálogo en otro idioma sobre la misma ilustración conservando el arte original.
- Creación de manga amateur: los 37 marcadores decorativos y las cinco formas de bocadillo con cola cubren las convenciones visuales del manga (marcas de enfado, notas musicales, chispas) sin necesidad de fuentes específicas.
- Integración en pipelines de CI/CD de contenido: el nodo de ComfyUI permite encadenar generación de imagen y lettering dentro de un grafo reproducible, útil para publicaciones programadas o generación por lotes.
- Diseño de portadas y carteles: los rótulos con contorno y sombra y los efectos de sonido inclinados se colocan sobre zonas libres de la ilustración, adecuados para portadas de cómic o promocionales.
- Prototipado rápido de guiones: un guionista puede generar una imagen de prueba, escribir el diálogo en el campo `Bubbles` (una línea por burbuja) y ver el resultado numerado sobre la imagen antes de comprometerse con el arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU propia: se ejecuta dentro del host de difusión (AUTOMATIC1111, Forge, reForge o ComfyUI), que es quien consume la VRAM.
- Dependencias de Python: `numpy`, `scipy` y `Pillow` 9.2 o superior, ya presentes en ambos hosts.
- No necesita Node.js: el editor se distribuye compilado.
- Opcional: `ultralytics` y un modelo de segmentación de personas para que la colocación automática evite a los personajes.
- Despliegue: extensión en el directorio `extensions` del host o nodo en `ComfyUI/custom_nodes`; se actualiza con `git pull` y reinicio del host.
- Latencia y throughput: no disponibles; dependen del procesamiento de imagen del host y del tamaño de la ilustración.

## Comparativa con modelos similares

| Herramienta | Tipo | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| Comic Lettering | Extensión / nodo | Detección y relleno de bocadillos, rótulos y efectos sobre imágenes generadas | AGPL-3.0 | Hugging Face (espejo) y GitHub |
| Editores de imagen manuales (Photoshop, GIMP, Clip Studio Paint) | Software de escritorio | Lettering manual completo | Propietaria o GPL | Comercial |
| Plugins de tipografía para Stable Diffusion | Extensiones | Colocación de texto sin detección de burbujas | Variable | Variable |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni imágenes por sí mismo; depende del host de difusión para la generación.
- La detección de burbujas se basa en procesamiento de imagen clásico, por lo que puede fallar en ilustraciones con bocadillos atípicos, muy solapados o con estilos poco convencionales.
- La licencia AGPL-3.0 impone obligaciones copyleft: si se modifica y se distribuye o se ofrece como servicio en red, el código derivado debe publicarse bajo la misma licencia. Es un caveat relevante para uso comercial en productos SaaS.
- El repositorio de Hugging Face es solo un espejo; las incidencias, actualizaciones e instalación se gestionan en GitHub, lo que puede provocar desfases entre ambas ubicaciones.
- El modo automático con segmentación de personas requiere instalar `ultralytics` y un modelo adicional; sin ellos, el texto puede colocarse sobre los personajes.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática, ya que la herramienta no procesa lenguaje de forma generativa.
- El tamaño del repositorio en Hugging Face es de 0.0 GB, lo que sugiere que el espejo puede no contener todos los artefactos del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/Kazzze/sd-comic-lettering
- GitHub (repositorio original): https://github.com/KazeKaze93/sd-comic-lettering
- Documentación de instalación y uso: incluida en el README del repositorio de GitHub
