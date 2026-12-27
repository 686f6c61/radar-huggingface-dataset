# adhithyan15/medical-byte-reader-v2

## Resumen

Medical Byte Reader v2 es un modelo de etiquetado de tokens (token classification) desarrollado por Adhithya Rajasekaran, investigador independiente, diseñado para extraer observaciones clínicas con enlace a la fuente a partir de notas médicas sintéticas cortas en inglés. El modelo opera a nivel de byte sobre entradas de entre 1 y 128 bytes UTF-8 y devuelve, junto a cada hallazgo, los intervalos exactos en bytes, las citas literales del texto original, atributos semánticos y las lagunas no cubiertas del texto.

Con 233.875 parámetros, dos capas Transformer y una implementación propia en NumPy que se ejecuta íntegramente en CPU, es un modelo de investigación acotado, no validado clínicamente y con un vocabulario conceptual limitado a un currículo existente de 58 conceptos. Su relevancia es metodológica: demuestra que un lector de bytes de tamaño mínimo puede localizar y clasificar observaciones médicas con trazabilidad exacta al texto fuente, sin depender de `transformers.AutoModel` ni de GPU.

El modelo se publica bajo licencia MIT y está orientado a experimentación reproducible, no a despliegue diagnóstico ni a tratamiento de datos identificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, anchura 96, 4 cabezas de atención, feedforward de anchura 288; cabeza BIO a nivel de byte y 7 cabezas factorizadas (kind, subject, predicate, value, polarity, certainty, time) |
| Parametros totales | 233.875 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1 a 128 bytes UTF-8 de entrada; las notas más largas se rechazan en lugar de truncarse |
| Tipos de cuantizacion | No disponible (pesos en precisión nativa; no se documentan esquemas de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos propios leídos por código local (sin pesos safetensors ni GGUF publicados); 944.596 bytes en disco, SHA-256 `a2fa0166fd882f04ab1910c3229018a7a6fda6cf7e3ed8eb48274d1055b73173` |

## Arquitectura y entrenamiento

El modelo es un Transformer de dos capas con anchura 96, cuatro cabezas de atención y capa feedforward de anchura 288, que procesa la entrada directamente como bytes. La cabeza principal es una BIO de etiquetado por byte para localizar intervalos; siete cabezas factorizadas predicen independientemente tipo, sujeto, predicado, valor, polaridad, certeza y tiempo. El ámbito conceptual se limita a un currículo de 58 conceptos ya existente, no a vocabulario médico general. La arquitectura está implementada en NumPy y no usa `transformers.AutoModel`; la inferencia no requiere GPU ni JAX.

La versión v2 se inicializó con warm start desde los pesos de v1 y un optimizador AdamW nuevo. Completó 43.750 actualizaciones con batch 32: 1.000.000 de notas originales únicas más 300.000 notas objetivo únicas, seguidas de un ensayo fijo, totalizando 1.400.000 muestras procesadas. Las etiquetas y las reglas clínicas fueron redactadas por un asistente y no han sido revisadas por especialistas. Solo se registró una semilla de entrenamiento. Los pesos ocupan 944.596 bytes y el repositorio, según la información de Hugging Face, tiene un tamaño de 0.0 GB.

## Capacidades

- Extracción de observaciones médicas con intervalos exactos en bytes y citas literales del texto fuente.
- Etiquetado BIO por byte para localización de menciones.
- Predicción factorizada de siete atributos semánticos: tipo, sujeto, predicado, valor, polaridad, certeza y tiempo.
- Detección de lagunas no cubiertas del texto (uncovered gaps).
- Filtrado de candidatos retenidos (withheld candidates) en la salida.
- Validación de bytes UTF-8 en la entrada, con rechazo explícito de notas de más de 128 bytes.
- Ejecución local sin GPU, sin red y sin `transformers`.
- No soporta: visión, audio, tool calling, function calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Anotación asistida de notas clínicas sintéticas en investigación: el modelo devuelve spans con cita literal en bytes, lo que permite auditar cada extracción contra el texto original en pipelines de etiquetado.
- Generación de datos de evaluación reproducibles: gracias a la salida determinista en CPU y a los hashes documentados, sirve para construir conjuntos de regresión con trazabilidad exacta de payload y revisión.
- Prototipado de pipelines de extracción de entidades a nivel de byte: útil para estudiar segmentación por bytes frente a tokenización subword en textos muy cortos (1 a 128 bytes).
- Validación de código de inferencia en entornos restringidos: al no depender de `transformers.AutoModel`, puede ejecutarse en entornos sin red y con Python 3.12 y NumPy, con `OPENBLAS_NUM_THREADS=1`.
- Estudio de calibración de confianza: al exponer certeza y probabilidad incalibrada de forma explícita, permite analizar por qué la confianza del modelo no equivale a probabilidad clínica.
- Investigación comparativa en etiquetado médico sintético: como línea base de 233.875 parámetros, es punto de referencia para comparar modelos más grandes sobre el mismo currículo de 58 conceptos.
- Reproducción de resultados con verificación de integridad: el `RELEASE_MANIFEST.json` y el hash de pesos permiten comprobar que un experimento se ejecutó sobre el mismo checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| F1 exacto span + significado (lector crudo) | 89,74% | Test sintético v2 congelado de 4.096 notas |
| F1 exacto span + significado (con grounding CPU) | 94,90% | Etapa de grounding separada, sin cambios |
| Exact-note accuracy con grounding | 92,72% | La puntuación incluye componente no neural |
| Comparativas con BERT o modelos clínicos | No disponible | No hay comparativas completas en esta versión |

Los datos proceden de un test sintético congelado de 4.096 notas generado con la misma gramática compartida. El rendimiento en disposiciones composicionales nuevas es más débil y el rendimiento en la gramática original regresó. El grounding es un componente de sistema separado; sus puntuaciones no deben presentarse como precisión exclusivamente neural.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia se ejecuta íntegramente en CPU. Los pesos ocupan 944.596 bytes.
- GPU recomendadas: no se requiere GPU; el autor documenta ejecución en CPU con NumPy. No hay recomendaciones de A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo: sí, aunque es innecesaria; también cabe en CPU sin aceleración.
- Opciones de despliegue: script local `infer.py` con Python 3.12, entorno virtual y `requirements-inference.txt`, usando `OPENBLAS_NUM_THREADS=1`. No usa `transformers.AutoModel` y no tiene endpoint de inferencia alojado configurado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se publican medidas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical Byte Reader v2 | 233.875 | 128 bytes de entrada | F1 exacto 89,74% crudo / 94,90% con grounding en test sintético de 4.096 notas | MIT | Repositorio local de candidato; se describe como candidato de release hasta su subida |
| BERT clínico o biomédico | No disponible | No disponible | No comparado en esta versión | No disponible | No aplica |
| Modelos frontera | No disponible | No disponible | No comparado en esta versión | No disponible | No aplica |

No se han publicado comparativas completas con BERT, BERT biomédico, datos clínicos independientes ni modelos frontera en esta versión. La comparación con alternativas de la misma categoría queda, por tanto, no disponible.

## Limitaciones y advertencias

- No está validado clínicamente y no debe usarse para decisiones diagnósticas o de tratamiento.
- Alcance conceptual limitado al currículo de 58 conceptos, no al vocabulario médico general.
- Entradas restringidas a 1 a 128 bytes UTF-8; las notas más largas se rechazan, no se truncan.
- El rendimiento en disposiciones composicionales nuevas es más débil y la gramática original ha regresado.
- Las etiquetas y las reglas clínicas fueron redactadas por un asistente y no han sido revisadas; además, solo se registró una semilla de entrenamiento.
- Se usó gramática sintética compartida y conjuntos de regresión previamente expuestos, lo que limita las afirmaciones de generalización.
- No hay comparativas completas con BERT, BERT biomédico, datos clínicos independientes ni modelos frontera en esta versión.
- La confianza del modelo no es una probabilidad clínica calibrada. Las citas válidas en bytes no garantizan una interpretación correcta.
- La etapa de grounding es un componente separado del modelo; sus puntuaciones no equivalen a precisión neural pura.
- No se importaron registros MIMIC con credenciales ni versiones completas de RxNorm para este entrenamiento.
- El autor advierte de no incluir registros médicos identificables en ejemplos ni en informes de problemas.
- La ejecución local no implica cumplimiento de privacidad ni confinamiento completo del sistema operativo.
- Licencia MIT para el código y los pesos; las instantáneas de fuentes mantienen sus propias licencias y atribuciones.
- Los hashes documentados detectan cambios respecto al inventario, pero no constituyen una firma del editor.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/medical-byte-reader-v2
- Repositorio fuente (commit congelado `bbb2c6131b836de8bb2c4206d85c99cc48e5295c`): https://github.com/adhithyan15/coding-adventures/tree/bbb2c6131b836de8bb2c4206d85c99cc48e5295c/code/specs/data/medical-shorthand
- DOI del informe: https://doi.org/10.5281/zenodo.25544473
- Documentos referenciados en la model card: `TRAINING_REPORT.json`, `RESTART_TRAINING.md`, `EVALUATION.md`, `RELEASE_MANIFEST.json`, `LICENSE`, `THIRD_PARTY_NOTICES.md`, `runtime/source_synth/SOURCES.md` y `runtime/source_synth/basis/registry.json`
