# frohrweck/rediscover-models

## Resumen

Rediscover Models es una colección de artefactos para reconocimiento de texto histórico (HTR, del inglés *Handwritten Text Recognition*) y OCR sobre manuscritos, desarrollada por el usuario frohrweck dentro del proyecto Rediscover. No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos especializados en Kraken (un motor de HTR/OCR basado en redes neuronales), modelos ONNX ligeros para CPU y léxicos históricos con garantía de cero fuga de datos (*zero-leakage*). El repositorio cubre escrituras como latín humanista, griego bizantino y renacentista, siríaco, alemán (Kanzlei y Kurrent), árabe documental y magrebí, griego papirológico, eslavo eclesiástico y copto sahídico.

El objetivo del proyecto es ofrecer transcripciones de calidad producción sobre material paleográfico real, con evaluaciones sobre folios estrictamente disjuntos del conjunto de entrenamiento (sin solapamiento de manuscrito ni de escriba). Los modelos se distribuyen con licencias compatibles con uso comercial (CC-BY-4.0, CC-BY-SA-4.0, CC-BY-2.0), y los artefactos derivados de fuentes no comerciales se alojan en repositorios separados.

La relevancia actual reside en que la mayoría de los motores OCR genéricos fallan sobre escritura manuscrita histórica; estos especialistas reportan mejoras sustanciales de F1 y CER frente a los modelos base de Kraken (por ejemplo, de 0,505 a 0,917 de `tri_f1` en latín humanista del siglo XVI). El tamaño del repositorio es de 0,4 GB y la librería asociada es Kraken.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de HTR/OCR para Kraken (segmentación y reconocimiento de líneas), modelos ONNX para CPU y léxicos/bigramas históricos; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen a texto, no generativo) |
| Tipos de cuantización | no disponible; se distribuyen pesos nativos de Kraken (`.mlmodel`) y modelos ONNX |
| Idiomas soportados | ar, syr, grc, de, la, he, cu, cop, gez (árabe, siríaco, griego antiguo, alemán, latín, hebreo, eslavo eclesiástico, copto, ge'ez) |
| Licencia | cc-by-sa-4.0 (repositorio); pesos individuales con CC-BY-4.0, CC-BY-SA-4.0, CC-BY-2.0; derivados no comerciales en repositorios aparte |
| Formato de pesos | Kraken `.mlmodel`, ONNX; léxicos y bigramas en formato propio del proyecto |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de las redes (número de capas, dimensión de embeddings o mecanismo de atención). Se sabe que los especialistas son pesos afinados de Kraken, un motor de HTR que combina segmentación de líneas y reconocimiento secuencial, y que el proyecto complementa estos pesos con modelos ONNX ligeros pensados para ejecución en CPU y con léxicos históricos y modelos de bigramas para postproceso y desambiguación.

El entrenamiento se realizó mediante ajuste fino sobre corpus paleográficos específicos (Bullinger/Gwalther para latín humanista, PTA para griego bizantino, CATMuS y McCATMuS para alemán, entre otros). La evaluación se hizo con packs de validación estrictamente disjuntos (`data/eval/packs/*`), sin solapamiento de manuscrito ni de escriba con el entrenamiento. No se especifican en la información proporcionada el número de tokens, la composición exacta de los datasets ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). Como innovación destacable, el proyecto incluye un enrutador universal ONNX que selecciona automáticamente el especialista adecuado (reportado como 100,0 % Top-1 en el caso eslavo) y un pipeline de escalado híbrido con modelos de lenguaje (por ejemplo, `LightOnOCR-3-1B` en la etapa 3e para Kurrent).

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) sobre líneas y páginas de manuscritos, con salida en PAGE-XML.
- OCR de impresos y documentación de archivo en escrituras latinas, griegas, siríacas, árabes, coptas, eslavas y ge'ez.
- Segmentación y transcripción de escrituras cursivas complejas: Kurrent alemán, Kanzleischrift, Serto siríaco, Estrangelo, uncial copta, *scriptio continua* en papiros griegos.
- Preservación de abreviaturas históricas, como los *titlo* del eslavo eclesiástico.
- Postproceso con léxicos históricos y bigramas (etiquetados como `lex3`) para corregir y desambiguar transcripciones.
- Enrutamiento automático entre especialistas mediante el Universal ONNX Router.
- Ejecución en CPU mediante modelos ONNX ligeros (bundle de aproximadamente 11,6 MB).
- Capacidades multilingües y multi-escritura dentro del ámbito histórico documental.
- No dispone de tool calling, razonamiento multi-paso generativo ni modo *thinking*: es un sistema de reconocimiento, no un modelo conversacional.

