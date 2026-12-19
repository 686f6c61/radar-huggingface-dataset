# 1bit-MONSTER/qwen3.5-27b-loom

## Resumen

`1bit-MONSTER/qwen3.5-27b-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) construido sobre el checkpoint GGUF `unsloth/Qwen3.5-27B-GGUF`, en su variante cuantizada `Qwen3.5-27B-UD-Q4_K_XL.gguf` (17,62 GB). No es un modelo entrenado desde cero, sino un empaquetado listo para servir con el runtime Loom (`loom-serve`) sobre GPUs AMD, generado en una máquina AMD Ryzen AI Max+ 395 ("Strix Halo") con GPU integrada Radeon 8060S mediante el flujo `loom-skills`.

El paquete resuelve un problema de ingeniería: seleccionar de forma medible la cuantización más pequeña que conserva la fidelidad respecto al BF16 de referencia y ofrecer un preset de servicio optimizado para hardware AMD. La tarjeta documenta una "escalera" de cuantizaciones medidas con divergencia KL y coincidencia de top-1 frente a los logits BF16, y fija como punto dulce `UD-Q4_K_XL` (95,83 % ± 0,31 % de mismo top-1, KLD medio 0,0103).

Es relevante ahora porque incluye datos de rendimiento comparativos frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con mejoras de +17 % en decodificación en contexto corto y +57 a +65 % en prefill, además de decodificación especulativa (DFlash, profundidad 3) activada por defecto en el preset.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como límite oficial; se reportan mediciones con contextos de hasta 32k tokens |
| Tipos de cuantizacion | GGUF: BF16 (referencia), Q8_0, Q6_K, Q5_K_M, UD-Q4_K_XL (paquete incluido), Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como `.loom` con `model.json` para Loom) |

## Arquitectura y entrenamiento

La información disponible corresponde al paquete de despliegue, no al entrenamiento del modelo base. El checkpoint subyacente es `unsloth/Qwen3.5-27B-GGUF` en revisión `3221f178`, y el paquete incluye `Qwen3.5-27B-UD-Q4_K_XL.gguf` (sha256 `13cb6228…`, 17,62 GB). No se documentan en la tarjeta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable está en la metodología de selección de cuantización y en el runtime. Se mide la divergencia KL media y la coincidencia de top-1 frente a los logits del BF16 de referencia con `llama-perplexity --kl-divergence` (fork propio de llama.cpp en `345dbad3c`, CPU only, `-ngl 0 -t 4`, 16 ventanas de 512 tokens de wikitext-2-raw). La regla de selección es: la cuantización más pequeña que supera el 95 % de mismo top-1 con al menos un error estándar de margen. El preset de Loom activa decodificación especulativa DFlash con profundidad 3 en las filas de un solo stream, y ofrece un ajuste `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking` (desactivado en el ejemplo de la tarjeta).
- Decodificación especulativa DFlash (profundidad 3) en el preset de Loom para un solo stream.
- Servicio multi-stream: se reportan mediciones con 4 peticiones en paralelo.
- Contextos largos: se miden decodificación y prefill con prompts de hasta 32k tokens.
- Cuantizaciones alternativas del mismo checkpoint (Q8_0, Q6_K, Q5_K_M, Q3_K_M) para ajustar calidad y tamaño.
- No se documentan en la tarjeta capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete está pensado para `loom-serve` sobre una Radeon 8060S, con un preset ya ajustado (espera activa y pool de memoria fijo) que evita tener que barrer parámetros de despliegue.
- Asistente conversacional con contexto largo: con 19,8 tok/s de decodificación tras un contexto de ~32k tokens, es viable mantener conversaciones o documentos extensos sin recortar el historial.
- Procesamiento de documentos de hasta 32k tokens: el prefill de 418,6 tok/s a 32k permite ingerir documentos largos en un tiempo razonable para resumen o extracción.
- Despliegue en máquinas sin GPU discreta: al caber en 17,62 GB de pesos cuantizados y ejecutarse sobre una GPU integrada, sirve para estaciones de trabajo o portátiles con memoria unificada.
- Inferencia con múltiples usuarios concurrentes: con 45,8 tok/s agregados en 4 streams, es adecuado para un pequeño equipo interno con peticiones simultáneas.
- Evaluación de calidad de cuantizaciones: la escalera medida (KLD y top-1 frente a BF16) permite elegir Q5_K_M, Q6_K o Q8_0 si se necesita más fidelidad a costa de tamaño.
- Integración en pipelines existentes: al exponer una API compatible con OpenAI, se puede sustituir un endpoint remoto por uno local sin cambiar el código cliente.

## Benchmarks y rendimiento

Calidad de cuantización frente al BF16 de referencia (PPL 7,7279 ± 0,31205; 16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamaño | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| BF16 (referencia) | 53,81 GB (2 shards) | 0,0000 | 100,00 % |
| Q8_0 | 28,60 GB | 0,0017 | 98,82 ± 0,17 % |
| Q6_K | 22,45 GB | 0,0040 | 97,53 ± 0,24 % |
| Q5_K_M | 19,61 GB | 0,0053 | 96,50 ± 0,29 % |
| UD-Q4_K_XL (paquete) | 17,62 GB | 0,0103 | 95,83 ± 0,31 % |
| Q3_K_M | 13,51 GB | 0,0366 | 91,98 ± 0,42 % |

Rendimiento Loom frente a llama.cpp ROCm (AMD Ryzen AI Max+ 395, Radeon 8060S, mismo GGUF y misma sesión):

| Métrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,6 | 26,4 | +17 % | 13,5 | 196 % |
| Decode tok/s, contexto 2k | 21,1 | 23,9 | +13 % | 13,4 | 178 % |
| Decode tok/s, contexto 32k | 19,6 | 19,8 | +1 % | 12,0 | 165 % |
| Prefill tok/s, documento 1k | 311,9 | 488,6 | +57 % | 895,7 | 55 % |
| Prefill tok/s, documento 2k | 302,5 | 498,1 | +65 % | 892,1 | 56 % |
| Prefill tok/s, documento 8k | 304,6 | 494,3 | +62 % | 871,2 | 57 % |
| Prefill tok/s, documento 16k | 293,5 | 467,9 | +59 % | 844,7 | 55 % |
| Prefill tok/s, documento 32k | 265,3 | 418,6 | +58 % | 796,4 | 53 % |
| 4 streams, decode agregado tok/s | 38,2 | 45,8 | +20 % | 53,8 | 85 % |
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

Metodología declarada: mediana de 1 sesión (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajustes en ninguno de los dos motores; en las filas de un solo stream Loom usa DFlash profundidad 3 y llama.cpp ROCm sin drafting (no es la misma configuración); en 4 streams ambos con drafting desactivado; carga de la máquina 2,02 al inicio y 2,33 al final sobre 32 núcleos. Los argumentos del servidor llama.cpp ROCm no se registraron.

## Requisitos de hardware

- VRAM/memoria para inferencia: 17,62 GB para el paquete `UD-Q4_K_XL`; 19,61 GB con Q5_K_M; 22,45 GB con Q6_K; 28,60 GB con Q8_0; 53,81 GB con BF16.
- GPU medidas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395, con memoria unificada.
- No hay datos de rendimiento en GPUs NVIDIA (A100, H100, RTX 4090) ni en consumer GPU de NVIDIA.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0`; el paquete también puede usarse como GGUF con llama.cpp u otros runtimes compatibles con GGUF.
- En hosts con memlock de 8 MiB, arrancar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o subir `ulimit -l`.
- Throughput medido: 26,4 tok/s de decodificación en contexto corto, 19,8 tok/s a 32k, 488,6 tok/s de prefill a 1k y 418,6 tok/s a 32k; 45,8 tok/s agregados con 4 streams.
- Decodificación especulativa: DFlash profundidad 3 activa en el preset para un stream; no se reportan cifras de tokens aceptados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.5-27b-loom (UD-Q4_K_XL) | 27B | no disponible (medido hasta 32k) | 26,4 tok/s decode, 488,6 tok/s prefill en Radeon 8060S | Apache 2.0 | Paquete Loom + GGUF |
| unsloth/Qwen3.5-27B-GGUF (Q4_K_XL) | 27B | no disponible | Mismo checkpoint; 22,6 tok/s decode y 311,9 tok/s prefill con llama.cpp ROCm en la misma máquina | Apache 2.0 | GGUF |
| Qwen3.5-27B Q5_K_M / Q6_K / Q8_0 | 27B | no disponible | Mayor fidelidad (96,50 % / 97,53 % / 98,82 % top-1) a cambio de 19,61 / 22,45 / 28,60 GB | Apache 2.0 | GGUF |

