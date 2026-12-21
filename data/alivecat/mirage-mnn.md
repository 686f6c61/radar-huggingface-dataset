# alivecat/mirage-mnn

## Resumen

Mirage Compact for MNN es una edición empaquetada del modelo Mirage de Cactus Compute, redistribuida por el usuario alivecat y adaptada para su ejecución con el runtime MNN en dispositivos. El modelo original está orientado a tareas de visión por computador sobre imágenes: descripción de escenas, detección de objetos con cajas delimitadoras, generación de máscaras de instancia, reconocimiento de texto impreso (OCR) y extracción de campos estructurados a partir de formularios. La salida se entrega en formato JSON, lo que facilita su integración en pipelines de datos y aplicaciones móviles.

Esta edición concreta, denominada Compact, ocupa 26,64 MiB de datos de modelo empaquetados, frente a los 209,51 MiB de la edición Standard, lo que supone una reducción de almacenamiento de 7,86 veces. Ambas ediciones proceden de los mismos pesos cuantizados, y la expansión de la versión Standard no recupera precisión perdida. El modelo base es Cactus-Compute/mirage y la licencia es Apache 2.0.

La relevancia de esta ficha radica en que se trata de un modelo de visión y OCR diseñado para inferencia en el dispositivo (on-device), con un tamaño lo suficientemente reducido como para ejecutarse en entornos con recursos limitados, siempre que se disponga de un runtime compatible con grafos Zstandard, pesos de visión MZW y el decodificador incremental MDK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de visión y texto con decodificador incremental) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 1.536 tokens (decodificador incremental A8) |
| Tipos de cuantizacion | A8 (decodificador incremental); pesos empaquetados con Zstandard y codebooks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos MNN empaquetados (Zstandard), pesos de visión MZW, tablas de búsqueda NPZ |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Cactus-Compute/mirage en la documentación proporcionada. Lo que sí se indica es que el modelo emplea un decodificador incremental A8 con una ventana de contexto de 1.536 tokens, y que la edición Compact utiliza grafos comprimidos con Zstandard, pesos de visión en formato MZW y tablas de búsqueda (lookups.npz) para el decodificador. La edición Standard, por su parte, embebe los pesos de visión, expande los codebooks empaquetados y utiliza operadores MNN estándar para el decodificador.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del esquema de empaquetado y del decodificador incremental.

## Capacidades

- Descripción de escenas: genera descripciones textuales del contenido de una imagen.
- Detección de objetos: devuelve cajas delimitadoras (bounding boxes) con puntuaciones de confianza.
- Segmentación de instancias: produce máscaras de instancia, con soporte para formato bitmap y polígonos (contornos).
- OCR de texto impreso: reconoce líneas de texto impreso y devuelve la cadena junto con su caja delimitadora y puntuación.
- Extracción de campos estructurados: a partir de una definición de formulario (form.json), extrae valores nombrados y los devuelve en JSON, distinguiendo valores desconocidos (null) de cero.
- Salida estructurada en JSON: todas las modalidades devuelven resultados en JSON, lo que facilita su consumo programático.
- Ejecución offline: una vez instalados los archivos y dependencias, la inferencia se ejecuta sin conexión.
- Control de parámetros de generación: permite limitar max_tokens, max_objects y max_text_lines, así como seleccionar secciones (text, scene, objects) y campos de salida (bbox, score).

## Casos de uso

