# crowleywizard/Qwen4-35B-A3B-Fable5-Coding-W4A16

## Resumen

Qwen4-35B-A3B-Fable5-Coding-W4A16 es una versión cuantizada a 4 bits (W4A16) del modelo Qwen4-35B-A3B de Qwen, sobre el que se ha aplicado un ajuste fino LoRA en BF16 destilado de las trayectorias de programación y depuración de Fable-5. Lo publica el usuario crowleywizard en Hugging Face y está orientado específicamente a tareas de código: leer el problema, razonar, corregir y explicar la solución.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, distribuidos en 40 capas. La ventana de contexto declarada es de 256.000 tokens, con `max_position_embeddings` de 1.000.000. La cuantización se ha realizado con AutoRound en esquema W4A16 con grupo de 128, y el modelo base es un checkpoint GGUF de banyohavlusu23.

Su relevancia radica en que permite servir un modelo MoE de 35B en una GPU profesional de 48 GB (RTX A6000) con contexto de 256K y un rendimiento reportado de unos 112 tokens por segundo, gracias a la combinación de pesos en 4 bits, caché KV en FP8 y una tabla PLE en FP8 alojada en RAM del host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, con atención lineal y MTP de 1 capa de atención completa |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 256K (max_position_embeddings: 1M) |
| Tipos de cuantización | W4A16 (4 bits pesos, 16 bits activaciones), grupo 128, AutoRound; caché KV FP8; tabla PLE FP8 (e4m3fn) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 40 capas y 3B de parámetros activos por token. Sobre esa base se aplicó un adaptador LoRA nativo en BF16 (`pilot_lora_v1`, rango 32, alpha 32) entrenado con trayectorias de programación y depuración de Fable-5. El adaptador afecta a 250 matrices, repartidas entre los módulos `linear_attn` (in_proj_qkv, in_proj_z, out_proj) y `mlp.shared_expert` (gate_proj, up_proj, down_proj). La fusión se realizó con addmm en FP32 sobre los pesos base y posterior conversión a BF16 antes de cuantizar.

La cuantización W4A16 se llevó a cabo con AutoRound usando 16 muestras de calibración (reducidas desde 256 por restricciones de VRAM), longitud de secuencia 256 e iteraciones 200 sobre el dataset NeelNanda/pile-10k. La tabla PLE en FP8 y la cabeza MTP (1 capa de atención completa) se injertaron desde el modelo donante wasifb/Qwen4-35B-A3B-AutoRound-W4A16. La tabla PLE permanece en RAM fijada del host, de modo que la GPU solo almacena los pesos W4A16 y la caché KV en FP8.

## Capacidades

- Generación de texto y razonamiento orientado a código, con flujo de lectura del problema, razonamiento, corrección y explicación.
- Depuración y corrección de errores en código, según el objetivo declarado del ajuste fino.
- Soporte de tool calling y function calling, con parser `qwen4` configurado en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4`).
- Capacidades de visión: la model card indica que la visión funciona sin necesidad del flag `--language-model-only`.
- Contexto largo de hasta 256K tokens, con soporte de chunked prefill y prefix caching en vLLM.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de depuración en IDE: el modelo puede recibir un fragmento de código con un error, razonar sobre la causa y proponer una corrección explicada, aprovechando el ajuste fino específico en trayectorias de depuración.
- Generación de código en pipelines de CI/CD: con tool calling y contexto de 256K, puede integrarse como agente que consulta el repositorio, ejecuta herramientas y propone parches.
- Revisión de código en repositorios grandes: la ventana de 256K permite cargar múltiples ficheros y el historial de cambios en una sola pasada para detectar inconsistencias.
- Agentes multi-paso de programación: el modo de razonamiento y el soporte de tool calling permiten encadenar pasos de planificación, edición y verificación.
- Servicio de asistencia técnica sobre bases de código extensas: el prefix caching y el chunked prefill de vLLM reducen el coste de consultas repetidas sobre el mismo contexto.
- Análisis de documentación técnica y ficheros de configuración: el contexto largo permite procesar manuales y ficheros de infraestructura completos junto con el código relevante.
- Despliegue en hardware de gama profesional: con 48 GB de VRAM (RTX A6000) se reportan unos 112 tok/s con contexto de 256K y aproximadamente un 15% de uso de caché KV a concurrencia 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado es de serving: aproximadamente 112 tokens por segundo en una RTX A6000 (48 GB) con contexto de 256K y alrededor del 15% de uso de caché KV a concurrencia 1.

## Requisitos de hardware

- VRAM estimada: el modelo se sirvió en una RTX A6000 de 48 GB con `--gpu-memory-utilization 0.92`; la tabla PLE en FP8 queda en RAM del host, no en VRAM.
- GPU recomendadas: RTX A6000 (48 GB) es la configuración probada; GPUs con 48 GB o más de VRAM son el objetivo razonable para contexto completo de 256K.
- Cabe en GPU de consumo: no disponible; no se reportan pruebas en GPUs de consumo.
- Opciones de despliegue: vLLM, con configuración probada que incluye `--dtype bfloat16`, `--max-model-len 262144`, `--max-num-seqs 2`, `--max-num-batched-tokens 16384`, `--enable-chunked-prefill`, `--enable-prefix-caching`, `--kv-cache-dtype fp8`, `--trust-remote-code`, `--compilation-config {"cudagraph_mode":"FULL_DECODE_ONLY"}`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--max-cudagraph-capture-size 4`.
- Latencia y throughput: aproximadamente 112 tok/s en RTX A6000 con contexto de 256K y concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable5-Coding-W4A16 | 35B totales / 3B activos | 256K | W4A16, AutoRound | Apache-2.0 | Hugging Face (31 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256K | BF16 original | Apache-2.0 | Hugging Face |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Hugging Face |
| wasifb/Qwen4-35B-A3B-AutoRound-W4A16 | 35B totales / 3B activos | no disponible | W4A16, AutoRound | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización usa solo 16 muestras de calibración en lugar de las 256 habituales; la propia model card advierte de que la calidad puede ser menos robusta que con una calibración completa, aunque el compromiso se considera aceptable para tareas de código.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se declaran idiomas soportados en la información disponible.
- No se han publicado benchmarks que respalden el rendimiento en tareas de código o razonamiento.
- El modelo tiene solo 31 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos donantes (wasifb y banyohavlusu23) cuyos componentes se injertaron.
- La tabla PLE reside en RAM del host, por lo que el despliegue requiere memoria de sistema suficiente además de la VRAM.
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/crowleywizard/Qwen4-35B-A3B-Fable5-Coding-W4A16
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo donante de PLE y MTP: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