La comparativa se limita al mismo checkpoint y sus cuantizaciones; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete está optimizado y medido únicamente en AMD Ryzen AI Max+ 395 con Radeon 8060S; no hay datos de rendimiento en otras GPU.
- Las mediciones son la mediana de una sola sesión, sin barrido de ajustes, y en las filas de un stream las configuraciones de drafting difieren entre motores (Loom con DFlash, llama.cpp sin drafting), por lo que la comparación no es homogénea.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que impide reproducir exactamente la línea base.
- La cuantización UD-Q4_K_XL pierde un 4,17 % de coincidencia de top-1 frente al BF16; Q3_K_M cae por debajo del umbral del autor (91,98 %) y no se recomienda.
- El porcentaje de roofline superior al 100 % en decodificación indica que el modelo de roofline usado no captura el efecto de la decodificación especulativa; no debe interpretarse como rendimiento por encima del límite teórico.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinación ni límites de contexto oficiales.
- La licencia Apache 2.0 del paquete aplica al empaquetado; conviene verificar la licencia del checkpoint base `unsloth/Qwen3.5-27B-GGUF` antes de uso comercial.
- El arranque en hosts con memlock de 8 MiB requiere el ajuste de `systemd-run` o subir `ulimit -l`; de lo contrario `loom-serve` puede fallar.
- El ajuste `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; en máquinas compartidas puede ser indeseable.
- El paquete tiene 105 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-27b-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
