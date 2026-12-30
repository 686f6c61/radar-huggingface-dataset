# mlboydaisuke/Idol-iPhone-LiteRT

## Resumen

Idol-iPhone-LiteRT es un paquete de artefactos LiteRT/TFLite para iOS que convierte una sola fotografía de un objeto en una representación 3D compuesta por 65.536 gaussianas (Gaussian Splatting). Lo publica el usuario mlboydaisuke y es una cuantización/adaptación de speridlabs/idol, incorporando los pesos de Idol Turbo de akhaliq, el codificador VAE de FLUX.2 (Black Forest Labs) y el codificador DINOv3 ViT-H+ de Meta.

No se trata de un modelo de lenguaje, sino de un pipeline de image-to-3D pensado para inferencia totalmente en el dispositivo (on-device) en iPhone, con un requisito declarado de 8 GB de memoria o más y ejecución en GPU. El repositorio ocupa 3,2 GB y sus piezas son las que descarga la aplicación Paper Pear, por lo que el modelo ¿funciona como recurso descargable de una app, no como librería de servidor.

Su interés práctico está en que empaqueta el proceso de reconstrucción 3D en formato LiteRT para Swift, lo que permite a apps iOS generar objetos 3D a partir de una foto sin enviar imágenes a la nube. Está restringido a objetos únicos completamente contenidos en la imagen, no a escenas o habitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline image-to-3D de Gaussian Splatting (65.536 gaussianas de salida) con codificadores VAE (FLUX.2) y DINOv3 ViT-H+; empaquetado en LiteRT/TFLite con ejecución en GPU |
| Parametros totales | No disponible (el repo es de 3,2 GB en pesos de coma flotante de 16 bits) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entrada de una sola imagen) |
| Tipos de cuantizacion | No disponible (las piezas se distribuyen en half floats para GPU) |
| Idiomas soportados | No disponible (la salida es 3D, no texto) |
| Licencia | Per-part (otra licencia): Idol/Idol Turbo Apache 2.0, FLUX.2 VAE Apache 2.0, DINOv3 License de Meta |
| Formato de pesos | LiteRT/TFLite (`.tflite`), con artefactos auxiliares como `oct` y `gs_*`; salida exportable en PLY |

## Arquitectura y entrenamiento

El modelo es una cadena de codificadores y un generador de gaussianas. La entrada es un recorte del objeto (cutout) obtenido de una fotografía; el pipeline usa un codificador VAE de FLUX.2 y un codificador visual DINOv3 ViT-H+ para extraer características de la imagen, y a partir de ellas genera una nube de 65.536 gaussianas 3D. Los archivos se nombran por su función: `den_*` (denoiser o red generadora), `oct` (estructura octree de gaussianas) y `gs_*` (parámetros de Gaussian Splatting).

Los pesos proceden de dos fuentes: Idol de Speridlabs junto con los pesos de Idol Turbo de akhaliq, más los codificadores de terceros (FLUX.2 VAE de Black Forest Labs y DINOv3 ViT-H+ de Meta). La publicación no documenta el dataset de entrenamiento, el número de tokens ni si hubo fases de refuerzo como RLHF o DPO; al ser un modelo perceptual de reconstrucción 3D, estas fases no son aplicables en el sentido habitual. Tampoco se detalla el proceso de conversión a LiteRT ni qué quirófanos de cuantización se aplicaron.

## Capacidades

- Image-to-3D: convierte una fotografía de un objeto en una representación 3D de 65.536 gaussianas exportable a PLY.
- Generación parametrizada por semilla (`seed`), lo que permite reproducir o variar el resultado.
- Ejecución en GPU mediante LiteRT/TFLite en iOS, con inferencia en el dispositivo.
- Integración con código Swift a través del paquete `Idol3D` (clase `Generator`, `LiveGraphs`, `compileGraph`) y eventos asíncronos con notificación de finalización.
- Uso sistemático de recortes: acepta el objeto ya recortado de la foto (`cutout`).
- Entrada de silicona sujeta a un objeto único completamente visible; no cubre escenas, habitaciones, personas ni cristal en pruebas declaradas.
- Multi-turno, tool calling, agentes, visión general y razonamiento textual: no aplicables, es un modelo de reconstrucción 3D.

## Casos de uso

