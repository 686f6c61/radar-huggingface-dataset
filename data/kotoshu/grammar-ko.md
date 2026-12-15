# kotoshu/grammar-ko

## Resumen

kotoshu/grammar-ko es un modelo de corrección gramatical y ortográfica (GEC, *grammar error correction*) para coreano, desarrollado por el autor independiente kotoshu. Se trata de la versión v2 de su línea de modelos de corrección gramatical en coreano, que sustituye a la v1 basada en mDeBERTa y que en esta iteración emplea un encoder DeBERTa-v3-base con decodificación de estilo GECToR, exportado como un único archivo ONNX en fp16.

El modelo resuelve la detección y corrección de errores en texto coreano mediante un enfoque de etiquetado de tokens (*tagger*): en lugar de generar la frase corregida de forma autoregresiva, predice etiquetas de edición (típicamente sustituciones) sobre cada token, lo que permite una inferencia rápida y determinista. Está pensado para integrarse en productos de escritura, correctores y pipelines de procesamiento de texto en coreano.

La relevancia de esta versión radica en la mejora medida frente a la v1: en un conjunto de evaluación fijo de 1.582 frases con 643 ediciones de referencia, el F0.5 sube de 0,3944 a 0,5558 (un +41 %), con un recall 2,3 veces mayor. El repositorio ocupa 0,7 GB e incluye los artefactos de servicio (ONNX, vocabulario, etiquetas y mapa de caracteres).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-base con decodificacion tipo GECToR (etiquetado de ediciones) |
| Parametros totales | no disponible (base DeBERTa-v3-base; cifra exacta no indicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_len 128 tokens durante el entrenamiento |
| Tipos de cuantizacion | Pesos en fp16 con nodos Cast-to-fp32 en ONNX; el autor indica que DeBERTa se distribuye sin int8 |
| Idiomas soportados | Coreano (ko) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | ONNX (`gec-tagger.int8.onnx`), mas `labels.json`, `pieces.json` y `charsmap.json` |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base y se entrena como un *tagger* de corrección gramatical al estilo GECToR: el encoder produce representaciones por token y la cabeza de decodificación emite etiquetas de edición, con un perfil de ediciones exclusivamente de tipo REPLACE según la model card. El entrenamiento se realizó en bf16 con 3 rondas, cada una compuesta de 4 épocas estándar más 2 épocas con ponderación KEEP (keep = 0,3) a una tasa de aprendizaje dividida por 10, con longitud máxima de 128 tokens y un tokenizador slow-spm con alineación por palabra.

El corpus de corrupción utilizado contiene 359.212 pares, pertenecientes a la familia de corpus *balanced-pack* (`ko_v10_gector.jsonl`, verificado a 1,00 ediciones por frase y perfil all-REPLACE), sobre la que ya se entrenó la línea v1, reconstruido con semilla 20261123. No se menciona en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de este paquete de corrupción.

## Capacidades

- Detección y corrección de errores gramaticales y ortográficos en coreano mediante etiquetado de ediciones (perfil REPLACE).
- Decodificación en una sola ronda (*1 round*) sobre la ruta de servicio SpmBpe.
- Tokenizador SpmBpe propio sobre un vocabulario podado de 55.132 piezas (`pieces.json`).
- Umbral de confianza configurable (`MIN_CONFIDENCE`) con valor por defecto calibrado de 0,7 en `serving.json`.
- Artefacto ONNX único apto para arm64 y x86.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo *thinking*.

## Casos de uso

- Corrección ortográfica y gramatical en editores de texto y correctores de coreano: el modelo etiqueta ediciones sobre la frase de entrada y devuelve las sustituciones con una confianza asociada, integrándose como paso de post-procesado en un corrector de escritorio o web.
- Revisión de textos en plataformas de publicación (blogs, foros, documentación): al ser un tagger no autoregresivo, la latencia es baja y el coste de cómputo reducido, adecuado para revisar muchas frases cortas.
- Normalización de texto en pipelines de NLP en coreano: limpiar errores tipográficos antes de tareas posteriores como clasificación, extracción de entidades o indexación de búsqueda.
- Filtrado de calidad en corpus de entrenamiento: aplicar el corrector sobre grandes volúmenes de texto para detectar y corregir errores sistemáticos antes de usarlos en otros modelos.
- Asistencia en la escritura para usuarios no nativos: señalar sustituciones de alta confianza (umbral 0,7) para no generar falsos positivos en frases ya correctas.
- Servicio embebido en aplicaciones móviles o de borde: el artefacto ONNX con nodos Cast-to-fp32 es compatible con arm64 y x86, lo que permite desplegarlo en dispositivos sin GPU dedicada.
- Evaluación comparativa de correctores: servir como referencia reproducible en la misma rebanada fija de 1.582 frases usada por el autor para medir mejoras entre versiones.

## Benchmarks y rendimiento

Datos publicados en la model card sobre una rebanada fija de evaluación (held-out, corruption-gold, 1.582 frases / 643 ediciones, 872 frases limpias mantenidas limpias por ambos modelos, decodificación en 1 ronda):

| Metrica | grammar-ko v2 (deberta) | grammar-ko v1 (mdeberta) |
|---|---|---|
| F0.5 | 0,5558 | 0,3944 |
| Precision | 0,6378 | 0,61 |
| Recall | 0,367 | 0,16 |

Barrido de calibración del umbral `MIN_CONFIDENCE` sobre la misma rebanada:

| MIN_CONFIDENCE | F0.5 | Precision | Recall |
|---|---|---|---|
| 0,0 | 0,5558 | 0,6378 | 0,367 |
| 0,3 | 0,5569 | 0,6396 | 0,367 |
| 0,5 | 0,5632 | 0,6501 | 0,367 |
| 0,7 (por defecto) | 0,5821 | 0,6821 | 0,367 |

El autor señala que el barrido mejora al subir el umbral (encoder sensible a calibración) y que la ganancia de precisión es gratuita hasta mc 0,5 sin pérdida de recall. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,7 GB y el artefacto es un ONNX en fp16, por lo que la huella en memoria es del orden de cientos de MB a ~1 GB según el runtime.
- GPU recomendadas: no se especifican; al ser un encoder base con max_len 128, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para un modelo de ~0,2-0,4 GB en fp16; el autor no da cifras concretas.
- Opciones de despliegue: el autor distribuye un artefacto ONNX con tokenizador SpmBpe propio (`pieces.json`, `labels.json`, `charsmap.json`) y un decodificador Ruby (`Ruby-ship-decoder`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un tagger no generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 (rebanada del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grammar-ko v2 (deberta) | no disponible (base DeBERTa-v3-base) | 128 tokens (entrenamiento) | 0,5558 | CC-BY-NC-SA-4.0 | ONNX en el repo |
| grammar-ko v1 (mdeberta) | no disponible | no disponible | 0,3944 | CC-BY-NC-SA-4.0 | En el historial del repo |
| Otros correctores coreanos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación publicada es frente a la versión anterior del mismo autor; no hay datos de modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia, lo que impide su integración en productos comerciales sin permiso del autor.
- Perfil de ediciones exclusivamente REPLACE: no cubre inserciones ni borrados, por lo que errores que requieran añadir o eliminar tokens no se corrigen.
- Longitud máxima de 128 tokens en entrenamiento: las frases más largas pueden requerir troceado y perder contexto entre fragmentos.
- Recall bajo (0,367): el modelo prioriza precisión sobre cobertura; muchas ediciones reales no se detectan.
- Riesgo de falsos positivos en texto ya correcto: aunque el umbral por defecto (0,7) reduce el problema, el autor advierte de que el encoder es sensible a calibración.
- Solo coreano: no hay soporte multilingüe declarado.
- No se han publicado datos de sesgos, alucinación en sentido generativo (no aplica al ser un tagger) ni evaluaciones fuera de la rebanada del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; el soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/kotoshu/grammar-ko
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
