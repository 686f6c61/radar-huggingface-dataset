# aiguancez/Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M

## Resumen

Qwen4-35B-A3B Uncensored Q6K-Q8 1M es una cuantización GGUF de la variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor de la cuantización es aiguancez, que publica este artefacto bajo el nombre de licencia qwen-research. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según se deduce del sufijo A3B y de la nomenclatura del modelo base.

La relevancia de esta ficha radica en tres factores: la ventana de contexto efectiva de 1.000.642 tokens verificada por el autor, la inclusión de decodificación especulativa mediante DFlash2 MTP y el soporte de visión a través de un proyector multimodal mmproj en BF16. El autor reporta pruebas de "aguja en un pajar" con 16/16 aciertos a 1M de contexto sobre una única RTX 5090 de 24 GB, lo que sitúa al modelo en un rango de despliegue poco habitual para contextos de esa magnitud.

No obstante, conviene subrayar que se trata de una cuantización de terceros sobre un modelo base del que no se proporcionan especificaciones oficiales en la información disponible. Los datos de arquitectura, entrenamiento y benchmarks del modelo original no están incluidos en la model card, por lo que esta ficha distingue explícitamente entre lo verificado por el autor de la cuantización y lo no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture-of-Experts (MoE), según nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B por token (según sufijo A3B); confirmación oficial no disponible |
| Longitud de contexto | 1.000.642 tokens (medido por el autor de la cuantización) |
| Tipos de cuantizacion | Q6_K con capa de salida en Q8; proyector visual mmproj en BF16 cargado como w4a8; KV cache en formato seal2 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF en 2 fragmentos: 00001 (cuerpo principal, 28,47 GiB) y 00002 (PLE, 20,27 GiB); total 48,74 GiB |
| Vision | mmproj-BF16.gguf (w4a8) |
| Decodificacion especulativa | DFlash2 MTP |
| Motor de inferencia | seppia v0.6.3 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B más allá de su condición de MoE con 35B parámetros totales y aproximadamente 3B activos. El autor de la cuantización menciona que los pesos de partida son "abliterated" (es decir, sometidos a una técnica de eliminación de direcciones de rechazo en el espacio de activaciones), lo que explica la etiqueta "uncensored". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica destacable de esta publicación es la combinación de cuantización Q6_K con calibración mediante imatrix, la separación del componente PLE en un segundo fragmento GGUF y la integración de decodificación especulativa DFlash2 MTP junto con un proyector visual cargado en w4a8. El autor reporta que el KV cache utiliza el formato seal2, lo que contribuye a mantener el consumo de VRAM dentro de los 18 GB de presupuesto configurado para una ventana de 1M de tokens. No se dispone de información sobre innovaciones de atención (attention linear, SSM híbrido, etc.) en el modelo base.

## Capacidades

- Generación de texto en chino e inglés, con soporte declarado únicamente para estos dos idiomas.
- Razonamiento de contexto largo: el autor verifica 16/16 aciertos en la prueba de aguja en un pajar a 1M de tokens.
- Procesamiento de imágenes mediante el proyector mmproj-BF16, cargado en w4a8.
- Decodificación especulativa con DFlash2 MTP, orientada a reducir la latencia en generación.
- Comportamiento "uncensored": los pesos abliterated eliminan parte de las respuestas de rechazo, según declara el autor (las "pruebas de rechazo" pasan, en sus palabras).
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso, modo thinking explícito ni capacidades de audio.

## Casos de uso

