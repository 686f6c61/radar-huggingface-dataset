# frohrweck/rediscover-models

## Resumen

Rediscover Models es una colección de checkpoints de reconocimiento de texto manuscrito e impreso antiguo (HTR/OCR) para la suite de segmentación y transcripción Kraken, publicada por el usuario frohrweck como parte del proyecto Rediscover. El paquete agrupa modelos especializados en escrituras históricas —árabe cristiano, siriaco, griego bizantino y renacentista, latín gótico abreviado con alfabeto MUFI, alemán Kurrent y Kanzlei, ge'ez etiópico, sánscrito en devanagari y latín humanista— junto con routers ONNX ligeros para CPU y léxicos históricos sin filtraciones.

Su rasgo diferencial es una política declarada de compatibilidad comercial estricta: el autor afirma haber auditado cada checkpoint en tres capas (pesos base, licencia de las anotaciones XML y licencia de las imágenes de la biblioteca depositaria) para evitar restricciones No Comercial o de digitalizaciones institucionales NC. Los modelos bajo esa política viven en este repositorio, mientras que los especialistas de investigación no comercial se publican aparte.

No es un modelo generativo de lenguaje: son redes de segmentación de línea y región (BLLA) y transcritores 1D-BiLSTM entrenados sobre corpus paleográficos concretos, empaquetados en `.mlmodel` y `.safetensors`, con 1,1 GB de tamaño total de repositorio y 615 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: segmentación 2D-Conv de 4 canales (BLLA, Kraken) y transcripción 1D-BiLSTM; un checkpoint Kraken 7 PP-OCRv6 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen, salida por línea) |
| Tipos de cuantizacion | no disponible; formatos Core ML (`.mlmodel`) y safetensors |
| Idiomas soportados | ar, syr, grc, de, la, he, cu, cop, gez; además sánscrito en devanagari (no listado en el campo de idiomas del repo) |
| Licencia | CC-BY-SA-4.0 para el repositorio; licencias efectivas por checkpoint entre CC-BY-4.0 y CC-BY-SA-4.0 |
| Formato de pesos | `.mlmodel` (Core ML), `.safetensors` (Kraken 7 PP-OCRv6) y ONNX para los routers de CPU |

## Arquitectura y entrenamiento

Los modelos se dividen en dos familias. Los segmentadores `blla_wave5/6/7_commercial` son redes convolucionales 2D de cuatro canales que combinan un backbone BLLA de Kraken (denominado "GroupNorm Soup" en la model card) mediante el promediado de pesos de dos olas de entrenamiento (0,55 × Wave 6 + 0,45 × Wave 7 water_stain_bridge). Se entrenaron sobre doce corpus verificados CC-BY-4.0, incluido ICDAR 2017 cBAD Complex, cuatro códices medievales multi-columna, muestras de daño por agua de la BBAW y trece plantillas sintéticas de flujo no convexas con licencia Apache-2.0; el autor declara un barrido A/B de 3/3 frente al `blla` estándar.

Los transcritores son redes recurrentes 1D-BiLSTM afinadas por transferencia desde bases como CATMuS-Medieval 1.6, McCATMuS V1, Muharaf, Sophro Mhiro o PTA `greek_minuscule`. Varias variantes `_synth_v1/v2` mezclan líneas sintéticas de fuentes tipográficas (por ejemplo, un 25 % de líneas OOV de escriba en latín gótico) para robustecer el reconocimiento fuera de dominio. La model card aporta tasas de error por checkpoint, como 10,87 % CER completo y 11,31 % CER en el latín gótico abreviado, 7,01 % CER en sánscrito sobre el conjunto himalaya-ai y 12,95 % sobre libros no vistos de Heidelberg (frente a 36,17 %), o un 0,4929 en árabe y 0,4311 en hebreo zero-shot para la segmentación Wave 7.

## Capacidades

