# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB es una cuantización GGUF de 14 GiB, creada por el usuario fritskarl, que parte del modelo Inkling-2-Mini de Thinking Machines (arquitectura MoE de aproximadamente 26 mil millones de parámetros totales). El build combina tres componentes del modelo fuente: los pesos *Fast* de Lucebox (razonamiento más corto), el merge *Unbound v2.1* (elimina las negativas de seguridad) y un ajuste *Anti-Overthinking* aplicado sobre `output.weight`. Su propósito es hacer que el modelo quepa completo en una GPU de 16 GiB de VRAM, algo que el archivo fuente original (16,4 GiB) no consigue.

El repositorio se marca explícitamente como **obsoleto (superseded)**: el propio autor advierte que, en pruebas agénticas con el agente de código pi, este build AntiOverthink se quedó atascado en bucles de tool calling (286 llamadas idénticas consecutivas en una de las ejecuciones) y abandonó tareas a mitad de camino. Se recomienda usar en su lugar las versiones Unbound v3 + Fast + pi. Aun así, la ficha se mantiene por reproducibilidad y los datos publicados son útiles para evaluar el impacto de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`, MoE (transformer con expertos enrutados) |
| Parámetros totales | 26.070.385.152 (≈26 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (≈24K tokens residentes en VRAM en una RTX 5060 Ti de 16 GB, según pruebas del autor) |
| Tipos de cuantización | IQ4_NL (imatrix) para casi todo; Q8_0 solo en `token_embd`; F32 en normas, router y controladores de bucle |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `mtp.safetensors` con el especulador DSpark oficial de Thinking Machines) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, una arquitectura MoE con 24 capas (0–23) donde los expertos enrutados (`ffn_gate_up_exps`, `ffn_down_exps`) se distribuyen en los primeros 20 layers y una "coda" en las capas 20–23 (originalmente en MXFP8 en el checkpoint oficial). Incluye controladores de bucle (`inkling2_loop`) y proyecciones de atención peculiares (`attn_sink_proj`, `attn_{k,v}_conv_proj`), lo que sugiere un diseño híbrido con componentes recurrentes o convolucionales sobre la base transformer.

Este repositorio no es un entrenamiento nuevo sino una requantización: los tensores que el fuente mantenía en Q8_0 (expertos de la coda, proyecciones de atención —donde reside el LoRA merged de Unbound— y `output.weight`, que contiene las filas Anti-Overthinking) se convierten a IQ4_NL usando una matriz de importancia (imatrix) calculada sobre el propio modelo fuente. Los tensores de enrutador, normas, convoluciones y controladores de bucle permanecen en F32 sin cambios (byte-idénticos), y `token_embd` se conserva en Q8_0. El layout de tensores coincide tensor a tensor (704/704) con `LuceLoop-26B-Fast-IQ4_NL-16GB.gguf` de Lucebox. No hay información disponible sobre los datos de entrenamiento del modelo base ni sobre RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`), solo texto: no incluye proyector de visión.
- Razonamiento con tokens de pensamiento controlados: los pesos *Fast* de Lucebox acortan el razonamiento y el ajuste Anti-Overthinking reduce el exceso de deliberación (662 tokens de razonamiento en el set de pruebas del fuente, 685 en este build).
- Tool calling / uso en bucles agénticos: probado con el agente pi y el servidor luce_server, aunque con problemas de bucles documentados (ver Limitaciones).
- Compatibilidad con decodificación especulativa: incluye el especulador oficial DSpark (`mtp.safetensors`, 607 MiB) y admite el drafter DFlash2 externo (`incoai/Inkling-2-Mini-DFlash2`), con ~4,82 tokens por ciclo de borrador.
- Sin filtros de seguridad: el merge Unbound reduce la tasa de negativas a un 0,4 % según la model card del fuente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Inferencia local en GPU de 16 GB:** el objetivo principal del build; cabe íntegro en una RTX 5060 Ti 16 GB con todo el modelo en VRAM, alcanzando 57,9 tok/s y ~24K tokens de contexto residentes.
- **Agentes de código en local:** puede integrarse en agentes tipo pi o pipelines de edición de proyectos, aunque para este caso el autor recomienda explícitamente la versión v3 por los bucles de tool calling detectados.
- **Despliegue en llama.cpp con cuantización agresiva:** útil como referencia para medir el coste de bajar de Q8_0 a IQ4_NL en tensores críticos (atención y LM head).
- **Servidores con decodificación especulativa en macOS:** compatible con oMLX/Splash y el especulador DSpark en Apple Silicon (M3 Max), obteniendo 50–73 tok/s según el método de medición.
- **Asistentes sin negativas de seguridad:** el merge Unbound (tasa de negativas del 0,4 %) lo orienta a usos donde el modelo base se niega a responder; el usuario asume la responsabilidad del filtrado.
- **Investigación sobre cuantización:** la documentación detallada (KL divergence, perplexity, % de coincidencia top-1) lo hace un buen caso de estudio del impacto de IQ4_NL con imatrix frente a Q8_0 en tensores de atención y salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas propias de calidad de la cuantización frente al modelo fuente:

| Métrica | Fuente (IQ4_NL + Q8_0) | Este build (IQ4_NL) |
|---|---|---|
| Tamaño de archivo | 16,42 GiB | 14,00 GiB |
| KL divergence media vs. fuente | — | 0,0122 |
| Coincidencia top-1 con el fuente | — | 97,3 % |
| Perplexity (código + docs held-out) | 2,111 | 2,129 (+0,84 %) |
| Set de 12 preguntas (greedy) | 12/12 | 12/12 |
| Tokens de razonamiento en ese set | 662 | 685 (+3,5 %) |
| Decode Splash + DFlash2 (M3 Max, run 1) | 67,5 tok/s | 73,5 tok/s |
| Decode Splash + DFlash2 (M3 Max, run 2) | 50,7 tok/s | 50,9 tok/s |
| Tokens por ciclo de draft (DFlash2) | 4,83 | 4,82 |
| RTX 5060 Ti 16 GB, llama.cpp, todo en GPU | no cabe | 57,9 tok/s, ≈24K contexto en VRAM |

En pruebas agénticas (pi, proyecto de galería de imágenes), el build se atascó en un bucle de 286 llamadas idénticas en una ejecución y abandonó la tarea en la otra; la versión v3 completó 8 ejecuciones sin bucles en 3,9 min de media con 38 tool calls.

## Requisitos de hardware

- **VRAM para inferencia:** ~14 GiB solo de pesos; el autor verifica que cabe completa en una GPU de 16 GB (RTX 5060 Ti) dejando espacio para ~24K tokens de contexto en VRAM. El archivo fuente de 16,4 GiB no cabe en 16 GB.
- **GPU recomendadas:** RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, o cualquier GPU de 16 GB compatible con llama.cpp. Con 20 GB o más (RTX 3090/4090, A100), el autor recomienda el archivo fuente por su mayor fidelidad.
- **Consumer GPU:** sí, expresamente diseñado para GPUs de 16 GB con el modelo íntegro en VRAM.
- **Apple Silicon:** verificado en M3 Max con oMLX/Splash y DFlash2 (50–73 tok/s).
- **Opciones de despliegue:** llama.cpp, oMLX/Splash, luce_server, Maya (`maya-ik2`); el drafter DFlash2 debe descargarse aparte de `incoai/Inkling-2-Mini-DFlash2`.
- **Throughput:** 57,9 tok/s en RTX 5060 Ti 16 GB (llama.cpp); 50,9–73,5 tok/s en M3 Max con Splash + DFlash2. Latencia no disponible.

## Comparativa con modelos similares

| | Este build | Fuente AntiOverthink GGUF | Unbound v3 + Fast + pi (IQ3_M) |
|---|---|---|---|
| Tamaño | 14,0 GiB | 16,4 GiB | no disponible |
| Cuantización | IQ4_NL casi íntegro | IQ4_NL + Q8_0 en atención/head | IQ3_M |
| Cabe en 16 GB | Sí | No | Sí |
| Fidelidad | KL 0,0122 vs. fuente | Referencia | no disponible |
| Bucles agénticos (pi) | Documentados (286 llamadas) | Hereda el riesgo | 8/8 ejecuciones sin bucles |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Estado | Obsoleto | Obsoleto (reemplazado por v3) | Recomendado por el autor |

## Limitaciones y advertencias

- **Estado obsoleto:** el autor recomienda usar las builds Unbound v3 + Fast + pi; este repositorio se conserva solo por reproducibilidad.
- **Bucles de tool calling:** en pruebas agénticas se documentaron 286 llamadas idénticas consecutivas y abandono de tareas a mitad; usuarios reportaron también interpretación excesivamente literal de instrucciones.
- **Modelo sin filtros (uncensored):** tasa de negativas del 0,4 %; el usuario es responsable del filtrado y del uso que haga del modelo.
- **Pérdida de precisión:** los tensores movidos de Q8_0 a IQ4_NL son precisamente los que el release original protegía (coda, atención, LM head con las filas Anti-Overthinking); el coste es una KL de 0,012 nats y +0,84 % de perplexity.
- **Solo texto:** no incluye proyector de visión.
- **Dependencias externas:** el drafter DFlash2 no está incluido y debe descargarse por separado.
- Sesgos, alucinaciones y capacidades multilingües: no disponibles.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Modelo fuente cuantizado: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de layout de tensores: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Reemplazo recomendado (Apple Silicon): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e
- Reemplazo recomendado (llama.cpp / 16 GB): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-IQ3_M-GGUF
