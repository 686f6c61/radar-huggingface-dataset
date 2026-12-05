# jgamboa/Qwen4-35B-A3B-NInfer-4090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen y publicado bajo licencia Apache-2.0. La variante aquí descrita no es el checkpoint original, sino un artefacto de cuantización en formato propietario `.ninfer`, creado por el usuario jgamboa para ejecutar el modelo en una única GPU de consumo RTX 4090 con 24 GB de VRAM. El paquete incluye los pesos convertidos desde el checkpoint oficial en BF16 mediante una receta específica (`qwen4_35b_a3b`) del port NInfer.

El interés de esta ficha radica en que demuestra una vía práctica para desplegar un modelo MoE de 35.000 millones de parámetros totales (con aproximadamente 3.000 millones activos, según la nomenclatura A3B) en hardware de gama alta para consumidores, empleando cuantización mixta por capas, decodificación especulativa con la capa MTP oficial y una tabla de embeddings n-gram por capa almacenada en memoria del sistema. El resultado son velocidades de decodificación de entre 143 y 454 tokens por segundo según configuración, y un contexto máximo probado de 98.304 tokens.

No obstante, el artefacto tiene una dependencia crítica: solo funciona con una rama no publicada del port NInfer para Windows y RTX 4090, por lo que no es cargable en llama.cpp, vLLM ni Transformers. Además, es un modelo solo de texto (la visión no está incluida en este fichero) y no se han ejecutado benchmarks estándar sobre esta cuantización concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) transformer con atención dispersa, capas GDN, hiper-conexiones, PLE y capa MTP |
| Parámetros totales | 35.000 millones (aproximado, según nomenclatura del modelo base) |
| Parámetros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 98.304 tokens probados con KV fp8 y `--max-context` explícito; contexto de ejecución de referencia 32.768 tokens |
| Tipos de cuantización | Mixta por capas: Q4/Q5/Q6/Q8 en pesos, BF16 en router e indexer, FP8 E4M3 en tabla n-gram; KV en fp8 o bf16 |
| Idiomas soportados | No disponible (la model card no los detalla; el conjunto de pruebas incluye tareas en español) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` propietario (dos ficheros: `qwen4_35b_a3b.ninfer` de 29,8 GiB y `qwen4_35b_a3b.ninfer.part-0001` de 10,2 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La model card del artefacto menciona componentes específicos: atención dispersa (sparse attention), capas GDN, hiper-conexiones (`hyper_connection`), proyecciones PLE, un indexador y una capa MTP (multi-token prediction) oficial. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La conversión a `.ninfer` aplica una receta de cuantización mixta: los expertos enrutados usan Q4 en gate/up y Q5 en down; las proyecciones de atención, GDN, experto compartido y densas usan Q8; el embedding de tokens es Q8 y la cabeza de salida Q6; el router, los mixers de hiper-conexión, el indexador y las proyecciones PLE se mantienen en BF16. La tabla de embeddings n-gram por capa se almacena como FP8 E4M3 en bruto con una única escala. Adicionalmente se incluye la capa MTP oficial y una cabeza de propuesta indexada con los 131.072 tokens más frecuentes en Q4, que habilita decodificación especulativa.

Una innovación destacable es la gestión de memoria: los pesos ocupan unos 20,8 GiB en la GPU y la tabla de embeddings n-gram (20,5 GiB) permanece en memoria del sistema como mapeo de fichero de solo lectura, lo que permite ejecutar el modelo en una RTX 4090 de 24 GB a cambio de requerir unos 21 GiB de RAM libre o almacenamiento rápido.

## Capacidades

- Generación de texto en modo chat y edición de código, con modo "thinking" desactivable mediante la plantilla de chat oficial de Qwen4.
- Razonamiento multi-paso y resolución de tareas con contexto largo (probado hasta 98.304 tokens).
- Tool calling y function calling, según la suite de 45 tareas del autor (que incluye pruebas de tool calling).
- Generación de código y edición de código con contexto extendido.
- Razonamiento matemático y generación de JSON estructurado.
- Capacidades multilingües: la suite de pruebas incluye tareas en español, aunque la model card no detalla la lista de idiomas.
- Decodificación especulativa mediante la capa MTP oficial y una cabeza de propuesta indexada, con tasas de aceptación del 44-81 % en chat y del 70-99 % en edición de código.
- Soporte de tabla de embeddings n-gram por capa para acelerar la propuesta de tokens.
- No incluye visión: el artefacto es solo de texto.

## Casos de uso

- Asistente de chat en local con GPU de consumo: una RTX 4090 ejecuta el modelo a 162 tok/s en decodificación sin especulación y 256 tok/s con MTP en prompts cortos, lo que permite conversaciones multi-turno fluidas sin depender de la nube.
- Edición de código asistida en el IDE: con MTP 3 y `--ngram chain` se alcanzan 454 tok/s tras 8K de contexto en tareas de edición, adecuado para autocompletado y refactorización en tiempo real.
- Procesamiento de documentos largos: el contexto probado de 98.304 tokens permite resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Automatización de tareas con tool calling: la suite de 45 tareas del autor incluye tool calling y JSON, lo que lo hace apto para pipelines de agentes que invocan APIs y devuelven estructuras validadas.
- Generación de código en CI/CD: la velocidad de prefill (unos 10.300 tok/s con prompts de 10K tokens y chunk 2048) permite procesar lotes de revisiones de código o generar pruebas automáticas en pipelines.
- Razonamiento matemático y resolución de problemas: el modelo base conserva sus capacidades de razonamiento en la cuantización mixta, útil para tutores o asistentes técnicos en local.
- Despliegue en estaciones de trabajo con Windows 11: el port NInfer para Windows y RTX 4090 permite ejecutar el modelo en entornos de desarrollo sin Linux ni clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) sobre esta cuantización. El autor indica explícitamente que no ejecutó benchmarks estándar y que no hace afirmaciones de precisión más allá de su propia suite. Los datos disponibles son mediciones de rendimiento y una suite interna de 45 tareas:

| Medición | Resultado |
|---|---|
| Decodificación sin especulación (chat corto / 8K / 32K) | 162 / 149 / 143 tok/s |
| Decodificación con MTP (draft 2, chat / edición de código, corto) | 256 / 348 tok/s |
| Decodificación con MTP 3 + `--ngram chain`, edición tras 8K | 454 tok/s |
| Aceptación MTP (chat / edición) | 44-81 % / 70-99 % (ventana 2-3) |
| Prefill, prompt de 10K tokens, chunk 2048 | ~10.300 tok/s |
| Contexto máximo probado | 98.304 tokens (KV fp8) |
| Suite interna de 45 tareas (tool calling, código, matemáticas, JSON, instrucciones, español) | 44/45 (el fallo es un prompt de 32K que excedía el contexto de 36.000 tokens usado) |

## Requisitos de hardware

- VRAM estimada: unos 20,8 GiB de pesos en la GPU, más KV cache en fp8 o bf16; encaja en una RTX 4090 de 24 GB.
- RAM del sistema: unos 21 GiB libres para la tabla de embeddings n-gram (20,5 GiB) mapeada como fichero de solo lectura, o almacenamiento rápido.
- GPU recomendadas: RTX 4090 (sm_89) es el objetivo declarado; no se documenta soporte para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090; no se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: exclusivamente el port NInfer para Windows y RTX 4090 (repositorio JGamboa/ninfer-4090-windows, rama `qwen4-port`, aún no publicada). No es compatible con llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Latencia y throughput: 162 tok/s sin especulación en chat corto, 256-348 tok/s con MTP, 454 tok/s con MTP 3 y n-gram en edición de código, y ~10.300 tok/s de prefill con prompts de 10K tokens.
- Formatos de KV admitidos: fp8 o bf16 para contextos superiores a 2.051 tokens (la atención dispersa no acepta otros formatos).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar de esta cuantización, por lo que la comparación se limita a características estructurales frente al checkpoint original y a otras alternativas MoE de tamaño similar.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B (NInfer, este artefacto) | 35B / 3B (aprox.) | 98.304 tokens probados | Apache-2.0 | `.ninfer`, solo NInfer RTX 4090 |
| Qwen4-35B-A3B (checkpoint oficial BF16) | 35B / 3B (aprox.) | No disponible en la información | Apache-2.0 | Safetensors, Transformers/vLLM |
| Alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables con datos verificables de rendimiento en esta cuantización.

## Limitaciones y advertencias

- Dependencia crítica de software: solo funciona con la rama `qwen4-port` del port NInfer para Windows y RTX 4090, que el autor indica que aún no está publicada; no carga en llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares sobre esta cuantización; la única evaluación es una suite interna de 45 tareas del propio autor.
- Solo texto: la visión no está incluida en este fichero, aunque el modelo base pudiera soportarla.
- Requisito de memoria del sistema: necesita unos 21 GiB de RAM libre o almacenamiento rápido para la tabla n-gram; sin ello el modelo no arranca correctamente.
- Restricciones de contexto: contextos superiores a 2.051 tokens exigen KV en fp8 o bf16; el contexto máximo probado es 98.304 tokens, pero la suite de calidad se ejecutó con 36.000 tokens.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de factualidad ni de sesgos; como en cualquier modelo generativo, persiste el riesgo de alucinación, especialmente en contextos largos.
- Idiomas: la model card no detalla la lista de idiomas soportados; solo se confirma que la suite de pruebas incluye tareas en español.
- Licencia: Apache-2.0 permite uso comercial, pero el artefacto depende de un port de terceros (NInfer) cuya licencia y disponibilidad futura no se detallan en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de su funcionamiento.
- Fecha de creación del repositorio (2026-12-05) y referencias a CUDA 13.4 y Windows 11: verificar compatibilidad con el entorno propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgamboa/Qwen4-35B-A3B-NInfer-4090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del port NInfer para Windows y RTX 4090: https://github.com/JGamboa/ninfer-4090-windows (rama `qwen4-port`, no publicada según la model card)
- Repositorio de referencia adaptado por el port: https://github.com/sybrix/qwen3.8-flash-next-ninfer