- Segmentación de región y línea (BLLA) sobre imágenes de manuscritos complejos, con soporte para diseños multi-columna, catenas griegas con marco en C y capitulares colgantes.
- Transcripción HTR/OCR de precisión de caracteres en latín gótico abreviado con normalización de macro y abreviaturas MUFI.
- Reconocimiento de escrituras cursivas alemanas (Kurrent, Kanzlei, alto alemán nuevo temprano) y de documentos dañados por agua.
- Reconocimiento de múltiples alfabetos y sistemas de escritura: árabe cristiano, siriaco, griego bizantino y renacentista, hebreo zero-shot, ge'ez etiópico, devanagari, copto y cirílico antiguo (cu).
- Integración nativa con el ecosistema Kraken (segmentación, OCR y evaluación) y exportación a Core ML para inferencia en Apple Silicon y ONNX para CPU.
- Routers ONNX ligeros que seleccionan el modelo especialista adecuado por página, pensados para ejecución en CPU.
- Léxicos históricos incluidos, declarados sin filtraciones de los corpus de entrenamiento.
- No dispone de tool calling, modo de razonamiento, visión general ni generación de texto libre: la salida es transcripción y geometría de línea.

## Casos de uso

- Digitalización de archivos municipales e históricos: usar los modelos Kurrent y Kanzlei para transcribir registros de propiedad y libros de actas de los siglos XVI a XIX (por ejemplo, el Grundbuch de Basilea o los Hofdiarien de Dresde), reduciendo la anotación manual a corrección de errores con CER declarado del orden del 12-19 %.
- Bibliotecas digitales de manuscritos bíblicos y patrísticos: transcribir latín gótico abreviado con MUFI y griego bizantino con el fin de alimentar corpus de búsqueda textual sobre códices abiertos, dado que los modelos están entrenados sobre ediciones con licencia CC-BY-4.0.
- Investigación sobre daño material en papel: el segmentador Wave 7 cierra la brecha de agua dañada en alemán (0,9069 en el benchmark de referencia con 857 aciertos de palabra) y permite extraer regiones de texto en escaneos degradados donde los modelos genéricos fallan.
- Digitalización de colecciones etiópicas y de Oriente Próximo: el modelo ge'ez, entrenado con las 15.000 líneas de HHD-Ethiopic, y los de árabe cristiano y siriaco sirven para catalogar manuscritos de bibliotecas con fondos poco representados en OCR convencional.
- Análisis paleográfico cuantitativo: la combinación de segmentador BLLA y transcritores permite obtener geometría de línea y transcripción simultáneas para estudiar cambios de mise en page o de mano en grandes corpus.
- Despliegue en estaciones de trabajo sin GPU: los routers ONNX y los `.mlmodel` permiten procesar lotes de páginas en portátiles o equipos locales sin depender de servicios en la nube con condiciones NC.
- Edición crítica asistida: la transcripción con normalización de abreviaturas y el léxico histórico asociado ayudan a construir borradores de edición que luego revisa un paleógrafo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas internas por checkpoint sobre conjuntos propios y no existe una tabla común con modelos comparables.

| Modelo | Métrica | Valor | Referencia |
|---|---|---|---|
| `blla_wave7_commercial` | Score segmentación árabe | 0,4929 | Récord declarado propio |
| `blla_wave7_commercial` | Score hebreo zero-shot | 0,4311 (1.057 aciertos) | — |
| `blla_wave7_commercial` | Alemán dañado por agua | 0,9069 (857 aciertos) | +0,0203 frente a Wave 6 |
| `blla_wave5_commercial` | Alemán dañado por agua | 0,9078 (6W/0L/0T) | — |
| `latin_gothic_mufi_ppocrv6_ft` | CER latín gótico (held-out) | 10,87 % completo / 11,31 % CER | 17,33 % zero-shot; 28,60 % CATMuS 1.6 |
| `sanskrit_devanagari_ccby_ft` | CER himalaya-ai | 7,01 % | — |
| `sanskrit_devanagari_ccby_ft` | CER Heidelberg no visto | 12,95 % | 36,17 % previo |
| `german_kurrent_ppocrv6_ft` | CER `gold12` | 18,77 % (score 0,7144) | Dresde 0,8788 |
| `syriac_codex_commercial_ft` | Score `gold24` | 0,7701 (3.006 aciertos) | Base 0,6948 |
| `arabic_commercial_ft` | Score `gold20` | 0,4705 (972 aciertos) | Variante NC 0,4672 |

## Requisitos de hardware

