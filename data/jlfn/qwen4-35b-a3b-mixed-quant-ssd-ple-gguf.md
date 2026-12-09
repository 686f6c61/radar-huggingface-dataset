# Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF

## Resumen

Qwen4-35B-A3B Mixed-Quant SSD-PLE GGUF es una conversión cuantizada de precisión mixta de Qwen/Qwen4-35B-A3B, publicada por el usuario Jlfn en Hugging Face. Se trata de un artefacto GGUF orientado a la jerarquía de memoria de un sistema concreto: mueve la tabla de embeddings latentes predictivos (PLE) fuera del conjunto de pesos residente en acelerador y la almacena como memoria de consulta BF16 respaldada por SSD, mientras que el backbone de texto mantiene 123 tensores de expertos enrutados en Q4_K, 284 matrices en Q8_0 y las normas, controles de router y estado recurrente en F32/BF16. El objetivo es reducir la huella en VRAM de un modelo de 35B con arquitectura MoE (3B activos) sin degradar en exceso las capas sensibles.

La relevancia del artefacto es doble. Por un lado, demuestra una receta de cuantización mixta consciente de la jerarquía de memoria (VRAM, RAM y SSD) aplicada a un modelo grande con contexto nativo declarado de 1.048.576 tokens. Por otro, incluye un sidecar de visión independiente (`mmproj-BF16.gguf`) extraído del checkpoint oficial, con métricas de latencia y throughput publicadas para dos plataformas concretas (GB10 y RTX 4070).

Es importante subrayar que la compatibilidad con runtimes GGUF estándar como llama.cpp, vLLM o SGLang no está implicada: el sidecar PLE requiere un lector específico denominado ds4 SSD-PLE, y el autor distribuye binarios `ds4-server` para linux-x86_64-sm89 y linux-aarch64-sm121. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con estado recurrente y tabla PLE (según model card) |
| Parametros totales | 395.158.784 en safetensors del repo; denominación comercial 35B |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (declarado por el checkpoint) |
| Tipos de cuantizacion | Q4_K, Q5_K, Q8_0, F32, BF16, FP8 (variante PLE-FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con sidecar PLE en binarios BF16/FP8 y `mmproj-BF16.gguf` para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, según la nomenclatura del checkpoint. La model card de esta conversión menciona explícitamente "estado recurrente" en F32/BF16, lo que sugiere componentes de tipo híbrido o atención lineal combinados con capas transformer; no se detalla la proporción ni el diseño exacto de esas capas. El checkpoint declara un contexto nativo de 1.048.576 tokens y una tabla de embeddings latentes predictivos (PLE) de 160.003.086 filas utilizables (de 160.003.584 con padding), con 128 valores por fila a 256 B, lo que da un sidecar de aproximadamente 41 GB en BF16.

La conversión de Jlfn no reentrena ni ajusta el modelo: es una receta de cuantización mixta. Los 911 tensores del backbone de texto se reparten en 123 tensores Q4_K (expertos enrutados), 284 matrices Q8_0, 305 F32 y 199 BF16. La tabla PLE se externaliza a SSD y se sirve mediante el lector ds4. Se ofrecen dos variantes principales: MQ-Q4K-SSD-PLE-BF16 (un shard de 22.041.303.840 B, payload de 20,517 GiB) y MQ-Q5-SSD-PLE-BF16 (tres shards de 23.674.461.696 B, payload de 22,048 GiB, con 74 tensores Q4_K y 49 Q5_K adicionales). La variante Q5 referencia la misma tabla PLE mediante `shared-ple-reference.json` en lugar de duplicar los 41 GB. Existe además `PLE-FP8/`, la misma tabla a un byte por columna, que puede respaldar cualquiera de las dos variantes.

El proceso de conversión y verificación es reproducible: el repo incluye scripts (`convert_35b.py`, `ple_sidecar.py`, `plan_q5_variant.py`, `extract_fp8_ple.py`), manifiestos, recetas (`quant-recipe.yaml`) y sumas SHA256. La verificación reportada incluye comprobación estructural del GGUF (`ok: true`), tokenizer con 33 tokens añadidos (bos `<|endoftext|>`, eos `<|im_end|>`, pad `<|endoftext|>`), identificación ds4 (familia 25, variante 29, 911 tensores, 79 pares KV) y muestreo de filas PLE en posiciones concretas (0, 12.345, 1.250.027, 1.250.028, 80.000.000, 158.750.000 y 160.003.085) que coinciden byte a byte con los safetensors del checkpoint. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento: el backbone de texto conserva las capacidades del checkpoint Qwen4-35B-A3B, con 911 tensores de lenguaje.
- Procesamiento de imágenes: el sidecar `mmproj-BF16.gguf` (899.282.976 B) aporta una torre de visión de 27 bloques, embedding 1152, FFN 4304, 16 cabezas de 72 dimensiones, patch 16 y fusión espacial 2, con merger de 4608 a 2048.
- Contexto largo: ventana nativa de 1.048.576 tokens declarada por el checkpoint, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información proporcionada).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; depende de las capacidades del modelo base, no documentadas aquí.
- Capacidades especiales: modo visión opcional con `--qwen-vision mmproj-BF16.gguf`; DeepStack no se usa en este checkpoint (`is_deepstack_layers` todo en false).

