# loom-ai-org/parakeet-rnnt-0.6b-loom

## Resumen

Parakeet-RNNT 0.6B (export loom) es una reempaquetación del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-rnnt-0.6b` de NVIDIA NeMo, publicada por el colectivo loom-ai-org. No se trata de un modelo nuevo: los pesos son los originales de NVIDIA, sin modificar, pero se han convertido a un único fichero GGUF autocontenido que incluye las topologías de grafo, el tokenizador y el script de control necesarios para ejecutarlo con el motor loom.cpp y su binding de Python `loom-py-rt`.

El modelo resuelve transcripción de voz a texto en inglés con una arquitectura RNNT (Recurrent Neural Network Transducer) de aproximadamente 627 millones de parámetros. Frente al checkpoint original de NeMo, que requiere el stack de NVIDIA NeMo para su despliegue, esta exportación busca reducir la fricción de integración: un solo artefacto, una API de alto nivel (`model.speech2text.infer`) y soporte de streaming con actualizaciones incrementales del texto.

Es relevante ahora porque demuestra un patrón de distribución alternativo para modelos de audio: empaquetar el modelo junto con su grafo de ejecución en un formato portable, de forma análoga a lo que GGUF ha hecho para los modelos de lenguaje. La licencia CC-BY-4.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) de NVIDIA NeMo, exportada a grafo loom.cpp |
| Parametros totales | 626.898.017 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia gestionada por el driver) |
| Tipos de cuantizacion | no disponible (el repo publica un único GGUF, `parakeet-rnnt-0.6b.gguf`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 (heredada de `nvidia/parakeet-rnnt-0.6b`) |
| Formato de pesos | GGUF autocontenido (generado con loom-exporter) |
| Entrada | audio mono, float, 16 kHz |
| Timestamps | no emite tokens de timestamp; `result.timestamped` es False |
| Libreria | `loom-py-rt` (PyPI), motor `loom.cpp` |
| Tamano del repo | 22,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un RNNT, un transductor que combina un encoder acústico con un predictor y una red de unión para alinear secuencias de audio y texto sin necesidad de un modelo de lenguaje externo en el decodificado. Es la arquitectura que NVIDIA emplea en la familia Parakeet para ASR en inglés, orientada a transcripción de alta precisión con latencia contenida y compatible con decodificación en streaming.

Esta publicación no aporta información sobre el entrenamiento: no se detallan el número de tokens de audio, la composición del corpus, ni si hubo etapas de ajuste fino con RLHF o preferencias (poco habituales en ASR). Tampoco se documentan innovaciones técnicas propias del export más allá del empaquetado: el GGUF embebe las topologías de grafo, el tokenizador y un script de control (`model.driver_source` permite inspeccionarlo) que define los argumentos aceptados por el motor. Los pesos, según la model card, son idénticos a los del modelo base.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio mono a 16 kHz.
- Decodificación en streaming: `model.speech2text.stream()` acepta audio por fragmentos y devuelve actualizaciones incrementales; el campo `update.revised` indica si el texto previo ha cambiado.
- API de alto nivel por modalidad (`model.speech2text.infer`) con gestión interna de ventaneo, muestreo y ensamblado.
- Acceso a la capa de bajo nivel mediante `model.infer(...)`, que pasa argumentos directamente al driver embebido en el GGUF.
- Salida de texto con estructura de segmentos; al no emitir tokens de timestamp, los segmentos son un único intervalo que cubre el clip completo.
- Sin soporte de selección de idioma: el parámetro `language=` se ignora con aviso, ya que el modelo solo decodifica en inglés.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida.

## Casos de uso

- Transcripción por lotes de reuniones y entrevistas en inglés: el modelo procesa audio de 16 kHz y devuelve el texto completo con una sola llamada, lo que simplifica pipelines ETL de audio a texto sin depender del stack NeMo.
- Subtitulado en directo: la API de streaming permite empujar audio segundo a segundo y mostrar la transcripción a medida que crece; conviene comprobar `update.revised` para reflejar correcciones en la interfaz.
- Integración en aplicaciones Python sin infraestructura NVIDIA: al distribuirse como GGUF con binding `loom-py-rt`, se instala con pip y se ejecuta en el motor loom.cpp, reduciendo dependencias frente al entorno NeMo.
- Investigación en ASR comparativa: sirve como referencia RNNT de 0,6B con pesos originales de NVIDIA para experimentos de decodificación, alineamiento o evaluación de motores alternativos.
- Dictado y notas de voz en herramientas internas: la ventana de inferencia gestionada por el driver y el formato de audio fijo facilitan la captura desde micrófono en pasos de un segundo.
- Indexación y búsqueda de archivos de audio en inglés: transcripción masiva para alimentar motores de búsqueda o sistemas RAG sobre contenido hablado, dado el tamaño moderado del modelo.
- Prototipado de asistentes de voz en inglés: la API de streaming y la salida incremental permiten construir interfaces conversacionales con latencia baja sin montar un servidor de inferencia complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 626,9 millones de parámetros, los pesos en FP32 ocuparían unos 2,5 GB y en FP16 unos 1,25 GB, pero el repo publica un único GGUF de 22,6 GB (tamaño del repo completo) y no se especifica el tipo de cuantización del fichero, por lo que no puede confirmarse el consumo real.
- GPU recomendadas: no disponible. El modelo base es de NVIDIA NeMo y esta exportación se ejecuta sobre loom.cpp, pero la model card no detalla requisitos de GPU ni backend (CPU/GPU).
- ¿Cabe en GPU de consumo? No confirmado. Por número de parámetros sería viable en GPUs de consumo con memoria suficiente, pero la falta de datos sobre el formato del GGUF impide afirmarlo.
- Opciones de despliegue: `loom-py-rt` (PyPI, extra `[hub]`, versión >= 1.0.0) sobre el motor `loom.cpp`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-ai-org/parakeet-rnnt-0.6b-loom | 626,9 M | en | GGUF (loom.cpp) | CC-BY-4.0 | Export del modelo NVIDIA; pesos sin modificar |
| nvidia/parakeet-rnnt-0.6b | 626,9 M | en | NeMo (checkpoint original) | CC-BY-4.0 | Modelo base; requiere stack NeMo |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

La comparación con alternativas de la misma categoría (por ejemplo, otros RNNT o CTC de tamaño similar) no puede elaborarse con rigor porque la información disponible no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Solo inglés: no admite otros idiomas y el parámetro `language=` se ignora con aviso.
- No emite tokens de timestamp: `result.timestamped` es False y los segmentos devueltos cubren el clip completo, por lo que no deben interpretarse como fronteras elegidas por el modelo.
- Sin datos de benchmarks ni de entrenamiento en la información disponible; no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Riesgo de alucinación inherente a los modelos ASR: pueden aparecer palabras o frases no presentes en el audio, especialmente con ruido, acentos no vistos en entrenamiento o audio fuera de dominio.
- Sesgos no documentados: no se detallan sesgos por acento, género, edad o dialecto del inglés.
- Requisitos de hardware y cuantización no especificados: el GGUF único del repo no indica su tipo de cuantización, lo que dificulta planificar el despliegue en producción.
- Ecosistema joven: depende de `loom-py-rt` y `loom.cpp`, proyectos de loom-ai-org con adopción limitada (49 descargas, 0 likes en el momento de la consulta); conviene evaluar la madurez y el mantenimiento del motor antes de usarlo en producción.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar a NVIDIA y a loom-ai-org y conservar el aviso de licencia.
- El tamaño del repo (22,6 GB) es considerable para un modelo de 0,6B, lo que puede encarecer la descarga y el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/parakeet-rnnt-0.6b-loom
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Binding Python loom-py: https://github.com/loom-ai-org/loom-py