- Al tratarse de modelos de segmentación 2D-Conv y BiLSTM, el consumo de memoria no es comparable al de un LLM: los `.mlmodel` operan cómodamente en unos pocos GB de memoria unificada.
- Exportaciones Core ML para Apple Silicon (M1 en adelante) con aceleración por Neural Engine o GPU; los `.mlmodel` también funcionan en CPU Intel.
- Routers ONNX diseñados explícitamente para CPU de gama media, lo que permite ejecutar el pipeline sin GPU dedicada.
- Para lotes de páginas a alto rendimiento, se recomienda GPU con al menos 8 GB (RTX 3060/4060 en adelante); A100 o H100 no aportan beneficio significativo frente a una GPU de consumo dado el tamaño de las redes.
- Despliegue mediante la librería Kraken (`kraken` CLI o API Python), Core ML (Xcode, `coremltools`) y ONNX Runtime; también es posible integración en pipelines de digitalización con separación previa de páginas y control de calidad por CER.
- No se han publicado mediciones de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Idiomas/dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rediscover Models (este repo) | HTR/OCR histórico + segmentación | Latín gótico, griego, árabe, siriaco, ge'ez, devanagari, alemán histórico | CC-BY-4.0 / CC-BY-SA-4.0 | Hugging Face, 1,1 GB |
| CATMuS-Medieval 1.6 | HTR medieval | Latín, griego, románico, multiescritura | CC-BY-4.0 | Usado aquí como base |
| Stock Kraken `blla.mlmodel` | Segmentación bLLA | Genérico | Apache-2.0 | Kraken |
| `frohrweck/rediscover-models-nc` | HTR histórico (investigación) | Especialistas griegos papirológicos y otros | NC | Hugging Face |
| PTA `greek_minuscule` | HTR griego papiro | Griego minúsculo | CC-BY-SA-4.0 | Zenodo 15838142 |

No se dispone de una comparativa pública con modelos comerciales de OCR de manuscritos como Transkribus o servicios en la nube, ya que no hay resultados equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Los modelos son especialistas por escritura y período: un checkpoint entrenado en Kurrent no transcribe árabe ni griego, y el pipeline exige enrutamiento correcto mediante los routers ONNX.
- Los CER declarados del 10-19 % en latín y alemán implican corrección humana obligatoria antes de dar transcripciones por válidas en publicaciones.
- Los conjuntos de evaluación son internos y pequeños (`gold12`, `gold20`, `gold24`, `gold30`), por lo que las cifras de score no son directamente comparables con benchmarks estándar.
- El modelo para hebreo es zero-shot: su segmentación rinde (0,4311) pero no se declara un transcritor hebreo publicado en esta información.
- Las evaluaciones en árabe, siriaco y griego muestran scores moderados (0,47-0,77), indicativos de que el reconocimiento de abreviatura y grafías cursivas sigue siendo difícil.
- La licencia del repositorio es CC-BY-SA-4.0, con virulencia compartir-igual: los checkpoints derivados deben mantener la misma licencia, y algunos modelos concretos (griego papiro y humanista temprano) son CC-BY-SA-4.0 por herencia de la base.
- La garantía de compatibilidad comercial depende de la auditoría declarada por el autor; conviene verificar por cuenta propia las licencias de imagen de las bibliotecas de origen antes de uso institucional.
- El repositorio no declara pipeline en Hugging Face ni una API de modelos remota; el uso requiere descargar los archivos e integrarlos localmente con Kraken.
- Algunos componentes (`PP-OCRv6`, `Muharaf`, `Sophro Mhiro`) provienen de bases con licencias CC-BY-4.0 o Apache-2.0; las atribuciones deben conservarse en cualquier redistribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio de código Rediscover (Apache-2.0): https://github.com/Flokey82/rediscover
- Especialistas no comerciales: https://huggingface.co/frohrweck/rediscover-models-nc
- Especialistas no comerciales de Guenizá hebrea: https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Referencias de datasets citadas en la model card (enlaces de Zenodo):
  - ICDAR 2017 cBAD Complex: Zenodo 257972
  - PP-OCRv6 medium: Zenodo 21788410
  - Muharaf: Zenodo 14295489
  - Sophro Mhiro: Zenodo 17406773
  - PTA greek_minuscule: Zenodo 15838142
  - Zenon Papyri HTR GT: Zenodo 6565706
  - Gwalther 16c Humanist: Zenodo 4780947
- Biblioteca digital de Heidelberg (Palatine Anthology): diglit.3449
