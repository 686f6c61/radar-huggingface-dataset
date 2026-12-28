# frohrweck/rediscover-models

## Resumen
Rediscover Models es un repositorio de modelos de reconocimiento de texto (OCR) y de transcripcion manuscrita (HTR) orientado a documentos historicos y paleografia, publicado por el usuario frohrweck dentro del proyecto Rediscover. No es un modelo de lenguaje generativo, sino una coleccion de checkpoints de segmentacion de lineas y reconocimiento de escritura entrenados sobre corpus historicos con licencias permisivas. El repositorio se presenta como la "tier comercial" del proyecto: todos los checkpoints han sido auditados en tres capas (pesos base, anotaciones XML y licencias de las imagenes de las bibliotecas) para excluir restricciones no comerciales, que se derivan a repositorios separados con sufijo `-nc`.

Tecnicamente, el paquete combina dos familias: modelos de segmentacion de layout BLLA (2D-Conv de 4 canales, implementados como "model soups" con GroupNorm) y modelos de reconocimiento de linea (1D-BiLSTM basados en CATMuS/McCATMuS, y modelos Kraken 7 sobre base PP-OCRv6-medium). La cobertura linguistica es amplia en el ambito historico: aleman (Kurrent y Kanzlei), arabe, sirio, griego antiguo, latin, hebreo, eslavo eclesiastico, copto y ge'ez, ademas de cursiva moderna del siglo XVIII al XX en aleman, ingles y frances.

Su relevancia actual radica en que resuelve el cuello de botella de licencias en digitalizacion de patrimonio: permite desplegar HTR en entornos comerciales sin riesgo de clausulas NC, con pesos exportados a MLModel (CoreML) y ONNX/safetensors para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: 2D-Conv 4-ch BLLA (segmentacion de layout) y 1D-BiLSTM / Kraken 7 PP-OCRv6 (reconocimiento de linea) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision; la "ventana" se define por la imagen de pagina o linea) |
| Tipos de cuantizacion | no disponible (exportaciones nativas CoreML `.mlmodel` y ONNX/safetensors) |
| Idiomas soportados | ar, syr, grc, de, la, he, cu, cop, gez |
| Licencia | cc-by-sa-4.0 (con subcomponentes CC-BY-4.0, Apache-2.0 y MIT) |
| Formato de pesos | `.mlmodel` (CoreML), `.safetensors` (Kraken 7), ONNX |

## Arquitectura y entrenamiento
La segmentacion de lineas la resuelven checkpoints BLLA de 2D-Conv con 4 canales de entrada y normalizacion GroupNorm, construidos como "model soups": combinaciones ponderadas de checkpoints previos (por ejemplo, `0.55 × Wave 7 + 0.45 × Wave 10`, o `0.55 × Wave 6 + 0.45 × Wave 7 water_stain_bridge`). Todas parten de los pesos base `blla.mlmodel` de Kraken con licencia Apache-2.0. El reconocimiento de linea emplea 1D-BiLSTM partiendo de `CATMuS-Medieval 1.6` y `McCATMuS V1` (CC-BY-4.0), y modelos Kraken 7 sobre `pp-ocrv6-medium` (Apache-2.0, Zenodo 21788410).

El entrenamiento se realizo sobre corpus estrictamente permisivos (CC-BY-4.0 y MIT): ICDAR 2017 cBAD Complex, BBAW del siglo XV, BBAW Water-Damaged, ICFHR 2016, Konigsfelden Charters, Dresdner Hofdiarien 1673, Historisches Grundbuch Basel, Swiss Federal Council 1848-1903, ScaDS 10k, CATMuS-Modern EN+FR, Bentham-HTR y Bullinger del siglo XVI (CC-BY-SA-4.0). Se incorporaron datasets sinteticos propios bajo Apache-2.0 ("Synthetic Realism v2" y v3) que modelan manchas de agua, tinta violeta de anilina, lapiz grafito, sangrado de tinta humeda, bordes irregulares de folio y papel cuadriculado. No se documenta el numero total de tokens ni el uso de RLHF/DPO, por tratarse de modelos discriminativos.

