# 1bit-MONSTER/lfm2.5-24b-a2b-loom

## Resumen

`1bit-MONSTER/lfm2.5-24b-a2b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` del repositorio `unsloth/LFM2.5-24B-A2B-GGUF`. No es un modelo nuevo ni un fine-tuning: es una distribución de inferencia optimizada para el runtime Loom sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo", iGPU Radeon 8060S), generada con el flujo de trabajo `loom-skills`.

El modelo subyacente, LFM2.5-24B-A2B, es un modelo de la familia Liquid AI con arquitectura MoE (24B parámetros totales, ~2B activos, según la nomenclatura A2B del identificador). El autor del paquete advierte explícitamente que la cuantización empaquetada queda por debajo de su umbral de calidad: mide 85,4 % de coincidencia top-1 y KLD medio de 0,0941 frente al GGUF BF16 de referencia, muy lejos del 95 % que exige su criterio.

Su relevancia es de nicho pero concreta: sirve como referencia reproducible de rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con ganancias medidas de entre +5 % y +68 % según la métrica (decodificación y prefill).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A2B del modelo base); detalles internos no disponibles |
| Parametros totales | 24B (según identificador del modelo) |
| Parametros activos | ~2B (según nomenclatura A2B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible en la ficha; se reportan mediciones con contextos de hasta 32k tokens |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL (empaquetado, 14,88 GB), Q8_0 (25,49 GB), Q3_K_M (11,46 GB), BF16 (47,96 GB) |
| Idiomas soportados | No disponibles |
| Licencia | `lfm1.0` (licencia "other" en tags de Hugging Face) |
| Formato de pesos | GGUF (empaquetado en distribución Loom) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de lo que sugiere el identificador `LFM2.5-24B-A2B` (familia LFM2.5 de Liquid AI, variante MoE con 24B parámetros totales y ~2B activos). No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

El paquete Loom en sí no modifica el checkpoint: la tarjeta indica explícitamente que envuelve el GGUF sin modificar. La innovación técnica relevante está en el runtime: Loom ejecuta el modelo sobre la iGPU AMD con espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), y el autor reporta ganancias frente a llama.cpp ROCm en decodificación y, sobre todo, en prefill (hasta +68 % en documentos de 32k tokens). No se usa decodificación especulativa: el GGUF no tiene cabeza MTP y no hay drafter para este modelo exacto.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Servido en modo chat mediante `loom-serve`.
- Procesamiento de prompts largos: se han medido prefill y decode con contextos de hasta 32k tokens.
- Soporte de múltiples flujos concurrentes: se reportan mediciones con 4 streams en paralelo (216,5 tok/s agregados).
- Tool calling, function calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación comparativa de runtimes de inferencia: usar este paquete para reproducir la comparativa Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con metodología documentada (wikitext-2, ventanas de 512 tokens, KLD y coincidencia top-1).
- Despliegue local en equipos AMD Strix Halo: el paquete está pensado para Ryzen AI Max+ 395 con iGPU Radeon 8060S; permite servir un modelo de 24B en ~15 GB de cuantización Q4 sin GPU dedicada, con ~100 tok/s de decodificación en prompt corto.
- Chat conversacional local con API OpenAI-compatible: `loom-serve` expone `/v1/chat/completions`, lo que permite integrarlo con clientes y frameworks existentes sin adaptadores propios.
- Servicio multiusuario ligero: con 4 streams concurrentes y 216,5 tok/s agregados medidos, es adecuado para un pequeño grupo de usuarios simultáneos en una sola máquina.
- Procesamiento de documentos largos: el prefill medido a 32k tokens (2.897 tok/s en Loom) permite resumir o analizar documentos extensos en local, aunque con la advertencia de calidad de la cuantización.
- Banco de pruebas de cuantizaciones: la escalera de cuantizaciones medida (BF16, Q8_0, UD-Q4_K_XL, Q3_K_M) sirve para estudiar el impacto de la cuantización en la fidelidad de logits (KLD de 0,0000 a 0,3487) en un modelo MoE de 24B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay métricas de fidelidad de cuantización y de rendimiento de inferencia:

Fidelidad de cuantización frente a BF16 (wikitext-2, 16 ventanas × 512 tokens, CPU, llama.cpp fork `345dbad3c`, `-ngl 0`):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 47,96 GB | 0,0000 | 100,00 % |
| Q8_0 | 25,49 GB | 0,0405 | 90,25 ± 0,47 % |
| UD-Q4_K_XL (empaquetado) | 14,88 GB | 0,0941 | 85,37 ± 0,55 % |
| Q3_K_M (local, sin imatrix) | 11,46 GB | 0,3487 | 72,25 ± 0,70 % |

Rendimiento Loom frente a llama.cpp ROCm (AMD Ryzen AI Max+ 395, Radeon 8060S, mismo GGUF y sesión):

| Metrica | llama.cpp | Loom | Margen | % del roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 95,7 | 100,7 | +5 % | 76 % |
| Decode tok/s, contexto 2k | 85,9 | 99,2 | +15 % | 77 % |
| Decode tok/s, contexto 32k | 69,2 | 74,7 | +8 % | 78 % |
| Prefill tok/s, documento 1k | 2290,6 | 3015,2 | +32 % | 30 % |
| Prefill tok/s, documento 2k | 2155,7 | 3284,0 | +52 % | 33 % |
| Prefill tok/s, documento 8k | 2248,0 | 3406,9 | +52 % | 37 % |
| Prefill tok/s, documento 16k | 1999,9 | 3277,5 | +64 % | 38 % |
| Prefill tok/s, documento 32k | 1720,5 | 2897,4 | +68 % | 38 % |
| 4 streams, decode agregado | 157,5 | 216,5 | +37 % | 41 % |

## Requisitos de hardware

- VRAM/memoria: el GGUF empaquetado ocupa 14,88 GB (UD-Q4_K_XL); la referencia BF16 ocupa 47,96 GB; Q8_0, 25,49 GB; Q3_K_M, 11,46 GB. En Strix Halo la memoria es unificada (CPU/iGPU), por lo que el modelo se sirve desde la memoria del sistema.
- GPU objetivo: AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (Strix Halo). Las mediciones se hicieron en esa plataforma, con `--device=amdgpu://`.
- GPU consumer dedicadas (RTX 4090, etc.): no disponible en la información proporcionada; el paquete está orientado a AMD.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). La comparativa usa llama.cpp ROCm como alternativa sobre el mismo GGUF.
- Latencia y throughput: ~100 tok/s de decode en prompt corto y ~2.900-3.400 tok/s de prefill según longitud del documento, medidos en Loom sobre Strix Halo. El margen frente a llama.cpp ROCm va de +5 % (decode corto) a +68 % (prefill 32k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (este paquete, GGUF UD-Q4_K_XL) | 24B totales / ~2B activos (MoE) | No disponible (medido hasta 32k) | 85,37 % top-1 vs BF16; ~100 tok/s decode en Strix Halo | lfm1.0 | Hugging Face (131 descargas) |
| LFM2.5-24B-A2B (referencia BF16, unsloth) | 24B totales / ~2B activos (MoE) | No disponible | 100 % top-1 por definición; 47,96 GB | lfm1.0 | Hugging Face |
| LFM2.5-24B-A2B (Q8_0, unsloth) | 24B totales / ~2B activos (MoE) | No disponible | 90,25 % top-1 vs BF16; 25,49 GB | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- El propio autor marca el paquete como "below our quality bar": la cuantización UD-Q4_K_XL alcanza 85,4 % de coincidencia top-1 y KLD medio de 0,0941 frente a BF16, por debajo del 95 % exigido; ninguna cuantización del repositorio base supera ese umbral (la mejor, Q8_0, llega a 90,25 %). Para calidad, el autor recomienda usar el GGUF a precisión completa.
- La comparativa de rendimiento frente a llama.cpp se hizo con una sola sesión (mediana de 1), sin barrido de ajustes en ninguno de los dos motores, y los argumentos del servidor llama.cpp ROCm no se registraron; los márgenes dentro de ±3 % deben considerarse empate.
- La licencia `lfm1.0` es "other": no se detallan en la información disponible las restricciones para uso comercial; deben consultarse los términos de la licencia LFM 1.0 antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- El paquete está atado al runtime Loom y a hardware AMD Strix Halo; no es portable a otros runtimes sin usar el GGUF subyacente directamente.
- No hay cabeza MTP ni drafter para este modelo, por lo que no se dispone de decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/lfm2.5-24b-a2b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
