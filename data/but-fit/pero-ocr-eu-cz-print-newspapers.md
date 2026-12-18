# BUT-FIT/pero-ocr-eu-cz-print-newspapers

## Resumen

PERO OCR European print, Czech newspapers es un pipeline completo de reconocimiento óptico de caracteres (OCR) desarrollado por el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology) dentro del proyecto PERO OCR. El paquete incluye dos redes: un modelo de análisis de layout (ParseNet) que detecta regiones de texto, líneas y líneas base en una página, y un modelo de OCR basado en CTC que transcribe cada línea recortada a texto. Está especializado en periódicos checos de baja calidad digitalizados desde microfilm, aunque lee bien la mayoría de documentos impresos en alfabeto latino y en la mayoría de lenguas europeas.

La relevancia de esta ficha radica en que se trata de una reempaquetado reproducible del release público `pero_eu_cz_print_newspapers_2022-09-26`, con los pesos idénticos byte a byte al release original pero con correcciones de portabilidad: los ficheros TorchScript ya no llevan el dispositivo de exportación incrustado (`cuda:0` o `cpu`), de modo que un único fichero funciona en CPU y en cualquier GPU. El modelo OCR tiene unos 17 M de parámetros y 511 clases de salida (latino con diacríticos europeos, cirílico, griego, puntuación y dígitos); el modelo de layout tiene unos 32 M de parámetros. El repositorio ocupa 0,3 GB y se distribuye bajo licencia BSD 3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: layout con ResNet-34 + decoder MAnet (ParseNet) y OCR con backbone convolucional VGG (inicializado con ImageNet) + LSTM bidireccional multi-escala entrenado con CTC |
| Parametros totales | Aproximadamente 49 M en conjunto: ~32 M (layout) + ~17 M (OCR) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto por líneas; la altura de línea de entrada es de 40 px) |
| Tipos de cuantizacion | No disponible (pesos TorchScript en precisión de entrenamiento) |
| Idiomas soportados | Checo (`cs`) declarado; el modelo OCR cubre alfabeto latino con diacríticos europeos, cirílico y griego, y lee la mayoría de lenguas europeas |
| Licencia | BSD 3-Clause |
| Formato de pesos | TorchScript (`model.pt`, `model.pt.cpu`, `layout.pt`, `layout.pt.cpu`) más `config.ini` y `ocr_engine.json` |

## Arquitectura y entrenamiento

El pipeline consta de dos redes independientes. El modelo de layout es una ParseNet con encoder ResNet-34 y decoder MAnet, de unos 32 M de parámetros, que predice líneas base, alturas de texto y bordes de región; a partir de esas predicciones pero-ocr construye las regiones y las líneas, y ordena las regiones en orden de lectura mediante reglas, sin red neuronal. El modelo de OCR es una red convolucional con backbone VGG inicializado con pesos de ImageNet, seguida de una LSTM bidireccional multi-escala y entrenada con pérdida CTC; tiene unos 17 M de parámetros y 511 salidas que cubren latino con diacríticos europeos, cirílico, griego, puntuación y dígitos. La altura de línea configurada es de 40 px y el `LINE_SCALE` es 1,25, el valor que indica el `ocr_engine.json` del modelo OCR.

No se dispone de información sobre el número de tokens, la composición exacta del dataset de entrenamiento ni sobre si se aplicó RLHF o DPO (no aplica en un modelo OCR). La especialización declarada es en periódicos checos de baja calidad digitalizados desde microfilm, aunque el modelo lee la mayoría de documentos impresos en alfabeto latino y la mayoría de lenguas europeas. El modelo de layout maneja tanto páginas impresas como manuscritas. Los pesos son los del release público `pero_eu_cz_print_newspapers_2022-09-26`, byte a byte; los cambios respecto al release son únicamente de empaquetado y configuración (dispositivo dinámico en los TorchScript, renombrado de ficheros y `LINE_SCALE = 1.25` en lugar de 1,0).

## Capacidades

- Detección de regiones de texto, líneas y líneas base en páginas escaneadas mediante el modelo de layout ParseNet.
- Ordenación de regiones en orden de lectura mediante reglas deterministas.
- Transcripción OCR de líneas de texto impreso con salida de 511 clases (latino con diacríticos europeos, cirílico, griego, puntuación y dígitos).
- Soporte de documentos históricos y periódicos de baja calidad digitalizados desde microfilm.
- Manejo de páginas impresas y manuscritas en el modelo de layout.
- Salida en XML de página y en formato ALTO mediante la herramienta `parse-folder` de pero-ocr.
- Capacidades multilingües: checo declarado y lectura de la mayoría de lenguas europeas en alfabeto latino, además de cirílico y griego en el repertorio de caracteres.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de imagen a texto, no un LLM generativo).
- No dispone de modo de pensamiento ni capacidades de audio o visión general más allá del OCR.

