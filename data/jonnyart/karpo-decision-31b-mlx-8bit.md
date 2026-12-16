# jonnyArt/karpo-decision-31B-mlx-8bit

## Resumen

Karpo Decision 31B MLX 8-bit es una conversión no oficial, cuantizada a 8 bits en formato MLX, del modelo MachinePulseAI/karpo-decision-31B, realizada por el usuario jonnyArt para su ejecución en equipos Mac con Apple Silicon. El modelo original es una versión modificada de Google DeepMind Gemma 4 31B-it orientada a la clasificación de texto y a la toma de decisiones estructuradas: en lugar de generar texto libre, responde a preguntas tipadas sobre un estado o contexto dado (por ejemplo, si una devolución es elegible según una política).

La relevancia de esta conversión radica en que permite ejecutar localmente un modelo de 31B parámetros en hardware Apple Silicon con memoria unificada, manteniendo una fidelidad muy alta respecto al checkpoint completo: según las mediciones del autor, sobre 1.606 preguntas en 340 peticiones, solo 2 respuestas principales cambiaron respecto al original, con una diferencia media de 0,0014 en las probabilidades. No obstante, requiere código de inferencia específico (el paquete `karpo-decision` de MachinePulse más el port `karpo-apple-silicon` de fluxcodestudio), ya que no se carga directamente con `mlx-lm`.

El repositorio ocupa 34,0 GB (aproximadamente 31,6 GB en memoria según macOS) y está pensado exclusivamente para peticiones de texto: los pesos de visión no están incluidos en esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Google DeepMind Gemma 4 31B-it; detalles internos no disponibles) |
| Parametros totales | 31B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 31.489 tokens verificados en pruebas; una petición de 63.269 tokens se procesa como dos secuencias. Límite máximo oficial no disponible |
| Tipos de cuantizacion | 8-bit con group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con NOTICE y licenses/Gemma-4-LICENSE incluidos) |
| Formato de pesos | MLX (cuantizado 8-bit); no compatible con carga directa en mlx-lm |
| Tamano del repositorio | 34,0 GB (≈31,6 GB en memoria) |
| Pipeline | text-classification |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es MachinePulseAI/karpo-decision-31B, descrito en la model card como una versión modificada de Google DeepMind Gemma 4 31B-it. La arquitectura subyacente es, por tanto, la de Gemma 4 31B-it (transformer), aunque la model card de esta conversión no detalla capas, dimensiones ni mecanismos de atención concretos. El modelo no funciona como un generador de texto convencional: "responde a través de su propio empaquetado de peticiones y readout" (request packing and readout), lo que implica una interfaz de entrada estructurada con un campo `state` (contexto) y `questions` (preguntas tipadas, por ejemplo de tipo `noul`), y una salida de probabilidades por respuesta.

La conversión a MLX 8-bit se realizó con `scripts/convert_mlx.py` del repositorio fluxcodestudio/karpo-apple-silicon, usando group size 64. Los pesos de readout, el tokenizador, la plantilla de chat y la configuración de decisión son los originales de MachinePulse, sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Clasificación de texto y toma de decisiones estructuradas: responde preguntas tipadas sobre un estado o contexto (por ejemplo, elegibilidad de una devolución según una política).
- Procesamiento de peticiones por lotes: la función `decide` acepta una lista de peticiones y devuelve una lista de resultados.
- Manejo de contextos largos: verificado hasta 31.489 tokens en una sola petición; peticiones de hasta 63.269 tokens se procesan como dos secuencias.
- Razonamiento sobre hechos plantados en el texto: en seis peticiones largas con hechos verificables (89 respuestas en total), todas fueron correctas.
- Salida probabilística: devuelve probabilidades por respuesta, lo que permite comparar fidelidad frente al checkpoint completo.
- Solo texto: las capacidades de visión no están incluidas en esta copia (los pesos de visión no se distribuyen).
- Soporte multilingüe: no disponible (no se especifican idiomas).
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de solicitudes de atención al cliente: el modelo evalúa si una petición cumple una política (por ejemplo, devoluciones dentro de plazo) a partir de un estado textual y una pregunta tipada, devolviendo una probabilidad de elegibilidad. Es adecuado porque su interfaz de decisión está diseñada exactamente para este tipo de tareas.
- Enrutamiento y triaje de tickets: con peticiones por lotes (`decide` acepta listas), se pueden clasificar cientos de casos en una sola ejecución; en pruebas del autor, 340 peticiones con 1.606 preguntas se procesaron con alta fidelidad respecto al original.
- Análisis de documentos largos en local: con contextos verificados de hasta 31.489 tokens (y 63.269 en dos secuencias), permite responder preguntas sobre contratos, informes o expedientes sin enviar datos a la nube, ejecutándose en un Mac con Apple Silicon.
- Verificación de cumplimiento normativo: dado un texto de política y un caso concreto, el modelo responde preguntas binarias o tipadas sobre cumplimiento, con salida probabilística que permite fijar umbrales de confianza.
- Evaluación de solicitudes de crédito o seguros: el modelo puede responder preguntas estructuradas sobre elegibilidad a partir de un estado descriptivo del caso, integrándose en un pipeline de decisión asistida.
- Procesamiento por lotes en estación de trabajo Mac: con 32,7 GB de memoria pico para peticiones de 1.049 tokens y 9 segundos de tiempo, es viable para flujos internos de clasificación en un MacBook Pro M2 Max de 96 GB.
- Prototipado y evaluación de modelos de decisión: al mantener los pesos de readout y la configuración originales, sirve para comparar el comportamiento del modelo en local frente a los resultados publicados en hardware NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una comparativa de fidelidad frente al checkpoint completo de 31B en hardware NVIDIA (peticiones de hasta 8.072 tokens, con hashes y conteos de tokens coincidentes antes de comparar probabilidades):

