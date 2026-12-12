# mitmul/Qwen4-35B-A3B-Metal-Q4-pfgen

## Resumen

Qwen4-35B-A3B-Metal-Q4-pfgen es una distribucion cuantizada y ajustada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta version concreta la publica el usuario mitmul y esta orientada especificamente a la inferencia nativa en Apple Silicon mediante un runtime Metal propio, con pesos en formato binario de 4 bits de acceso directo (zero-copy) y una tabla de embeddings PLE (n-gram) de 160M x 128.

El modelo base resuelve el problema de la generacion de texto multilingue con un MoE de 35B parametros totales y 3B activos por token, lo que permite una decodificacion rapida con un coste computacional bajo por token. La contribucion de esta variante es doble: por un lado, empaqueta los pesos en un formato Metal page-aligned que evita copias en memoria; por otro, aplica un fine-tuning con Quantization-Aware Training (QAT) sobre la capa 39 (shared expert), `final_hc` y `lm_head` para corregir la fuga de cola larga del vocabulario de 248k tokens.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse a ~100 tok/s de decodificacion en un M1 Max de 64 GB de memoria unificada, con una puntuacion de 0.9939 en el benchmark oficial pfgen-bench, lo que abre la puerta a desplegar modelos de esta escala en hardware de consumo Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP head y PLE n-gram embeddings |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (`Q4_g64` para linear/MoE/HC/lm_head, `Q4_0` simetrico por fila para PLE); router en FP16, normas en FP32 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario Metal zero-copy (`qwen4_core.bin` 20.97 GB + `qwen4_ple_q4.bin` 10.56 GB) con `manifest.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, e incorpora un MTP head (multi-token prediction) y una tabla de embeddings PLE de 160M x 128 entradas. Esta variante mantiene la arquitectura pero reorganiza los pesos en un binario Metal page-aligned con `hc.up` pre-interleaved, router en FP16 y normas en FP32, ademas de una tabla PLE cuantizada a `Q4_0` con lookup por mmap en CPU.

El ajuste se realizo con MLX Quantization-Aware Fine-Tuning sobre las activaciones de la capa 39 extraidas directamente del motor Metal (autotest numerico `shared_out cos = 1.0000000`, `final_h cos = 0.9999998`). Se editaron el shared expert `#256` de la capa 39 (`gate_proj`, `up_proj`, `down_proj`, `shared_expert_gate`), `final_hc` (`norm`, `down`, `up`) y `lm_head` (escala de logits `α = 1.5` mas un LoRA de rango 48 fusionado sin perdida en `Q4_g64`). El entrenamiento uso un Straight-Through Estimator exacto sobre `Q4_g64` con un pulido Stage-2 Q4 contra el `lm_head` recuantizado congelado, un ancla de divergencia KL contra el modelo base y regularizacion por proyeccion ortogonal del LoRA sobre prompts diversos en japones e ingles para preservar capacidades generales.

## Capacidades

- Generacion de texto en japones e ingles.
- Razonamiento y respuesta a prompts de completacion (modo `completion` verificado en pfgen-bench).
- Capacidades generales heredadas del modelo base Qwen4-35B-A3B (no reentrenadas de forma extensiva; solo se ajustaron capas concretas).
- Inferencia nativa en Apple Silicon via Metal con decodificacion zero-copy.
- Soporte de contexto largo en el motor (evaluacion con 1.650 tokens de entrada y 33.160 tokens generados).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en Mac: el modelo esta disenado para ejecutarse en Apple Silicon con memoria unificada (probado en M1 Max de 64 GB), lo que permite tener un MoE de 35B en un portatil o estacion de trabajo Apple sin GPU dedicada.
- Generacion de texto en japones e ingles en produccion ligera: con ~100 tok/s de decodificacion en M1 Max, es adecuado para asistentes de escritura o resumenes donde la latencia por token importa.
- Evaluacion de tecnicas QAT: sirve como referencia reproducible de como un QAT sobre `lm_head` y shared expert corrige la cola larga del vocabulario (de 0.5334 a 0.9939 en pfgen-bench) y puede usarse como caso de estudio metodologico.
- Prototipado de motores de inferencia Metal: el formato `manifest.json` con offsets, shapes y dtypes exactos facilita integrar el modelo en otros runtimes Metal o comparar implementaciones.
- Benchmarking de hardware Apple: el modelo incluye mediciones de ancho de banda efectivo (204.8 GB/s wall, 74.5% del techo DRAM de 356.23 GB/s en M1 Max) utiles para validar el rendimiento de un equipo.
- Investigacion en cuantizacion de MoE: la separacion entre `qwen4_core.bin` (Q4_g64) y `qwen4_ple_q4.bin` (Q4_0) permite estudiar el impacto de distintos esquemas de cuantizacion por componente.

