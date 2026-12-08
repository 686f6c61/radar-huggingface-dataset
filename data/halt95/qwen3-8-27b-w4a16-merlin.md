# halt95/Qwen3.8-27B-W4A16-Merlin

## Resumen

Qwen3.8-27B-W4A16-Merlin es una cuantización INT4 del modelo denso Qwen3.8-27B de Qwen, publicada por el usuario halt95 y empaquetada específicamente para el motor de inferencia Merlin 3.0.2.5. El checkpoint reduce el peso de los pesos de 52 GiB en BF16 a aproximadamente 16 GiB, lo que permite servir el modelo completo con su ventana de contexto nativa de 262.144 tokens sobre GPUs de consumo con 24 GB de VRAM, en concreto las RTX 3090 (Ampere, sm86). El modelo conserva la torre de visión del original, por lo que mantiene la capacidad image-text-to-text.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización W4A16 (pesos INT4, activaciones de 16 bits) con capas selectivas en BF16 y caché KV en FP8 E4M3; por otro, demuestra que un modelo de 27.000 millones de parámetros con contexto de 262K puede ejecutarse en hardware consumer cuando se combinan cuantización agresiva, decodificación especulativa mediante una capa MTP (multi-token prediction) y un motor optimizado para sm86. El autor reporta 131 tok/s en decodificación de un solo stream sobre una única RTX 3090 y 1.012 tok/s agregados con ocho peticiones concurrentes sobre cuatro RTX 3090.

Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: no aporta pesos entrenados desde cero ni fine-tuning, sino una transformación del Qwen3.8-27B base bajo licencia Apache 2.0. Su utilidad práctica depende de usar el motor Merlin, ya que el formato compressed-tensors con capas mixtas INT4/BF16 y la caché KV en FP8 no son portables directamente a otros runtimes sin conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, de las cuales 16 son de atención completa y 48 usan Gated DeltaNet (atención lineal), con torre de visión y capa MTP |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | W4A16: INT4 g128 asimétrico (AWQ) en feed-forward, atención completa y proyecciones DeltaNet; INT4 g128 GPTQ en `lm_head`; INT4 g128 en capa MTP; BF16 en embeddings, DeltaNet a/b, convoluciones, normas y torre de visión; caché KV en FP8 E4M3 con escalas estáticas por capa |
| Idiomas soportados | Inglés (declarado en la model card; el modelo base Qwen3.8-27B es multilingüe, pero esta ficha no documenta otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; pensado para el motor Merlin 3.0.2.5 (servidor compatible con la API de OpenAI) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3.8-27B base, que combina atención completa en 16 capas con Gated DeltaNet en 48 capas. Gated DeltaNet es una variante de atención lineal con estado recurrente y compuerta, diseñada para reducir el coste de memoria y cómputo en secuencias largas; las 16 capas de atención completa actúan como mecanismo de recuperación exacta sobre el contexto. Esta mezcla es la que hace viable el contexto de 262K sin un crecimiento cuadrático prohibitivo del coste de atención. El modelo incluye además una torre de visión para entrada image-text-to-text y una capa MTP que se usa como cabeza de borrador en decodificación especulativa.

No se ha realizado ningún entrenamiento adicional: la model card describe exclusivamente el proceso de cuantización. La receta aplica AWQ asimétrico con grupo de 128 sobre las proyecciones lineales principales, GPTQ con la misma granularidad sobre `lm_head` (que también sirve como cabeza de borrador, ya que la capa MTP no tiene cabeza propia) y mantiene en BF16 los componentes sensibles a la precisión: embeddings, parámetros a/b de DeltaNet, convoluciones, normas y toda la torre de visión. La caché KV se almacena en FP8 E4M3 con escalas estáticas calculadas por capa. La innovación práctica del paquete es la integración de decodificación especulativa vía MTP junto con esta caché FP8, que es lo que permite sostener 262K tokens de contexto en 24 GB de VRAM.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Razonamiento con modo thinking activable y niveles de esfuerzo (las pruebas del autor usan esfuerzo medio).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con soporte declarado de imágenes de hasta 4 MP en una sola RTX 3090.
- Procesamiento de documentos largos y conversaciones extensas gracias al contexto de 262K.
- Decodificación especulativa mediante capa MTP, que acelera la generación sin cambiar la distribución objetivo del modelo.
- Servicio compatible con la API de OpenAI a través del motor Merlin, lo que facilita la integración con clientes existentes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se documenta explícitamente en la model card de esta cuantización; debe verificarse contra el modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés para este checkpoint.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 262K tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos sin troceado ni recuperación externa, lo que elimina errores de concatenación entre fragmentos.
- Asistente de código sobre repositorios medianos: la ventana permite incluir varios ficheros y su historial de cambios en el mismo prompt; el modo thinking ayuda en tareas de depuración que requieren razonamiento encadenado.
- Procesamiento de imágenes en flujos documentales: la torre de visión en BF16 permite extraer información de capturas, diagramas o páginas escaneadas y combinarla con texto largo en el mismo contexto.
- Despliegue on-premise con GPUs de consumo: una única RTX 3090 de 24 GB sirve el modelo completo con 262K de contexto para un usuario, lo que encaja en entornos con requisitos de soberanía de datos y sin presupuesto para A100/H100.
- Servicio multiusuario de baja concurrencia: con dos o cuatro RTX 3090 y P2P, el motor sostiene tres o siete sesiones simultáneas respectivamente con contexto completo, adecuado para equipos pequeños de investigación.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir la degradación de calidad de W4A16 frente a BF16 en tareas de razonamiento y visión, dado que el autor publica tarjeta de benchmarks del motor.
- Prototipado de agentes con contexto largo: la combinación de API compatible con OpenAI y ventana de 262K permite construir bucles de agente que acumulen trazas de herramientas sin truncar, aunque el soporte formal de tool calling debe validarse contra el modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo se documentan métricas de rendimiento del motor de inferencia:

| GPUs | Decodificación, un stream (4K / 262K) | 8 peticiones concurrentes | Prefill (prompt de 100K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 (24 GB) | 316 / 267 tok/s | 1.012 tok/s | 3.023 tok/s | 262K |
| 2× RTX 3090 (24 GB) | 248 / 160 tok/s | 740 tok/s | 1.687 tok/s | 262K |
| 1× RTX 3090 (24 GB) | 131 / 75 tok/s | No ejecutado | 891 tok/s | 262K |

Las cifras corresponden a modo thinking activado con esfuerzo medio. La métrica de ocho peticiones concurrentes es la suma de decodificación de ocho conversaciones de 16K tokens cada una. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 16 GiB para los pesos en INT4, más la caché KV en FP8. Una RTX 3090 de 24 GB sirve el modelo con 262K de contexto y una sesión; dos tarjetas permiten tres sesiones concurrentes y cuatro tarjetas, siete.
- GPU probadas: RTX 3090 (Ampere, sm86) en configuraciones de 1, 2 y 4 unidades. Las configuraciones de 2 y 4 tarjetas usan P2P entre GPUs.
- GPU en pruebas: 2× y 4× RTX 4090 (24 GB) con contexto de 262K, según la model card.
- Otras GPU: el autor remite a una matriz de hardware del repositorio de Merlin; no se detallan en la información proporcionada.
- RAM de host: no medida por el autor.
- Disco: aproximadamente 16 GiB para el checkpoint, más el motor y las cachés.
- Opciones de despliegue: el motor Merlin 3.0.2.5 es el runtime soportado y probado; expone un servidor compatible con la API de OpenAI en el puerto 8100. No se documenta compatibilidad con vLLM estándar, llama.cpp, Ollama ni TGI, pese a que la librería declarada en Hugging Face sea `vllm`.
- Latencia y throughput: ver la tabla de benchmarks; el prefill de un prompt de 100K tarda aproximadamente 33 segundos en una RTX 3090 (891 tok/s) y unos 33 segundos también en cuatro tarjetas (3.023 tok/s), es decir, el escalado de prefill con cuatro GPU es de aproximadamente 3,4×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-Merlin | 27,36 B (denso) | 262K | W4A16 + KV FP8 | Apache 2.0 | Hugging Face, requiere motor Merlin |
| Qwen3.8-27B (base) | 27,36 B (denso) | 262K | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ estándar) | 27,36 B | Limitado por el runtime | Variable | Apache 2.0 | No verificado en la información disponible |

La comparación relevante es contra el modelo base en BF16: el checkpoint ocupa unos 16 GiB frente a 52 GiB, a cambio de una pérdida de calidad no cuantificada en la model card (no se publican evaluaciones comparativas). Frente a cuantizaciones GGUF o AWQ genéricas, la diferencia es la integración con Merlin: caché KV en FP8, decodificación especulativa MTP y soporte de contexto completo en 24 GB, que en otros runtimes requeriría más VRAM o truncar el contexto. No se dispone de datos para comparar con alternativas de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- No se publican evaluaciones de calidad que cuantifiquen la degradación de W4A16 frente a BF16; la pérdida en razonamiento, matemáticas o visión es desconocida y debe medirse antes de usar el modelo en producción.
- El checkpoint está empaquetado para el motor Merlin 3.0.2.5; cargarlo en vLLM estándar, llama.cpp u otros runtimes no está documentado y probablemente requiera conversión.
- La model card solo declara inglés; el comportamiento en castellano u otros idiomas no está verificado para esta cuantización.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; el contexto largo puede aumentar la confianza en información incorrecta presente en el prompt.
- La capa MTP se usa como cabeza de borrador y comparte `lm_head`; no se documenta su comportamiento fuera de decodificación especulativa.
- La RAM de host no está medida, lo que dificulta planificar el despliegue en máquinas con poca memoria del sistema.
- Las configuraciones de dos y cuatro GPU dependen de P2P; sin P2P el rendimiento puede degradarse de forma no documentada.
- El soporte de tool calling, agentes y modo thinking se infiere del modelo base, pero no se detalla en esta model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el checkpoint cuantizado; la responsabilidad de validación recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-27B-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Tarjeta de benchmarks: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/models/qwen38-27b/benchmarks/2026-11-21/BENCH-CARD.md
- Changelog del motor: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen3.8-27B-W4A16-Merlin/blob/main/LICENSE
