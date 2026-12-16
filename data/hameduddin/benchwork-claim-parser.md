# hameduddin/benchwork-claim-parser

## Resumen

`benchwork-claim-parser` es un modelo de análisis sintáctico multitaréa especializado en reivindicaciones de patentes, desarrollado por el usuario de Hugging Face `hameduddin`. Se construye mediante ajuste fino del encoder `nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large` y resuelve de forma conjunta tres tareas: etiquetado POS con 50 etiquetas Penn Treebank, chunking superficial BIO con 9 etiquetas y análisis de dependencias con 31 relaciones Universal Dependencies más arcos biaffine decodificados mediante el algoritmo Chu-Liu-Edmonds de árbol de expansión mínima con raíz única.

El modelo está pensado para ejecutarse localmente con baja latencia (16 ms p50 en CPU para secuencias de 128 tokens con Core ML) y mantiene paridad exacta de argmax entre PyTorch, ONNX y Core ML (0 flips por millón). Su relevancia radica en que aborda un nicho poco cubierto, el análisis estructural de reivindicaciones de patente en inglés, con artefactos listos para producción en formato ONNX (116 MB) y Core ML, además de pesos PyTorch.

La arquitectura es un transformer encoder compacto de 6 capas y dimensión oculta 384, derivado por destilación de RoBERTa Large. El modelo solo soporta inglés y se distribuye bajo licencia CC BY-SA 4.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6-H384, destilado de RoBERTa Large) con cabezas multitaréa POS, BIO y biaffine dependency parsing |
| Parametros totales | no disponible (repo de 0,3 GB; ONNX autocontenido de 116 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens con esquema de ventaneo `(preamble + element)` para reivindicaciones largas; buckets Core ML de 128/256/512 |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y Core ML sin cuantización declarada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 para pesos; Apache 2.0 para código, scripts y runtimes Swift/Python |
| Formato de pesos | PyTorch (`best.pt`), ONNX (`c2_parser.onnx`, 116 MB), Core ML (`c2_parser.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo parte del encoder `nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large`, un transformer de 6 capas y dimensión oculta 384 obtenido por destilación de RoBERTa Large. Sobre ese encoder se añaden cabezas multitaréa que predicen simultáneamente etiquetas POS (50 clases Penn Treebank), etiquetas BIO de chunking (9 clases: `O`, `B/I-NP`, `B/I-VP`, `B/I-PP`, `B/I-CLAUSE`) y relaciones de dependencia (31 relaciones Universal Dependencies) con arcos biaffine decodificados mediante Chu-Liu-Edmonds con raíz única.

El entrenamiento utiliza un profesor plateado (silver teacher) de Stanza, lo que explica la procedencia Share-Alike de UD-EWT y UD-GUM y la elección de licencia CC BY-SA 4.0 para los pesos. El repositorio incluye scripts de entrenamiento (`training/train_c2.py`), exportación a Core ML con `EnumeratedShapes` para buckets 128/256/512 (`training/export_coreml.py`), exportación a ONNX (`scripts/export_onnx.py`) y herramientas de paridad. La model card menciona un proceso de adjudicación por aprendizaje activo, aunque no se detallan el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Etiquetado POS con 50 etiquetas Penn Treebank sobre texto de reivindicaciones de patente en inglés.
- Chunking superficial BIO con 9 etiquetas (`O`, `B/I-NP`, `B/I-VP`, `B/I-PP`, `B/I-CLAUSE`).
- Análisis de dependencias con 31 relaciones Universal Dependencies y arcos biaffine decodificados mediante Chu-Liu-Edmonds de raíz única.
- Ventaneo `(preamble + element)` para procesar reivindicaciones de longitud arbitraria más allá de la ventana de 512 tokens.
- Inferencia local en tres backends con paridad exacta de argmax: PyTorch, ONNX y Core ML (0 flips por millón).
- Ejecución en CPU con latencias bajas (16/36/83 ms p50 en buckets 128/256/512 con Core ML).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de etiquetado de tokens.

## Casos de uso

- Análisis estructural de reivindicaciones en pipelines de propiedad industrial: el modelo descompone cada reivindicación en sintagmas nominales, verbales, preposicionales y cláusulas, lo que permite indexar y comparar reivindicaciones entre patentes de forma automática.
- Extracción de relaciones de dependencia para construcción de grafos de reivindicaciones: las 31 relaciones UD y los arcos biaffine permiten reconstruir dependencias entre elementos (por ejemplo, qué término modifica a qué sintagma nominal) en herramientas de análisis de libertad de operación.
- Búsqueda y recuperación semántica sobre corpus de patentes: las etiquetas POS y BIO sirven como características para indexación, filtrado y agrupación de reivindicaciones por estructura sintáctica.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con latencias de decenas de milisegundos, es adecuado para digitalizar y analizar grandes volúmenes de patentes en infraestructura convencional.
- Aplicaciones móviles o de escritorio en macOS/iOS: la exportación a Core ML con `EnumeratedShapes` (128/256/512) y el runtime Swift permiten integrar el parser en apps nativas de Apple sin dependencias de servidor.
- Validación y control de calidad de anotaciones lingüísticas: los scripts de paridad PyTorch/ONNX/Core ML y las métricas de desarrollo permiten usar el modelo como referencia para auditar anotaciones humanas o de otros sistemas en corpus de patentes.
- Sistemas de resumen y reescritura de reivindicaciones: la segmentación en chunks y dependencias facilita la generación de resúmenes estructurados o la reformulación controlada de reivindicaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo gold `c2-minilm-l6-cased-gold` (época 6, 18.611 tokens):

| Metrica | Valor |
|---|---:|
| BIO NP F1 | 99,16 % |
| BIO Token Accuracy | 99,60 % |
| POS Accuracy | 98,65 % |
| Verb / Non-Verb Accuracy | 99,49 % |
| UAS (Unlabeled Attachment) | 95,34 % |
| LAS (Labeled Attachment) | 93,92 % |
| Latencia Core ML (buckets 128 / 256 / 512, CPU) | 16 ms / 36 ms / 83 ms p50 |
| Flips PyTorch ↔ Core ML / ONNX (argmax) | 0 ppm (coincidencia exacta) |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX ocupa 116 MB y el repositorio completo 0,3 GB, lo que sugiere huella de memoria muy reducida (del orden de cientos de MB en FP32).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU (latencia Core ML medida en CPU). Cualquier GPU consumer (RTX 4090, etc.) o profesional (A100, H100) puede ejecutarlo sin problemas, pero no aporta ventajas declaradas frente a CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del encoder (6 capas, 384 de dimensión oculta).
- Opciones de despliegue: PyTorch (`weights/pytorch`), ONNX Runtime (`weights/onnx`, backend `onnx` en `ClaimParser`), Core ML (`weights/coreml`, runtime Swift `BenchworkClaimParser`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de token classification.
- Latencia y throughput estimados: Core ML en CPU con buckets 128/256/512 da 16 ms / 36 ms / 83 ms p50; no se publica throughput (tokens/s) ni latencias para ONNX o PyTorch.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia estructural, el modelo se basa en `nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large` (encoder de 6 capas, 384 de dimensión oculta, inglés), pero no se dispone de datos comparativos de rendimiento frente a otros parsers de dependencias o etiquetadores POS como los de Stanza o spaCy en el dominio de patentes.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benchwork-claim-parser | no disponible (encoder MiniLMv2-L6-H384) | 512 tokens (con ventaneo) | POS + BIO + dependency parsing en reivindicaciones | CC BY-SA 4.0 (pesos) / Apache 2.0 (código) | Hugging Face, ONNX, Core ML |
| nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large | no disponible | no disponible | Encoder generalista | no disponible | Hugging Face |
| Stanza (UD-EWT / UD-GUM) | no disponible | no disponible | Dependency parsing general | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Dominio restringido a reivindicaciones de patentes: el rendimiento fuera de ese registro lingüístico no está documentado.
- La ventana de 512 tokens exige el esquema de ventaneo `(preamble + element)` para reivindicaciones largas; sin ese preprocesado, las reivindicaciones extensas pueden truncarse.
- Los pesos se distribuyen bajo CC BY-SA 4.0 por la procedencia Share-Alike de UD-EWT y UD-GUM del profesor plateado de Stanza; el uso comercial está permitido con atribución y compartir igual, pero impone obligaciones de licencia que deben revisarse antes de integrar en productos propietarios.
- El código, los scripts y los runtimes Swift/Python están bajo Apache 2.0, por lo que la licencia de los pesos y la del código difieren.
- Riesgo de alucinación estructural: el parser puede producir análisis sintácticos plausibles pero incorrectos en construcciones atípicas; la propia model card advierte de que los análisis sintácticos son ayudas de análisis lingüístico y no constituyen construcción legal de reivindicaciones ni opiniones de infracción o validez.
- No se publican datos sobre sesgos, robustez ante adversariales ni evaluación fuera del conjunto de desarrollo gold.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/hameduddin/benchwork-claim-parser
- Modelo base: https://huggingface.co/nreimers/MiniLMv2-L6-H384-distilled-from-RoBERTa-Large
- Documentación del modelo (referenciada en la model card): `docs/MODEL-CARD.md`
- Guía de anotación de dependencias (referenciada): `docs/dependency-guideline.md`
- Avisos de terceros (referenciado): `THIRD-PARTY-NOTICES.md`
- Guía de contribución (referenciada): `CONTRIBUTING.md`
- Scripts de entrenamiento y exportación (referenciados): `training/train_c2.py`, `training/export_coreml.py`, `scripts/export_onnx.py`
