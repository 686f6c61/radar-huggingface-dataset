# abooka8/Qwen3-30B-A3B-BitSurgeon-GGUF

## Resumen

Qwen3-30B-A3B-BitSurgeon-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen3-30B-A3B, publicada por el usuario abooka8 bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de una receta de compresión que aplica la técnica BitSurgeon para asignar formatos de cuantización distintos a cada tensor, buscando un presupuesto de bytes equivalente al de una cuantización estándar Q3_K_M pero con menor divergencia respecto a la referencia FP16.

El modelo base, Qwen3-30B-A3B, es un transformer MoE de 30.532 millones de parámetros totales con aproximadamente 3.000 millones activos por token. Esta ficha describe el artefacto GGUF resultante, orientado a inferencia con llama.cpp, y no el modelo original de Qwen.

La relevancia de esta publicación es metodológica: el autor documenta un protocolo de evaluación de la cuantización con métricas de divergencia KL sobre Wikitext-2, comparación pareada contra un baseline stock y certificación estadística de la degradación en tareas de function calling (BFCL v4). El resultado declarado es una mejora de la KLD media de 0,039547 a 0,033803 y del p99.9 de 2,312099 a 1,634370 con un archivo 34.816 bytes menor que el baseline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-30B-A3B); el artefacto es una cuantización GGUF de precisión mixta |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones (heredado del modelo base Qwen3-30B-A3B) |
| Longitud de contexto | No especificada en la información disponible; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | Precisión mixta por tensor (mapa exacto en `recipe.yaml`); baseline de referencia Q3_K_M; caché KV en q8_0 según el ejemplo del autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en un único archivo (`bs-equal.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer con mezcla de expertos (MoE) de tipo fused 3D, con 30.532 millones de parámetros totales y alrededor de 3.000 millones activos por token. Esta publicación no entrena el modelo: parte de los pesos originales y aplica una asignación de formatos de cuantización por tensor mediante el método BitSurgeon, con el objetivo de igualar el presupuesto de bytes de una cuantización Q3_K_M estándar.

El proceso de calibración emplea una imatrix (importance matrix) cuya huella SHA-256 se documenta en la model card. La comparación se realiza en condiciones de igualdad de bytes e igualdad de imatrix: el candidato ocupa 14.711.812.032 bytes frente al baseline stock, una diferencia de -34.816 bytes. La evaluación de divergencia usa ventanas retenidas de Wikitext-2 con `llama-perplexity -c 512 --chunks 8` y logits de referencia en FP16. El autor declara además una certificación TOST con margen de ±2 puntos porcentuales sobre el comportamiento de invocación de herramientas, y un resultado PASS en la reproducción del solver de programación dinámica. La evaluación AST se marca explícitamente como solo de cribado (SCREENING_ONLY).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-30B-A3B.
- Razonamiento y matemáticas, sujeto a la degradación introducida por la cuantización.
- Generación de código, con evidencia de evaluación AST limitada a cribado.
- Function calling y tool calling: el autor publica evidencia BFCL v4 comparando candidato y baseline.
- Razonamiento multi-paso y uso como agente, condicionado a la pérdida de precisión de la cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado para este artefacto en la documentación disponible.

## Casos de uso

- Despliegue local en llama.cpp: el archivo único GGUF de 14,9 GB puede servirse con `llama-server` en una máquina con suficiente VRAM o RAM, usando el comando documentado por el autor con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 8192`.
- Servicio conversacional con contexto medio: la ventana de 8.192 tokens del ejemplo de ejecución cubre diálogos multi-turno y resúmenes de documentos de extensión moderada.
- Automatización con herramientas: la evidencia BFCL v4 del autor permite evaluar si la cuantización conserva la fiabilidad de invocación de funciones necesaria para pipelines de agentes.
- Reproducción de investigación en cuantización: los artefactos `recipe.yaml`, `release_manifest.json` y los ficheros de `passport/` permiten replicar la comparación pareada contra el baseline stock.
- Evaluación de compromiso tamaño-calidad: útil cuando el presupuesto de disco o VRAM impide servir el modelo en FP16 o en cuantizaciones de mayor tamaño.
- Prototipado de asistentes de código en local: adecuado para entornos de desarrollo sin acceso a APIs externas, asumiendo la degradación propia de una cuantización de ~4 bits efectivos.

## Benchmarks y rendimiento

| Metrica | Candidato (bs-equal.gguf) | Baseline stock (Q3_K_M, misma imatrix) |
|---|---:|---:|
| KLD media | 0,033803 | 0,039547 |
| KLD p99.9 | 1,634370 | 2,312099 |
| Bytes del archivo | 14.711.812.032 | 14.711.846.848 (delta -34.816 B) |

Protocolo: ventanas retenidas de Wikitext-2, `llama-perplexity -c 512 --chunks 8`, logits de referencia FP16. El autor publica además evidencia BFCL v4 y una certificación TOST con margen de ±2 puntos porcentuales, pero los valores numéricos de esas pruebas no se detallan en la información disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 14,9 GB; con caché KV en q8_0 y contexto de 8.192 tokens, el consumo total supera ligeramente el tamaño del archivo.
- GPU recomendadas: el autor menciona pruebas de throughput en V100; tarjetas con 24 GB o más (RTX 3090, RTX 4090, A10G, L4, A100) permiten cargar el modelo completo en GPU con `-ngl 99`.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 de 24 GB; en tarjetas de 16 GB requeriría descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte declarado para `ggml >= 1.0.0`; no se declara soporte para `ik_llama`, GGUF fragmentado ni Ollama o vLLM en la documentación disponible.
- Latencia y throughput: el autor referencia un fichero `passport/bench.json` con throughput en V100 o un estado explícito de control negativo, pero las cifras no se incluyen en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-BitSurgeon-GGUF (este) | 30,5B totales / ~3B activos | No disponible (ejemplo a 8.192) | Apache 2.0 | GGUF único | KLD media 0,033803 frente a Q3_K_M stock 0,039547 |
| Qwen3-30B-A3B (original) | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | safetensors | Referencia FP16/BF16; sin pérdida de cuantización |
| Qwen3-30B-A3B en Q3_K_M estándar | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Baseline stock del autor; KLD media 0,039547 |

## Limitaciones y advertencias

- Artefacto de cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Qwen3-30B-A3B.
- La documentación no detalla los idiomas soportados ni la longitud de contexto nativa; el valor de 8.192 tokens procede únicamente del comando de ejemplo.
- Riesgo de alucinación incrementado respecto al modelo en FP16 por la cuantización de aproximadamente 4 bits efectivos.
- La certificación TOST se limita a ±2 puntos porcentuales sobre el comportamiento de invocación de herramientas; la evaluación AST se declara explícitamente como solo de cribado.
- Límites de soporte declarados en v1.0: no cubre MoE no fusionado, eliminación de SSM/MTP, GGUF fragmentado, `ik_llama`, AutoRound ni calibración con más de 2.000 trazas de dominio real.
- Requiere `ggml >= 1.0.0`; versiones anteriores de llama.cpp pueden no cargar el archivo correctamente.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B.
- El repositorio tiene 771 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/Qwen3-30B-A3B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