## Casos de uso

- Digitalización masiva de hemerotecas: el pipeline procesa páginas de periódicos checos digitalizados desde microfilm, detecta regiones y líneas con ParseNet y transcribe cada línea con el modelo CTC, generando XML de página y ALTO para su ingesta en repositorios digitales.
- Extracción de texto en archivos históricos: para fondos con tipografía impresa antigua y calidad irregular, el modelo está especializado en ese dominio y produce texto con caracteres históricos y ligaduras tal como aparecen, sin normalizar.
- Integración en pipelines de preservación digital: la salida ALTO permite indexar y buscar en colecciones de prensa histórica, y el uso de `parse-folder` con `config.ini` facilita la ejecución por lotes sobre carpetas de imágenes.
- Procesamiento de documentos europeos multilingües: gracias a las 511 clases de salida (latino con diacríticos, cirílico y griego), el modelo OCR puede transcribir documentos impresos en la mayoría de lenguas europeas, no solo checo.
- Flujo con detección de líneas externa: el modelo es utilizado por MetaKat, que ejecuta su OCR sobre líneas de texto ya detectadas por otro sistema, lo que permite sustituir la etapa de layout cuando se dispone de una segmentación propia.
- Despliegue en entornos sin GPU: al haberse eliminado el dispositivo incrustado en los TorchScript, un único fichero `model.pt` funciona en CPU y en cualquier GPU, lo que simplifica el despliegue en servidores heterogéneos y en máquinas sin acelerador.
- Evaluación y reproducción de resultados: al ser los pesos idénticos byte a byte al release público y producir logits bit-idénticos en `cuda:0` y en CPU, el repositorio sirve para reproducir experimentos y comparar salidas frente al release original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~49 M de parámetros en conjunto (32 M de layout + 17 M de OCR) en TorchScript, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 4090, RTX 3090 y gamas inferiores; el release original fallaba en GPUs distintas de la primera porque el dispositivo `cuda:0` estaba incrustado en el TorchScript, problema corregido en este repositorio.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de ambos modelos.
- Opciones de despliegue: pero-ocr 0.8.0 o superior con `parse-folder -c <model_dir>/config.ini -i <images> --output-xml-path <page_xml> --output-alto-path <alto>`; selección de dispositivo con `--device gpu --gpu-id 0` o `--device cpu` en 0.8.0, y `--device cuda:0` o `--device cpu` en versiones posteriores. También se usa desde MetaKat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/pero-ocr-eu-cz-print-newspapers | ~49 M (32 M layout + 17 M OCR) | No aplica (imagen a texto por líneas, 40 px de altura) | No disponible | BSD 3-Clause | Hugging Face y release público `pero_eu_cz_print_newspapers_2022-09-26` |
| Release original `pero_eu_cz_print_newspapers_2022-09-26` | ~49 M | No aplica | No disponible | BSD 3-Clause | Descarga desde Nextcloud de BUT-FIT |
| Otros modelos PERO OCR de BUT-FIT | No disponible | No aplica | No disponible | BSD 3-Clause | Repositorio pero-ocr y Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos OCR alternativos en la información proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto PERO OCR.

## Limitaciones y advertencias

- Solo texto impreso: no reconoce escritura manuscrita ni fuentes Fraktur (blackletter), pese a que el modelo de layout sí maneja páginas manuscritas.
- No puede escribir las vocales alemanas antiguas con una e pequeña encima (`aͤ oͤ uͤ`), por lo que la impresión alemana antigua se lee, como mucho, con ortografía modernizada.
- El texto de salida no está normalizado: escribe lo que ve, incluidos caracteres históricos y ligaduras.
- Los ficheros GPU y CPU del modelo de layout son dos exportaciones de la misma red y sus resultados pueden diferir ligeramente.
- El modelo OCR está especializado en periódicos checos de baja calidad digitalizados desde microfilm; su rendimiento en otros dominios o calidades no está documentado en la información disponible.
- Restricciones de licencia: BSD 3-Clause permite uso comercial con atribución y sin endoso; deben conservarse el aviso de copyright y la cláusula de no endoso.
- No se han publicado resultados de benchmarks que permitan estimar la precisión esperada en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/pero-ocr-eu-cz-print-newspapers
- Repositorio pero-ocr: https://github.com/DCGM/pero-ocr
- Descarga del release público `pero_eu_cz_print_newspapers_2022-09-26`: https://nextcloud.fit.vutbr.cz/s/NtAbHTNkZFpapdJ
- MetaKat (consumidor del modelo): https://github.com/DCGM/MetaKat