- Digitalización de documentos y formularios: el modelo puede extraer campos nombrados de una imagen de formulario mediante la opción `--form form.json`, devolviendo un JSON con los valores solicitados. Es adecuado para digitalizar formularios en papel en entornos sin conexión.
- OCR en aplicaciones móviles: con el modo `--mode ocr`, el modelo devuelve líneas de texto con sus cajas delimitadoras y puntuaciones, lo que permite integrar lectura de texto impreso en apps de escaneo de documentos.
- Etiquetado automático de imágenes para datasets: el modo de descripción de escena y detección de objetos permite generar anotaciones preliminares (cajas y descripciones) que luego pueden revisarse manualmente.
- Segmentación para edición de imágenes: la generación de máscaras de instancia en formato bitmap o polígonos permite aislar objetos para tareas de recorte, sustitución de fondo o edición selectiva.
- Análisis de escenas en dispositivos con recursos limitados: la edición Compact, con 26,64 MiB de datos de modelo, está pensada para despliegues on-device donde el almacenamiento y la memoria pico son restrictivos.
- Extracción de información en pipelines de datos: al devolver JSON estructurado, el modelo puede integrarse en flujos automatizados que procesan imágenes y alimentan bases de datos o sistemas de indexación.
- Verificación de presencia de objetos y conteo: la extracción de campos permite consultar propiedades como el número de personas (`form.n_people.value`) en una escena, útil en aplicaciones de aforo o inventario visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La documentación menciona únicamente una prueba funcional con una imagen de tarjeta incluida, que debe producir la salida `MIRAGE, OFFLINE, VISION, 12345`, sin acompañarla de métricas cuantitativas de precisión o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los datos de modelo empaquetados ocupan 26,64 MiB en la edición Compact y 209,51 MiB en la edición Standard (sin contar dependencias, scripts, ejemplos ni cachés opcionales).
- GPU recomendadas: no disponible. El modelo está orientado a ejecución on-device con el runtime MNN, no a GPU de centro de datos.
- Cabe en GPU consumer: no se indica; el enfoque es la inferencia en dispositivo con MNN.
- Opciones de despliegue: paquete oficial MNN (versión 3.6.2 citada en la documentación), junto con NumPy y Pillow para la edición Standard. La edición Compact requiere un runtime compatible con grafos Zstandard, pesos de visión MZW, decodificador incremental MDK y tablas de búsqueda; el paquete oficial MNN por sí solo no puede desempaquetarla.
- Latencia y throughput estimados: no disponible. La documentación afirma que la edición Compact ofrece generación de escena más rápida y menor memoria pico en la comparación realizada por el autor, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mirage Compact (esta ficha) | 26,64 MiB empaquetado | 1.536 tokens | Apache 2.0 | Hugging Face (alivecat/mirage-mnn) |
| Mirage Standard v1.0.0 | 209,51 MiB extraído | no disponible | Apache 2.0 | Hugging Face (alivecat/mirage-mnn-standard) |
| Cactus-Compute/mirage (base) | no disponible | no disponible | no disponible | Hugging Face (Cactus-Compute/mirage) |

La comparación se limita a las ediciones del mismo modelo base, ya que no se han identificado en la información proporcionada otros modelos comparables de la misma categoría (visión y OCR on-device con salida JSON).

## Limitaciones y advertencias

- La edición Compact requiere un runtime compatible específico (grafos Zstandard, pesos MZW, decodificador MDK y tablas de búsqueda). El paquete oficial MNN por sí solo no puede desempaquetarla, y el script de la edición Standard espera una disposición de archivos distinta.
- Renombrar un archivo empaquetado a `.mnn` no cambia su codificación; no es una vía válida para ejecutarlo con MNN estándar.
- La expansión de pesos de la edición Compact a la Standard no recupera precisión perdida por la cuantización.
- La ventana de contexto del decodificador incremental es de 1.536 tokens, lo que limita la longitud de las descripciones y extracciones generadas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y aviso de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 14 de diciembre de 2026; se trata de una redistribución reciente sin validación comunitaria documentada.
- La documentación advierte de que cada comando sobrescribe un archivo de resultado existente con el mismo nombre, lo que debe tenerse en cuenta en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alivecat/mirage-mnn
- Edición Standard: https://huggingface.co/alivecat/mirage-mnn-standard
- ZIP de la edición Standard v1.0.0: https://huggingface.co/alivecat/mirage-mnn-standard/resolve/bundle-v1.0.0/Mirage-MNN-v1.0.0.zip?download=true
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Paquete MNN en PyPI (versión 3.6.2): https://pypi.org/project/MNN/3.6.2/
- Directorio de artefactos de la edición Compact: https://huggingface.co/alivecat/mirage-mnn-compact/tree/main/artifacts
- Directorio Standard de la edición Compact: https://huggingface.co/alivecat/mirage-mnn-compact/tree/main/standard
