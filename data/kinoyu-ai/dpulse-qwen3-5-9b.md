# Kinoyu-ai/DPulse-Qwen3.5-9B

## Resumen

DPulse-Qwen3.5-9B es un adaptador de borrador (draft model) para decodificación especulativa, desarrollado por Kinoyu-ai, que acelera la inferencia del modelo base Qwen/Qwen3.5-9B sin necesidad de un modelo borrador independiente ni de una caché KV adicional. En lugar de replicar la arquitectura del modelo objetivo, reutiliza la última capa de atención completa del propio modelo (L31, congelada) y su caché KV verificada en vivo, añadiendo únicamente un puente de captura multicapa y adaptadores LoRA de atención y MLP. El resultado es un sidecar de 146,81 MiB en GGUF Q8_0 con 0 B de VRAM extra para caché KV.

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas que combina Gated DeltaNet con atención completa y un total de 9B parámetros. El adaptador DPulse, con 144,4 millones de parámetros propios, se entrena post-hoc en 16,8 minutos sobre 2× V100 con solo 224 secuencias on-policy, sin modificar los pesos del modelo base.

Su relevancia actual reside en que ofrece una alternativa ligera y de bajo coste a los mecanismos MTP (multi-token prediction) nativos: en decodificación con K=1 alcanza el 90,1% de la longitud de aceptación del MTP nativo (1,676 frente a 1,861) y supera al decodificado base en código (+7,1%), matemáticas (+7,0%) e inglés (+1,1%), con un coste de memoria muy inferior al del MTP nativo. La licencia MIT facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de borrador sobre transformer híbrido (Gated DeltaNet + atención completa); reutiliza la capa L31 del modelo base y añade puente de captura multicapa + LoRA de atención y MLP |
| Parametros totales | 144.404.480 (adaptador); modelo base Qwen3.5-9B: 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks se realizan con `-c 2048` |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado), GGUF F16; SafeTensors F16 |
| Idiomas soportados | Inglés, japonés, código |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (Q8_0, F16), SafeTensors (F16) |

## Arquitectura y entrenamiento

DPulse es un adaptador de decodificación especulativa con reparto de capas (layer-split) y pesos compartidos. En lugar de mantener un modelo borrador separado, reutiliza la capa final de atención completa del modelo objetivo (L31, congelada, que representa el 3,1% del backbone) y la caché KV verificada en vivo. Sobre esa base, incorpora un puente de captura multicapa con puntos en las capas [4, 16, 28, 32] (normalizados con RMS, concatenados y proyectados a d_model = 4096) y una fusión de entrada por paso mediante SwiGLU con normalización de escala (emb_adapter_ff = 2048), proyección emb_proj y delta_scale aprendido. Los adaptadores de cola incluyen LoRA de atención Q/K/V/O (r = 32, alpha = 64) y LoRA de MLP Gate/Up/Down (r = 16, alpha = 32).

El entrenamiento se realizó post-hoc en 16,8 minutos sobre 2× Tesla V100 con 224 secuencias on-policy, sin tocar los pesos del modelo base. El objetivo combina destilación KL Top-K con K=4 desenrollado, alineación coseno dual de estados ocultos y autoalimentación progresiva (de 0,35 a 0,75). El adaptador ejecuta K pasos autorregresivos antes de una verificación sin pérdida en una sola pasada. La inspiración conceptual proviene de PHOTON (arXiv:2512.20687), sobre compresión jerárquica de contexto.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con verificación sin pérdida (lossless) sobre Qwen3.5-9B.
- Generación de borradores autorregresivos para K pasos (K=1 a K=4) con aceptación media de hasta 2,374 tokens en K=4.
- Soporte de dominios de código, matemáticas, inglés y japonés, con mejores resultados relativos en código y matemáticas.
- Integración con llama.cpp mediante el flag `--photon-draft` y el parche de referencia del repositorio.
- Compatibilidad con PyTorch/HuggingFace mediante pesos SafeTensors F16.
- Cero VRAM adicional para caché KV (reutiliza la del modelo objetivo).
- No es un modelo generativo autónomo: requiere el modelo base Qwen3.5-9B para funcionar.
- No dispone de tool calling, capacidades de agente ni multimodalidad propias; estas dependen del modelo base.