- Análisis de documentación extensa: con 1M de tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes completos o bases de código de gran tamaño en una sola pasada, evitando estrategias de chunking y recuperación fragmentada.
- Investigación sobre corpus legales o académicos: la ventana de contexto permite comparar secciones distantes de un mismo documento y mantener coherencia entre referencias cruzadas a lo largo de cientos de miles de tokens.
- Asistencia sobre repositorios de código: la combinación de contexto largo y capacidades de generación permite razonar sobre múltiples ficheros simultáneamente, aunque la ausencia de datos sobre tool calling limita la automatización de pipelines.
- Procesamiento de imágenes con texto asociado: el proyector visual permite describir, extraer información o responder preguntas sobre capturas, diagramas o documentos escaneados junto con su contexto textual.
- Despliegue en estación de trabajo con GPU de consumo: el autor demuestra inferencia a 1M de contexto en una RTX 5090 de 24 GB con presupuesto de 18 GB de VRAM, lo que habilita prototipos de contexto largo sin infraestructura de centro de datos.
- Experimentación en investigación sobre alineación y censura: al tratarse de una variante abliterated, resulta útil para estudiar el comportamiento de modelos sin rechazo y comparar con la versión base, siempre dentro de los límites de la licencia qwen-research.
- Evaluación de decodificación especulativa: la integración de DFlash2 MTP permite medir el impacto de drafters especulativos en throughput sobre hardware consumer, con cifras reportadas de 352 tok/s en decode a 1M de profundidad.

## Benchmarks y rendimiento

El autor de la cuantización reporta las siguientes mediciones en una RTX 5090 de 24 GB con presupuesto de VRAM de 18 GB:

| Metrica | Resultado reportado |
|---|---|
| Contexto máximo verificado | 1.000.642 tokens |
| Prueba de aguja en pajar (1M) | 16/16 aciertos |
| VRAM pico a 1M de contexto | ~23,0 GB |
| Prefill | ~5.846 tok/s |
| Decode (a 1M de profundidad) | ~352 tok/s |
| Pruebas de texto corto, 32K, visión y rechazo | superadas según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de ~23,0 GB con `--vram-budget 18gb` a 1M de contexto; recomienda dejar al menos 1 GB de margen de VRAM del sistema y señala que 19 GB resulta más estable pero con menos holgura.
- GPU recomendadas: RTX 5090 de 24 GB (único hardware verificado por el autor); para GPUs con menos VRAM no hay datos publicados.
- Cabe en GPU de consumo: sí, según la medición del autor en RTX 5090; no se confirma para modelos inferiores.
- Opciones de despliegue: motor seppia v0.6.3 (verificado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible, y el formato GGUF con PLE separado y drafter DFlash2 sugiere dependencia del motor seppia.
- Latencia y throughput: prefill ~5.846 tok/s y decode ~352 tok/s a 1M de profundidad en RTX 5090, según el autor.
- Configuración de referencia: `--ctx 1000642 --vram-budget 18gb --no-cuda-graphs`, con `--ple-path` apuntando al segundo fragmento y `--drafter dflash2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored Q6K-Q8 1M (esta ficha) | 35B totales / ~3B activos | 1.000.642 tokens (medido) | qwen-research | GGUF (2 fragmentos) | Cuantización de terceros con visión y DFlash2 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | qwen-research | no disponible | Referencia oficial; sin datos publicados en la información disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables en la documentación consultada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la variante abliterated; la eliminación de direcciones de rechazo puede alterar el comportamiento en dominios sensibles y aumentar la probabilidad de respuestas inapropiadas.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de contexto muy largo tienden a degradar la fidelidad en el extremo de la ventana, y el autor solo reporta la prueba de aguja en pajar, no evaluaciones de fidelidad.
- Idiomas: únicamente chino e inglés declarados; no hay soporte verificado de castellano ni de otras lenguas.
- Licencia qwen-research: restringe el uso, presumiblemente a fines de investigación; debe revisarse el texto completo de la licencia antes de cualquier uso comercial.
- Dependencia del motor seppia v0.6.3: la configuración con PLE separado, drafter DFlash2 y KV cache seal2 no está confirmada en otros runners, lo que limita la portabilidad.
- La ventana de 1M consume ~23 GB de VRAM en RTX 5090 con presupuesto de 18 GB; no hay datos de despliegue en GPUs con menos memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-09), por lo que carece de validación comunitaria independiente.
- No se dispone de información sobre tool calling, agentes o modo thinking, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-Uncensored-Q6K-Q8-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a esta cuantización.