## Casos de uso

- Inferencia de contexto largo en una sola GPU: el modelo declara 1.048.576 tokens de contexto y externaliza la tabla PLE a SSD, lo que permite cargar el backbone en VRAM y atender documentos muy extensos sin que la tabla de embeddings consuma 41 GB de memoria de acelerador. Adecuado para análisis de códigos legales, repositorios completos o libros técnicos en una sola pasada.
- Procesamiento de imágenes con torre de visión: usando `--qwen-vision mmproj-BF16.gguf`, se pueden enviar imágenes junto con prompts de texto en la misma petición. Las métricas publicadas (245 ms TTFT y 423 tok/s de prefill en GB10; 471 ms y 212 tok/s en RTX 4070) lo hacen viable para OCR asistido, descripción de capturas y análisis de documentos escaneados.
- Despliegue en estaciones con poca VRAM: la variante Q4K con sidecar PLE en SSD permite ejecutar un modelo de 35B en hardware consumer, ya que el backbone cuantizado ocupa unos 20,5 GiB y la tabla queda en disco. Interesante para prototipado local y entornos de investigación sin clúster.
- Servicio de generación de texto con latencia medida: el autor publica throughput de decodificación de 51-54 tok/s en respuestas cortas y 58-60 tok/s en largas en una RTX 4070, lo que permite dimensionar un endpoint de chat o de resumen para equipos pequeños.
- Evaluación comparativa de recetas de cuantización: al incluir recetas, manifiestos y scripts de verificación, el artefacto sirve como base reproducible para estudiar el impacto de cuantizaciones mixtas (Q4_K, Q5_K, Q8_0, F32) en la calidad de un MoE grande.
- Archivado y distribución de modelos con sidecar compartido: la variante Q5 reutiliza la misma tabla PLE mediante `shared-ple-reference.json`, lo que reduce el almacenamiento y el ancho de banda en despliegues que sirven varias configuraciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de rendimiento de inferencia y visión:

| Metrica | GB10 | RTX 4070 |
|---|---|---|
| TTFT vision (fixture 256 parches, 95 tokens de prompt) | 245 ms | 471 ms |
| Prefill vision | 423 tok/s | 212 tok/s |
| Decodificacion texto, respuestas cortas | no disponible | 51-54 tok/s |
| Decodificacion texto, respuestas largas | no disponible | 58-60 tok/s |

En la RTX 4070, el modo visión mantiene un pool de 2560 MiB y descarta la reutilización parcial porque la torre y el pool de 2 GiB del checkpoint no caben juntos en la cuota de 128K. La torre no penaliza la línea de texto: la decodificación se mantiene en el rango previo a la visión.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Q4K ocupa unos 20,5 GiB de payload; con overhead de runtime conviene prever 22-24 GiB. La variante Q5 sube a unos 22 GiB de payload. El sidecar PLE (41 GB en BF16 o aproximadamente la mitad en FP8) reside en SSD, no en VRAM.
- GPU recomendadas: el autor publica binarios para sm89 (Ada Lovelace, p. ej. RTX 4090, L4) y sm121 (arquitectura GB10). Una RTX 4070 se usa en las pruebas publicadas con visión.
- Cabe en GPU consumer: sí, en GPUs con 24 GiB o más para el backbone Q4K; en 12-16 GiB requeriría offload adicional del backbone, no documentado.
- Opciones de despliegue: `ds4-server` (binarios incluidos para linux-x86_64-sm89 y linux-aarch64-sm121). La compatibilidad con llama.cpp, vLLM, SGLang u otros runtimes GGUF no está implicada y requiere un lector ds4 SSD-PLE.
- Latencia y throughput: ver tabla de benchmarks. Decodificación de 51-60 tok/s en RTX 4070; prefill de visión de 212-423 tok/s según plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Mixed-Quant SSD-PLE (este) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | GGUF + sidecar PLE | Requiere runtime ds4; PLE en SSD |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | safetensors | Pesos originales; sin cuantizar |
| Otras conversiones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Apache-2.0 (heredada) | GGUF | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar la calidad de esta conversión frente al modelo base ni frente a otras cuantizaciones. La comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp, vLLM, SGLang ni otros runtimes GGUF estándar. Requiere el lector ds4 SSD-PLE y los binarios `ds4-server` incluidos en el repo.
- Dependencia de SSD: la tabla PLE se sirve desde disco; el rendimiento y la latencia dependen de la velocidad del SSD y del ancho de banda de E/S.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes para esta conversión, por lo que no se puede cuantificar la degradación frente al modelo base.
- Idiomas no declarados: la información disponible no especifica los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no documentados en la información proporcionada; se heredan los del modelo base, no evaluados aquí.
- Visión opcional con limitaciones en GPUs pequeñas: en RTX 4070 el modo visión descarta la reutilización parcial de caché por falta de cuota de memoria (torre más pool de 2 GiB frente a la cuota de 128K).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los binarios `ds4-server` distribuidos.
- Repo de gran tamaño: 109,3 GB en total, lo que exige planificación de almacenamiento y ancho de banda para la descarga.
- Modelo base fijado a una revisión concreta (`849378c8db0d4537b7c6731738147378729d8920`): cambios posteriores en el checkpoint original no están cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