## Casos de uso

- Aceleración de servidores de inferencia con llama.cpp: desplegar DPulse como sidecar junto a Qwen3.5-9B-Q4_K_M para aumentar el throughput en un 2,6% global con K=1, con un coste de solo 146,81 MiB de pesos adicionales.
- Generación de código en producción: en el dominio Code, DPulse K=1 alcanza 101,60 tok/s frente a 94,88 tok/s del base (+7,1%), lo que lo hace adecuado para asistentes de autocompletado y pipelines de CI/CD que generan código frecuentemente.
- Razonamiento matemático interactivo: con K=1 logra 101,09 tok/s frente a 94,44 tok/s del base (+7,0%), útil en herramientas de resolución paso a paso donde la latencia importa.
- Despliegue en GPUs con VRAM limitada: al no requerir caché KV adicional (0 B extra), es adecuado para entornos donde el MTP nativo añadiría 8,00 MiB de KV a contexto 2048 y un 3,3% de pesos extra.
- Evaluación e investigación en decodificación especulativa: el adaptador entrena en 16,8 minutos con 224 secuencias, lo que permite reproducir y experimentar con la técnica de layer-split sobre otros modelos base.
- Atención al cliente multilingüe (inglés/japonés): acelera respuestas en conversaciones multi-turno con contexto de hasta 2048 tokens, aunque en japonés el rendimiento cae un 4,9% con K=1 frente al base.
- Sustitución del MTP nativo cuando se busca menor huella de memoria: DPulse Q8_0 ocupa un 8,2% menos de pesos extra que el MTP nativo (146,81 frente a 159,98 MiB) y elimina por completo el coste de KV adicional.

## Benchmarks y rendimiento

Medidos en llama.cpp sobre 1× Tesla V100-SXM2-16GB con Qwen3.5-9B-Q4_K_M.gguf (`-ngl 99 -c 2048 -n 160 --temp 0`), agregando cuatro dominios (Code, Math, English, Japanese).

| Metodo | Global (tok/s) | vs Base | Longitud de aceptacion media | Latencia de borrador |
|---|---|---|---|---|
| Base | 94,51 | 0,0% | 1,000 | — |
| DPulse K=1 (Q8_0) | 96,97 | +2,6% | 1,676 | 2,81 ms |
| DPulse K=2 (Q8_0) | 92,99 | -1,6% | 2,068 | 5,04 ms |
| DPulse K=3 (Q8_0) | 82,03 | -13,2% | 2,251 | 7,06 ms |
| DPulse K=4 (Q8_0) | 74,83 | -20,8% | 2,374 | 9,12 ms |
| MTP nativo K=1 | 119,26 | +26,2% | 1,861 | — |
| MTP nativo K=2 | 120,55 | +27,6% | 2,440 | — |
| MTP nativo K=4 | 108,56 | +14,9% | 3,131 | — |

Resultados por dominio (K=1 y K=2):

| Dominio | Base (tok/s) | DPulse K=1 (vs Base) | DPulse K=2 (vs Base) | MTP nativo K=1 (vs Base) | MTP nativo K=2 (vs Base) |
|---|---|---|---|---|---|
| Code | 94,88 | 101,60 (+7,1%) | 101,84 (+7,3%) | 120,97 (+27,5%) | 128,89 (+35,8%) |
| Math | 94,44 | 101,09 (+7,0%) | 98,49 (+4,3%) | 125,02 (+32,4%) | 126,20 (+33,6%) |
| English | 94,20 | 95,23 (+1,1%) | 91,20 (-3,2%) | 116,43 (+23,6%) | 116,52 (+23,7%) |
| Japanese | 94,53 | 89,94 (-4,9%) | 80,43 (-14,9%) | 114,64 (+21,3%) | 110,58 (+17,0%) |

Huella de memoria (c=2048):