## Capacidades
- Segmentacion de layout de pagina historica (BLLA): deteccion de lineas de texto y regiones en paginas complejas, con columnas multiples, miniaturas, iniciales colgantes y catenas bizantinas con marco en C.
- Transcripcion de escritura manuscrita (HTR) y texto impreso (OCR) sobre imagenes de linea.
- Escrituras historicas alemanas: Kurrent y Kanzlei (germanos tempranos del siglo XV-XIX).
- Cursiva moderna multilingue del siglo XVIII al XX en aleman, ingles y frances (incluye evaluacion sobre Bentham e IAM).
- Multiples sistemas de escritura historica: arabe, sirio, griego antiguo, latin, hebreo (zero-shot), eslavo eclesiastico, copto y ge'ez.
- Robustez ante degradaciones documentales: manchas de agua, sangrado de tinta, tinta humeda, papel cuadriculado y bordes de folio irregulares.
- Exportacion para inferencia en CPU mediante CoreML y ONNX, con routers ONNX ligeros incluidos.
- Lexicones historicos "zero-leakage" complementarios para el proyecto Rediscover.
- No incluye generacion de texto, razonamiento, tool calling, agentes, vision generativa ni audio.

## Casos de uso
- Digitalizacion comercial de fondos archivisticos: el paquete permite transcribir libros de actas y registros del siglo XV-XVII en aleman (Kanzlei/Kurrent) sin clausulas NC, usando los modelos `german_kanzlei_commercial_ppocrv6_ft.safetensors` y `german_kurrent_*_ft`.
- Pipeline de segmentacion sobre paginas complejas: los BLLA comerciales (Wave 7 como flagship) separan lineas en codices medievales multicolumna, catenas bizantinas y paginas con iniciales, paso previo necesario a cualquier reconocedor de linea.
- Archivistica de manuscritos ar previos a la imprenta: el BLLA Wave 9 alcanza 865 impactos de GT en arabe, y Wave 7 registra 0,4929 de Tri-F1 ahi, con capacidad zero-shot en hebreo (0,4311, 1.057 impactos), sin entrenamiento supervisado en ese script.
- Procesado de documentos danados por agua: caso especifico con Soporte BBAW Water-Damaged, donde Wave 9 alcanza 0,9093 y 866 impactos, y Wave 10 mejora la segmentacion alemana danada a 0,6988 Tri-F1.
- Transcripcion de caligrafia moderna para BYOD de ONG y empresas de digitalizacion: el modelo `modern_cursive_ppocrv6_ft` en su variante v3 procesa manuscritos del XVIII-XX anglo-francos con 3,14% CER en Bentham (54,8% exactos).
- Auditoria legal de activos digitalizados: el repo permite sustituir modelos con licencia NC por checkpoints certificados comerciales antes de publicar un producto SaaS de busqueda sobre archivos historicos.
- Extraccion de datos en investigacion paleografica con licencias abiertas: el paquete CC-BY-SA-4.0 permite redistribuir derivados si se respeta la atribucion y la puesta en abierto del resultado.

## Benchmarks y rendimiento

