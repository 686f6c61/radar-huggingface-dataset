# alivecat/mirage-mnn-standard

## Resumen

Mirage MNN Standard es una conversión del modelo Mirage de Cactus-Compute a grafos MNN estándar, publicada por el usuario alivecat. Mirage es un modelo multimodal orientado a visión y OCR que combina segmentación de objetos, detección de cajas, lectura de texto y extracción de campos estructurados a partir de imágenes, todo ejecutándose en local sin conexión. Esta edición empaqueta seis grafos MNN independientes junto con tablas de búsqueda, tokenizador y un script de inferencia en Python, con el objetivo de que funcione con el paquete oficial de MNN sin compilaciones personalizadas ni plugins nativos.

El paquete pesa 209,51 MiB en datos de modelo antes de la compresión ZIP (el repositorio ocupa 0,1 GB) y está pensado para inferencia en CPU con MNN 3.6.x. La conversión expande los pesos cuantizados del modelo original a operadores MNN estándar, lo que prioriza la compatibilidad sobre la eficiencia de almacenamiento. El contexto del decodificador es de 1.536 tokens y el lector OCR cubre letras latinas, dígitos y algunos símbolos seleccionados.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de visión-lenguaje pequeño en entornos sin GPU y sin infraestructura de servidores de inferencia, a costa de una pérdida de precisión heredada de la cuantización original y de un alcance funcional acotado a tareas de percepción y extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal con grafos MNN separados: codificador visual, memoria espacial, atención cruzada, decodificador autorregresivo, cabecera de máscaras y OCR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.536 tokens en el decodificador |
| Tipos de cuantizacion | Pesos originales cuantizados (la conversión expande los pesos empaquetados a operadores MNN estándar); no se detallan esquemas adicionales |
| Idiomas soportados | no disponible; el lector OCR cubre letras latinas, dígitos y símbolos seleccionados |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`.mnn`), más `lookups.npz`, `runtime_metadata.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura se distribuye en seis grafos MNN con responsabilidades separadas: `mirage-vision-generic.mnn` codifica un lienzo de 512 × 512 con relleno y propone regiones; `mirage-memory-generic.mnn` combina características espaciales y ranuras de región; `mirage-cross-a8.mnn` prepara claves y valores de atención cruzada; `decoder.mnn` ejecuta un paso de decodificación manteniendo un contexto de 1.536 tokens; `mirage-mask-generic.mnn` predice máscaras de objeto; y `mirage-ocr.mnn` reconoce texto en recortes de línea. Las tablas de embeddings, el tokenizador y el alfabeto de reconocimiento se almacenan en `lookups.npz`, `runtime_metadata.json` y `config.json`.

La conversión a MNN expande los pesos de codebook empaquetados y expresa en el grafo la cuantización de activaciones, la atención y la normalización iterativa del modelo original. El autor advierte explícitamente de que expandir los pesos no recupera la precisión perdida en la cuantización original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base Cactus-Compute/mirage.

## Capacidades

- Lectura de texto (OCR) sobre imágenes, devolviendo líneas, cajas de texto y puntuaciones de propuesta de región.
- Detección de objetos con atributos de escena y cajas normalizadas en el rango 0-1000.
- Segmentación de objetos con contornos, descripciones, regiones, relaciones y texto reconocido.
- Extracción de campos definidos por el usuario mediante un esquema JSON con enumeraciones, enteros acotados y cadenas acotadas.
- Decodificación autorregresiva de escenas con máscaras en formato de longitudes de ejecución en orden por columnas.
- Ejecución totalmente offline una vez descargados los archivos y las dependencias.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe más allá del alfabeto latino del OCR.

## Casos de uso

- Digitalización de tarjetas y documentos impresos: el modo OCR extrae líneas y cajas de texto de imágenes de hasta 4096 píxeles en el lado mayor, con un tiempo observado de 0,53 s para una tarjeta de 640 × 384 y 9 líneas detectadas.
- Extracción de campos en formularios y tickets: con un esquema `form.json` que define enumeraciones y enteros acotados, el modelo devuelve valores estructurados; en la prueba del autor procesó una imagen de calle de 960 × 524 en 1,28 s con 2 campos.
- Inventario y catalogación de escenas: el modo boxes identifica objetos con cajas y atributos de escena, útil para anotación automática de imágenes en pipelines de datos; la prueba de referencia generó 6 objetos y 195 tokens en 2,54 s.
- Segmentación para edición o análisis: el modo scene produce máscaras bitmap, contornos, regiones y relaciones entre objetos, adecuado para tareas de comprensión espacial sin GPU.
- Procesamiento en dispositivos sin conexión: al ejecutarse con MNN en CPU y sin dependencias nativas personalizadas, encaja en entornos de borde o portátiles donde no hay GPU disponible.
- Automatización de pruebas de percepción: el script `mirage.py` y la API `predict()` permiten integrar la inferencia en scripts de validación que comparan salidas JSON de referencia.
- Preprocesado de datos para entrenamiento: la combinación de OCR, cajas y máscaras permite generar metadatos estructurados a partir de imágenes antes de pasarlas a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor incluye mediciones ilustrativas de una sola ejecución con MNN 3.6.2, desde la apertura de la imagen hasta la escritura del JSON, excluyendo el arranque del intérprete y la instalación de dependencias:

| Prueba | Entrada | Tiempo observado | Resultado |
|---|---|---:|---|
| OCR | Tarjeta impresa, 640 × 384 | 0,53 s | 9 líneas |
| Formulario | Calle, 960 × 524 | 1,28 s | 2 campos |
| Cajas | Misma calle | 2,54 s | 6 objetos, 195 tokens generados |
| Escena | Misma calle | 3,16 s | 6 objetos, 3 regiones, 2 relaciones |

## Requisitos de hardware

- Inferencia en CPU mediante el paquete oficial MNN (probado con MNN 3.6.0 y 3.6.2 y Python 3.13); no se requieren GPU.
- VRAM estimada: no aplica para la ruta CPU documentada; no se proporcionan requisitos de VRAM para aceleración por GPU.
- GPU recomendadas: no disponible; el autor solo valida la ruta CPU.
- Cabe en cualquier equipo de consumo con suficiente RAM para cargar 209,51 MiB de datos de modelo más el intérprete MNN.
- Opciones de despliegue: paquete MNN de Python con NumPy y Pillow, script `mirage.py` o la función `predict()`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 0,53 s y 3,16 s por imagen según la tarea en las mediciones del autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Cactus-Compute/mirage es la referencia directa, pero no se incluyen sus especificaciones ni las de alternativas de la misma categoría (visión-lenguaje pequeño para OCR y segmentación en dispositivo).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mirage MNN Standard (esta ficha) | no disponible | 1.536 tokens | Apache 2.0 | Hugging Face, paquete MNN |
| Cactus-Compute/mirage | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La expansión de pesos cuantizados a operadores MNN estándar no recupera la precisión perdida en la cuantización original del modelo base.
- El lector OCR solo cubre letras latinas, dígitos y símbolos seleccionados; no se documenta soporte para otros alfabetos ni idiomas.
- Las puntuaciones OCR miden propuestas de región, no exactitud ortográfica; el autor recomienda verificar las predicciones contra la imagen cuando la precisión sea crítica.
- El contexto del decodificador está limitado a 1.536 tokens, lo que restringe la complejidad de las escenas y el número de objetos descritos.
- El decodificador de campos solo admite enumeraciones, enteros acotados y cadenas acotadas; los valores nulos se preservan como desconocidos, distintos de cero.
- Las imágenes se redimensionan si superan 4096 píxeles en el lado mayor, lo que puede degradar la lectura de texto pequeño.
- El script sobrescribe el archivo de salida especificado; hay que elegir rutas distintas para conservar resultados.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base Cactus-Compute/mirage, que conviene verificar antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alivecat/mirage-mnn-standard
- Modelo base: https://huggingface.co/Cactus-Compute/mirage
- Descarga del ZIP v1.0.0: https://huggingface.co/alivecat/mirage-mnn-standard/resolve/bundle-v1.0.0/Mirage-MNN-v1.0.0.zip?download=true
- Archivos del modelo: https://huggingface.co/alivecat/mirage-mnn-standard/tree/v1.0.0/models
- Paquete MNN en PyPI: https://pypi.org/project/MNN/3.6.2/
