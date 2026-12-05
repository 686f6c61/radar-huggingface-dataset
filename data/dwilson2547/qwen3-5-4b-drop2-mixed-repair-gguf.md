# dwilson2547/Qwen3.5-4B-drop2-mixed-repair-GGUF

## Resumen

Qwen3.5-4B-drop2-mixed-repair-GGUF es una build en formato GGUF de un experimento de cirugía de modelos llevado a cabo por el usuario dwilson2547 sobre Qwen/Qwen3.5-4B. El autor elimina quirúrgicamente 2 de las 36 capas del decodificador, seleccionadas por un ranking de importancia basado en similitud coseno entre vecinos, dejando intactas las capas de atención completa de la arquitectura híbrida. Posteriormente repara el modelo dañado mediante QLoRA con rango 16 sobre un corpus mixto de pequeño tamaño (FineWeb-EDU, wikitext-2 y código open source).

El resultado es un transformer de 4.100.503.168 parámetros (frente a los aproximadamente 4.400 millones del checkpoint original, dado que se han retirado dos capas) empaquetado en cuantización Q4_K_M con un tamaño de 2,63 GB. La relevancia de esta ficha es doble: por un lado documenta una técnica de compresión estructural (structured pruning) poco frecuente en modelos densos de este tamaño; por otro, sirve como artefacto de investigación reproducible para estudiar el impacto del recorte de capas en la perplejidad y en el comportamiento generativo.

Se trata explícitamente de un artefacto de investigación, no de un modelo de producción: el propio autor advierte de reparación parcial, ausencia de benchmarks académicos y comportamientos de bucle en contexto largo. La licencia es Apache-2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (atención completa + capas de atención lineal, según la familia Qwen3.5); 34 de 36 capas tras el recorte |
| Parametros totales | 4.100.503.168 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (única build publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B-drop2-mixed-repair-Q4_K_M.gguf, 2,63 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only con arquitectura híbrida que combina capas de atención completa con capas de atención lineal. El proceso de cirugía retira 2 de las 36 capas del decodificador, seleccionadas mediante un ranking de importancia por similitud coseno entre vecinos; las capas de atención completa de la arquitectura híbrida se preservan íntegras, de modo que la poda afecta únicamente a capas consideradas redundantes. Tras el recorte, el modelo se repara con QLoRA de rango 16 sobre un corpus mixto que combina FineWeb-EDU, wikitext-2 (CC BY-SA 3.0, Salesforce) y código open source público.

La build GGUF incorpora el bloque MTP (multi-token-prediction) del checkpoint base tras la conversión, lo que habilita decodificación especulativa. El autor advierte de que los tensores del draft son anteriores al recorte de capas, por lo que la tasa de aceptación de la decodificación especulativa es aproximada; en cualquier caso, los drafts siempre se verifican contra el modelo principal, de modo que la corrección de la salida no se ve afectada. Según las mediciones del autor, la brecha de perplejidad entre Q4 y f16 en esta familia es pequeña, y el factor dominante de calidad es la cirugía más la reparación, no la cuantización.

## Capacidades

- Generación de texto conversacional: la plantilla de chat de Qwen está embebida en el GGUF y el autor recomienda el modo chat/completions para un comportamiento óptimo.
- Razonamiento y generación de código: el corpus de reparación incluye código open source, aunque no se documenta el alcance exacto de la capacidad resultante.
- Decodificación especulativa mediante el bloque MTP embebido, con verificación por el modelo principal.
- Compatibilidad con runtimes GGUF estándar (llama.cpp, LM Studio y servidores compatibles).
- Soporte de endpoints compatibles (tag endpoints_compatible en el repo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre poda estructural: el modelo permite reproducir y extender el estudio del impacto del recorte de capas en un transformer denso de 4B, comparando perplejidad en tres corpus no relacionados frente al checkpoint original.
- Evaluación de recetas de reparación con QLoRA: sirve como caso de estudio para medir cuánto rendimiento se recupera con un fine-tuning de rango 16 sobre un corpus mixto pequeño tras una cirugía agresiva.
- Pruebas de decodificación especulativa con MTP: útil para analizar la tasa de aceptación de drafts cuando los tensores del bloque MTP son anteriores al recorte de capas.
- Despliegue ligero en local para experimentación: con 2,63 GB en Q4_K_M, cabe en equipos de consumo y permite iterar rápidamente en prototipos de chat mediante llama.cpp o LM Studio.
- Benchmarking de robustez en contexto largo: el autor documenta comportamientos de bucle que dependen de la temperatura de muestreo, lo que lo convierte en un caso útil para estudiar estabilidad generativa.
- Docencia y divulgación sobre compresión de modelos: ejemplo tangible de las diferencias entre cuantización (pérdida numérica) y poda estructural (pérdida de capacidad), con material de soporte en el repo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que aún no hay cifras de benchmarks académicos y remite al repo principal para los resultados de perplejidad en tres corpus no relacionados.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,6-3,5 GB con la build Q4_K_M publicada, dependiendo del tamaño de la ventana de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la build Q4_K_M; para contextos largos conviene disponer de 6-8 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 y superiores; también en Apple Silicon vía Metal.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio y servidores compatibles con GGUF; el autor no documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-drop2-mixed-repair-GGUF (este) | 4,10 B (34 capas) | No disponible | Apache-2.0 | GGUF Q4_K_M, 308 descargas | Artefacto de investigación con poda estructural y reparación QLoRA |
| Qwen/Qwen3.5-4B (base) | Aprox. 4,4 B (36 capas) | No disponible | Apache-2.0 | Pesos originales en Hugging Face | Referencia completa sin cirugía; mayor capacidad y sin artefactos de reparación parcial |
| dwilson2547/Qwen3.5-4B-drop2-mixed-repair (safetensors) | 4,10 B | No disponible | Apache-2.0 | Pesos safetensors | Mismo modelo antes de la conversión a GGUF; útil para comparar efectos de la cuantización |

## Limitaciones y advertencias

- Reparación parcial: el fine-tuning QLoRA se realizó sobre un corpus mixto pequeño y el autor reconoce que la recuperación no es completa.
- Sin benchmarks académicos: no hay cifras publicadas de MMLU, HumanEval, GSM8K ni similares, por lo que no puede compararse objetivamente con alternativas.
- Comportamiento de bucle en contexto largo: el autor advierte de que el modelo tiende a entrar en bucles con contexto extenso y recomienda temperaturas de muestreo ligeramente más bajas.
- Decodificación especulativa aproximada: los tensores del bloque MTP son anteriores al recorte de capas, de modo que la tasa de aceptación de drafts no es fiable; la corrección de salida sí está garantizada por la verificación del modelo principal.
- Artefacto de investigación, no de producción: el propio autor lo etiqueta como research artifact y remite al repo principal para la lista completa de limitaciones.
- Idiomas soportados no documentados: no puede garantizarse un comportamiento multilingüe equivalente al del modelo base.
- Sesgos y alucinaciones: no documentados específicamente en la información disponible; al derivar de Qwen3.5-4B y de corpus web (FineWeb-EDU), cabe esperar los sesgos habituales de ese tipo de datos.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de un artefacto experimental con limitaciones documentadas, no se recomienda su despliegue en producción sin una evaluación propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dwilson2547/Qwen3.5-4B-drop2-mixed-repair-GGUF
- Modelo base de la cirugía: https://huggingface.co/dwilson2547/Qwen3.5-4B-drop2-mixed-repair
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset FineWeb-EDU: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset wikitext-2: https://huggingface.co/datasets/Salesforce/wikitext
