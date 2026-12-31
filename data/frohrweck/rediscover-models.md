# frohrweck/rediscover-models

## Resumen

Rediscover Models (Commercial-Compatible Tier) es un repositorio de modelos de reconocimiento de texto histórico (HTR/OCR) publicado por el usuario frohrweck en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de una colección de modelos especializados en segmentación de líneas (BLLA) y transcripción de documentos históricos, orientada a proyectos de paleografía, manuscritos medievales y archivos digitalizados.

El repositorio se distribuye bajo la librería Kraken e incluye checkpoints en formato CoreML, ONNX y safetensors, junto con léxicos históricos. Su rasgo diferenciador es una política estricta de compatibilidad comercial: cada checkpoint se audita en tres capas (pesos base, licencia de anotaciones/XML y licencia de las imágenes de la biblioteca depositaria) para verificar que no arrastra restricciones Non-Commercial (NC). Los especialistas de investigación no comerciales se alojan en repositorios separados.

La colección cubre múltiples tradiciones escriturarias —árabe, siríaco, griego antiguo, hebreo, latín, alemán (Kanzlei y Kurrent), francés del siglo XVIII, copto, ge'ez y eslavo eclesiástico— con modelos base como CATMuS-Medieval, McCATMuS y PP-OCRv6-medium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 2D-Conv 4-ch BLLA (segmentación), 1D-BiLSTM y Kraken 7 PP-OCRv6 (transcripción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelos de OCR/HTR por página o línea) |
| Tipos de cuantizacion | no disponible (formatos CoreML, ONNX y safetensors) |
| Idiomas soportados | ar, syr, grc, de, la, he, cu, cop, gez (más francés del siglo XVIII en checkpoints específicos) |
| Licencia | cc-by-sa-4.0 (checkpoints derivados: CC-BY-4.0 o CC-BY-SA-4.0 según tabla de procedencia) |
| Formato de pesos | `.mlmodel` (CoreML), `.onnx`, `.safetensors` |

## Arquitectura y entrenamiento

La colección combina dos familias de modelos. Por un lado, segmentadores de líneas BLLA (Baseline Line Assignment) basados en una arquitectura 2D-Conv de 4 canales con GroupNorm, derivados de los pesos base `blla.mlmodel` de Kraken (Apache-2.0) y entrenados mediante combinaciones de tipo *model soup* (por ejemplo, `0.55 × Wave 7 + 0.45 × Wave 10`) sobre corpus verificados CC-BY-4.0: ICDAR 2017 cBAD Complex, códices medievales multi-columna, páginas de BBAW con daño por agua, además de plantillas sintéticas no convexas Apache-2.0. Por otro lado, transcritores basados en 1D-BiLSTM (derivados de CATMuS-Medieval 1.6 y McCATMuS V1) y en PP-OCRv6-medium de Kraken 7 (Apache-2.0), afinados sobre charteras, registros de cancillería y documentación marítima del siglo XVIII.

El entrenamiento pone el énfasis en la procedencia de los datos: cada línea sintética y cada corpus real se etiqueta con su licencia, y se excluyen explícitamente fuentes NC como `StABS Ratsbuch` o EpiSearch. Los modelos incorporan variantes `_synth_v1` y `_synth_v2` con líneas sintéticas de encabezados góticos rubricados, símbolos farmacéuticos (℞ ʒ ℥ ℈ ℔ § ¶) y cantidades en *livres/sous/deniers* del Antiguo Régimen. No se documenta el uso de RLHF ni DPO, al no tratarse de modelos generativos. En cuanto a los resultados de resistencia OOD, se reportan valores como 7,50 % CER en *Buch der Medizin* de UB Heidelberg o 7,34 % CER en CREMMA-18 (*held-out*).

## Capacidades

