# kevinporsv/torogoz-modelos

## Resumen

Torogoz · Modelos es un repositorio de modelos de visión por computador en formato ONNX destinado a las aplicaciones móviles (Android) de Torogoz Studio, como Documenta. No contiene un modelo único de lenguaje, sino un conjunto de seis utilidades de procesamiento de imagen: segmentación (BiRefNet, SAM 2.1), inpainting (MI-GAN, LaMa) y corrección de perspectiva documental (UVDoc), empaquetadas como archivos ONNX que las apps descargan bajo demanda y verifican por SHA-256.

El repositorio actúa como catálogo de distribución: cada app lee un `modelos.json` con clave, archivo, tamaño, huella SHA-256, versión y licencia, y descarga el binario la primera vez que se necesita. El tamaño total del repo es de aproximadamente 0,7 GB y el autor es la cuenta de usuario `kevinporsv`. La versión en Hugging Face se sincroniza automáticamente desde la rama `main` del proyecto, entregando cada modelo en un único archivo sin particiones.

Es relevante para desarrolladores móviles que necesiten inferencia local en Android de segmentación de objetos, eliminación de fondo, inpainting y rectificación de documentos, con licencias permisivas (MIT y Apache 2.0 en los modelos individuales) y sin dependencia de servicios en la nube, ya que todo el cómputo ocurre en el dispositivo con ONNX Runtime 1.26 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos ONNX de visión: BiRefNet lite (segmentación saliente), MI-GAN (inpainting), LaMa (inpainting), SAM 2.1 tiny encoder/decoder (selección por toque), UVDoc (rectificación documental) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de visión, no son modelos de lenguaje) |
| Tipos de cuantizacion | no disponible; los archivos se distribuyen en ONNX tal cual, sin variantes cuantizadas documentadas |
| Idiomas soportados | no disponible (no aplica; modelos de imagen) |
| Licencia | Mixta por modelo: `birefnet` MIT, `birefnet1024` MIT, `migan` MIT, `lama` Apache 2.0, `sam2enc` + `sam2dec` Apache 2.0, `uvdoc` MIT |
| Formato de pesos | ONNX (con partes `.part0`, `.part1`, etc. en el repo original; una sola pieza en Hugging Face) |

Tamaño de cada componente según la model card:

| Clave | Función | Tamaño |
|---|---|---|
| `birefnet` | Quitar fondo a 768 px | 173 MB |
| `birefnet1024` | Quitar fondo a 1024 px | 173 MB |
| `migan` | Borrador mágico rápido | 28 MB |
| `lama` | Borrador mágico de máxima calidad | 208 MB |
| `sam2enc` + `sam2dec` | Selección por toque (SAM 2.1 tiny) | 53 + 21 MB |
| `uvdoc` | Alisar hojas onduladas | 31 MB |

## Arquitectura y entrenamiento

No es un modelo entrenado por el autor, sino un conjunto de modelos de terceros reempaquetados y exportados a ONNX para su uso en Android. BiRefNet proviene del proyecto BiRefNet de ZhengPeng7 (variante lite, exportada a 768 px con `birefnet/export_birefnet.py`); SAM 2.1 tiny se usa en la clásica separación encoder/decoder; MI-GAN y LaMa son modelos conocidos de inpainting; y UVDoc, del proyecto de TangyMagne, produce una malla de aplanado que se aplica posteriormente sobre la foto a resolución completa.

No hay detalles en la model card sobre datasets, número de tokens, RLHF/DPO, tokenizadores o innovaciones propias de entrenamiento. El valor técnico diferencial está en el pipeline de distribución: exportación a ONNX, verificación por SHA-256 antes de la carga, descarga por partes para modelos grandes (`birefnet` y `lama`) y control de versión para invalidar caché en el dispositivo. Los modelos requieren ONNX Runtime 1.26 o superior.

## Capacidades

