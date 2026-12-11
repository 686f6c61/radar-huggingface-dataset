# empiriolabsai/escha-runtime-qwen3moe

## Resumen

Escha Runtime `qwen3moe` es un repositorio de runtimes de inferencia publicados por Escha Labs Inc. para servir modelos cuantizados a 2 y 3 bits (formato propietario `eschamoe`) de la arquitectura `qwen3_5_moe`, es decir, variantes Mixture-of-Experts de la familia Qwen3.5 / Qwen3.6 con 256 expertos. No es un modelo de pesos en sí, sino el conjunto de motores de ejecución necesarios para cargar y servir los modelos Escha compatibles, como `Qwen3.6-35B-A3B-Escha-W2`.

El repositorio incluye dos motores: un fork de SGLang orientado a servidores con batching continuo, KV cache paginada y radix prefix cache, y ZML (Zig + MLIR/XLA) pensado para despliegues de un solo usuario sin dependencias de Python ni CUDA toolkit. Ambos ejecutan los mismos kernels CUDA de Escha y sirven los mismos ficheros de modelo. Para Apple Silicon existe un runtime separado, `escha-mlx`, basado en MLX con kernels Metal.

La relevancia actual reside en la eficiencia: el modelo de referencia de 35B totales con 3B activos en formato de 2 bits cabe en una RTX 4090 de 24 GB y alcanza contextos nativos de hasta 262.144 tokens, con velocidades de decodificación de 218-241 tok/s en un solo stream. Es un caso práctico de cuantización agresiva combinada con arquitectura híbrida (atención + gated delta net) para llevar modelos MoE grandes a hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Runtimes de inferencia para modelos `qwen3_5_moe` (transformer MoE híbrido con 256 expertos, capas de atención y gated delta net) |
| Parámetros totales | No disponible en el repositorio (el modelo de referencia `Qwen3.6-35B-A3B-Escha-W2` tiene 35B totales) |
| Parámetros activos | No disponible en el repositorio (el modelo de referencia activa 3B) |
| Longitud de contexto | Hasta 262.144 tokens (nativo del modelo); SGLang entrega 32.768 por defecto y alcanza 159.480-234.796 según `MEM`; ZML entrega 1.024 por defecto y sirve 261.966 |
| Tipos de cuantización | 2 bits y 3 bits en formato `eschamoe` (W2 y W3) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos cuantizados `eschamoe`; el repositorio contiene runtimes (wheel de SGLang, binario ZML), no pesos |
| Tamaño del repositorio | 2,2 GB |
| Motores incluidos | SGLang (fork), ZML; MLX en repositorio aparte |
| Plataformas | NVIDIA/Linux (CUDA 12, PyTorch >= 2.9); Apple Silicon M1-M5 con macOS 14+ vía escha-mlx |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: distribuye motores de inferencia. La arquitectura objetivo es `qwen3_5_moe`, un transformer MoE con 256 expertos que combina 10 capas de atención con 30 capas de gated delta net (estado recurrente fijo de unos 66 MB). Esta hibridación reduce el KV cache a aproximadamente 20 KiB por token, lo que permite sostener 262.144 tokens en 5,37 GB de memoria junto a 12,3 GB de pesos en una GPU de 24 GB.

El motor SGLang es un fork del proyecto original con soporte de batching continuo, KV cache paginada, radix prefix cache con ramificación entre sesiones, tool calling, salida estructurada por JSON schema y parser de modo thinking. El motor ZML está construido en Zig sobre MLIR/XLA, se distribuye como binario único sin Python ni CUDA toolkit, procesa una petición cada vez y usa decodificación greedy fusionada en chunks de 16 tokens. Ambos comparten los kernels CUDA de Escha. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO para los modelos servidos.

## Capacidades

- Generación de texto con decodificación en streaming vía endpoint compatible con OpenAI.
- Razonamiento en modo thinking con parser dedicado en SGLang.
- Tool calling y function calling (solo motor SGLang).
- Salida estructurada mediante JSON schema (solo motor SGLang).
- Concurrencia multi-usuario con batching continuo y KV cache paginada (solo SGLang).
- Reutilización de prefijos multi-turno mediante radix cache con ramificación y soporte entre sesiones (SGLang); append-only en una sola sesión (ZML).
- Contexto largo de hasta 262.144 tokens en una GPU de 24 GB.
- Despliegue en Apple Silicon mediante escha-mlx con batching continuo, prefix caching y endpoint compatible con OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes a escala con tool calling: SGLang permite batching continuo, salida estructurada y parser de thinking, lo que encaja en orquestadores de agentes que encadenan llamadas a funciones y necesitan consistencia en el formato de respuesta.
- Generación de código en pipelines de CI/CD: el modelo servido puede integrarse como servicio OpenAI-compatible detrás de un runner; SGLang aporta tool calling para invocar linters o ejecutar tests, y el contexto largo permite pasar repositorios o diffs extensos.
- Asistentes de documentación técnica sobre corpus grandes: con 262.144 tokens de contexto nativo y KV cache de ~20 KiB por token, se puede inyectar documentación completa o varios ficheros de referencia sin recuperación externa.
- Chat multi-turno de atención al cliente: la radix prefix cache de SGLang reutiliza el prefijo de conversaciones ramificadas entre sesiones, reduciendo el tiempo hasta el primer token en prompts largos (0,06-0,24 s medidos en una RTX 4090).
- Generación long-form en estación de trabajo personal: ZML ofrece 235-241 tok/s en respuestas de 500 tokens o más en una RTX 4090 con un binario sin dependencias, adecuado para escritura asistida o resumen de documentos en local.
- Inferencia local en Mac: escha-mlx sirve los mismos ficheros en Apple Silicon con 12,25 GB de huella residente, 27,3 tok/s en un M4 base y 59,7 tok/s en un M5 Pro, útil para prototipado sin GPU NVIDIA.
- Evaluación de modelos cuantizados a 2-3 bits: el repositorio permite comparar fidelidad y rendimiento de `eschamoe` frente a cuantizaciones estándar en el mismo hardware y con los mismos pesos base.

