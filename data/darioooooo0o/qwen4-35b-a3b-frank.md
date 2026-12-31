# darioooooo0o/Qwen4-35B-A3B-Frank

## Resumen

Qwen4-35B-A3B-Frank es un repositorio de cuantizaciones del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario darioooooo0o. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura "A3B". El repositorio no contiene un modelo original, sino una escalera de builds cuantizados con el formato propietario Frank (FRK1), diseñados para ajustarse a distintos presupuestos de VRAM: 48 GB, 32 GB, 24 GB y 16 GB, además de una variante "near-lossless" en la carpeta `nl/`.

La relevancia de este repositorio radica en su enfoque de despliegue optimizado para memoria: cada tier es un directorio autocontenido con pesos en formato `model.frk1`, `config.json`, `frank_manifest.json` y ficheros de tokenizer, pensado para servirse con vLLM mediante los flags `--quantization frank` y `--load-format frank`. El tier de 24 GB alcanza una longitud de contexto de 983.000 tokens (de un objetivo de 1.048.576) con un peso en GPU de 18,02 GB, lo que permite ejecutar un modelo MoE de 35B en una GPU de 24 GB. El repositorio ocupa 82,5 GB en total y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo `qwen4_moe` |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura "A3B") |
| Longitud de contexto | Hasta 1.048.576 tokens objetivo; variable por tier (1024k en 48GB/32GB, 983k en 24GB, 132k en 16GB) |
| Tipos de cuantización | Frank FRK1 en múltiples tiers: fp8-full (8.13 bpw), near-lossless-marlin+fp8 (6.14 bpw), balanced-mxfp4-marlin (4.53 bpw), max-compress-mode-c-44 (3.49 bpw); build `nl/` a 4.55 bpw no-emb + PLE 4-bit GateRQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Frank FRK1 (`model.frk1`), con `config.json`, `frank_manifest.json` y tokenizer; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos. El repositorio Frank no reentrena el modelo: aplica cuantizaciones específicas por tier, con estrategias diferenciadas como `marlin_100pct` en los tiers de 48 GB, 32 GB y 24 GB, y `gpu_active_expert_mode_c` en el tier de 16 GB. La build `nl/` (near-lossless) usa 4.55 bits por peso sin embeddings más un PLE (probablemente "Per-Layer Embedding" o módulo equivalente) de 10,24 GB en 4-bit GateRQ.

La pila técnica asociada incluye tres componentes del mismo autor: Frank (formato de pesos y runtime de cuantización), ManifoldKV (gestión de caché KV) y UniSpec (decodificación especulativa). El modelo soporta el pipeline `image-text-to-text` según los tags, lo que indica capacidades multimodales de entrada, aunque el tier de 24 GB y el de 16 GB desactivan la visión (`vis->off`) y mueven los embeddings a CPU (`emb->cpu`) para ahorrar VRAM. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada imagen-texto según el tag `image-text-to-text`, aunque desactivada en los tiers de 24 GB y 16 GB.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de pensamiento (thinking): no disponible.
- Despliegue con vLLM mediante cuantización Frank y carga de pesos FRK1.
- Escalado de contexto por tier: hasta 1.048.576 tokens en los tiers altos.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de 24 GB: el tier `24gb/` ocupa 18,02 GB de pesos en GPU y permite servir el modelo con 983.000 tokens de contexto, adecuado para entornos con una RTX 4090 o A6000.
- Servicio de chat de contexto largo en producción: con 1.048.576 tokens de contexto en los tiers de 48 GB y 32 GB, el modelo puede procesar documentos extensos, libros completos o historiales de conversación muy largos sin truncamiento.
- Inferencia en estaciones de trabajo con 32 GB: el tier `32gb/` ofrece una build near-lossless con 6,14 bpw y contexto completo, útil para tareas de razonamiento y generación de código donde la fidelidad de pesos importa.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de perplejidad (35,58 mnat en 6 dominios y 1,82 mnat en 100 turnos para la build `nl/` en Colab L4), lo que permite medir el impacto de cada nivel de compresión.
- Prototipado en entornos con 16 GB: el tier `16gb/` con 3,49 bpw y contexto de 132.000 tokens sirve para pruebas y desarrollo en GPUs consumer de gama alta.
- Integración en pipelines con vLLM: los directorios autocontenidos y los flags `--quantization frank --load-format frank` permiten levantar el servicio con un solo comando, facilitando despliegues reproducibles.
- Investigación sobre decodificación especulativa: la pila UniSpec del autor sugiere que el modelo puede combinarse con técnicas de speculative decoding para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento es la perplejidad de la build `nl/`: 35,58 mnat en 6 dominios y 1,82 mnat en 100 turnos, medidos en una Colab L4.

| Tier | bpw | Contexto | Peso en GPU | Notas |
|---|---|---|---|---|
| 48GB | 8.13 (fp8-full) | 1024k/1024k | 32,81 GB | PLE en host (9,9 GB) |
| 32GB | 6.14 (near-lossless-marlin+fp8 42%) | 1024k/1024k | 24,41 GB | PLE en host, visión off, emb en CPU |
| 24GB | 4.53 (balanced-mxfp4-marlin) | 983k/1024k | 18,02 GB | PLE en host, visión off, emb en CPU |
| 16GB | 3.49 (max-compress-mode-c-44) | 132k/1024k | 13,87 GB | PLE en host, visión off, emb en CPU |

## Requisitos de hardware

- VRAM estimada: 47,35 GB (tier 48GB), 31,77 GB (tier 32GB), 24,00 GB (tier 24GB), 16,00 GB (tier 16GB), según la escalera de VRAM del autor.
- GPU recomendadas: A100 80GB o H100 para el tier de 48 GB; A100 40GB o L40S para el tier de 32 GB; RTX 4090, A6000 o L4 para el tier de 24 GB; RTX 4080/4090 o GPUs de 16 GB para el tier de 16 GB.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con el tier `24gb/`, y en GPUs de 16 GB con el tier `16gb/`.
- Opciones de despliegue: vLLM con `--quantization frank --load-format frank`; requiere instalar `pip install git+https://github.com/riceharvest/frank.git`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La build `nl/` reporta 35,58 mnat en 6 dominios y 1,82 mnat en 100 turnos en Colab L4, pero no se traduce a tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Frank (24GB) | 35B totales / 3B activos | 983k | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 (según base) | Hugging Face |
| Otros MoE de ~35B | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base Qwen/Qwen4-35B-A3B, del que este repositorio es una cuantización.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Los tiers de 24 GB y 16 GB desactivan la visión y mueven los embeddings a CPU, lo que reduce capacidades multimodales y puede aumentar la latencia.
- El tier de 16 GB reduce el contexto a 132.000 tokens frente al objetivo de 1.048.576, una limitación significativa para tareas de contexto largo.
- La cuantización a 3,49 bpw (tier 16 GB) implica pérdida de calidad no cuantificada con benchmarks estándar.
- El formato Frank (FRK1) y el runtime asociado son propietarios del autor; la compatibilidad con herramientas estándar fuera de vLLM no está documentada.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B de forma independiente.
- El repositorio ocupa 82,5 GB; la descarga selectiva por tier es necesaria para no consumir espacio innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/Qwen4-35B-A3B-Frank
- Tier `nl/`: https://huggingface.co/darioooooo0o/Qwen4-35B-A3B-Frank/tree/main/nl
- Frank (pesos): https://github.com/riceharvest/frank
- ManifoldKV (caché KV): https://github.com/riceharvest/manifold-kv
- UniSpec (decodificación especulativa): https://github.com/riceharvest/unispec
- Autor en X: https://x.com/imdariotoo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
