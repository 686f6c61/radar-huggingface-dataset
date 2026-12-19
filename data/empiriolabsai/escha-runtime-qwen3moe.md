# empiriolabsai/escha-runtime-qwen3moe

## Resumen

Escha Runtime `qwen3moe` es un repositorio de runtimes de inferencia publicados por Escha Labs Inc. (distribuido aquí como espejo sin modificaciones por empiriolabsai) para servir modelos cuantizados a 2 y 3 bits con el esquema propietario `eschamoe`, específicamente modelos de la arquitectura `qwen3_5_moe` (Qwen3.5 / Qwen3.6 Mixture-of-Experts con 256 expertos). No es un modelo de pesos en sí, sino un paquete de motores de servicio: un fork de SGLang para CUDA/Linux y un motor ZML (Zig + MLIR/XLA) de binario único, ambos compartiendo los mismos kernels CUDA de Escha.

Su relevancia radica en que demuestra que un MoE de 35B totales y ~3B activos cuantizado a 2 bits puede servirse íntegramente en una RTX 4090 de 24 GB con contextos de hasta 262.144 tokens, gracias a que la arquitectura híbrida (10 capas de atención más 30 capas de gated-delta-net con estado recurrente fijo de ~66 MB) consume solo ~20 KiB de KV por token. El repositorio ocupa 2,2 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia para modelos `qwen3_5_moe` (transformer híbrido MoE: 10 capas de atención + 30 capas gated-delta-net, 256 expertos) |
| Parametros totales | No disponible en el repositorio; el modelo compatible de referencia (Qwen3.6-35B-A3B-Escha-W2) indica ~35B totales |
| Parametros activos | ~3B (según el sufijo A3B del modelo compatible) |
| Longitud de contexto | Hasta 262.144 tokens (nativo del modelo); SGLang entrega 32.768 por defecto y alcanza 159.480–234.796 tokens en 24 GB; ZML entrega 1.024 por defecto y sirve hasta 261.966 tokens |
| Tipos de cuantizacion | 2-bit y 3-bit con el esquema propietario `eschamoe` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos cuantizados `eschamoe` consumidos por los motores SGLang, ZML y MLX (sin paso de conversión) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino los runtimes que ejecutan modelos `qwen3_5_moe` cuantizados. La arquitectura objetivo es un MoE híbrido con 256 expertos y 10 capas de atención completa combinadas con 30 capas de gated-delta-net (atención lineal con estado recurrente). Esta mezcla es la que permite que el KV cache sea de solo ~20 KiB por token: 262.144 tokens ocupan 5,37 GB frente a los 12,3 GB de pesos, lo que hace viable el contexto completo en una GPU de 24 GB.

Los dos motores comparten los kernels CUDA de Escha pero difieren en el stack: SGLang (fork de SGLang sobre Python 3.12 + PyTorch CUDA 12) ofrece continuous batching, KV cache paginado, radix prefix cache, parser de tool calls, JSON schema y modo thinking; ZML (Zig + MLIR/XLA) es un binario único sin Python ni CUDA toolkit, con decodificación en un solo flujo y fast path greedy. En Apple Silicon, el runtime separado `escha-mlx` (MLX con kernels Metal) sirve los mismos ficheros de pesos sin conversión. No se dispone de datos de entrenamiento, dataset ni método de alineación (RLHF/DPO) del modelo subyacente.

## Capacidades

- Generación de texto en streaming con endpoint compatible con OpenAI en los tres motores (SGLang, ZML y escha-mlx).
- Tool calling / function calling y salida estructurada con JSON schema (solo en el motor SGLang).
- Parseo de modo thinking mediante etiquetas think (solo en SGLang).
- Concurrencia con continuous batching, KV cache paginado y radix prefix cache para reutilización multi-turno y entre sesiones (SGLang).
- Contextos largos de hasta 262.144 tokens con coste de KV de ~20 KiB por token.
- Despliegue en Apple Silicon (M1–M5, macOS 14+, 24 GB de memoria unificada) mediante escha-mlx.
- Inferencia con sampling (`temperature > 0`) a velocidad completa en SGLang; en ZML el fast path es solo greedy (~104 tok/s con sampling).
- No se documentan capacidades de visión, audio ni multilingüismo específicas del runtime.

## Casos de uso

- Servicio multi-usuario en producción: SGLang con continuous batching y KV paginado permite atender peticiones concurrentes de un MoE de 35B en una única RTX 4090, con TTFT de 0,06–0,24 s para prompts de 128 a 1890 tokens.
- Agentes a escala con tool calling: el parser de tool calls, JSON schema y thinking de SGLang habilitan pipelines de agentes multi-paso con salida estructurada verificable.
- Generación long-form en un solo flujo: ZML ofrece 235–241 tok/s en respuestas de ≥500 tokens (un 8–14% más que SGLang) con despliegue de binario único sin Python, adecuado para estaciones de trabajo individuales.
- Procesado de documentos largos: el contexto nativo de 262.144 tokens con KV de ~20 KiB/token permite analizar libros completos o repositorios enteros en una sola pasada en 24 GB de VRAM.
- Despliegue en portátiles Apple: escha-mlx sirve el mismo modelo en un M4 base (27,3 tok/s, huella residente de 12,25 GB) o un M5 Pro (59,7 tok/s), con throughput agregado de 185,6 y 539,3 tok/s a batch 128.
- Chat multi-turno con caché de prefijos: el radix prefix cache de SGLang reutiliza ramas de conversación entre sesiones, reduciendo el coste de prompts repetidos en atención al cliente automatizada.
- Evaluación de modelos cuantizados a 2 bits: el repositorio permite medir el impacto de la cuantización `eschamoe` frente a pesos en mayor precisión usando los mismos ficheros y kernels.