| Ejecución | Preguntas | Respuesta principal cambiada | Diferencia media | Diferencia máxima |
|---|---:|---:|---:|---:|
| Esta copia 8-bit, port 0.2.0 (340 peticiones) | 1.606 | 2 | 0,0014 | 0,078 |
| Esta copia 8-bit, port 0.1.0 (mismas peticiones) | 1.606 | 2 | 0,0016 | 0,079 |
| Checkpoint completo en Mac con PyTorch, port 0.2.0 (referencia) | 1.606 | 1 | 0,0012 | 0,090 |

Rendimiento medido con el port 0.2.0 en un MacBook Pro M2 Max de 96 GB (una sola ejecución de cada caso, tiempos aproximados):

| Petición | Tiempo | Memoria pico |
|---|---:|---:|
| 1.049 tokens | 9 s | 32,7 GB |
| 7.464 tokens | 82 s | 34,5 GB |
| 10.196 tokens, 40 preguntas | 141 s | 35,6 GB |
| 16.170 tokens | 165 s | 37,2 GB |
| 31.489 tokens | 399 s | 41,9 GB |

Además, en seis peticiones largas con hechos plantados (cinco de entre 13.140 y 31.489 tokens y una de 63.269 tokens respondida como dos secuencias), las 89 respuestas verificables fueron correctas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 31,6 GB en memoria para cargar el modelo (34,0 GB en disco). Memoria pico medida con el port 0.2.0: 32,7 GB para peticiones de 1.049 tokens, 34,5 GB para 7.464 tokens, 35,6 GB para 10.196 tokens, 37,2 GB para 16.170 tokens y 41,9 GB para 31.489 tokens.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; las mediciones se realizaron en un MacBook Pro con M2 Max de 96 GB. No hay datos para otros chips.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo (el formato es MLX para Apple Silicon). En Mac, requiere al menos unos 42 GB de memoria unificada para peticiones largas y unos 33 GB para peticiones cortas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. Requiere el paquete `karpo-decision` de MachinePulse (commit c52d3507a254d3ad8423726c6bc6568c99113e7d) y el port `karpo-apple-silicon[mlx]` v0.2.0 de fluxcodestudio.
- Latencia y throughput: 9 s para 1.049 tokens, 82 s para 7.464 tokens, 141 s para 10.196 tokens con 40 preguntas, 165 s para 16.170 tokens y 399 s para 31.489 tokens (M2 Max de 96 GB, ejecución única, valores orientativos).

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La única referencia cuantitativa es el propio checkpoint completo MachinePulseAI/karpo-decision-31B:

| Modelo | Formato | Memoria | Fidelidad vs. original | Licencia |
|---|---|---|---|---|
| karpo-decision-31B-mlx-8bit (esta copia) | MLX 8-bit, group size 64 | ≈31,6 GB en memoria; pico 32,7–41,9 GB | 2 de 1.606 respuestas cambiadas; diferencia media 0,0014 | Apache-2.0 |
| MachinePulseAI/karpo-decision-31B (original) | no disponible | no disponible | referencia | Apache-2.0 |
| Checkpoint completo en Mac con PyTorch (port 0.2.0) | PyTorch | no disponible | 1 de 1.606 respuestas cambiadas; diferencia media 0,0012 | Apache-2.0 |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, respaldada ni soportada por MachinePulse ni por Google. El crédito por la calidad del modelo corresponde a MachinePulse.
- No se carga con `mlx-lm`: requiere el código de inferencia de MachinePulse y el port `karpo-apple-silicon`; sin ellos los pesos no son utilizables.
- Ruta MLX experimental: el propio autor recomienda tratar esta vía como experimental.
- Sin visión: los pesos de visión no están incluidos en esta copia; solo admite peticiones de texto.
- Resultados no verificados: no se han comprobado los resultados publicados más allá de 8.072 tokens ni la puntuación del Decision Index de esta copia.
- Contexto: el límite máximo oficial no está documentado; las pruebas verificadas llegan a 31.489 tokens y una petición de 63.269 tokens se procesa como dos secuencias.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache-2.0, pero el modelo base es una versión modificada de Gemma 4 31B-it, por lo que deben revisarse `LICENSE`, `NOTICE` y `licenses/Gemma-4-LICENSE` antes de uso comercial.
- Rendimiento: las mediciones de tiempo y memoria provienen de una única ejecución en un equipo en uso, por lo que son orientativas.
- Sesgos y alucinación: no se dispone de información específica sobre sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión probabilística, conviene fijar umbrales de confianza en producción.
- Descargas y likes: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/jonnyArt/karpo-decision-31B-mlx-8bit
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Port para Apple Silicon: https://github.com/fluxcodestudio/karpo-apple-silicon
- Método y límites verificados del port: https://github.com/fluxcodestudio/karpo-apple-silicon#what-is-verified-and-how
- Paquete de inferencia de MachinePulse: https://github.com/machinepulse-ai/karpo-decision