## Casos de uso

- Digitalización de archivos históricos: transcripción masiva de cartas y documentos del siglo XVI en latín humanista (Bullinger/Gwalther) con `western_early_modern_ft.mlmodel`, que alcanza un `tri_f1` de 0,917 frente al 0,505 del modelo base, reduciendo drásticamente la revisión manual.
- Proyectos de paleografía griega: procesamiento de códices bizantinos y renacentistas con `greek_byz_ren_ft.mlmodel` (F1 de 0,902, CER de 6,9 %), adecuado para corpus académicos que requieren fidelidad por línea.
- Estudios siríacos: transcripción de manuscritos en Serto y Estrangelo (siglos VI–XII) con `syriac_codex_ft.mlmodel`, que multiplica por 2,44 los aciertos de palabras frente a la versión anterior y funciona sobre material no visto (551 CE, `Vat.sir.112`).
- Archivos centroeuropeos: digitalización de documentación administrativa en Kanzleischrift y correspondencia en Kurrent con `german_kanzlei_ft.mlmodel` y `german_kurrent_ft.mlmodel`, este último con F1 de 0,765 y precisión de palabra del 66,1 % tras el escalado híbrido.
- Humanidades digitales en árabe: transcripción de documentos y códices magrebíes con `arabic_documentary_ft.mlmodel`, con F1 de 0,748 y precisión de palabra del 50,5 % en la porción del Magreb.
- Papirología: lectura de papiros ptolomaicos del siglo III a. C. en *scriptio continua* con `greek_papyrus_ft.mlmodel`, que supera a un modelo generativo grande (Gemma-4-26B) con 2,4 veces más velocidad.
- Patrimonio eslavo y copto: transcripción de manuscritos vaticanos en eslavo eclesiástico (con enrutado automático al 100 % Top-1) y de códices coptos sahídicos con `coptic_codex_ft.mlmodel` (CER del 13,76 % frente al 23,34 % de la versión anterior).
- Integración en pipelines de investigación reproducibles: el CLI de Rediscover permite descargar activos y pesos, verificar su integridad y ejecutar evaluaciones estandarizadas sobre packs de validación.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre packs de validación disjuntos (cero solapamiento de manuscrito y escriba):

| Modelo | Pack de evaluación | Base (`tri_f1` / `skel_CER`) | Ajustado (`tri_f1` / `skel_CER`) | Híbrido (Word P/R) |
|---|---|---|---|---|
| `western_early_modern_ft.mlmodel` | `gold12_western_em_gwalther` (N=12) | 0,505 / 28,9 % | 0,917 ± 0,014 / 5,3 % | 83,3 % / 84,3 % |
| `greek_byz_ren_ft.mlmodel` | `gold12_greek_byz_ren` (N=12) | 0,705 / 17,8 % | 0,902 ± 0,021 / 6,9 % | 67,6 % / 68,6 % |
| `syriac_codex_ft.mlmodel` | `gold24_syriac_serto_estrangelo` (N=24) | 0,690 (Sophro Mhiro) | 0,759 (CER Serto 27,7 %) | 81,4 % / 80,2 % (con CTC Beam) |
| `german_kanzlei_ft.mlmodel` | `gold12_german_kanzlei` (N=12) | 0,554 / 27,4 % | 0,748 ± 0,155 / 18,1 % | 53,3 % / 58,5 % |
| `german_kurrent_ft.mlmodel` | `gold12_german_kurrent` (N=12) | 0,433 / 38,4 % | 0,601 / 25,7 % | 66,1 % / 65,9 % |
| `arabic_documentary_ft.mlmodel` | `gold20_arabic_regional` (N=20) | 0,386 / 52,2 % (v2) | — | 46,7 % (Magreb: 0,748 / 50,5 %) |
| `greek_papyrus_ft.mlmodel` | `p2_greek_papyri_byz` (N=4) | 0,150 / 67,4 % | 0,245 / 58,2 % | — |
| `coptic_codex_ft.mlmodel` | SCAM-A (N=260 líneas) | 23,34 % / 16,09 % | 13,76 % (raw) | — |
| `slavonic_cyrillic.mlmodel` | Vaticano no visto | — | conf. 0,946–0,971 | — |