| Modelo / Checkpoint | Dataset / Metrica | Resultado | Referencia comparativa |
|---|---|---|---|
| `german_kanzlei_commercial_ppocrv6_ft.safetensors` | READ 2016 Bozen (CER) | 6,66% CER / 30,8% exactos | NC Kanzlei 6,98%; zero-shot 20,47% |
| `german_kanzlei_commercial_ppocrv6_ft.safetensors` | ICFHR 2016 | 0,8087 | NC Kanzlei 0,8017 |
| `german_kurrent_ppocrv6_ft_synth_v2` | gold12_kurrent (CER) | 18,78% CER (record) | version anterior 31,33%->28,60% en ScaDS-pad |
| `german_kurrent_ppocrv6_ft` | dresden (CER) | 4,26% CER | no disponible |
| `modern_cursive_ppocrv6_ft_synth_v3` | Bentham-HTR | 3,14% CER / 54,8% exactos | no disponible |
| `blla_wave7_commercial.mlmodel` | arabe (Tri-F1) | 0,4929 (record) | stock blla inferior |
| `blla_wave7_commercial.mlmodel` | hebreo zero-shot | 0,4311 / 1.057 impactos | stock blla inferior |
| `blla_wave9_commercial.mlmodel` | aleman danado por agua | 0,9093 / 866 impactos | Wave 7: 0,9069 / 857 |
| `blla_wave10_commercial.mlmodel` | aleman danado por agua (Tri-F1) | 0,6988 | Wave 7: 0,6907 |
| `blla_wave9_commercial.mlmodel` | arabe GT-hits | 865 | Wave 7: 853 (+12) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) por no aplicarse a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma cifrada; el repositorio pesa 2,8 GB en total y los modelos individuales de reconocimiento de linea son de tamano reducido, pensados para CPU.
- GPU recomendadas: no disponible. El diseno explicito prioriza inferencia en CPU mediante exportaciones CoreML y ONNX, por lo que no requiere auntentica GPU dedicada.
- Compatibilidad con GPU de consumidor: si, en la practica cualquier GPU consumer es innecesaria; cualquier CPU moderna con suficiente RAM para el modelo individual puede ejecutarlos.
- Opciones de despliegue: Kraken (libreria nativa, `library_name: kraken`), ONNX Runtime para los routers y modelos exportados, CoreML/`coremltools` en macOS y iOS. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama por no tratarse de un LLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto / Disposicion | Rendimiento documentado |
|---|---|---|---|---|
| `frohrweck/rediscover-models` | HTR/OCR historico (Kraken + BLLA + PP-OCRv6) | CC-BY-SA-4.0 (comercial safe) | Segmentacion por pagina, 9 idiomas historicos | Ver tabla de benchmarks; records en Kurrent, Kanzlei, Bentham, arabe |
| `frohrweck/rediscover-models-nc` | Especialistas de investigacion NC | Restricciones NC | Mismo dominio | no disponible |
| `CATMuS-Medieval 1.6` | HTR historico (1D-BiLSTM) | CC-BY-4.0 | Pesos base de la familia | 0,80+ en ICFHR 2016 en la variante fine-tuned |
| Stock `blla.mlmodel` (Kraken) | Segmentacion de layout | Apache-2.0 | Base de todos los BLLA soup | Inferior a Wave 5/6/7/9 en los barridos A/B documentados |
| `pp-ocrv6-medium` (PaddleOCR) | OCR generalista | Apache-2.0 | Base de la familia Kraken 7 | Zero-shot 20,47% CER en Bozen frente a 6,66% del fine-tuned |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan análisis de sesgo; el rendimiento esta sesgado hacia corpora occidentales y alemanes, con cobertura mas debil en los scripts minoritarios (copto, ge'ez).
- Riesgo de alucinacion: como todo HTR, puede producir transcripciones erroneas en manuscritos fuera de dominio; se recomienda comprobar CER en un conjunto local antes de produccion.
- Limitaciones de contexto e idioma: no incluye criptografia por imagen completa mas alla del BLLA; la lista de idiomas es cerrada y el "zero-shot" en hebreo documentado es solo para segmentacion (Wave 7), no para reconocimiento.
- Restricciones de licencia: `CC-BY-SA-4.0` obliga a mantener la misma licencia y a atribuir al autor; algunos subcomponentes tienen licencias derivadas (`CC-BY-SA-4.0` en `german_kurrent_ppocrv6_ft`, `CC-BY-4.0` en los BLLA, `Apache-2.0` en pesos base, `MIT` en datasets). Debe revisarse capa por capa antes de redistribuir pesos derivados; el codigo fuente del proyecto es Apache-2.0 separado.
- Caveats para produccion: el repositorio es un contenedor de 2,8 GB con multiples checkpoints; hay que seleccionar el modelo especifico y no tratar el repo completo como un unico modelo. El README mezcla modelos comerciales y referencias a modelos NC alojados en otros repositorios, lo que puede confundir en descargas.
- No se documentan ni smoke tests de inferencia, ni bias reports, ni evaluaciones independientes externas; la validacion procede de las cifras del propio autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/frohrweck/rediscover-models
- Repositorio NC (especialistas de investigacion): https://huggingface.co/frohrweck/rediscover-models-nc
- Repositorio NC hebreo-genizah: https://huggingface.co/frohrweck/rediscover-hebrew-genizah-nc
- Codigo fuente del proyecto Rediscover: https://github.com/Flokey82/rediscover
- Dataset PP-OCRv6-medium: Zenodo 21788410 (referencia citada en la model card)
- Dataset ICDAR 2017 cBAD Complex: Zenodo 257972 (referencia citada en la model card)
- Paper / demo: no disponible
