# hipfire-models/qwen3.8-27b-escha

## Resumen

Qwen3.8-27B-Escha-W2 (build de hipfire) es una cuantización de 2 bits mediante trellis del modelo denso Qwen3.8-27B, empaquetada específicamente para el runtime hipfire sobre GPUs AMD RDNA3 y RDNA4. El modelo base es EschaLabs/Qwen3.8-27B-Escha-W2, y esta publicación de hipfire-models ofrece tres variantes que comparten códigos trellis idénticos byte a byte y difieren únicamente en el almacenamiento de los tensores densos (embeddings, lm_head, biases y las proyecciones F16 de GatedDeltaNet).

La propuesta central es la residencia en 2 bits: los códigos trellis se decodifican dentro del propio kernel GEMV, sin paso de decodificación al cargar ni copia descomprimida en memoria. Esto permite que un modelo de 27B ocupe entre 10,45 y 11,16 GB en disco, con un consumo residente medido de 11,89 a 12,66 GB incluyendo una caché KV de 8192 tokens en q8.

Es relevante porque demuestra que una cuantización de 2 bits con calidad cercana a la referencia (KLD de 0,000534 frente al build `-pro`) puede ejecutarse en hardware de consumo AMD como Strix Halo (gfx1151), a costa de un throughput de decodificación moderado (10,8 a 12,3 tok/s) por el coste aritmético de decodificar el trellis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas GatedDeltaNet (proyecciones `in_proj_a`/`in_proj_b` en F16); cuantización trellis 2-bit decodificada en el kernel GEMV |
| Parámetros totales | 27B (según nombre del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Trellis 2-bit en proyecciones codificadas; tensores densos en MQ6 (build por defecto), Q8_0 (`-pro`) y variante reducida (`-xt`); F16 en MTP head y proyecciones GatedDeltaNet |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de hipfire (`.escha`, `.escha-xt`, `.escha-pro`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento: hereda la arquitectura del Qwen3.8-27B denso de EschaLabs, que combina capas de atención con capas GatedDeltaNet (las proyecciones `in_proj_a` e `in_proj_b` se mantienen en F16). La innovación técnica de esta publicación es el esquema de cuantización trellis de 2 bits: los códigos se almacenan verbatim y se decodifican dentro del GEMV, con 7 operaciones aritméticas por peso. No hay paso de decodificación al cargar ni re-cuantización de las proyecciones codificadas.

Las tres variantes difieren solo en los tensores densos: el build por defecto usa MQ6, `-pro` usa Q8_0 (repack bit-exacto del int8 por fila de Escha al formato por bloque de 32 de hipfire) y `-xt` reduce aún más el tamaño. Todas incluyen la cabeza de predicción multi-token (MTP) del modelo upstream: 15 tensores `mtp.*`, 849 MB en F16, idénticos byte a byte entre builds, que hipfire carga para decodificación especulativa (tasa de aceptación medida de 0,568, ~2,7 tokens confirmados por ventana de verificación). A diferencia del modelo MoE hermano `qwen3.6-35b-a3b-escha`, aquí `gate_proj` es K=2 mientras que `up_proj` y `down_proj` son K=3, por lo que no pueden compartir llamada de kernel.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3.8-27B denso, aunque la cuantización de 2 bits introduce una degradación medible (PPL 9,6753 frente a 9,0042 del build mq6 de 4 bits).
- Decodificación especulativa con cabeza MTP: acelera la generación confirmando ~2,7 tokens por ventana de verificación con una tasa de aceptación de 0,568.
- Ejecución en GPUs AMD RDNA3/RDNA4 mediante el runtime hipfire, con decodificación trellis integrada en el kernel GEMV.
- Soporte de tool calling, agentes, matemáticas, código y capacidades multilingües: no documentado en la información disponible (se heredan, en su caso, del modelo base).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en hardware AMD de consumo: con 11,89 a 12,66 GB residentes (incluyendo KV de 8192 tokens en q8), cabe en una Strix Halo con memoria unificada, permitiendo ejecutar un modelo de 27B en un equipo sin GPU dedicada de datacenter.
- Inferencia local con restricción severa de VRAM: el build `-xt` (10,45 GB) o el build por defecto (10,77 GB) permiten mantener el modelo residente en GPUs con 12-16 GB, donde un build mq6 de 21,75 GB no cabría.
- Evaluación de calidad frente a throughput: la tabla de la model card permite elegir entre `-pro` (máxima fidelidad, KLD 0,000000 de referencia), build por defecto (+0,28% PPL, +12% decode) y `-xt` (+0,78% PPL, máxima velocidad), adecuado para pipelines donde el coste por token importa.
- Prototipado de aplicaciones de razonamiento en entornos ROCm: la integración con hipfire y el tag `gfx1151` facilitan probar flujos de agente y generación larga en estaciones de trabajo AMD sin salir del ecosistema ROCm.
- Benchmarking de esquemas de cuantización: sirve como referencia práctica para comparar trellis 2-bit frente a mq3 (12,62 GB, PPL 10,0643) y mq6 (21,75 GB, PPL 9,0042) en la misma máquina y harness.
- Generación de texto por lotes en local con decodificación especulativa: activando la cabeza MTP se obtienen ~2,7 tokens por ventana, útil para tareas de resumen o extracción donde el throughput agregado importa más que la reproducibilidad exacta del greedy.

## Benchmarks y rendimiento

Medidos en gfx1151 (Strix Halo, 40 CU, ~209–220 GB/s alcanzables), hipfire en `bb77ff87d`, PPL y KLD sobre un slice fijo de wikitext-2 (1020 tokens puntuados, KV sin cuantizar), prefill y decode a prompt de 2k, greedy, mediana de ejecuciones repetidas.

| Build | Tamaño | Residente | Prefill | Decode | PPL | KLD vs `-pro` |
|---|---|---|---|---|---|---|
| `qwen3.8-27b.escha-xt` | 10,45 GB | 11,89 GB | 122 tok/s | 12,3 tok/s | 9,7242 | 0,008943 |
| `qwen3.8-27b.escha` (por defecto) | 10,77 GB | 12,22 GB | 119 tok/s | 12,1 tok/s | 9,6753 | 0,000534 |
| `qwen3.8-27b.escha-pro` | 11,16 GB | 12,66 GB | 113 tok/s | 10,8 tok/s | 9,6486 | 0,000000 |

Comparativa con la escalera no-escha del mismo slice y harness (`hipfire-models/qwen3.8-27b`):

| Build | Tamaño | PPL | Decode |
|---|---|---|---|
| `qwen3.8-27b.mq6` | 21,75 GB | 9,0042 | 9,5 tok/s |
| `qwen3.8-27b.escha-pro` | 11,16 GB | 9,6486 | 10,8 tok/s |
| `qwen3.8-27b.escha` | 10,77 GB | 9,6753 | 12,1 tok/s |
| `qwen3.8-27b.escha-xt` | 10,45 GB | 9,7242 | 12,3 tok/s |
| `qwen3.8-27b.mq3` | 12,62 GB | 10,0643 | 15,7 tok/s |

Los builds escha superan a `mq3` en calidad siendo más pequeños, y a `mq6` en velocidad y tamaño a cambio de +7% de perplejidad. El decode de escha alcanza 121–130 GB/s frente a los ~198–207 GB/s de mq3/mq6, que están limitados por ancho de banda; la diferencia se debe a las 7 operaciones aritméticas por peso del trellis. Una ablación eliminando esa aritmética da 1,83× en ese kernel, y como los GEMV de escha son aproximadamente un tercio de un paso de decode, el techo end-to-end se sitúa en 12–13 tok/s.

## Requisitos de hardware

- VRAM/residente: 11,89 GB (`-xt`), 12,22 GB (por defecto), 12,66 GB (`-pro`), medidos como delta de GTT con caché KV q8 de 8192 tokens incluida.
- GPU objetivo: AMD RDNA3/RDNA4; las mediciones se realizaron en gfx1151 (Strix Halo, 40 CU).
- Cabe en GPU de consumo: sí, en GPUs AMD con 12-16 GB de memoria; no está soportado en CUDA/NVIDIA según la información disponible.
- Despliegue: runtime hipfire (`hipfire run qwen3.8-27b.escha "..."`), con soporte de decodificación especulativa MTP (`HIPFIRE_MTP_MODE=off` para desactivarla, `HIPFIRE_MTP_ACCEPT_STATS=1` para estadísticas de aceptación).
- Latencia y throughput: prefill 113–122 tok/s, decode 10,8–12,3 tok/s en el hardware de referencia.
- Requiere una build de hipfire con soporte escha; los tags de registro (`qwen3.8:27b-escha`, `-pro`, `-xt`) solo resuelven cuando dicho soporte llegue a una release.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | PPL (mismo slice) | Decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Escha-W2 (este, por defecto) | 27B denso | 10,77 GB | 9,6753 | 12,1 tok/s | Apache 2.0 | hipfire, AMD RDNA3/4 |
| `qwen3.8-27b.mq3` | 27B denso | 12,62 GB | 10,0643 | 15,7 tok/s | Apache 2.0 | hipfire |
| `qwen3.8-27b.mq6` | 27B denso | 21,75 GB | 9,0042 | 9,5 tok/s | Apache 2.0 | hipfire |
| `qwen3.6-35b-a3b-escha` | 35B MoE | no disponible | no disponible | no disponible | Apache 2.0 | hipfire, AMD RDNA3/4 |

## Limitaciones y advertencias

- La cuantización de 2 bits degrada la calidad: PPL 9,6753 frente a 9,0042 del mq6 de 4 bits (+7% de perplejidad); el build `-xt` añade otro +0,78%.
- La decodificación especulativa MTP altera la salida greedy: el paso de verificación usa kernels distintos al decode de un solo token y difieren a nivel de ULP, lo que invierte empates ocasionales. Si se necesita un flujo reproducible exacto, hay que fijar `HIPFIRE_MTP_MODE`.
- El formato de pesos es propietario de hipfire; no hay safetensors ni GGUF, lo que limita la portabilidad a otros runtimes (llama.cpp, vLLM, TGI, Ollama).
- Solo soportado en AMD RDNA3/RDNA4; sin soporte documentado para NVIDIA/CUDA.
- Throughput de decode limitado a 10,8–12,3 tok/s por el coste aritmético del trellis; no apto para aplicaciones de baja latencia estricta.
- Los tags de registro no resuelven hasta que el soporte escha llegue a una release de hipfire; hasta entonces hay que apuntar al fichero directamente.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base EschaLabs/Qwen3.8-27B-Escha-W2.

## Enlaces

- Hugging Face: https://huggingface.co/hipfire-models/qwen3.8-27b-escha
- Modelo base: https://huggingface.co/EschaLabs/Qwen3.8-27B-Escha-W2
- Runtime hipfire: https://github.com/warpfront/hipfire
- Modelo hermano MoE: https://huggingface.co/hipfire-models/qwen3.6-35b-a3b-escha
- Escalera no-escha: https://huggingface.co/hipfire-models/qwen3.8-27b
