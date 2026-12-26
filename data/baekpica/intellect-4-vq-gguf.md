# Baekpica/INTELLECT-4-VQ-GGUF

## Resumen

INTELLECT-4-VQ-GGUF es una conversión experimental a GGUF de INTELLECT-4, un modelo de razonamiento de tipo MoE desarrollado por Prime Intellect con 284B parámetros totales y 13B activos (284B-A13B). El modelo base está post-entrenado a partir de DeepSeek-V4-Flash-Base para tareas agénticas de contexto largo, y esta conversión lo comprime en aproximadamente 99,9 GB para que quepa en una única estación DGX Spark de 128 GB.

La particularidad técnica del repositorio es el uso de cuantización vectorial híbrida (hVQ) con libros de códigos entrenados sobre expertos ponderados por calibración, aplicando realimentación de errores sobre la correlación de entradas de cada experto. Los expertos enrutados, que albergan el 97 % de los pesos, se almacenan a 2.625 bits por peso, muy por debajo de los cuantizados GGUF habituales de 4 bits, mientras que el resto del cuerpo mantiene la receta MXQ de 8 y 16 bits.

Es relevante ahora porque demuestra que es viable servir un modelo de 284B parámetros con contexto de 1.048.576 tokens en hardware de escritorio o de borde (DGX Spark / GB10), a costa de una degradación medible pero contenida: mantiene el siguiente token más probable del original el 94,8 % de las veces en texto de razonamiento y KL de 0,022 nats. El autor advierte explícitamente de que no es un reemplazo directo del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), destilado/post-entrenado desde DeepSeek-V4-Flash-Base |
| Parametros totales | 284.334.567.511 (~284B) |
| Parametros activos | ~13B (284B-A13B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF con hVQ (vector quantization) a 2.625 bits por peso en expertos enrutados; cuerpo en 8 y 16 bits (receta MXQ); el autor menciona además tags de gptq, gptvq, hessian y error-feedback |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (10 shards, fichero INTELLECT-4-VQ-00001-of-00010.gguf + SHA256SUMS) |

Datos adicionales del repositorio: tamaño del repo 99,9 GB, pipeline `text-generation`, 1.568 descargas y 3 likes en el momento de la consulta, creado el 23 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Etiquetas adicionales relevantes: `1m-context`, `reasoning`, `agentic`, `tool-calling`, `dgx-spark`, `gb10`, `ds4`, `ds4-dfm-rs`.

## Arquitectura y entrenamiento

El modelo subyacente es INTELLECT-4 de Prime Intellect, un MoE de 284B parámetros totales con 13B activos por token, obtenido mediante post-entrenamiento sobre DeepSeek-V4-Flash-Base y orientado a trabajo agéntico de contexto largo. La arquitectura sigue el patrón de transformer disperso con expertos enrutados; los expertos concentran el 97 % de los pesos, motivo por el cual la cuantización agresiva se aplica precisamente a esa parte.

La conversión de Baekpica aplica hVQ: se entrenan libros de códigos sobre los expertos ponderados por calibración y después se elige cada código mediante realimentación de errores a través de la matriz de correlación de entradas del propio experto. El resto de la red mantiene la receta MXQ empleada para DeepSeek V4 Flash (cuerpo en 8 y 16 bits). El autor no detalla la composición exacta del dataset de calibración ni el número de tokens de entrenamiento original de INTELLECT-4 en la información disponible; sí indica que la evaluación de fidelidad se hizo con 21 secuencias y 79.784 posiciones de texto no visto por la calibración. No se documentan detalles de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés con cadena de razonamiento visible: el servidor devuelve el razonamiento en `reasoning_content` y la respuesta final en `content`.
- Control del esfuerzo de razonamiento mediante el parámetro `reasoning_effort` con valores `low`, `high` y `max` (este último es el predeterminado del modelo fuente y puede pensar durante mucho tiempo).
- Llamada a herramientas (tool calling) compatible con la API de OpenAI: se pasan `tools` y las llamadas se devuelven en `tool_calls`.
- Flujos agénticos de varios pasos, según la orientación declarada del modelo fuente para "long agentic work".
- Contexto de 1.048.576 tokens, con dos sesiones simultáneas en una DGX Spark ociosa.
- Cuantización orientada a despliegue en un único nodo de 128 GB con el runtime `ds4-dfm-rs`, que expone servidor compatible con OpenAI y Anthropic.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas declaradas al inglés; de hecho, el autor advierte de que la cuantización puede provocar cambios de idioma a mitad de palabra.

## Casos de uso

- Análisis de repositorios completos en una sola pasada: con 1M tokens de contexto y un prefill de 1.365 tok/s a 1M (y 2.603 tok/s a 64K) en una DGX Spark, es posible cargar un árbol de código extenso y hacer preguntas transversales sin trocear el repositorio.
- Agentes de desarrollo con tool calling: el soporte nativo de `tools` en la API de OpenAI permite integrarlo en flujos que invocan compiladores, linters, ejecutores de tests o la API de GitHub, con el bucle de orquestación en el cliente.
- Catalogación y extracción de datos de documentación extensa: para corpus de manuales, documentación legal o páginas de Wikipedia acumulados en cientos de miles de tokens, el modelo reduce la necesidad de sistemas RAG complejos al mantener todo el material en contexto.
- Asistentes de investigación con razonamiento largo: con `reasoning_effort: "max"` puede resolver problemas de matematicas y lógica que requieren decenas de miles de tokens de razonamiento intermedio, separando el razonamiento de la respuesta en la API.
- Servicio de inferencia en hardware de borde o de estación de trabajo: en una única DGX Spark (128 GB) el modelo se sirve con 104 GiB de plan de memoria para 64K de contexto, lo que habilita despliegues on-premise con datos sensibles que no pueden salir a la nube.
- Evaluación de técnicas de cuantización: el repositorio y el motor `ds4-dfm-rs` incluyen registros de benchmark y scripts de calibración, por lo que sirve como banco de pruebas reproducible para estudiar hVQ frente a MXFP8 en modelos MoE grandes.
- Prototipado de asistentes conversacionales de dominio con contexto persistente: dos sesiones de 1M tokens caben en 113,7 GiB, lo que permite mantener un historial de conversación muy largo sin resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación cuantitativa publicada es la fidelidad de la conversión frente al checkpoint original MXFP8 en el mismo código de PyTorch, mediante teacher forcing sobre 21 secuencias y 79.784 posiciones de texto no visto por la calibración (KL en nats, original ‖ convertido):

| Texto retenido | Posiciones | KL | Mismo siguiente token | NLL original → convertido |
|---|---:|---:|---:|---:|
| Razonamiento, respuestas y llamadas a herramientas | 36.510 | 0,022 | 94,8 % | 0,849 → 0,861 |
| Prompts, código y salida de herramientas | 28.184 | 0,076 | 92,7 % | 1,394 → 1,431 |
| Páginas web y Wikipedia | 15.090 | 0,095 | 89,0 % | 1,549 → 1,637 |
| **Total** | **79.784** | **0,055** | **93,0 %** | **1,174 → 1,209** |

Rendimiento medido con `ds4-bench` en una DGX Spark a 300–2.200 MHz, una sesión, fragmentos de 4.096 tokens, 64 tokens greedy por punto y sin drafter (cada punto añade sus tokens nuevos al contexto anterior):

| Contexto | Tokens nuevos de prompt | Prefill tok/s | Decode tok/s |
|---:|---:|---:|---:|
| 2K | 2K | 2.417 | 25,1 |
| 4K | 2K | 2.278 | 24,6 |
| 8K | 4K | 2.725 | 24,3 |
| 16K | 8K | 2.708 | 24,4 |
| 32K | 16K | 2.661 | 24,4 |
| 64K | 32K | 2.603 | 24,2 |
| 128K | 64K | 2.389 | 24,5 |
| 256K | 128K | 2.174 | 24,2 |
| 512K | 256K | 1.813 | 23,6 |
| 1M | 512K | 1.365 | 22,4 |

Añadido del autor: un prompt en frío de 1.047.552 tokens tarda 10,7 minutos (1.633 tokens/s); la media entre 2K y 64K es de 2.565 tok/s en prefill y 24,5 tok/s en decode, con dos repeticiones adicionales que dieron 2.560/24,5 y 2.562/24,9.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 99,9 GB; el plan de memoria del servidor `ds4-server` incluye 6 GiB reservados para el sistema.
- Plan de memoria del servidor (GiB):

| Contexto (`-c`) | Una sesión | Dos sesiones |
|---:|---:|---:|
| 65.536 | 104,0 GiB | 104,8 GiB |
| 262.144 | 105,0 GiB | 106,6 GiB |
| 1.048.576 | 108,8 GiB | 113,7 GiB |

- Con dos sesiones de 1.048.576 tokens y un prompt de 256K en una de ellas, quedaban 9,7 GiB libres.
- GPU recomendadas: DGX Spark (GB10), compilando con `CUDA_ARCH=sm_121`. No se proporcionan datos para A100, H100 ni otras GPU con memoria separada, y con 284B parámetros totales el modelo no cabe en ninguna GPU consumer actual (RTX 4090, etc.).
- Compatibilidad con GPU consumer: no cabe en VRAM dedicada de 24 o 48 GB; requiere un sistema con al menos ~105 GiB de memoria unificada o agregada para una sesión de 64K.
- Opciones de despliegue: el autor indica exclusivamente `ds4-dfm-rs` (rama `main` con el PR #183 aplicado, commit `dd9c2b87eb68d2ec7f8132c3e1ef15635d0c998a`), con servidor compatible con OpenAI y Anthropic. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 2.417 a 1.365 tok/s según contexto (2K a 1M) y decode de 22,4 a 25,1 tok/s en una DGX Spark; 10,7 minutos para procesar un prompt en frío de 1.047.552 tokens.
- Ajustes de servicio: `--check-config` imprime el plan de memoria sin cargar el modelo; `-c` reduce el contexto; el servidor abre los diez shards a partir del primero.
- Muestreo recomendado por Prime Intellect: temperature 1.0 y top-p 0.95, salvo que la petición especifique otros valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| INTELLECT-4-VQ-GGUF (este repo) | 284B totales, ~13B activos | 1.048.576 | GGUF hVQ, 2.625 bits en expertos, cuerpo 8/16 bits | MIT | 93,0 % de mismo siguiente token frente al original; 2.565 tok/s prefill y 24,5 tok/s decode en DGX Spark |
| PrimeIntellect/INTELLECT-4 (modelo base) | 284B totales, ~13B activos | 1.048.576 | Pesos originales (no cuantizado) | MIT | Referencia de fidelidad; requiere hardware muy superior a una DGX Spark |
| DeepSeek-V4-Flash-Base (punto de partida del post-entrenamiento) | No disponible en la información | No disponible | No disponible | No disponible | Modelo sobre el que se post-entrenó INTELLECT-4; el cuerpo MXQ de este GGUF reutiliza su receta |
| Cuantizados GGUF convencionales de 4 bits de modelos MoE de escala similar | No disponible | No disponible | GGUF Q4 y similares | No disponible | El autor sitúa los 2.625 bits de los expertos muy por debajo de los 4 bits habituales, aunque no ofrece comparación numérica con ellos |

No se dispone de comparaciones con alternativas de terceros (por ejemplo, modelos MoE de contexto largo de otros proveedores) en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento de baja precisión experimental: los expertos enrutados, que contienen el 97 % de los pesos, están a 2.625 bits por peso, muy por debajo de los GGUF de 4 bits habituales; el autor lo describe explícitamente como investigación de cuantización exploratoria y no como reemplazo directo del modelo fuente.
- Fallos observados: razonamiento en bucle que nunca llega a una respuesta, texto cortado a mitad de carácter (aparece `�`), cambio de idioma a mitad de palabra y respuestas en general más débiles.
- Fidelidad limitada en texto no estructurado: la coincidencia de siguiente token baja al 89,0 % en páginas web y Wikipedia (KL 0,095) frente al 94,8 % en razonamiento, respuestas y llamadas a herramientas.
- Riesgo de alucinación: no hay una evaluación de tasas de alucinación publicada; los datos anteriores miden solo divergencia respecto al modelo fuente, no corrección factual.
- Idioma: el modelo declara únicamente inglés; no hay garantía de comportamiento en otros idiomas y el propio autor advierte de mezclas de idioma por la cuantización.
- Archivos mutables: el autor avisa de que cualquier fichero puede ser sustituido por una nueva revisión; para fijar una build hay que descargar un commit concreto (`hf download ... --revision <commit>`) y verificar `SHA256SUMS`.
- Dependencia de un runtime específico y de una rama no fusionada: se necesita `ds4-dfm-rs` con el PR #183 y el commit indicado, compilado para `sm_121` (DGX Spark); no hay soporte documentado en motores estándar como llama.cpp, vLLM, Ollama o TGI.
- Restricciones de hardware: pese a la compresión, el plan del servidor exige 104,0 GiB para una sesión de 64K y 113,7 GiB para dos sesiones de 1M, lo que restringe el despliegue a máquinas con memoria unificada o agregada de ese orden.
- Coste de razonamiento: con `reasoning_effort: "max"` (el valor por defecto del modelo fuente) el modelo puede pensar durante mucho tiempo, con la consiguiente latencia y consumo de contexto.
- Licencia MIT: permite uso comercial, pero la advertencia del autor sobre comportamiento errático hace necesaria una validación propia antes de llevarlo a producción; el modelo base mantiene su propia licencia MIT según los metadatos del Hub.
- Sin datos de sesgo, seguridad ni evaluaciones estándar publicadas en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/INTELLECT-4-VQ-GGUF
- Modelo base INTELLECT-4: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Pestaña de discusión (reporte de problemas): https://huggingface.co/Baekpica/INTELLECT-4-VQ-GGUF/discussions
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Pull request del runtime para INTELLECT-4: https://github.com/Baekpica/ds4-dfm-rs/pull/183
- Commit fijado del runtime: https://github.com/Baekpica/ds4-dfm-rs/tree/dd9c2b87eb68d2ec7f8132c3e1ef15635d0c998a
- Registros de velocidad: https://github.com/Baekpica/ds4-dfm-rs/tree/dd9c2b87eb68d2ec7f8132c3e1ef15635d0c998a/speed-bench
- Documento de optimización del motor: https://github.com/Baekpica/ds4-dfm-rs/blob/dd9c2b87eb68d2ec7f8132c3e1ef15635d0c998a/docs/evidence/campaigns/2026-12/intellect4-optimization.md
- Gráfica de prefill y decode: https://huggingface.co/Baekpica/INTELLECT-4-VQ-GGUF/blob/main/gb10_spark_intellect4_hvq_ts.png
- Paper referenciado en los tags (arXiv:2612.35428): https://arxiv.org/abs/2612.35428
