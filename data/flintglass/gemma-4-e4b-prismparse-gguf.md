# flintglass/Gemma-4-E4B-PrismParse-GGUF

## Resumen

Flintglass Gemma-4-E4B-PrismParse es un modelo de visión-lenguaje (VLM) especializado en OCR y análisis de documentos, desarrollado por Flintglass Labs sobre la familia Google Gemma-4 (variante Edge E4B). El modelo está afinado específicamente para tareas de extracción estructurada de información a partir de imágenes de documentos: recibos, facturas, tablas, fórmulas matemáticas y preguntas sobre documentos. Su objetivo es convertir imágenes de documentos en JSON, HTML o LaTeX con alta fidelidad, resolviendo el problema de la digitalización automática de documentos con modelos que quepan en hardware de consumo.

La versión publicada en este repositorio es la cuantización GGUF oficial para `llama.cpp`, acompañada de un proyector de visión multimodal (`mmproj`) en BF16. El modelo base en precisión completa tiene 7.463.013.674 parámetros (aproximadamente 7,5 mil millones), y las cuantizaciones van desde Q4_K_M (5,0 GB) hasta Q8_0 (7,5 GB). La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo declara una mejora agregada de +33,70 puntos porcentuales en un conjunto de cinco benchmarks sobre 2.244 imágenes reales de documentos, con mejoras muy marcadas en recibos CORD-v2 (+73,19 puntos) y facturas en JSON (+65,19 puntos). Es relevante ahora porque ofrece capacidades de parsing documental de nivel producción en un tamaño que cabe en portátiles de 8–16 GB de RAM y en Apple Silicon, sin necesidad de GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Gemma-4 Edge E4B; no disponible el detalle exacto de la arquitectura interna |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de arranque usa `--ctx-size 8192` |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (pesos del modelo); proyector de visión en BF16 |
| Idiomas soportados | inglés y multilingüe (según metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos del modelo y `mmproj` multimodal) |

## Arquitectura y entrenamiento

El modelo es un VLM de la familia Gemma-4 en su variante Edge E4B, con un proyector de visión multimodal separado que se carga junto al modelo de lenguaje mediante el flag `--mmproj` en `llama.cpp`. La cuantización GGUF preserva el proyector de visión en BF16 (946 MB) para no degradar la calidad de la codificación visual, mientras que los pesos del modelo de lenguaje se ofrecen en Q4_K_M, Q5_K_M y Q8_0. El modelo base en precisión completa se distribuye por separado en formato `transformers`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card solo indica que el modelo fue afinado por Flintglass Labs para parsing de documentos y que los resultados se verificaron sobre 2.244 imágenes reales de documentos. La innovación principal declarada es el ajuste fino específico para extracción estructurada (JSON, HTML, LaTeX) manteniendo el tamaño compacto de la variante Edge.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de documentos.
- OCR y extracción de texto de recibos, facturas, tablas y documentos escaneados.
- Extracción estructurada en JSON estricto (líneas de recibo, subtotal, impuestos, total).
- Conversión de tablas a HTML (evaluado con métrica TEDS en PubTabNet).
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX (LaTeX-OCR).
- Respuesta a preguntas sobre documentos visuales (DocVQA).
- Entrada image-text-to-text: acepta imágenes junto con prompts de texto.
- Capacidades multilingües declaradas en los metadatos (inglés y multilingüe).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Digitalización de recibos y tickets: el modelo extrae líneas de artículo, subtotal, impuestos y total en JSON estricto, lo que permite alimentar sistemas de contabilidad automática sin intervención manual; su mejora de +73,19 puntos en CORD-v2 lo hace adecuado para este flujo.
- Procesamiento de facturas en pipelines financieros: convierte facturas escaneadas en JSON estructurado (mejora de +65,19 puntos en el benchmark de facturas), integrándose en sistemas de cuentas a pagar y validación de gastos.
- Extracción de tablas de informes y documentos técnicos: genera HTML de tablas con TEDS de 85,75%, útil para convertir PDFs e imágenes de informes en datos tabulares explotables.
- Conversión de fórmulas matemáticas a LaTeX: con 87,32% en LaTeX-OCR, sirve para digitalizar apuntes, papers y libros técnicos con ecuaciones, integrándose en editores científicos o bases de conocimiento.
- Asistente de preguntas sobre documentos: con 88,08% de ANLS en DocVQA, puede responder consultas sobre el contenido de contratos, manuales o formularios sin extracción previa completa.
- Despliegue en portátiles y estaciones de trabajo sin GPU dedicada: la cuantización Q4_K_M (5,0 GB) corre en portátiles de 8–16 GB de RAM y en Apple Silicon, lo que permite OCR local con privacidad de datos sin enviar documentos a la nube.
- Servicio de OCR multimodal autohospedado: mediante `llama-server` con `--mmproj` se puede exponer una API compatible con endpoints para procesar lotes de documentos en una infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2.244 imágenes reales de documentos (modelo base frente a la versión PrismParse):

| Benchmark | Antes | Después | Mejora |
|---|---:|---:|---:|
| Macro de 5 benchmarks | 48,60% | 82,30% | +33,70 pts |
| CORD-v2 (recibos) | 8,10% | 81,29% | +73,19 pts |
| Facturas JSON | 3,88% | 69,07% | +65,19 pts |
| PubTabNet HTML (TEDS) | 79,63% | 85,75% | +6,12 pts |
| LaTeX-OCR (matemáticas) | 72,89% | 87,32% | +14,43 pts |
| DocVQA (ANLS) | 78,51% | 88,08% | +9,57 pts |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en las mismas métricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere unos 5,0 GB para los pesos más 946 MB del proyector de visión; Q5_K_M unos 5,4 GB; Q8_0 unos 7,5 GB. Hay que sumar la memoria del contexto (el ejemplo usa 8.192 tokens).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que Q4_K_M corre en portátiles de 8–16 GB de RAM y Apple Silicon. Para Q8_0 se recomienda VRAM o memoria unificada de 16 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para Q4_K_M, y en equipos con memoria unificada de 16 GB o más para Q8_0.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-mtmd-cli`, `llama-cli`), y por extensión los entornos compatibles con GGUF como Ollama; el modelo base en `transformers` se distribuye en el repositorio principal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks comparables con otros modelos de OCR documental o VLM de tamaño similar. La model card solo compara el modelo PrismParse con su versión base (antes/después del ajuste fino), no con alternativas externas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Datos comparativos |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismParse (este) | 7,46 B | no disponible | Apache-2.0 | GGUF, transformers | Benchmarks propios en la tabla anterior |
| Alternativas de OCR/VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo en la información disponible; al derivar de Gemma-4, puede heredar sesgos del modelo base, que no se detallan.
- Riesgo de alucinación en la extracción estructurada: aunque el modelo está afinado para JSON estricto, los benchmarks muestran que la precisión en facturas es del 69,07%, por lo que se recomienda validación posterior en producción.
- El rendimiento en documentos fuera de las categorías evaluadas (recibos, facturas, tablas, fórmulas, DocVQA) no está verificado.
- El contexto máximo no se documenta explícitamente; el ejemplo de arranque usa 8.192 tokens, lo que puede limitar documentos muy extensos o imágenes de alta resolución con mucho texto.
- Los idiomas declarados son inglés y multilingüe, pero los benchmarks publicados están en inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Gemma-4 de Google por si imponen condiciones adicionales.
- La cuantización Q4_K_M puede degradar ligeramente la fidelidad en tablas densas o fórmulas; el autor recomienda Q5_K_M o Q8_0 para esos casos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-GGUF
- Modelo base en precisión completa: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
