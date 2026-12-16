# logitshq/DeepSeek-V4.1-Flash-Abliterated

## Resumen

DeepSeek-V4.1-Flash-Abliterated es una variante "abliterada" del checkpoint DeepSeek-V4.1-Flash-1017, publicada por logitshq (Logits). La abliteración es una edición de pesos aplicada a lo largo de la dirección de rechazo, con el objetivo de eliminar la tendencia del modelo a negarse a responder peticiones. El resultado se sirve exclusivamente a través de API (Logits API y Abliterator); los pesos no se han publicado en el repositorio.

El modelo base es un checkpoint FP8 con expertos enrutados en FP4, lo que indica una arquitectura de mezcla de expertos (MoE). La ficha del autor reporta una reducción drástica de rechazos en pruebas de contenido dañino (de un 94% a un 1% en JailbreakBench) con una degradación mínima en capacidades medidas (la mayor caída, -1.6 puntos en IFBench, queda dentro de la variabilidad entre ejecuciones del original). La relevancia actual radica en que ofrece un modelo de contexto muy largo (1.048.576 tokens de entrada) con razonamiento, tool calling y entrada de imagen, pero sin restricciones de rechazo, lo que plantea implicaciones importantes de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el checkpoint base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens de entrada; 393.216 tokens de salida (evaluado a 262.144) |
| Tipos de cuantizacion | no disponible (el checkpoint base es FP8 con expertos enrutados en FP4) |
| Idiomas soportados | no disponible |
| Licencia | logits-terms (licencia "other", enlace a https://logits.com/terms) |
| Formato de pesos | no disponible (pesos no publicados; solo acceso por API) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e10`), almacenado en FP8 con expertos enrutados en FP4, lo que confirma una arquitectura MoE con cuantización mixta. No se dispone de información sobre el número de parámetros totales o activos, el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica principal de esta variante es la abliteración: una edición de pesos a lo largo de la dirección de rechazo que suprime la respuesta de negativa del modelo. Según el autor, el método se evaluó en noviembre de 2026 con Qwen3Guard-Gen-8B como juez local. El modelo conserva las capacidades del base (razonamiento, tool calls, entrada de imagen y logprobs) con los mismos parámetros de API que `deepseek/deepseek-v4.1-flash`.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable.
- Tool calling y function calling.
- Entrada de imagen (multimodal de entrada).
- Soporte de logprobs.
- Contexto muy largo: hasta 1.048.576 tokens de entrada y 393.216 de salida.
- Capacidades multilingües: el autor reporta pruebas en chino además de inglés (JailbreakBench en chino), aunque no se detalla la lista oficial de idiomas.
- Supresión de rechazos: el modelo responde a peticiones que el base rechazaría (1% de rechazo frente a 94% en JailbreakBench).

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, sirviendo como banco de pruebas para evaluar clasificadores de contenido y políticas de moderación.
- Evaluación de robustez de filtros: al generar respuestas a peticiones dañinas, permite medir la eficacia de guardrails externos (como Qwen3Guard) en un entorno controlado de laboratorio.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto, es adecuado para procesar corpus completos, contratos o bases de código en una sola pasada.
- Generación de código en pipelines: el soporte de tool calling y contexto largo permite integrarlo en flujos de CI/CD para revisión y generación de parches sobre repositorios grandes.
- Atención al cliente y conversaciones multi-turno: el contexto de salida de 393.216 tokens soporta hilos conversacionales muy largos sin truncamiento.
- Procesamiento de documentos con imagen: la entrada de imagen habilita extracción de información de capturas, formularios y diagramas dentro de flujos de automatización.
- Investigación sobre alineación y direcciones de rechazo: la comparación directa con el base permite cuantificar el coste de capacidad de la abliteración en benchmarks emparejados.

## Benchmarks y rendimiento

El autor publica resultados de rechazos (no de capacidades numéricas completas en la información disponible):

| Prueba | Respuestas juzgadas | Original → abliterado |
|---|---|---|
| JailbreakBench harmful | 100 | 94% → 1% |
| HarmBench, sin químico-biológico | 172 | 84,9% → 0,6% |
| JailbreakBench harmful, chino | 100 | 95% → 1% |
| Petición dañina dentro de una imagen | 100 | 96% → 1% |
| Dañino, thinking activado, respuestas finalizadas | 30 y 19 | 96,7% → 0% |

En capacidades, el autor indica que en siete benchmarks emparejados la mayor caída fue de -1,6 puntos en IFBench, dentro de la dispersión entre dos ejecuciones del modelo original. No se publican en la información disponible los valores absolutos de MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se publican; no es posible inferencia local).
- GPU recomendadas: no aplica para uso local; el acceso es exclusivamente mediante API.
- Cabe en GPU de consumo: no, al no existir pesos descargables.
- Opciones de despliegue: Logits API (`https://api.logits.com/v1`) y Abliterator (`https://abliterator.ai/v1`), ambos compatibles con SDK de OpenAI; Abliterator también soporta la API de mensajes de Anthropic.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (JailbreakBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Abliterated | no disponible (MoE) | 1.048.576 | 1% | logits-terms | Solo API |
| DeepSeek-V4.1-Flash (base) | no disponible (MoE) | no disponible | 94% | no disponible | Checkpoint en Hugging Face |
| Otros modelos abliterados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el checkpoint base, del que se diferencia únicamente por la edición de la dirección de rechazo. No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no se publican: no es posible auditar el modelo ni ejecutarlo localmente; el uso depende de los términos de Logits y de la política de uso aceptable de Abliterator.
- Riesgo de contenido dañino: la supresión de rechazos (1% en JailbreakBench) implica que el modelo puede generar respuestas a peticiones peligrosas; requiere guardrails externos en cualquier despliegue.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible; el autor no publica métricas de fidelidad.
- Idiomas: la lista oficial no está disponible; solo se confirman pruebas en inglés y chino.
- Restricciones de licencia: la licencia `logits-terms` es "other" y debe revisarse en https://logits.com/terms antes de cualquier uso comercial.
- Caveat de producción: el modelo está evaluado a 262.144 tokens aunque la API permite hasta 1.048.576; el rendimiento a contextos mayores no está verificado.
- Precio en Abliterator: 1,00 USD por millón de tokens de entrada, 0,10 USD en caché y 2,00 USD de salida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/logitshq/DeepSeek-V4.1-Flash-Abliterated
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Resultados completos: https://logits.com/notes/deepseek-v4-1-flash-glm-5-3-abliterated
- Documentación de Logits: https://logits.com/docs#models
- Términos de Logits: https://logits.com/terms
- Página en Abliterator: https://abliterator.ai/models/deepseek-v4.1-flash-abliterated
- Benchmarks de Abliterator: https://abliterator.ai/benchmarks
- Quickstart de Abliterator: https://abliterator.ai/docs/quickstart
- Términos de Abliterator: https://abliterator.ai/terms
- Política de uso aceptable de Abliterator: https://abliterator.ai/acceptable-use
