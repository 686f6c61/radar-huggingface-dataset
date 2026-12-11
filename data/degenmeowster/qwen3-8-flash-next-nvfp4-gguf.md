# degenmeowster/Qwen3.8-Flash-Next-NVFP4-GGUF

## Resumen

Qwen3.8-Flash-Next NVFP4 (Ember GGUF) es una conversión de formato del checkpoint `nvidia/Qwen3.8-Flash-Next-NVFP4`, publicado por el usuario degenmeowster. No se trata de un modelo entrenado desde cero, sino de un reempaquetado sin pérdida de los pesos calibrados por NVIDIA (ModelOpt 0.46) en superbloques NVFP4 para el motor de inferencia Ember, basado en HIP. El objetivo es hacer que un modelo de gran tamaño (179.551.197.825 parámetros según los safetensors del modelo base) pueda ejecutarse en GPUs de consumo con 24 GB de VRAM, manteniendo los expertos enrutados en su cuantización original.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de conversión poco habitual (reempaquetado byte a byte de expertos NVFP4 a ggml sin dequantizar); por otro, sirve como ejemplo de las limitaciones de este tipo de publicaciones, ya que el autor no ha publicado evaluaciones de calidad (KLD) ni datos de benchmarks. El modelo base es Qwen3.8-Flash-Next, presumiblemente un transformer con mezcla de expertos (MoE) y componentes SSM/hyper-connection según los nombres de tensores mencionados en la model card.

La licencia es la Qwen Community License 1.0, lo que condiciona el uso comercial. El repositorio ocupa 264,8 GB y se distribuye en shards de menos de 40 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes SSM/hyper-connection (inferido de los nombres de tensores de la model card) |
| Parámetros totales | 179.551.197.825 (según safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 200.000 tokens (`--max-ctx 200000` en el ejemplo de la model card) |
| Tipos de cuantización | NVFP4 para expertos enrutados (4,5 bpw); BF16 o Q8_0 para tensores densos según variante; FP8 para tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | GGUF (shards de menos de 40 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con expertos enrutados, componentes SSM, hyper-connection, PLE y router, además de una tabla n-gram. No se especifica el número de parámetros activos ni la composición del dataset de entrenamiento. Los expertos enrutados ya estaban en NVFP4 en el checkpoint de NVIDIA (ModelOpt 0.46, group size 16, escalas de bloque E4M3, calibración MSE). Esta conversión los reempaqueta byte a byte: 4 escalas UE4M3 más 32 bytes de nibbles E2M1 por cada 64 pesos (4,5 bpw), más los tensores de escala fp32 por experto. No se dequantizó ningún peso de experto.

La conversión se realizó con `convert_hf_to_gguf.py --outtype auto` de llama.cpp, usando la ruta de reempaquetado NVFP4 de Ember, seguida de `llama-quantize --pure` (q8_0) con reglas explícitas de tipo de tensor para que los expertos pasaran intactos. Existen dos variantes: `bf16dense/` (tensores densos en BF16 exactamente como se distribuyeron, sin dequantización) y `q8dense/` (tensores densos en Q8_0, SSM/hyper-connection/PLE/router en BF16, tabla n-gram en FP8), pensada para tarjetas de 24 GB. No se ha ejecutado ninguna evaluación de calidad (KLD) sobre estos archivos.

## Capacidades

- Generación de texto conversacional (tag `conversational` en Hugging Face).
- Razonamiento multi-paso y soporte de agentes: la model card menciona decodificación especulativa mediante `--dflash2` o `--mtp-model`, lo que sugiere soporte de draft models para acelerar la generación.
- Ventana de contexto larga de hasta 200.000 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 200.000 tokens de contexto, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada, aunque el rendimiento real dependerá de la VRAM disponible para la caché KV (configurable en NVFP4 con `--kv-type nvfp4`).
- Asistentes conversacionales de dominio específico: el tag `conversational` y el formato GGUF permiten desplegarlo con Ember en entornos con GPUs de 24 GB, útil para prototipos de atención al cliente o asistentes internos.
- Experimentación con cuantización NVFP4: este repositorio sirve como caso de estudio para investigadores que quieran evaluar el reempaquetado byte a byte de expertos MoE sin dequantización, comparando las variantes `bf16dense` y `q8dense`.
- Generación de código asistida: si el modelo base hereda las capacidades de código de la familia Qwen, podría integrarse en pipelines de CI/CD, aunque no hay datos publicados que lo confirmen.
- Inferencia en hardware AMD: el motor Ember está basado en HIP, por lo que este GGUF es una de las pocas opciones para ejecutar un MoE de este tamaño en GPUs AMD con ROCm.
- Investigación sobre decodificación especulativa: el soporte de `--dflash2` y `--mtp-model` permite medir la aceleración de draft models en un MoE cuantizado a NVFP4.
- Despliegue en clústeres pequeños: los shards de menos de 40 GB facilitan la distribución del modelo entre varias GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna evaluación de calidad (KLD) sobre estos archivos.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 264,8 GB; la variante `q8dense/` está pensada para tarjetas de 24 GB, lo que implica que el modelo se reparte entre varios dispositivos o se carga con offloading.
- GPUs recomendadas: no hay una lista oficial; el motor Ember usa HIP, por lo que se orienta a GPUs AMD con ROCm. Para NVIDIA no se documenta soporte en esta model card.
- ¿Cabe en GPU de consumo? La variante `q8dense/` está diseñada para tarjetas de 24 GB, pero al tratarse de un modelo de ~179.500 millones de parámetros, lo habitual es usar varios dispositivos o memoria unificada.
- Opciones de despliegue: Ember (`ember-server`) es el motor documentado. No se menciona compatibilidad con vLLM, llama.cpp estándar, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con `--dflash2` o `--mtp-model` puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~180.000 millones de parámetros cuantizado a NVFP4) con datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluación de calidad (KLD) sobre estos archivos; son una conversión de formato, no una re-cuantización validada.
- El autor es un usuario individual (degenmeowster), no el equipo de Qwen ni NVIDIA; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- La licencia Qwen Community License 1.0 puede imponer restricciones al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El modelo solo está documentado para el motor Ember (HIP); no hay garantías de funcionamiento en llama.cpp estándar, vLLM u otros motores.
- La ventana de 200.000 tokens requiere una caché KV considerable; con NVFP4 para la caché (`--kv-type nvfp4`) el consumo se reduce, pero sigue siendo elevado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible, lo que impide garantizar un rendimiento adecuado en castellano.
- El tamaño del repositorio (264,8 GB) y la necesidad de cargar el shard `-00001-of-...` añaden complejidad operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/degenmeowster/Qwen3.8-Flash-Next-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Ember: https://github.com/Chromadera/ember
