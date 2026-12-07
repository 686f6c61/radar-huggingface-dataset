# frohrweck/rediscover-models

## Resumen

Rediscover Models es una colección de pesos especializados para reconocimiento de texto manuscrito histórico (HTR, *Handwritten Text Recognition*) y modelos ONNX ligeros para CPU, publicada por el usuario frohrweck dentro del proyecto Rediscover. No se trata de un modelo de lenguaje generativo, sino de un conjunto de especialistas de transcripción entrenados sobre la librería Kraken para distintas tradiciones caligráficas: latín humanista, griego bizantino y renacentista, siríaco, alemán (Kanzleischrift y Kurrent), árabe documental, etíope clásico, entre otras. Su propósito es digitalizar y transcribir manuscritos históricos con alta fidelidad, un problema crítico para bibliotecas, archivos y proyectos de humanidades digitales.

El repositorio combina tres tipos de artefactos: modelos ONNX preentrenados de ejecución en CPU, lexicones históricos y modelos de bigramas sin fuga de datos (*zero-leakage*), y pesos especialistas afinados sobre Kraken en formato `.mlmodel` (CoreML). Cada especialista se evalúa sobre conjuntos de folios estrictamente disjuntos del entrenamiento, con métricas de F1 trigrama (`tri_f1`) y CER sobre esqueleto (`skel_CER`). El tamaño total del repositorio es de 0,7 GB y la licencia es CC-BY-SA-4.0, con artefactos derivados de fuentes no comerciales alojados en repositorios separados.