## Requisitos de hardware

- Inferencia en CPU: los modelos ONNX están diseñados explícitamente para ejecución ligera en CPU; el bundle de activos ocupa aproximadamente 11,6 MB.
- VRAM estimada: no disponible; al tratarse de modelos de reconocimiento de imagen ligeros, no requieren GPU dedicada para funcionar.
- GPU recomendadas: no especificadas; cualquier GPU compatible con el backend de Kraken o con ONNX Runtime acelerado puede usarse, pero no hay cifras publicadas.
- GPU de consumo: presumiblemente cabe en cualquier GPU de consumo e incluso en CPU, aunque no se aportan requisitos mínimos concretos.
- Opciones de despliegue: Kraken (pesos `.mlmodel`) y ONNX Runtime (modelos ONNX); el proyecto Rediscover ofrece un CLI (`scripts/setup_reproduce.py`) para descargar y verificar los activos.
- Latencia y throughput: el autor reporta tiempos por página de aproximadamente 14,4 s (latín humanista), 13,9 s (griego bizantino), 23,8 s (Kanzlei) y 13,8 s (papiros griegos); para eslavo, 6–27 s por página con 138–151 palabras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas/escrituras | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Rediscover (especialistas Kraken) | HTR/OCR especializado + léxicos | la, grc, syr, de, ar, cop, cu, gez, he | CC-BY-4.0 / CC-BY-SA-4.0 / CC-BY-2.0 | Hugging Face (0,4 GB) | F1 de 0,60–0,92 según especialista |
| Kraken stock (McCATMuS V1, PTA, CATMuS 1.6, Sophro Mhiro) | HTR/OCR genérico | Multiescritura | según modelo base | Público | F1 de 0,43–0,71 en los mismos packs |
| Gemma-4-26B (referencia en papiros griegos) | LLM multimodal generativo | Multilingüe | según proveedor | Público | `tri_f1` de 0,216 en `p2_greek_papyri_byz` |
| LightOnOCR-3-1B (etapa híbrida) | OCR basado en modelo de lenguaje | Multilingüe | según proveedor | Público | Usado como etapa 3e en Kurrent; métricas completas no disponibles |

La comparación se limita a los datos publicados por el autor; no se dispone de evaluaciones independientes de terceros.

## Limitaciones y advertencias

- Sesgos y cobertura: el rendimiento está medido sobre corpus concretos (Bullinger/Gwalther, PTA, CATMuS, SCAM-A); puede degradarse en manuscritos de otras regiones, épocas o manos no representadas.
- Riesgo de error de transcripción: los CER reportados oscilan entre el 5,3 % y el 58,2 % según especialista; en papiros griegos y árabe documental la calidad sigue siendo limitada y requiere revisión humana.
- Modelos marcados como experimentales: `greek_papyrus_ft.mlmodel` es una versión v1 experimental; no debe asumirse calidad de producción.
- Licencias: el repositorio principal es CC-BY-SA-4.0 y algunos pesos son CC-BY-4.0 o CC-BY-2.0; los derivados de fuentes no comerciales (`rediscover-hebrew-genizah-nc`, `rediscover-models-nc`) están bajo CC-BY-NC-SA-4.0 y CC-BY-NC-4.0 y no pueden usarse comercialmente. Es imprescindible verificar la licencia de cada peso antes de desplegarlo.
- Sin datos de benchmarks independientes: todas las cifras proceden del autor; no hay validación externa publicada.
- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su uso está acotado a transcripción y postproceso léxico.
- Idiomas y formatos: la salida se orienta a PAGE-XML y a los formatos del ecosistema Kraken; la integración con otros pipelines requiere conversión.
- Repositorio con pocas descargas (101) y ningún *like*: comunidad reducida, menor probabilidad de soporte o mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio de modelos no comerciales (hebreo): https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Repositorio de modelos no comerciales (armenio y sánscrito): https://huggingface.co/frohrweck/rediscover-models-nc
- Proyecto Rediscover en GitHub: https://github.com/Flokey82/rediscover
- Kraken (motor HTR): https://kraken.re/
- Pesos eslavos en Zenodo (referencia `7755483`): https://zenodo.org/record/7755483
