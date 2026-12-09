# dh-unibe/kraken-medieval-german-v2

## Resumen

kraken-medieval-german-v2 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por dh-unibe (Digital Humanities de la Universidad de Berna) para la librería kraken. No es un modelo de lenguaje: es un reconocedor línea a línea que, dado un recorte de línea de un manuscrito o impreso antiguo, devuelve su transcripción graphemática. Está afinado a partir de CATMuS Medieval, un modelo kraken para manuscritos medievales en francés antiguo y medio, latín, español e italiano.

El modelo se entrena sobre cuatro corpus del proyecto bernés: los *Rats- und Richtebücher* (siglos XV-XVI), el corpus de autores de la correspondencia de Heinrich Bullinger, los cartularios de Königsfelden posteriores a 1500 y los archivos del *Archiv für Agrargeschichte* (AEB, siglos XIV-XVII). El objetivo es la digitalización masiva de fondos manuscritos centroeuropeos con un pipeline clásico de segmentación (blla) más reconocimiento, en lugar de un VLM de página completa.

La relevancia actual es doble: por un lado, ofrece pesos abiertos con licencia MIT para HTR histórica, un nicho donde predominan modelos propietarios o de acceso restringido; por otro, la model card documenta con inusual transparencia un error de registro del modelo base (un identificador equivocado que describía alemán moderno temprano en escritura Kurrent cuando el DOI real corresponde a CATMuS Medieval), corregido en el registro del servicio de entrenamiento en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | kraken HTR (red neuronal de reconocimiento de línea sobre segmentación blla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: imagen de línea; sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos kraken/CoreML; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible en la model card; por el corpus de entrenamiento, alemán histórico (siglos XIV-XVII) y latín |
| Licencia | MIT |
| Formato de pesos | kraken (repo de 0.0 GB; también etiquetado coreml) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de kraken: un reconocedor de secuencia sobre recortes de línea, alimentado por la segmentación de línea base (`blla`) que kraken aplica a la imagen de página completa. El modelo nunca ve una página entera como una sola entrada; procesa una línea cada vez. Esto lo diferencia de los fine-tunes de VLM del mismo proyecto (por ejemplo `qwen3vl-german-xix-v2`), donde la página se devuelve fragmentada y se fuerza una llamada por línea.

El ajuste fino parte de CATMuS Medieval (Pinche y Clérice, 2025; DOI 10.5281/zenodo.15030337), un modelo kraken para manuscritos medievales en francés antiguo y medio, latín, español e italiano con transcripciones graphemáticas. Los datos de entrenamiento provienen de cuatro datasets de dh-unibe, con proyectos nominales por volumen y autor; la evaluación se hizo sobre una partición a nivel de página con `partition=0.9` y `seed=42`, de modo que ninguna página aporta líneas a ambos lados. Los pesos publicados corresponden al mejor checkpoint de validación, no a la última época. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni fases de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito histórico línea a línea sobre imágenes de página o de línea.
- Transcripción graphemática (no normalizada) de manuscritos alemanes de los siglos XIV-XVII y de textos latinos presentes en los corpus.
- Segmentación de línea integrada mediante `blla` de kraken cuando se le pasa la página completa.
- Acepta tanto imágenes de página como polígonos o recortes de línea ya preparados.
- Salida de texto plano por línea, apta para pipelines de digitalización masiva.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo *thinking*: no es un modelo generativo de propósito general.
- No dispone de capacidades de visión general (descripción de imágenes, VQA) ni de audio.

## Casos de uso

- Digitalización masiva de libros de actas municipales: los *Rats- und Richtebücher* de los siglos XV-XVI son el núcleo del corpus de entrenamiento, por lo que el modelo está ajustado a su mano y sus abreviaturas; se puede procesar un fondo completo pasando páginas a kraken con segmentación blla.
- Correspondencia de la Reforma: el corpus Bullinger cubre decenas de autores del siglo XVI; el modelo sirve para transcribir cartas autógrafas y generar texto buscable sobre el que aplicar búsqueda léxica o indexación.
- Cartularios monásticos posteriores a 1500: los documentos de Königsfelden permiten usar el modelo para extraer texto de diplomas y registros de derechos con estructura repetitiva.
- Archivos agrarios (AEB, siglos XIV-XVII): útil para transcribir series documentales homogéneas donde la variabilidad de mano es limitada y el volumen justifica un pipeline automático con revisión posterior.
- Investigación en humanidades digitales: generación de transcripciones de trabajo para análisis de frecuencias, onomástica o lingüística histórica, aceptando el coste de corrección manual que implica un CER del 21 %.
- Preanotación para transcripción asistida: el texto producido puede servir como borrador inicial en herramientas de anotación, reduciendo el trabajo de tecleado antes de la revisión filológica.
- Segmentación y reconocimiento en lote con kraken: integrable en scripts de línea de comandos o servicios de inferencia (el propio proyecto `serving-atr-inference`) para procesar carpetas de escaneos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER | 21,31 % |
| WER | 59,70 % |
| Muestras evaluadas | no disponible |
| Caracteres evaluados | 882.255 |
| Errores de caracter | 188.022 |

Los resultados se midieron sobre la partición de validación propia de esta ejecución (nivel de página, con semilla), no sobre un benchmark compartido, y no son transferibles a otro corpus. No se han publicado resultados comparativos con otros modelos HTR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los modelos kraken son ligeros y suelen ejecutarse en CPU, pero no se documenta el consumo concreto.
- GPU recomendadas: no disponible. kraken puede ejecutarse en CPU y en GPU consumer; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: previsiblemente sí (el repo ocupa 0.0 GB y la librería kraken está pensada para equipos modestos), aunque no se confirma en la documentación.
- Opciones de despliegue: librería kraken (CLI y API Python), servicio `serving-atr-inference` del mismo proyecto; existe etiqueta coreml, lo que sugiere conversión para Apple Silicon, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-medieval-german-v2 | kraken HTR | CATMuS Medieval | 21,31 % (validación propia) | MIT | Hugging Face |
| CATMuS Medieval | kraken HTR | — | no disponible | no disponible | Zenodo (DOI 10.5281/zenodo.15030337) |
| qwen3vl-german-xix-v2 | VLM afinado | Qwen3-VL | no disponible | no disponible | Hugging Face (dh-unibe) |

La comparación directa con CATMuS Medieval no es posible con los datos disponibles: este modelo parte de él y lo especializa en un corpus bernés concreto, pero no se publican métricas del base en el mismo conjunto de validación. Frente al enfoque VLM del mismo proyecto, la diferencia es operativa: kraken segmenta y reconoce línea a línea, mientras que el VLM recibe la página y devuelve fragmentos, lo que obliga a una llamada por línea.

## Limitaciones y advertencias

- El CER del 21,31 % y el WER del 59,70 % son altos para producción sin revisión humana; el WER indica que más de la mitad de las palabras contienen al menos un error.
- La métrica procede de la validación propia del run y no es comparable con resultados de benchmarks públicos ni transferible a otros corpus.
- El modelo está especializado en los fondos berneses de entrenamiento; su rendimiento en otras manos, regiones o tradiciones escriturarias no está documentado.
- La model card advierte de un error histórico en el identificador del modelo base: el nombre `kraken-early_modern_german` era incorrecto y correspondía a CATMuS Medieval. Conviene verificar la procedencia al citar el modelo.
- No se documentan sesgos, pero al tratarse de transcripción graphemática de textos históricos puede reproducir convenciones ortográficas y abreviaturas de la época sin normalizar.
- Riesgo de alucinación en el sentido de lecturas plausibles pero erróneas en pasajes dañados o abreviados; no hay mecanismo de confianza documentado.
- Licencia MIT: permite uso comercial, pero el usuario debe evaluar la licencia de los corpus de entrenamiento subyacentes si redistribuye derivados.
- No apto para OCR de impresos modernos ni para texto no histórico; no es un modelo de lenguaje y no responde a instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dh-unibe/kraken-medieval-german-v2
- Modelo base CATMuS Medieval (DOI): https://doi.org/10.5281/zenodo.15030337
- Servicio de entrenamiento `serving-atr-inference`: https://github.com/thodel/serving-atr-inference
- Issue de corrección del registro del modelo base: https://github.com/thodel/serving-atr-inference/issues/101
- Pull request de corrección: https://github.com/thodel/serving-atr-inference/pull/198
- Issue sobre fragmentación de página en VLM: https://github.com/thodel/serving-atr-inference/issues/165
- Dataset Rats- und Richtebücher: https://huggingface.co/datasets/dh-unibe/image-text_rats-und-richtebuecher_xv-xvi
- Dataset Bullinger autores: https://huggingface.co/datasets/dh-unibe/image-text_bullinger-autoren
- Dataset Königsfelden: https://huggingface.co/datasets/dh-unibe/image-text_koenigsfelden-charters-post-1500
- Dataset AEB: https://huggingface.co/datasets/dh-unibe/image-text_aaeb-xiv-xvii
- VLM comparable del mismo proyecto: https://hf.co/dh-unibe/qwen3vl-german-xix-v2