## Benchmarks y rendimiento

Resultados verificados en Apple M1 Max (GPU de 32 nucleos, 64 GB de memoria unificada) con el kernel Metal personalizado:

| Benchmark | Resultado | Notas |
|---|---:|---|
| Decodificacion de un token (100 iteraciones) | 100.85 tok/s wall (9.916 ms); 105.68 tok/s GPU (9.462 ms) | 204.8 GB/s wall / 214.6 GB/s GPU efectivos (74.5% del suelo fisico DRAM + barrera de 7.05 ms) |
| `lm_head` [248320 x 2048] | 0.905 ms/tok (316-320 GB/s) | 89-90% del techo DRAM del M1 Max |
| Prefill de 1024 tokens | 495.6 tok/s (2066.1 ms) | GEMM W4A16 tileado con `simdgroup_matrix` y MoE agrupado |
| Arranque en frio (mmap + page-in de PLE) | 0.33 s | `ple_cpu = 0.006-0.017 ms/tok` |
| Evaluacion de contexto largo (1.650 tok, 10 trials) | 402.8 tok/s prefill / 78.17 tok/s decode | 33.160 tokens generados a T=1.0, top_p=0.98 |

Resultados en el benchmark oficial pfgen-bench (`mode=completion`, `num_trials=10`, `temperature=1.0`, `top_p=0.98`, `top_k=0`, `ignore_failure=False`):

| Variante | Puntuacion (media ± desv.) | Trials (validos) | Longitud (chars) | Fluidez | Veracidad | Utilidad |
|---|---:|---:|---:|---:|---:|---:|
| Baseline Q4 Metal sin editar | 0.5334 | 1 (50/50) | 135.9 ± 88.9 | 0.6132 | 0.6870 | 0.3000 |
| Solo escala de `lm_head` (α=1.8) | 0.7319 | 1 (50/50) | 97.9 ± 15.5 | 0.7730 | 0.8988 | 0.5240 |
| Qwen4-35B-A3B-Metal-Q4-pfgen | 0.9939 ± 0.0432 | 10 (500/500) | 103.8 ± 38.0 | 1.0920 | 0.9783 | 0.9116 |

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 31.5 GB en total (`qwen4_core.bin` 20.97 GB + `qwen4_ple_q4.bin` 10.56 GB), por lo que se necesita un equipo con al menos ~32 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon con Metal; el benchmark oficial se ejecuto en M1 Max de 32 nucleos GPU y 64 GB. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple: si, en equipos con memoria unificada suficiente (probado en M1 Max de 64 GB). No se documenta en GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el runtime Metal personalizado `qwen4-metal` del repositorio `one-kernel-ai/kuroko` (PR #1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 100.85 tok/s de decodificacion wall y 495.6 tok/s de prefill en M1 Max; arranque en frio de 0.33 s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Metal-Q4-pfgen | 35B | 3B | no disponible | 4-bit Metal zero-copy | Apache 2.0 | HF, requiere runtime Metal propio |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | BF16/FP16 (original) | Apache 2.0 | HF, ecosistema estandar |
| Baseline Q4 Metal sin editar | 35B | 3B | no disponible | 4-bit Metal | Apache 2.0 | Referencia interna del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada, salvo las tres variantes del propio autor en pfgen-bench.

## Limitaciones y advertencias

- Requiere un runtime Metal personalizado (`qwen4-metal`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- Solo se documentan japones e ingles como idiomas soportados; el rendimiento en castellano no esta verificado.
- El ajuste se limita a la capa 39, `final_hc` y `lm_head`; el resto de capacidades dependen del modelo base y no se han reevaluado de forma independiente.
- La puntuacion de 0.9939 ± 0.0432 en pfgen-bench se obtuvo con una configuracion de muestreo concreta (T=1.0, top_p=0.98, top_k=0); otros ajustes pueden degradar el rendimiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el benchmark mide veracidad (0.9783) solo en el dominio de pfgen-bench.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen4-35B-A3B conviene revisar los terminos del modelo base.
- El formato binario propietario con `manifest.json` exige herramientas propias para inspeccionar o convertir los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/mitmul/Qwen4-35B-A3B-Metal-Q4-pfgen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Metal (PR): https://github.com/one-kernel-ai/kuroko/pull/1
- Benchmark pfgen-bench: https://github.com/pfnet-research/pfgen-bench
