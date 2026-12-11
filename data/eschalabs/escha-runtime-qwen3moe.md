# EschaLabs/escha-runtime-qwen3moe

## Resumen

Escha Runtime (`escha-runtime-qwen3moe`) es un repositorio de runtimes de inferencia publicados por Escha Labs Inc. para servir modelos cuantizados a 2 y 3 bits (formato propietario `eschamoe`) de la arquitectura `qwen3_5_moe`, es decir, variantes Mixture-of-Experts de la familia Qwen3.5/Qwen3.6 con 256 expertos. No es un modelo de pesos en sí, sino un paquete de motores de ejecución optimizados que acompaña a los checkpoints publicados por el mismo autor, como `Qwen3.6-35B-A3B-Escha-W2`.

El repositorio ofrece dos motores para NVIDIA/Linux: SGLang (fork propio con batching continuo, KV cache paginada y radix prefix cache) y ZML (binario único construido sobre Zig + MLIR/XLA, sin Python ni toolkit CUDA, orientado a un solo usuario y un solo stream). Para Apple Silicon existe un runtime separado, `escha-mlx`, con kernels Metal y endpoint compatible con OpenAI. La propuesta de valor es servir un MoE de 35B totales y 3B activos en una única RTX 4090 de 24 GB con contexto nativo de hasta 262.144 tokens gracias a una cuantización agresiva y a una arquitectura híbrida con solo 10 capas de atención.

La relevancia actual reside en la combinación de tres factores: cuantización de 2 bits funcional sobre un MoE grande, contexto muy largo en hardware de consumo y dos motores con perfiles de rendimiento complementarios medidos sobre el mismo harness. El repositorio ocupa 2,2 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtimes de inferencia para modelos `qwen3_5_moe` (transformer MoE híbrido con capas de atención y gated-delta-net) |
| Parametros totales | 35B en el checkpoint de referencia (`Qwen3.6-35B-A3B-Escha-W2`); el repo de runtime no contiene pesos |
| Parametros activos | 3B (sufijo A3B del checkpoint de referencia) |
| Longitud de contexto | Hasta 262.144 tokens (nativo del modelo); SGLang entrega 159.480 tokens con `MEM=0.78` y 234.796 con `MEM=0.90` en una RTX 4090; ZML alcanza 261.966 tokens con `ESCHA_CTX=262144` |
| Tipos de cuantizacion | 2 bits (`eschamoe`, W2) y 3 bits (W3, mencionado como variante futura); no hay FP16/BF16 en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propietarios `eschamoe` (no safetensors ni GGUF); kernels CUDA propios y kernels Metal en el runtime MLX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: distribuye motores de inferencia. El modelo objetivo es un transformer Mixture-of-Experts con 256 expertos y 3B parámetros activos sobre 35B totales, con una arquitectura híbrida en la que solo 10 capas usan atención completa mientras 30 capas son gated-delta-net con estado recurrente fijo de aproximadamente 66 MB. Esa proporción explica el reducido coste de KV cache, estimado en unos 20 KiB por token, lo que permite 262.144 tokens en 5,37 GB de KV junto a 12,3 GB de pesos en una GPU de 24 GB.

El motor SGLang es un fork del proyecto original que incorpora los kernels CUDA de Escha, batching continuo, KV cache paginada, radix prefix cache con reutilización entre sesiones, parser de tool calls, JSON schema y modo thinking, además de decodificación especulativa MTP (multi-token prediction) que reporta una aceleración de aproximadamente 1,57× en decodificación sobre una RTX 4090. El motor ZML se apoya en Zig + MLIR/XLA, se distribuye como binario único sin dependencias de Python ni CUDA toolkit, y usa un chunk de decodificación fusionado de 16 tokens que favorece respuestas largas pero penaliza respuestas cortas. En Apple Silicon, `escha-mlx` implementa kernels Metal con batching continuo y prefix caching sobre los mismos ficheros de modelo, sin paso de conversión.

## Capacidades

- Generación de texto y razonamiento de cadena larga con contexto nativo de hasta 262.144 tokens.
- Modo thinking con parser dedicado en el motor SGLang.
- Tool calling y function calling, exclusivo del motor SGLang.
- Salida estructurada mediante JSON schema, exclusivo de SGLang.
- Batching continuo y radix prefix cache para cargas multiusuario y agentes a escala en SGLang.
- Reutilización de prefijo append-only de sesión única en ZML.
- Decodificación especulativa MTP con draft construido a partir del release oficial de Qwen.
- Inferencia en Apple Silicon vía `escha-mlx` con endpoint compatible con OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes a escala con tool calling: SGLang es el único motor que soporta function calling, JSON schema y batching continuo, por lo que encaja en orquestadores multiagente que necesitan varias peticiones concurrentes con salida estructurada verificable.
- Generación long-form para un único usuario en GPU propia: ZML alcanza 235–241 tok/s en respuestas de 500 tokens o más frente a 218–231 tok/s de SGLang, con un binario único sin Python, lo que simplifica el despliegue en estaciones de trabajo.
- Procesado de documentos extensos: con 262.144 tokens de contexto y un KV de solo ~20 KiB por token, el modelo puede ingerir contratos, expedientes o bases de código completas en una sola pasada sobre una RTX 4090.
- Asistente conversacional multi-turno: la radix prefix cache de SGLang reutiliza prefijos ramificados entre sesiones, reduciendo el TTFT en conversaciones con historial compartido; el TTFT medido va de 55 ms con prompt de 128 tokens a 237 ms con 1.890 tokens.
- Despliegue en Mac para desarrollo y demos: `escha-mlx` requiere M1–M5, macOS 14+, Python 3.10–3.13 y 24 GB de memoria unificada, con 12,25 GB residentes y 27,3 tok/s en M4 base o 59,7 tok/s en M5 Pro a stream único.
- Servicio interno de bajas latencias en respuestas cortas: SGLang gana en TTFT sobre prompts largos (237 ms frente a 353 ms con 1.890 tokens de entrada) y en respuestas de 128 tokens, adecuado para autocompletado o clasificación generativa.
- Inferencia por lotes en Apple Silicon: `escha-mlx` reporta 185,6 tok/s agregados en M4 base y 539,3 tok/s en M5 Pro con batch 128, útil para procesamiento por lotes en hardware de escritorio.