- Eliminación de fondo de máxima calidad (pelo, mallas, bordes finos) con `birefnet` (768 px) y `birefnet1024` (1024 px).
- Inpainting / borrador mágico: modo rápido para objetos pequeños (`migan`) y modo de máxima calidad para zonas grandes (`lama`).
- Segmentación interactiva por toque: SAM 2.1 tiny con encoder y decoder separados (`sam2enc` + `sam2dec`).
- Rectificación de perspectiva de documentos: `uvdoc` genera una malla de aplanado aplicable a la fotografía original a resolución completa.
- Ejecución 100 % local en dispositivo con ONNX Runtime 1.26+; sin inferencia en servidor.
- Integración con el patrón `ModelStore.kt` para Android: descarga, verificación SHA-256, caché local y borrado.
- Distribución fragmentada (`birefnet`, `lama`) para modelos de mayor tamaño.
- Catálogo `modelos.json` con versión, tamaño, huella y licencia para control de actualizaciones.
- No soporta texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Edición de fotos en apps Android: eliminación de fondo en retratos y productos con `birefnet` o `birefnet1024`, manteniendo matices de pelo y bordes finos sin salir del dispositivo.
- Limpieza de imágenes en galería o edición rápida: retirada de objetos pequeños con `migan` (28 MB, baja latencia) y de zonas extensas o de alta exigencia con `lama` (208 MB).
- Escaneo de documentos: uso de `uvdoc` para corregir hojas onduladas, arrugadas o curvas antes de aplicar OCR o exportación a PDF en apps tipo Documenta.
- Selección interactiva en interfaz de usuario: `sam2enc` + `sam2dec` permiten al usuario tocar un objeto para obtener una máscara precisa, útil en herramientas de recorte y edición manual.
- Recorte de producto para comercio electrónico: combinación de `birefnet1024` para el recorte y `lama` para rellenar huecos o sombras residuales en la imagen resultante.
- Preprocesado de imágenes para OCR en Android: rectificación del folio con `uvdoc` seguida de procesamiento OCR, todo con descarga inicial de unos pocos MB y sin subir el documento a la nube.
- Aplicaciones de accesibilidad o vision asistida: segmentación local de objetos con SAM 2.1 tiny para detectar regiones de interés mediante toques del usuario.
- Reducción de tamaño de APK: distribución bajo demanda vía Hugging Face (un archivo por modelo, sin particiones) evita empaquetar 0,7 GB en cada aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: los modelos están pensados para ejecutarse en Android con ONNX Runtime 1.26+, presumiblemente en CPU, GPU o NPU del teléfono; el autor no indica aceleración concreta.
- VRAM/RAM estimada: no disponible de forma explícita; como referencia, los tamaños de archivo son 28 MB (`migan`), 31 MB (`uvdoc`), 53 + 21 MB (`sam2`), 173 MB (`birefnet` / `birefnet1024`) y 208 MB (`lama`). Se debe sumar el pico de memoria de activaciones durante la inferencia, sensiblemente superior al peso del archivo.
- `birefnet1024` consume, según la model card, aproximadamente el doble de tiempo y memoria que `birefnet` a 768 px.
- GPU de escritorio recomendadas: no disponible; los modelos son pequeños y caben en GPUs consumer (por ejemplo, RTX 3050 o superiores) si se desea ejecutarlos en servidor con ONNX Runtime.
- Despliegue: ONNX Runtime (Android, Windows, Linux), con exportaciones para CPU/GPU. No se indica soporte nativo de vLLM, llama.cpp, Ollama o TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles en la model card. Como orientación, el autor indica que `birefnet1024` tarda el doble que `birefnet`.

## Comparativa con modelos similares

| Modelo | Categoría | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Torogoz · Modelos | Suite ONNX de visión para Android | 0,7 GB total; 28-208 MB por componente | no aplica | no documentado | MIXTA (MIT y Apache 2.0) | Hugging Face (kevinporsv/torogoz-modelos) |
| BiRefNet original | Segmentación saliente | no disponible en la información | no aplica | no disponible en la información | MIT | GitHub ZhengPeng7/BiRefNet |
| SAM 2.1 | Segmentación interactiva | variantes tiny / pequeño / etc. | no aplica | no disponible en la información | Apache 2.0 | GitHub facebookresearch/sam2 |
| UVDoc | Rectificación documental | no disponible en la información | no aplica | no disponible en la información | MIT | GitHub tangymagne/UVDoc |
| MI-GAN | Inpainting | no disponible en la información | no aplica | no disponible en la información | MIT | GitHub/PyTorch (MI-GAN) |
| LaMa | Inpainting | no disponible en la información | no aplica | no disponible en la información | Apache 2.0 | GitHub/Sberbank AI |

La comparativa directa más relevante es con los proyectos originales de los que proviene cada componente; Torogoz no introduce nuevos pesos, sino que exporta y empaqueta estas utilidades a ONNX para uso móvil.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en Hugging Face en el momento de la ficha; sin evidencia pública de pruebas comunitarias.
- No hay model card de los modelos base incluida en este repositorio; la información de rendimiento y entrenamiento debe consultarse en los proyectos originales.
- La licencia global del repo no está declarada; las licencias individuales son MIT y Apache 2.0, por lo que el uso comercial está permitido siempre que se respeten los avisos de cada modelo (incluidos los archivos `LICENSE.txt` de `birefnet` y `uvdoc`).
- Requiere ONNX Runtime 1.26 o superior; versiones antiguas no funcionarán.
- Los modelos `birefnet` y `lama` están partidos en varios archivos en el repo original; es necesario descargar y unir todas las partes y verificar el SHA-256 antes de ejecutarlos.
- Es un catálogo de modelos de visión; no es un modelo de lenguaje ni soporta tareas generativas de texto.
- No se documentan sesgos concretos, pero los modelos heredados (BiRefNet, SAM, MI-GAN, LaMa, UVDoc) pueden presentar los sesgos propios de sus datasets de entrenamiento.
- Riesgo de fallos en imágenes fuera de distribución (iluminación extrema, documentos muy dañados) no cuantificado.
- El tamaño del repositorio es 0,7 GB; las apps deben gestionar la descarga y la caché local, ya que Android no permite compartir archivos privados entre aplicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/kevinporsv/torogoz-modelos
- BiRefNet (proyecto original): https://github.com/ZhengPeng7/BiRefNet
- SAM 2 (Meta, no enlazado en la model card pero referenciado por `sam2enc` / `sam2dec`): https://github.com/facebookresearch/sam2
- UVDoc (proyecto original): https://github.com/tanguymagne/UVDoc
- MI-GAN: no se incluye enlace explícito en la model card; se recomienda consultar el proyecto original citado en el README.
- LaMa: no se incluye enlace explícito en la model card; se recomienda consultar el proyecto original citado en el README.