- Segmentación de líneas y regiones en páginas manuscritas con diseños complejos: columnas múltiples, catenas bizantinas en marco en C, iniciales colgantes rojas, bordes de folio irregulares, sangrado de tinta y papel cuadriculado o rayado.
- Transcripción de texto histórico (HTR) para escritura Kanzlei alemana de los siglos XV–XVI, Kurrent alemán, correspondencia y contabilidad marítima francesa del siglo XVIII.
- Reconocimiento de símbolos especializados: sellos postales, cancelaciones postales, rúbricas góticas y notación farmacéutica.
- Manejo de deterioro documental: manchas de agua, tinta húmeda corrida y transparencia por detrás (*bleed-through*).
- Cobertura multilingüe de tradiciones escriturarias antiguas: árabe, siríaco, griego antiguo, hebreo, latín, copto, ge'ez y eslavo eclesiástico.
- Extracción de tablas 2D de alta precisión en documentos contables (por ejemplo, *Prize Papers* HCA 32 de TNA).
- Enrutadores ligeros de CPU en formato ONNX para preprocesado y clasificación.
- Léxicos históricos libres de filtraciones (*zero-leakage*) para postprocesado y normalización.
- No disponible: soporte de tool calling, function calling, agentes o razonamiento multi-paso (no aplica a modelos de OCR/HTR).

## Casos de uso

- Digitalización de archivos municipales alemanes (Kanzlei): el modelo `german_kanzlei_commercial_ppocrv6_ft` transcribe documentos de cancillería de los siglos XV y XVI con un CER de 6,66 % en READ 2016 Bozen, adecuado para proyectos de historia local con requisitos de licencia comercial.
- Procesamiento de expedientes marítimos del siglo XVIII: permite extraer correspondencia y libros de carga en francés con un CER de 7,34 % en CREMMA-18, útil para digitalizar fondos de prizepapers sin tocar corpus NC como EpiSearch.
- Edición de manuscritos árabes y hebreos de la Genizah: los segmentadores BLLA Wave 7–9 alcanzan 0,4929 de Tri-F1 en árabe y 0,4311 en hebreo zero-shot, aptos para generación de transcripciones a gran escala con licencia CC-BY-SA-4.0.
- Normalización de registros eclesiásticos Kurrent: `german_kurrent_ft` y `german_kurrent_ppocrv6_ft` transcriben libros de bautismos y actas suizas del siglo XIX con 18,78 % CER en `gold12_kurrent`, suficiente para indexación y búsqueda previa a revisión humana.
- Extracción de tablas contables en papel: la variante francesa de PP-OCRv6 en combinación con BLLA extrae tablas 2D de `HCA 32` de TNA, permitiendo ingestión casi automática de datos financieros históricos.
- Segmentación de códices medievales multi-columna: `blla_wave7_commercial` (flagship recomendado) separa catenas bizantinas y estructuras en marco en C, usado en pipelines de edición crítica digital de manuscritos griegos y latinos.
- Limpieza de fondos con manchas de agua: `blla_wave9_commercial` logra 0,9093 de Tri-F1 en páginas alemanas dañadas, útil para archivos afectados por inundaciones o humedad.
- Auditoría de licencias en proyectos editoriales: el inventario de procedencia del propio repositorio sirve para validar que un pipeline de OCR comercial no incorpora restricciones NC en ninguna de las tres capas (pesos, anotación, imagen).

## Benchmarks y rendimiento

| Modelo | tarea / dataset | Metrica | Resultado |
|---|---|---|---|
| `blla_wave10_commercial` | alemán dañado por agua | Tri-F1 | 0,6988 |
| `blla_wave9_commercial` | árabe (GT-hits) | hits | 865 (+12 vs W7) |
| `blla_wave9_commercial` | alemán dañado por agua | Tri-F1 / hits | 0,9093 / 866 |
| `blla_wave7_commercial` | árabe | Tri-F1 | 0,4929 |
| `blla_wave7_commercial` | hebreo zero-shot | Tri-F1 / hits | 0,4311 / 1.057 |
| `blla_wave7_commercial` | alemán dañado por agua | hits | 857 |
| `german_kanzlei_commercial_ppocrv6_ft` | READ 2016 Bozen (Habsburg) | CER / exact | 6,66 % / 30,8 % |
| `german_kanzlei_commercial_ppocrv6_ft` | ICFHR 2016 | métrica (no especificada en README) | 0,8087 |
| `..._synth_v1` | UB Heidelberg *Buch der Medizin* (OOD) | CER | 7,50 % |
| `french_18c_maritime_ppocrv6_ft_synth_v1` | CREMMA-18 (held-out) | CER | 7,34 % |
| `german_kurrent_ppocrv6_ft_synth_v2` | gold12_kurrent | métrica / CER | 0,7435 / 18,78 % |
| `german_kurrent_ppocrv6_ft_synth_v2` | dresden | métrica / CER | 0,9146 / 4,26 % |

