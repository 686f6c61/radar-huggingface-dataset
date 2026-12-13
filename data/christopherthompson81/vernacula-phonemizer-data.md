# christopherthompson81/vernacula-phonemizer-data

## Resumen

vernacula-phonemizer-data no es un modelo de lenguaje, sino un repositorio de datos y artefactos auxiliares que consume el motor de conversión grafema-fonema (G2P) vernacula-phonemizer, implementado en TypeScript, C# y Rust. Contiene léxicos, tablas de reglas, manifiestos y pequeños modelos ONNX cuantizados a int8 que el motor lee en tiempo de ejecución para transcribir texto a IPA (Alfabeto Fonético Internacional).

El repositorio lo mantiene christopherthompson81 y su función es empaquetar de forma versionada todos los recursos lingüísticos que necesita el fonemizador, de modo que una clave de datos como `languages/english/g2p-dict.tsv` corresponde a una ruta dentro del propio repositorio. La revisión actual está etiquetada como `2395cd31` y se construyó a partir del commit `2395cd317721f0215543370cebcbe8a9362b5dd7` del motor, por lo que se recomienda fijar la misma etiqueta en la revisión git del motor para garantizar la compatibilidad.

Su relevancia radica en que concentra recursos de múltiples idiomas (entre ellos inglés, japonés y sindhi) con una política de licencias por fichero, lo que lo convierte en una pieza crítica para pipelines de síntesis de voz, reconocimiento de habla y herramientas de pronunciación que necesiten una capa G2P reproducible y auditable. El tamaño del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de datos con modelos ONNX int8 para G2P; no es un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | int8 (modelos ONNX incluidos, p. ej. `sd-g2p-tagger.int8.onnx`) |
| Idiomas soportados | inglés, japonés, sindhi (mencionados explícitamente); conjunto completo no disponible |
| Licencia | per-file (MIT para el trabajo propio; CC0, CC-BY, CC-BY-SA, GPL-3.0 y dos licencias a medida en ficheros derivados) |
| Formato de pesos | ONNX int8, TSV, TXT y manifiestos |
| Tamano del repositorio | ~0,1 GB |
| Version | etiqueta `2395cd31` |
| Descargas | 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo en el sentido habitual. Su contenido son artefactos de datos: léxicos en TSV, tablas de reglas, manifiestos de configuración y clasificadores G2P exportados a ONNX con cuantización int8. Estos artefactos los consume el motor vernacula-phonemizer en sus implementaciones TypeScript, C# y Rust, que los carga en tiempo de ejecución según la clave de datos solicitada.

La organización interna separa los recursos por idioma (por ejemplo `languages/english/`, `languages/japanese/`, `languages/sindhi/`). Algunos idiomas combinan léxico y etiquetador neuronal (el sindhi incluye `sindhi-lexicon.tsv` y `sd-g2p-tagger.int8.onnx`), mientras que otros se apoyan en diccionarios y ficheros de respaldo (`readings.tsv`, `fallback.tsv`, `adverbs.txt` en japonés). No se dispone de información sobre el proceso de entrenamiento de los modelos ONNX, el volumen de datos empleado ni las técnicas de optimización aplicadas más allá de la cuantización a int8.

## Capacidades

- Conversión grafema-fonema (G2P) a representación IPA para los idiomas cubiertos por el repositorio.
- Suministro de léxicos de pronunciación en formato TSV para consulta directa.
- Tablas de reglas y ficheros de respaldo para resolver palabras fuera de léxico.
- Clasificación/etiquetado fonético mediante modelos ONNX int8 (por ejemplo, el etiquetador de sindhi).
- Soporte multiidioma con recursos separados por idioma.
- Integración con tres implementaciones del motor (TypeScript, C# y Rust).
- Versionado reproducible mediante etiquetas que se fijan al commit del motor.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidad de agentes.

## Casos de uso

- Síntesis de voz (TTS): el motor puede obtener la transcripción IPA de cada palabra antes de alimentar el sintetizador, usando los léxicos y reglas de este repositorio para idiomas como inglés o japonés.
- Reconocimiento automático del habla (ASR): conversión de transcripciones ortográficas a fonemas para alinear léxicos de pronunciación y modelos acústicos.
- Herramientas de aprendizaje de idiomas: generación de transcripciones IPA de palabras y frases para aplicaciones de pronunciación, apoyándose en los diccionarios incluidos.
- Procesamiento de sindhi: uso del léxico y del etiquetador ONNX int8 para obtener fonemas de texto en sindhi en aplicaciones de accesibilidad o transcripción.
- Diccionarios y correctores de pronunciación: consulta directa de `g2p-dict.tsv` y ficheros de respaldo para validar o sugerir pronunciaciones.
- Pipelines de investigación lingüística: reproducción exacta de experimentos fijando la etiqueta `2395cd31` junto al commit del motor, lo que permite auditar qué recursos se usaron en cada ejecución.
- Despliegue embebido: los modelos ONNX int8 y los ficheros TSV son ligeros y aptos para entornos con recursos limitados donde no cabe un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos ONNX int8 incluidos son pequeños y no requieren GPU dedicada en la mayoría de casos.
- GPU recomendadas: no disponible; la inferencia G2P con modelos int8 puede ejecutarse en CPU.
- GPU de consumo: previsiblemente compatible con cualquier GPU de consumo o incluso solo CPU, aunque no se aportan cifras oficiales.
- Opciones de despliegue: el repositorio está pensado para el motor vernacula-phonemizer (TypeScript, C# y Rust); también puede consumirse con ONNX Runtime para los ficheros `.onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre alternativas comparables en la documentación proporcionada. Se puede mencionar como referencia genérica la familia de herramientas G2P (por ejemplo, eSpeak NG o Epitran), pero no se aportan datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa; por tanto, se indica "no disponible".

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La licencia no es única: cada fichero conserva su licencia de origen (CC0, CC-BY, CC-BY-SA, GPL-3.0 y dos licencias a medida), lo que obliga a revisar `LICENSES/PROVENANCE.md` y los sidecars `*.PROVENANCE.md` antes de redistribuir.
- Atribuciones obligatorias por nombre: los ficheros de japonés derivan de JMdict/EDICT y KANJIDIC (EDRDG, CC-BY-SA 4.0) y el léxico de sindhi procede de SindhiLanguage.org, preparado por Amar Fayaz Buriro; deben respetarse en cualquier redistribución.
- La licencia GPL-3.0 en ficheros derivados puede condicionar el uso comercial o la integración en productos propietarios.
- Cobertura idiomática limitada a los idiomas incluidos; no se documenta una lista completa.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- La calidad de la transcripción depende de los léxicos y reglas de cada idioma; no se aportan métricas de precisión (por ejemplo, tasa de error de fonema).
- Es necesario fijar la etiqueta `2395cd31` para garantizar la compatibilidad con el motor; mezclar revisiones puede provocar fallos de carga.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de contexto porque no aplican a un repositorio de datos G2P.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/christopherthompson81/vernacula-phonemizer-data
- Motor vernacula-phonemizer: https://github.com/christopherthompson81/vernacula-phonemizer
- Fichero de procedencia de licencias: https://huggingface.co/christopherthompson81/vernacula-phonemizer-data/blob/2395cd31/LICENSES/PROVENANCE.md
- Licencia EDRDG (JMdict/EDICT, KANJIDIC): https://www.edrdg.org/edrdg/licence.html
- Sindhi Open Lexicon: https://sindhilanguage.org/
