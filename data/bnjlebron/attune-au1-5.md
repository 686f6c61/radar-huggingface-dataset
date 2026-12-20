# bnjlebron/Attune-Au1.5

## Resumen

Attune-Au1.5 es un ajuste fino del modelo Qwen4-35B-A3B, desarrollado por el usuario bnjlebron, orientado a tareas de mejora recursiva (recursive self-improvement, RSI) y trabajo de investigación sobre datos reales: lectura de registros, diagnóstico de fallos, escritura de correcciones ejecutables y verificación de métricas en rondas sucesivas. El modelo parte de una arquitectura MoE híbrida de 35B parámetros totales con 3B activos y una proporción 3:1 entre capas Gated DeltaNet (estado recurrente de memoria constante) y atención completa, con una longitud de contexto nativa de 262 144 tokens.

El repositorio distribuye un checkpoint FP8 autónomo de 33 shards (60,17 GB) con el LoRA ya fusionado, además de un LoRA nativo en formato GGUF para llama.cpp (154 MB) y un enrutador cortical de 4 primitivas (222 MB). Sin embargo, el modelo fue retirado (recalled) el 18 de diciembre de 2026: su conjunto de entrenamiento de RSI presenta patrones de repetición que pueden provocar bucles aleatorios y regurgitación de datos de entrenamiento en ejecuciones largas. Los archivos permanecen disponibles únicamente por reproducibilidad y no deben usarse en producción ni en flujos agénticos de largo horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 3:1 Gated DeltaNet + atención completa (30 de 40 capas con estado recurrente O(1)) |
| Parametros totales | 35B (según modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | FP8 (checkpoint principal), GGUF UD-Q6_K_XL (backbone), LoRA GGUF nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards FP8, 60,17 GB), GGUF (LoRA 154 MB y enrutador cortical 222 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un MoE con 35B parámetros totales y 3B activos, donde 30 de las 40 capas emplean Gated DeltaNet (estado recurrente de memoria constante) y las restantes usan atención completa. Esta proporción 3:1 permite que una caché KV de 131 072 tokens ocupe aproximadamente 2,7 GB en FP16 o 1,3 GB en Q8_0.

Sobre el backbone UD-Q6_K_XL se fusionaron: un LoRA de rango 32 en atención y Gated DeltaNet (28,5M parámetros, 0,05 % del backbone, 130 proyecciones) entrenado durante 60 pasos con 1,47M tokens (24 576 tokens por paso) sobre el corpus `bnjlebron/attune-rsi-corpus-v1`; y un parche Sparse Engram post-2025 con compuerta PLE en la capa 1 (15 453 filas de engram y 6 pesos de compuerta), fusionado con un desplazamiento de escala FP8 en potencias de 2 sin valores recortados en los 64 361 tensores verificados. El modelo emplea etiquetas think con bloques de razonamiento más largos que el modelo base, por lo que recomienda contextos de 128k a 262k tokens y `max_tokens` de 16k a 64k.

## Capacidades

- Generación de texto y razonamiento multi-etapa con bloques de pensamiento extendidos (etiquetas think).
- Diagnóstico de fallos a partir de registros en bruto y escritura de correcciones ejecutables.
- Iteración en rondas sucesivas con verificación de métricas en conjuntos reservados (flujo RSI).
- Procesamiento de entradas de imagen y texto (etiqueta `image-text-to-text`).
- Soporte de contexto largo: hasta 262 144 tokens nativos.
- Enrutador cortical de 4 primitivas para pensamiento latente continuo y enrutamiento de profundidad.
- Compatibilidad con endpoints y despliegue mediante vLLM, Transformers y llama.cpp (fork específico).

## Casos de uso

- Investigación de fallos en entrenamiento: el modelo lee registros de validación y propone ablaciones falsables con contexto de 128k tokens, adecuado para trazas largas de experimentos.
- Automatización de ciclos de depuración: integrado en un bucle que lee registros, diagnostica y escribe parches ejecutables, aprovechando su entrenamiento en trazas de investigación multi-etapa.
- Análisis de repositorios extensos: con 262 144 tokens de contexto puede cargar múltiples archivos y registros de herramientas en una sola ventana.
- Evaluación de hipótesis con verificación numérica: su entrenamiento incluye comprobación de métricas en conjuntos reservados, útil para tareas de validación automatizada.
- Despliegue local cuantizado: mediante llama.cpp con el LoRA GGUF de 154 MB sobre el backbone UD-Q6_K_XL, para entornos sin GPU de gran memoria.
- Enrutamiento adaptativo de profundidad: el enrutador cortical permite ajustar el esfuerzo de razonamiento según la tarea.
- Advertencia: todos estos casos quedan condicionados a la retirada del modelo; no se recomienda su uso en producción ni en flujos agénticos de largo horizonte.

## Benchmarks y rendimiento

La model card incluye una comparativa cabeza a cabeza entre el modelo base Qwen4-35B-A3B y Attune-Au1.5 sobre conjuntos de prueba sin solapamiento, con el mismo backbone UD-Q6_K_XL y los mismos límites de tokens. Los datos numéricos de la tabla están truncados en la información disponible, salvo dos ejemplos citados en el texto: en la suite C1 la precisión pasó del 10 % con 512 tokens al 60 % con 1 024 tokens; en C2, del 13,9 % con 384 tokens al 36,1 % con 768 tokens. El autor atribuye estas diferencias a que los límites cortos interrumpen los bloques de razonamiento antes de llegar al código o a `FINAL_ANSWER:`.

## Requisitos de hardware

- Checkpoint FP8 completo: 60,17 GB en disco; requiere GPU con al menos 64 GB de VRAM para carga completa (A100 80GB, H100, H200).
- Backbone GGUF UD-Q6_K_XL con LoRA de 154 MB: viable en GPU de consumo de 24 GB (RTX 4090) con cuantización Q6, y en equipos con menos VRAM usando cuantizaciones menores.
- Caché KV: 131 072 tokens ocupan aproximadamente 2,7 GB en FP16 o 1,3 GB en Q8_0, gracias a las capas Gated DeltaNet de estado constante.
- Despliegue: vLLM (`vllm serve` con `--trust-remote-code`), Transformers con `device_map="auto"`, y llama.cpp mediante el fork `legobele/llama.cpp` rama `attune-au1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Attune-Au1.5 | 35B totales / 3B activos | 262 144 | Apache 2.0 | Retirado (recalled) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262 144 | Apache 2.0 | Disponible |
| Attune-Au2 | no disponible | no disponible | no disponible | Retirado (recalled) |

El único comparable directo con datos suficientes es el modelo base Qwen4-35B-A3B, del que Attune-Au1.5 es un ajuste fino. Attune-Au2 comparte linaje y fue retirado el mismo día por el mismo problema de bucles.

## Limitaciones y advertencias

- Modelo retirado (recalled) el 18 de diciembre de 2026: no debe usarse para trabajo agéntico ni de largo horizonte.
- El conjunto de entrenamiento de RSI contiene patrones de repetición (enumeración de filas, narración de bucles de reparación, señales de parada débiles) que pueden causar bucles aleatorios y regurgitación de datos de entrenamiento en ejecuciones largas.
- Los bloques de razonamiento son más largos que en el modelo base; con límites de tokens inferiores a 1 000 se interrumpen antes de producir la respuesta final.
- Los archivos permanecen solo por reproducibilidad; las afirmaciones de capacidades de la model card son históricas y no deben usarse para decisiones de despliegue.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible como dato específico, aunque la regurgitación de datos de entrenamiento es un riesgo documentado.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero la retirada del modelo desaconseja su empleo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bnjlebron/Attune-Au1.5
- Fork de llama.cpp: https://github.com/legobele/llama.cpp/tree/attune-au1
- Corpus de entrenamiento citado: `bnjlebron/attune-rsi-corpus-v1` (referencia en la model card, sin URL directa disponible)