## Requisitos de hardware

- VRAM estimada: no disponible. Los segmentadores BLLA y los transcritores 1D-BiLSTM de Kraken se ejecutan típicamente en CPU; los modelos PP-OCRv6-medium pueden correr en GPU modesta (6–8 GB VRAM) o en CPU con latencia mayor.
- GPU recomendadas: para segmentación y transcripción por lotes, NVIDIA RTX 3060/4070/4090 o T4 para inferencia en servidor; no se han publicado requisitos mínimos ni recomendados por el autor.
- Compatibilidad con GPU de consumo: probablemente sí para los checkpoints CoreML/ONNX; no disponible la latencia medida.
- Opciones de despliegue: Kraken (librería nativa), CoreML en macOS/iOS, ONNX Runtime para CPU/GPU multiplataforma; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rediscover Models (este) | HTR/OCR histórico (BLLA + PP-OCRv6 + BiLSTM) | ar, syr, grc, de, la, he, cu, cop, gez, fr 18c | cc-by-sa-4.0, CC-BY-4.0 | Hugging Face, CoreML/ONNX/safetensors |
| Kraken stock `blla.mlmodel` | Segmentación BLLA | multi | Apache-2.0 | Incluido en Kraken |
| CATMuS-Medieval 1.6 | Transcripción HTR (BiLSTM) | latín, francés, alemán medieval | CC-BY-4.0 | Hugging Face / Zenodo |
| PP-OCRv6-medium (Zenodo 21788410) | OCR (Kraken 7) | multi | Apache-2.0 | Zenodo |
| Rediscover Models NC | HTR/OCR histórico especialistas | hebreo (Genizah), otros | no comercial | Hugging Face |

Comparativamente, la colección aporta modelos afinados sobre escrituras y deterioros concretos (Kanzlei, Kurrent, prensa marítima francesa y Genizah árabe/hebrea) que los modelos base de Kraken, CATMuS o PP-OCRv6 no cubren con la misma especificidad, y lo hace sin arrastrar restricciones NC en la cadena de licencias.

## Limitaciones y advertencias

- Modelos especializados por dominio: la cobertura se limita a las escrituras y corpora listados; para otras tradiciones escriturarias el rendimiento no está documentado.
- Riesgo de alucinación y errores de transcripción: CER entre ~4 % y 19 % según el corpus; se recomienda revisión humana para ediciones críticas o usos legales.
- Licencia mixta por checkpoint: la licencia efectiva puede ser CC-BY-SA-4.0 (repositorio) o CC-BY-4.0 en función del archivo derivado; es obligatorio conservar atribución y, en CC-BY-SA, mantener la misma licencia en obras derivadas.
- La tabla de procedencia es la única garantía declarada de compatibilidad comercial; conviene auditar por cuenta propia si se redistribuye el modelo o sus salidas.
- No aplica como modelo de lenguaje: no hay ventana de contexto, generación libre, agentes ni tool calling.
- Restricciones NC en modelos externos referenciados (StABS Ratsbuch, EpiSearch) que se excluyen del tier comercial; mezclar pipelines comercial y NC invalida la garantía de licencia.
- El repositorio ocupa 3,0 GB y agrupa múltiples checkpoints; hay que seleccionar ficheros específicos para descarga.
- Documentación en inglés, con nombres de ficheros y corpus muy densos; la reproducibilidad exacta de cada *model soup* no siempre es trazable.

## Enlaces

- Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio de código (Apache-2.0): https://github.com/Flokey82/rediscover
- Modelos especialistas NC: https://huggingface.co/frohrweck/rediscover-models-nc
- Genizah hebreo NC: https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Base PP-OCRv6-medium: Zenodo 21788410
- Dataset ICDAR 2017 cBAD Complex: Zenodo 257972