## Benchmarks y rendimiento

Mediciones del autor con el mismo harness (2026-07-26, una RTX 4090, greedy, batch 1, medianas de 2 repeticiones sobre una rejilla ISL×OSL de 128–1.890 tokens de entrada y salida):

| Metrica | SGLang | ZML |
|---|---|---|
| Decodificación a stream único (tok/s) | 218,2 de mediana (rango 176,8–230,9) | 234,8 de mediana (rango 184,6–240,7) |
| TTFT con prompt de 128 tokens | 55 ms | 55 ms |
| TTFT con prompt de 500 tokens | 91 ms | 95 ms |
| TTFT con prompt de 1.000 tokens | 143 ms | 178 ms |
| TTFT con prompt de 1.890 tokens | 237 ms | 353 ms |
| Contexto maximo en 4090 (24 GB) | 159.480 tokens con `MEM=0.78`; 234.796 con `MEM=0.90` | 261.966 tokens con `ESCHA_CTX=262144` |
| Muestreo con `temperature>0` | Velocidad completa | ~104 tok/s (fast path solo greedy) |

Aceleración adicional con decodificación especulativa MTP en SGLang: aproximadamente 1,57× en decodificación sobre RTX 4090.

Apple Silicon (`escha-mlx`):

| Metrica | M4 base | M5 Pro |
|---|---|---|
| Decodificación a stream único (tok/s) | 27,3 | 59,7 |
| Throughput agregado a batch 128 (tok/s) | 185,6 | 539,3 |
| Huella residente | 12,25 GB | 12,25 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,3 GB de pesos en W2 más KV de ~20 KiB por token; 5,37 GB de KV para 262.144 tokens, total en torno a 17,7 GB en el peor caso.
- GPU recomendadas: RTX 4090 (24 GB) validada por el autor; A100 y H100 no han sido medidas en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB; el contexto máximo depende de `MEM` (SGLang) o `ESCHA_MEM` (ZML).
- Apple Silicon: M1–M5 con macOS 14+, Python 3.10–3.13 y 24 GB de memoria unificada mediante `escha-mlx`.
- Opciones de despliegue: SGLang (fork propio, Python 3.12, venv, PyTorch CUDA 12.8, wheel `escha-*.whl`), ZML (binario único, sin Python ni CUDA toolkit) y `escha-mlx` en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 55 a 353 ms según longitud de prompt; decodificación de 218 a 241 tok/s en 4090; 27,3–59,7 tok/s a stream único en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Escha Runtime + Qwen3.6-35B-A3B-Escha-W2 | 35B totales / 3B activos | Hasta 262.144 tokens | Apache-2.0 | Hugging Face (EschaLabs) |
| Qwen3.6-35B-A3B en precisión original | 35B totales / 3B activos | No disponible en la información | No disponible en la información | No disponible en la información |
| MLX 4-bit estándar (comparativa citada por el autor) | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparación head-to-head frente a MLX 4-bit en el repositorio `escha-mlx`, pero no se proporcionan cifras en la información disponible. No se dispone de datos de benchmarks de calidad que permitan comparar frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene runtimes, no pesos: requiere descargar por separado el checkpoint compatible (`Qwen3.6-35B-A3B-Escha-W2` u otro `qwen3_5_moe`).
- Un modelo de arquitectura distinta no cargará; es obligatorio usar el repo `escha-runtime-<arch>` correspondiente.
- La cuantización de 2 bits puede degradar la calidad frente al modelo original; no se han publicado evaluaciones de calidad en la información disponible.
- SGLang y ZML son exclusivos de NVIDIA/Linux; en Mac es necesario un runtime distinto (`escha-mlx`).
- ZML no soporta tool calling, JSON schema ni parser de thinking, y su fast path es solo greedy: con `temperature>0` cae a ~104 tok/s.
- ZML atiende una sola petición a la vez y su reutilización de prefijo es append-only de sesión única.
- El contexto máximo depende de la configuración de memoria; los valores por defecto son conservadores (`CTXLEN=32768` en SGLang, `ESCHA_CTX=1024` en ZML).
- Idiomas soportados no documentados; riesgo de comportamiento irregular fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 cubre el runtime, pero el uso comercial del checkpoint depende de la licencia del modelo base, no especificada aquí.

## Enlaces

- Hugging Face: https://huggingface.co/EschaLabs/escha-runtime-qwen3moe
- Checkpoint compatible: https://huggingface.co/EschaLabs/Qwen3.6-35B-A3B-Escha-W2
- Escha Labs: https://eschalabs.com/
- Runtime MLX para Apple Silicon: https://github.com/EschaLabs/escha-mlx
- ZML: https://github.com/zml/zml
- SGLang: https://github.com/sgl-project/sglang
- Instalación SGLang del fork: `sglang/INSTALL.md` dentro del repositorio