| Metrica | Base | DPulse (Q8_0) | MTP nativo (blk.32) |
|---|---|---|---|
| Pesos extra de borrador | 0,00 MiB | +146,81 MiB (+3,0%) | +159,98 MiB (+3,3%) |
| Cache KV extra | 0,00 MiB | 0,00 MiB (0,0%) | +8,00 MiB (+12,5% del KV base) |
| Tamano del sidecar | — | 146,81 MiB (Q8_0) / 275,49 MiB (F16) | Integrado en el GGUF |

En evaluación PyTorch con 16 secuencias held-out y K=4, la longitud de aceptación media es 2,5938, con acuerdo Top-1 por posición de [71,1%, 49,6%, 37,5%, 24,2%].

## Requisitos de hardware

- VRAM estimada: el adaptador añade solo 146,81 MiB en Q8_0 (275,49 MiB en F16) sobre el modelo base; no requiere caché KV adicional.
- GPU recomendadas: los benchmarks se realizaron en 1× Tesla V100-SXM2-16GB; el entrenamiento se hizo en 2× V100.
- GPU de consumo: al ser un sidecar pequeño, cabe en cualquier GPU que pueda alojar el modelo base Qwen3.5-9B cuantizado (por ejemplo, RTX 4090 con Q4_K_M); no se especifican requisitos mínimos adicionales.
- Opciones de despliegue: llama.cpp con el parche `patches/llama.cpp-dpulse.patch` y el binario `llama-speculative-simple`; PyTorch/HuggingFace con los pesos SafeTensors.
- Latencia de borrador: 2,81 ms (K=1), 5,04 ms (K=2), 7,06 ms (K=3), 9,12 ms (K=4).
- Throughput: 96,97 tok/s global con K=1 en V100, frente a 94,51 tok/s del base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (global tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DPulse-Qwen3.5-9B | Adaptador de borrador layer-split | 144,4 M (adaptador) | No disponible (benchmarks a 2048) | 96,97 (K=1) | MIT | HuggingFace, GGUF y SafeTensors |
| MTP nativo de Qwen3.5-9B | Mecanismo de predicción multi-token integrado | Integrado en el GGUF (+159,98 MiB) | Igual que el base | 119,26 (K=1) | Segun el modelo base | Integrado en el GGUF del base |
| DPulse-Qwen3-8B | Adaptador de borrador hermano | No disponible | No disponible | No disponible | MIT | HuggingFace |
| DPulse-Inkling-2-Mini | Adaptador de borrador hermano | No disponible | No disponible | No disponible | MIT | HuggingFace |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen3.5-9B como modelo objetivo y no puede generar texto por sí mismo.
- En japonés el rendimiento cae por debajo del base con K=1 (-4,9%) y K=2 (-14,9%), por lo que no es recomendable para cargas en ese idioma sin validación previa.
- Con K≥2 el throughput global empeora frente al base (-1,6% en K=2, -13,2% en K=3, -20,8% en K=4); el punto óptimo medido es K=1.
- El MTP nativo supera a DPulse en throughput global en todos los K medidos (+26,2% en K=1), aunque DPulse gana en código y matemáticas con K=1 y en huella de memoria.
- Requiere compilar llama.cpp con un parche específico; el flag `--photon-draft` se mantiene por compatibilidad binaria y puede resultar confuso.
- Solo soporta oficialmente inglés, japonés y código; no se documentan otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual del adaptador; hereda las características del modelo base.
- La licencia MIT aplica a los pesos del adaptador (sin pesos del modelo base); el uso del modelo base Qwen3.5-9B se rige por su propia licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- HuggingFace del modelo: https://huggingface.co/Kinoyu-ai/DPulse-Qwen3.5-9B
- Repositorio GitHub (código, scripts de entrenamiento y parche de llama.cpp): https://github.com/kinoyu-ai/DPulse
- Adaptador hermano DPulse-Qwen3-8B: https://huggingface.co/Kinoyu-ai/DPulse-Qwen3-8B
- Adaptador hermano DPulse-Inkling-2-Mini: https://huggingface.co/Kinoyu-ai/DPulse-Inkling-2-Mini
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia PHOTON (arXiv:2512.20687): https://arxiv.org/abs/2512.20687