## Benchmarks y rendimiento

Mediciones del autor con el mismo arnés (RTX 4090, batch 1, greedy, medianas de 2 repeticiones sobre una rejilla ISL×OSL de 128-1890 tokens de entrada y salida, 2026-07-26):

| Métrica | SGLang | ZML |
|---|---|---|
| Decodificación single-user (tok/s) | 218-231 (mediana 218,2) | 235-241 (mediana 234,8) |
| TTFT con prompt de 128 tokens | 55 ms | 55 ms |
| TTFT con prompt de 500 tokens | 91 ms | 95 ms |
| TTFT con prompt de 1.000 tokens | 143 ms | 178 ms |
| TTFT con prompt de 1.890 tokens | 237 ms | 353 ms |
| Contexto máximo en 24 GB | 234.796 tokens con `MEM=0.90` | 261.966 tokens con `ESCHA_CTX=262144` |
| Sampling con temperature > 0 | Velocidad completa | ~104 tok/s (ruta rápida solo greedy) |

Apple Silicon (escha-mlx):

| Métrica | M4 base | M5 Pro |
|---|---|---|
| Decodificación single-stream | 27,3 tok/s | 59,7 tok/s |
| Throughput agregado a batch 128 | 185,6 tok/s | 539,3 tok/s |
| Huella residente | 12,25 GB | 12,25 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en NVIDIA: 12,3 GB de pesos más KV cache de ~20 KiB por token; 262.144 tokens añaden 5,37 GB, total ~17,7 GB, lo que cabe en 24 GB.
- GPU recomendada: RTX 4090 (24 GB) validada por el autor; A100 y H100 son compatibles por arquitectura pero no hay cifras publicadas.
- Consumer GPU: sí, en RTX 4090 y previsiblemente en cualquier GPU con 24 GB o más; no se documenta funcionamiento en GPUs de 16 GB o menos.
- Apple Silicon: M1-M5, macOS 14+, Python 3.10-3.13 y 24 GB de memoria unificada mínimo.
- Despliegue NVIDIA: SGLang (Python 3.12, venv, PyTorch >= 2.9 con CUDA 12.8, wheel `escha-*.whl`) o ZML (binario único, sin Python ni CUDA toolkit).
- Despliegue Apple: escha-mlx con endpoint compatible con OpenAI.
- Latencia y throughput: TTFT de 55-353 ms según longitud de prompt; decodificación de 218-241 tok/s en RTX 4090; 27,3-59,7 tok/s en Apple Silicon según chip.

## Comparativa con modelos similares

| Criterio | Escha Runtime qwen3moe (SGLang/ZML) | SGLang estándar con modelo 4-bit | escha-mlx (Apple) |
|---|---|---|---|
| Tipo | Runtimes para pesos `eschamoe` 2/3 bits | Runtime genérico | Runtime MLX con kernels Metal |
| Modelo objetivo | `qwen3_5_moe` (35B-A3B de referencia) | Cualquier arquitectura soportada | Mismos ficheros `eschamoe` |
| Contexto máximo | 262.144 tokens | Depende del modelo y VRAM | 262.144 tokens |
| Tool calling / JSON schema | Sí (solo SGLang) | Sí | No documentado |
| Concurrencia | Batching continuo (SGLang) | Batching continuo | Batching continuo |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Plataforma | NVIDIA/Linux | NVIDIA/Linux | Apple Silicon |

No se dispone de comparativas de calidad frente a modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un mirror sin modificaciones de `EschaLabs/escha-runtime-qwen3moe`; el crédito y el mantenimiento corresponden a Escha Labs.
- Los runtimes solo cargan modelos de arquitectura `qwen3_5_moe`; un modelo de otra arquitectura no arrancará y requiere el repositorio `escha-runtime-<arch>` correspondiente.
- El formato `eschamoe` es propietario: no es compatible con llama.cpp, Ollama, TGI ni vLLM estándar.
- Los motores SGLang y ZML son exclusivamente NVIDIA/Linux; en Mac hay que usar escha-mlx.
- ZML no soporta tool calling, JSON schema ni parser de thinking, y su ruta rápida es solo greedy (~104 tok/s con temperature > 0).
- El contexto por defecto es conservador (32.768 en SGLang, 1.024 en ZML) y debe elevarse manualmente; los valores altos son sensibles a la configuración de memoria.
- La cuantización a 2 bits puede degradar la calidad frente a los pesos originales; no se publican evaluaciones de fidelidad en la información disponible.
- No hay datos sobre sesgos, tasas de alucinación ni cobertura idiomática de los modelos servidos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos de los modelos base Qwen3.5/Qwen3.6 que se sirvan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/empiriolabsai/escha-runtime-qwen3moe
- Repositorio original: https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Modelo compatible: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Runtime Apple Silicon: https://github.com/EschaLabs/escha-mlx
- ZML: https://github.com/zml/zml
- SGLang: https://github.com/sgl-project/sglang
- Web de Escha Labs: https://eschalabs.com/