La relevancia actual reside en que muchos de estos especialistas alcanzan el estado `PRODUCTION_READY` con mejoras sustanciales frente a los modelos base de Kraken, como el especialista de latín humanista que reduce el CER oficial de Bullinger del 48,08 % al 21,48 %, o el de griego bizantino que sube el F1 de 0,705 a 0,904. No se dispone de información sobre arquitectura de red, número de parámetros ni longitud de contexto, ya que no son magnitudes aplicables a este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (especialistas HTR sobre Kraken; modelos ONNX ligeros para CPU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a HTR por líneas/folios) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.mlmodel` CoreML y modelos ONNX) |
| Idiomas soportados | ar, syr, grc, de, la, fr, it, he, cu, cop, gez |
| Licencia | cc-by-sa-4.0 (artefactos NC en repositorios separados) |
| Formato de pesos | `.mlmodel` (CoreML) y ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos (número de capas, tipo de encoder, mecanismo de atención). Se sabe que los especialistas se construyen sobre la librería Kraken, un motor de HTR basado en redes neuronales para transcripción de líneas de manuscritos, y que se distribuyen como pesos CoreML (`.mlmodel`). Los modelos ONNX ligeros están pensados para inferencia en CPU.

El entrenamiento sigue una metodología de *fine-tuning* desde un checkpoint base de cada dominio, sin encadenamiento iterativo, sobre corpus específicos: Gwalther y Bullinger para latín humanista del siglo XVI, CREMMA-17/18 y EpiSearch para francés e italiano modernos tempranos, PTA para griego bizantino, Sophro Mhiro para siríaco Serto y Estrangelo, Königsfelden, BBAW e ICFHR 2016 para alemán Kanzleischrift, y PGP, RASAM, Muharaf y Agapet para árabe documental. La evaluación se realiza sobre folios y escribas estrictamente disjuntos del entrenamiento (*zero-leakage*), lo que aporta garantías metodológicas poco habituales en HTR. Existen variantes *Wave 3 synthetic-hardened* entrenadas con datos sintéticos endurecidos, distribuidas por separado.

## Capacidades

- Transcripción de texto manuscrito histórico (HTR) sobre imágenes de líneas y folios.
- Cobertura de múltiples tradiciones caligráficas: latín humanista, griego bizantino y renacentista, siríaco (Serto, Estrangelo, siríaco oriental), alemán Kanzleischrift y Kurrent, árabe documental, magrebí y cristiano, etíope clásico (geez), copto, eslavónico y hebreo.
- Reconocimiento sobre materiales degradados: el especialista alemán Kanzleischrift mejora de 0,617 a 0,875 en el conjunto *Water-Damaged*.
- Modelos ONNX ligeros aptos para ejecución en CPU sin GPU.
- Lexicones históricos y modelos de bigramas sin fuga de datos para post-procesado o corrección léxica.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generación de texto libre: es un sistema especializado de transcripción, no un modelo conversacional.

## Casos de uso

- Digitalización de archivos históricos: aplicar los especialistas Kraken sobre colecciones de manuscritos latinos, griegos o alemanes para generar transcripciones con CER de un solo dígito en dominios bien cubiertos, como el 4,6 % del especialista latino humanista.
- Proyectos de paleografía y humanidades digitales: transcribir corpus de correspondencia (Bullinger, Gwalther) o códices bizantinos (Palatine Anthology) para su análisis lingüístico y filológico.
- Preservación de patrimonio documental en árabe: transcribir documentos árabes documentales, magrebíes y cristianos (Agapet) con F1 en torno a 0,78, útil para archivos nacionales y colecciones eclesiásticas.
- Investigación sobre manuscritos siríacos: procesar códices en Serto, Estrangelo y siríaco oriental (Alqosh 65) con F1 de 0,853 en el conjunto oriental, adecuado para estudios de cristianismo oriental.
- Despliegue en infraestructura sin GPU: los modelos ONNX ligeros para CPU permiten integrar la transcripción en servidores modestos, portátiles o entornos de archivo con recursos limitados.
- Corrección y normalización léxica: emplear los lexicones históricos y bigramas sin fuga de datos como capa de post-procesado sobre las salidas del HTR para reducir errores en nombres propios y fórmulas documentales.
- Análisis de escritura alemana Kurrent y Kanzleischrift: transcribir documentos administrativos de los siglos XV a XX, con mejoras notables en conjuntos como Dresden 1673 (CER de 42,6 % a 19,5 %).

## Benchmarks y rendimiento

Resultados de los especialistas limpios (human-GT) sobre conjuntos de evaluación retenidos, según la model card:

| Modelo | Conjunto de evaluacion | Baseline (`tri_f1` / `skel_CER`) | Fine-tuned (`tri_f1` / `skel_CER`) |
|---|---|---|---|
| `western_early_modern_ft` (v3) | `gold12_western_em_gwalther` + `bullinger_test_la` | 0,505 / 28,9 % | 0,929 / 4,6 % |
| `european_vernacular_em_ft` (v1) | `gold20_early_modern` + `cremma18` + `italian_18c` | 0,600 / 28,2 % | 0,658 / 24,6 % |
| `greek_byz_ren_ft` (v2) | `gold12_greek_byz_ren` + `s13_eval_greek_palatine_10c` | 0,705 / 17,8 % | 0,904 / 7,6 % |
| `syriac_codex_ft` (v3) | `gold24_syriac_serto_estrangelo` + `s13_eval_syriac_east_alqosh65` | 0,690 | 0,773 |
| `german_kanzlei_ft` (v2) | `gold12_german_kanzlei` + 3 packs | 0,554 / 27,4 % | 0,753 / 18,0 % |
| `german_kurrent_ft` (v2) | `gold12_german_kurrent` + `s13_eval_german_dresden_kurrent` | 0,433 / 38,4 % | 0,622 / 24,6 % |
| `arabic_documentary_ft` (v6) | `gold20_arabic_regional` + `s13_eval_arabic_agapet` | 0,386 / 52,2 % | 0,466 (0,537 con escalado) |

Destacan mejoras puntuales: CER de línea en `bullinger_test_la` de 48,08 % a 21,48 %; F1 en griego Palatine del 0,749 al 0,897; F1 en siríaco oriental Alqosh 65 del 0,520 al 0,853; F1 en BBAW 15c del 0,609 al 0,961. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos ONNX están diseñados para inferencia en CPU y los pesos `.mlmodel` son ligeros (el repositorio completo ocupa 0,7 GB).
- GPU recomendadas: no se especifican; el diseño prioriza CPU. Cualquier GPU compatible con CoreML o con el runtime ONNX puede acelerar la inferencia.
- Cabe en GPU de consumo: sí, con holgura, dado el reducido tamaño de los pesos; también funciona sin GPU.
- Opciones de despliegue: Kraken (librería nativa), runtime CoreML para los `.mlmodel`, ONNX Runtime para los modelos ONNX, y la CLI del proyecto Rediscover (`scripts/setup_reproduce.py`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| Rediscover Models (este repositorio) | Especialistas HTR Kraken + ONNX CPU | ar, syr, grc, de, la, fr, it, he, cu, cop, gez | CC-BY-SA-4.0 | Producción (varios especialistas) |
| Kraken stock (McCATMuS, PTA, Sophro Mhiro, CATMuS 1.6) | HTR genérico base | Multilingüe | Según modelo base | Usado como baseline en las evaluaciones |
| `frohrweck/rediscover-models-nc` | Especialistas HTR (armenio, sánscrito, griego papiro) | armenio, sánscrito, griego | CC-BY-NC-4.0 | No comercial |
| `frohrweck/rediscover-hebrew-genizah-nc` | Especialista HTR hebreo Genizah | he | CC-BY-NC-SA-4.0 | No comercial |

No se dispone de datos comparativos con otros sistemas HTR de terceros (Transkribus, eScriptorium, TrOCR) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes. Su uso está restringido a transcripción de imágenes de manuscritos.
- Los sesgos dependen del corpus de entrenamiento: el rendimiento cae fuera de los dominios y escribas cubiertos (por ejemplo, árabe documental con F1 de 0,466 frente a 0,929 en latín humanista).
- Riesgo de error en caligrafías no representadas o en documentos muy degradados; las métricas reportadas son sobre conjuntos controlados y pueden no generalizar a colecciones nuevas.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar su compatibilidad con usos comerciales concretos.
- Los artefactos derivados de fuentes no comerciales (armenio, sánscrito, griego papiro, hebreo Genizah) están en repositorios separados con licencias NC y no deben usarse comercialmente.
- Las variantes *Wave 3 synthetic-hardened* se entrenaron con datos sintéticos; su comportamiento en documentos reales puede diferir del de los especialistas limpios.
- No se documentan limitaciones de longitud de contexto ni de idioma más allá de la cobertura indicada, al no ser magnitudes aplicables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio no comercial general: https://huggingface.co/frohrweck/rediscover-models-nc
- Repositorio hebreo Genizah no comercial: https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Proyecto Rediscover (GitHub): https://github.com/Flokey82/rediscover
- Kraken (librería HTR): https://kraken.re/