- Catálogos de e-commerce en móvil: el modelo genera una malla/nube gaussiana PLY a partir de la foto de un producto, lo que permite a una app iOS mostrar vista previa 3D sin subir la imagen a un servidor, adecuado gracias a la ejecución on-device.
- Escaneo de objetos en apps de inventario: capturar una foto de un objeto de almacén y obtener una representación 3D local para inspección o conteo, aprovechando el requisito de objeto único y completamente visible.
- Realidad aumentada en educación: los desarrolladores pueden reproducir el PLY generado para visualizar artefactos o maquetas en AR dentro de la misma app, sin dependencia de backend.
- Archivado digital de colecciones: fotografiar piezas de coleccionismo o arqueológicas y generar un modelo 3D para registro, con la limitación de que el objeto debe encajar en una sola foto y no ser cristal ni persona.
- Prototipado creativo en Paper Pear: el paquete es el recurso que descarga la app, así que sirve directamente para generar objetos 3D decorativos a partir de fotos recogidas por el usuario.
- Pruebas de accesibilidad de herramientas 3D central: paquete para desarrolladores que quieran integrar generación 3D en sus propios clientes Swift y probar pipelines de LiteRT en dispositivos con 8 GB o más de memoria.
- Flujos híbridos iOS/Android o Python: para entornos no Apple se recomienda la versión de litert-community/Idol, lo que permite mantener un mismo pipeline de image-to-3D entre plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria declarada por el autor: iPhone con 8 GB de memoria o más.
- GPU: ejecución en GPU mediante LiteRT/TFLite para iOS; no se detallan modelos de iPhone concretos soportados.
- Tamaño de descarga: 3,2 GB de pesos en half floats.
- Cabe en dispositivos Apple con al menos 8 GB de RAM; no se especifica compatibilidad con GPUs de escritorio ni con Android con esta publicación (se remite a litert-community/Idol para Android y Python).
- Despliegue: mediante el paquete Swift `Idol3D` o compilando la app Paper Pear; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo 3D TFLite y no un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño/distribución | Entrada/salida | Licencia | Plataforma |
|---|---|---|---|---|---|
| mlboydaisuke/Idol-iPhone-LiteRT | Image-to-3D LiteRT (Gaussian Splatting) | 3,2 GB en repo; 65.536 gaussianas | Una foto → PLY | Per-part (Apache 2.0 + DINOv3 License) | iOS (GPU, ≥8 GB) |
| litert-community/Idol | Adaptación LiteRT de Idol | No disponible | Imagen → 3D | No disponible en la información | Android y Python |
| speridlabs/idol (modelo base) | Image-to-3D | No disponible | Imagen → 3D | Apache 2.0 | No especificada |
| speridlabs/idol-turbo (pesos) | Image-to-3D | No disponible | Imagen → 3D | Apache 2.0 | No especificada |

No hay datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Diseñado para objetos únicos completamente dentro de la foto; no es adecuado para habitaciones o escenas completas.
- Personas y cristal no fueron probados según la model card; no se garantiza calidad en esos casos.
- Requisito de 8 GB de memoria o más; dispositivos inferiores quedan fuera.
- Licencia per-part: las piezas de DINOv3 están sujetas a la DINOv3 License de Meta, con condiciones propias; hay que revisar `LICENSES.md` antes de uso comercial.
- No se detallan sesgos, riesgo de alucinación ni limitaciones multilingües porque la salida no es textual; aun así, la reconstrucción 3D puede ser inexacta con oclusiones, reflejos o iluminación compleja no documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario escaso y poca validación externa.
- No se documentan tipos de cuantización ni proceso de conversión; la reproducibilidad exacta de los pesos no está descrita.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Idol-iPhone-LiteRT
- Licencias por partes: https://huggingface.co/mlboydaisuke/Idol-iPhone-LiteRT/blob/main/LICENSES.md
- Licencia DINOv3: https://huggingface.co/mlboydaisuke/Idol-iPhone-LiteRT/blob/main/LICENSE-DINOv3.md
- Aplicación Paper Pear: https://github.com/john-rocky/paper-pear
- Modelo base Idol: https://huggingface.co/speridlabs/idol
- Pesos Idol Turbo: https://huggingface.co/speridlabs/idol-turbo
- Adaptación para Android y Python: https://huggingface.co/litert-community/Idol