## Benchmarks y rendimiento

Mediciones del autor (2026-07-26, una RTX 4090, mismos ficheros de modelo, cliente OpenAI en streaming, greedy, batch 1, medianas de 2 repeticiones sobre una rejilla ISL×OSL de 128–1890 entrada y 128–1890 salida):

| Metrica | SGLang | ZML |
|---|---|---|
| Decode single-user (tok/s) | 218–231 (mediana 218,2) | 235–241 en ≥500 tokens (mediana 234,8); ~190 en ≤128 tokens |
| TTFT, prompt de 128 tok | 55 ms | 55 ms |
| TTFT, prompt de 500 tok | 91 ms | 95 ms |
| TTFT, prompt de 1000 tok | 143 ms | 178 ms |
| TTFT, prompt de 1890 tok | 237 ms | 353 ms |
| Contexto maximo en 24 GB | 159.480 tok @ `MEM=0.78`; 234.796 @ `MEM=0.90` | 261.966 tok @ `ESCHA_CTX=262144` |
| Sampling (`temperature>0`) | Velocidad completa | ~104 tok/s (fast path solo greedy) |

Apple Silicon (escha-mlx): 27,3 tok/s en M4 base y 59,7 tok/s en M5 Pro en decodificación de un solo flujo; 185,6 y 539,3 tok/s agregados a batch 128. El autor advierte que estas cifras no son comparables a las de CUDA porque el ancho de banda del M4 base (~120 GB/s) es muy inferior al de una 4090 (1008 GB/s) y la decodificación es memory-bound.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: ~12,3 GB de pesos para el modelo de 35B a 2 bits (`Qwen3.6-35B-A3B-Escha-W2`); el KV cache añade ~20 KiB por token, de modo que 262.144 tokens suman 5,37 GB. Huella residente medida en Apple Silicon: 12,25 GB.
- GPU recomendadas: RTX 4090 de 24 GB (mediciones del autor); el modelo cabe en tarjetas consumer de 24 GB o más. No se documentan cifras para A100 ni H100.
- Apple Silicon: M1–M5 con macOS 14+, Python 3.10–3.13 y 24 GB de memoria unificada mínimos mediante escha-mlx.
- Opciones de despliegue: SGLang (fork de Escha, Python 3.12 + PyTorch CUDA 12), ZML (binario único Zig + MLIR/XLA, sin Python ni CUDA toolkit) y escha-mlx (MLX con kernels Metal).
- Latencia y throughput: TTFT de 0,06–0,24 s (SGLang) y 0,06–0,35 s (ZML) según longitud de prompt; decode de 176,8–240,7 tok/s en 4090 a batch 1.
- El repositorio no carga modelos de arquitecturas distintas de `qwen3_5_moe`: hace falta el repositorio `escha-runtime-<arch>` correspondiente.

## Comparativa con modelos similares

| Aspecto | Escha Runtime qwen3moe (SGLang/ZML) | escha-mlx | SGLang estándar (sin Escha) |
|---|---|---|---|
| Plataforma | NVIDIA/Linux (CUDA) | Apple Silicon (Metal) | NVIDIA/Linux |
| Concurrencia | Continuous batching, KV paginado, radix cache (SGLang); un flujo (ZML) | Continuous batching y prefix caching | Continuous batching y KV paginado |
| Tool calling / JSON schema | Sí (solo SGLang) | Endpoint compatible con OpenAI | Depende del modelo servido |
| Contexto máximo en 24 GB | Hasta 262.144 tokens | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Dependencias | Python 3.12 + PyTorch CUDA (SGLang) o binario único (ZML) | Python 3.10–3.13 + MLX | Python + PyTorch CUDA |

No se dispone de comparativas con runtimes de cuantización alternativos (llama.cpp, vLLM) en la información proporcionada.

## Limitaciones y advertencias

- Es un repositorio de runtimes, no un modelo: no sirve para cargar pesos de otras arquitecturas ni incluye los pesos del modelo (el repo de 2,2 GB contiene los motores y su documentación).
- Los motores SGLang y ZML son exclusivamente NVIDIA/Linux; en Mac hay que usar el repositorio separado escha-mlx.
- ZML no soporta tool calls, JSON schema, parser de thinking ni concurrencia, y su fast path es solo greedy (~104 tok/s con sampling).
- El contexto por defecto es conservador (32.768 en SGLang, 1.024 en ZML) y hay que elevarlo explícitamente; cerca del límite de 262.144 tokens la inferencia es memory-bound.
- La cuantización propietaria a 2 bits `eschamoe` no es estándar (no es GGUF ni bitsandbytes) y requiere los kernels CUDA de Escha; no se han publicado evaluaciones de calidad que cuantifiquen la degradación frente a pesos en mayor precisión.
- El repositorio es un espejo sin modificaciones de EschaLabs/escha-runtime-qwen3moe; la autoría y el soporte corresponden a Escha Labs Inc.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se documentan sesgos ni riesgos de alucinación específicos del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/empiriolabsai/escha-runtime-qwen3moe
- Repositorio original (espejo): https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Modelo compatible de 2 bits: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Web de Escha Labs: https://eschalabs.com/
- Runtime MLX para Apple Silicon: https://github.com/EschaLabs/escha-mlx
- ZML (Zig + MLIR/XLA): https://github.com/zml/zml
- SGLang: https://github.com/sgl-project/sglang
