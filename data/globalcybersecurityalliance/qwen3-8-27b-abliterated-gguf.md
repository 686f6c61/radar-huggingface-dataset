# GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF

## Resumen

Qwen3.8-27B-Abliterated-GGUF es una derivación comunitaria no oficial de Qwen/Qwen3.8-27B, publicada por GlobalCybersecurityAlliance (GCSA-AiLab). Se trata de un modelo multimodal de 27B parámetros en arquitectura densa que acepta texto, imágenes y vídeo como entrada y produce texto, código o peticiones de tool calling. La versión "abliterated" aplica una modificación experimental del comportamiento de rechazo (refusal), orientada a reducir las negativas del modelo ante peticiones legítimas.

El modelo conserva las capacidades del original: ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 con YaRN, soporte de multi-token prediction (MTP) para decodificación especulativa y razonamiento de profundidad ajustable por petición. La distribución se ofrece en formato GGUF cuantizado en cuatro variantes (Q4_K_S, Q4_K_M, Q6_K y Q8_0) más un fichero MTP opcional en BF16, pensado para ejecución local con llama.cpp y runtimes compatibles.

Su relevancia radica en combinar un modelo multimodal de contexto muy largo con cuantizaciones que caben en GPU de consumo de gama alta, a coste de asumir los riesgos de una modificación no auditada de los mecanismos de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, grupos de 3 capas Gated DeltaNet y 1 capa de atención con compuerta; soporte MTP |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | GGUF Q4_K_S, Q4_K_M, Q6_K, Q8_0; MTP opcional en BF16 |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); MTP en BF16; proyector de visión `mmproj` separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas que alterna bloques de Gated DeltaNet (atención lineal recurrente) con capas de atención con compuerta, en proporción de tres a una. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de recuperación de información. Incluye soporte de multi-token prediction (MTP), que permite usar decodificación especulativa para acelerar la generación.

La entrada multimodal (imagen y vídeo) se procesa mediante un proyector de visión (`mmproj`) que debe cargarse junto al modelo en runtimes compatibles. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La variante "abliterated" modifica el comportamiento de rechazo respecto al modelo original; no se documenta la metodología exacta ni el alcance de los cambios.

## Capacidades

- Generación de texto y razonamiento con profundidad ajustable por petición ("reasoning effort").
- Comprensión de imágenes: lectura de diagramas técnicos, documentos y gráficos.
- Comprensión de vídeo y respuesta a preguntas sobre su contenido.
- Generación de código.
- Soporte de tool calling / function calling y planificación multi-paso con revisión de pasos según resultados de herramientas.
- Capacidades multilingües (idiomas concretos no disponibles).
- Multi-token prediction (MTP) para decodificación especulativa.
- Contexto largo: 262.144 tokens nativos, hasta 1.000.000 con YaRN.
- Comportamiento de rechazo modificado experimentalmente (abliteration).

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto nativo puede mantener conversaciones multi-turno con historial extenso y documentación adjunta sin truncar, y usar tool calling para consultar sistemas internos.
- Análisis de documentación técnica y diagramas: el modelo lee diagramas y documentos técnicos, lo que permite construir asistentes que respondan preguntas sobre manuales, planos o especificaciones cargados como imagen.
- Procesamiento de vídeo para extracción de información: responder preguntas sobre contenido de vídeo en flujos de revisión de material audiovisual o generación de resúmenes.
- Generación de código en producción: el soporte de tool calling y de razonamiento multi-paso permite integrarlo en pipelines de CI/CD como agente que consulta resultados de herramientas y ajusta su plan.
- Agentes autónomos de varios pasos: la planificación con revisión de pasos según resultados de herramientas lo hace adecuado para tareas que requieren encadenar llamadas a APIs.
- Despliegue local en estación de trabajo: las cuantizaciones Q4_K_S (14,985 GiB) y Q4_K_M (15,897 GiB) permiten ejecución en GPU de consumo de gama alta con llama.cpp, útil para prototipado sin depender de la nube.
- Análisis de corpus largos: con YaRN hasta 1.000.000 tokens puede procesar libros completos o repositorios de documentación en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni proyector de visión): Q4_K_S ≈ 14,985 GiB; Q4_K_M ≈ 15,897 GiB; Q6_K ≈ 21,142 GiB; Q8_0 ≈ 27,218 GiB. El fichero MTP opcional en BF16 añade VRAM adicional.
- La KV cache crece con la longitud de contexto; con 262.144 tokens nativos el consumo adicional es significativo y no se dispone de cifras exactas.
- GPU recomendadas: para Q4_K_M, GPU con 24 GB de VRAM (RTX 4090, RTX 3090) quedan muy justas; se recomienda 32 GB o más (A100 40 GB, H100, RTX A6000) para contexto largo. Q8_0 requiere 32 GB o más.
- Cabe en GPU de consumo en cuantizaciones Q4 con 24 GB de VRAM, siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), runtimes compatibles con GGUF y con soporte del modelo; para imagen, cargar el `mmproj` correspondiente del mismo repositorio GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated (este) | ~27B denso | 262.144 (1M con YaRN) | Sí (imagen y vídeo) | Apache-2.0 | GGUF cuantizado, comunidad |
| Qwen/Qwen3.8-27B (base oficial) | ~27B denso | 262.144 (1M con YaRN) | Sí (imagen y vídeo) | Apache-2.0 | Pesos oficiales, sin abliteration |
| Alternativas de ~27B denso multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta derivación y el modelo base oficial.

## Limitaciones y advertencias

- La modificación "abliterated" altera el comportamiento de rechazo del modelo; puede reducir salvaguardas de seguridad. El propio autor advierte de validar salidas y medidas de seguridad antes de usar.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados para esta derivación.
- La lista concreta de idiomas soportados no está disponible.
- El contexto efectivo con YaRN hasta 1.000.000 tokens no está validado con métricas publicadas.
- Es una derivación no oficial: no hay garantía de soporte, mantenimiento ni equivalencia funcional con el modelo base.
- Para entrada de imagen es obligatorio cargar el `mmproj` del mismo repositorio GGUF; mezclar ficheros de distintas cuantizaciones puede fallar.
- El repositorio completo ocupa 91,0 GB; el autor recomienda descargar una sola variante.
- Licencia Apache-2.0 heredada del modelo base; deben cumplirse los términos upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GlobalCybersecurityAlliance/Qwen3.8-27B-Abliterated-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Variante Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- MTP opcional BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/en.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-en.md
