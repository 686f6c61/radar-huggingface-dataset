# kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF

## Resumen

`kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF` es un artefacto de investigación que contiene el bloque de Multi-Token Prediction (MTP) del modelo `Qwen/Qwen3.8-Flash-Next`, extraído y convertido a GGUF por el usuario kingjones777. No es un modelo completo: son únicamente las cabezas borrador ("draft heads") que consumiría un motor de decodificación especulativa tipo llama.cpp con `--spec-type draft-mtp`, cuantizadas en varios formatos (Q4_K_M, Q6_K, Q8_0, BF16 y variantes ROCmFP4).

Su relevancia no está en generar texto por sí mismo, sino en habilitar decodificación especulativa (MTP) sobre Flash-Next, donde las cifras publicadas de rendimiento son no-MTP. El autor documenta ganancias de hasta +34% en tok/s con `--spec-draft-n-max 1` una vez aplicado un parche al grafo MTP en su fork de ROCmFPX, siempre que el checkpoint principal esté verificado.

Sin embargo, el propio autor advierte con claridad: los archivos **no cargan** en ninguna build pública conocida por un tensor ausente (`blk.0.hc_attn_norm.weight`), y la cuantización solo es aplicable a las cabezas, no al modelo base. Es un experimento abierto, no un release listo para producción. El repositorio ocupa 22,4 GB en total y presenta 1.116 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP (Multi-Token Prediction) draft heads, extraídas del bloque MTP de Qwen/Qwen3.8-Flash-Next; cabezas de decodificación especulativa, no un transformer completo |
| Parametros totales | no disponible (la model card no declara el recuento; el tamaño del repo no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como dato propio; el autor recomienda limitar el uso con `draft-mtp` a ≤32K de contexto en el modelo huésped |
| Tipos de cuantizacion | Q4_K_M (5,72 bits media), Q6_K (7 bits), Q8_0 (8,51 bits), BF16 (16,01 bits), más dos variantes ROCmFP4 (FAST y STRIX) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en la card) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Tamaños de archivo declarados: Q4_K_M 2,78 GB; Q6_K 3,39 GB; Q8_0 4,12 GB; BF16 7,76 GB; Q4_0_ROCMFP4_FAST 2,07 GB; Q4_0_ROCMFP4_STRIX 2,26 GB.

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo lingüístico completo, sino el bloque MTP que `Qwen/Qwen3.8-Flash-Next` incluye internamente. Ese bloque se compone de cabezas borrador que proponen varios tokens futuros y que son verificados posteriormente por el modelo principal, de modo que la salida final es idéntica a la de generación no especulativa. La conversión a GGUF preserva tres componentes: la *built-in draft head*, el *input embedding* y el *output head*, con precisiones mixtas según el archivo (por ejemplo, Q4_K_M combina capas en Q4_K, Q8_0 y Q6_K).

No hay datos del entrenamiento del bloque MTP (tokens, dataset, RLHF/DPO, detalles de la arquitectura del backbone) en la información disponible; el modelo base es de Qwen/Alibaba y su ficha original es la referencia. La innovación técnica principal documentada por el autor es un parche al grafo `qwen4exp` (`qwen4exp-mtp-graph.patch`) que corrige un combinador defectuoso: antes hacía *mean-pooling* sobre los *hyper-connection streams* y solo aceptaba ~0,36 de los borradores; tras el parche, la tasa de aceptación sube a 0,94 en un caso de razonamiento. El parche debe aplicarse al fork `kingjones30/ROCmFPX` y recompilar; existe también una variante `qwen4exp-mtp-graph-d3ca537.patch` para la ruta de compilación de `charlie12345/ROCmFPX` en el commit `d3ca537`.

## Capacidades

- No genera texto por sí mismo: son cabezas borrador para decodificación especulativa sobre Qwen/Qwen3.8-Flash-Next.
- No verifica tokens; la verificación la hace el modelo huésped, por lo que el output final es idéntico al modo no especulativo.
- Acelera la generación en el modelo base; la ganancia depende del tipo de tarea (mayor en razonamiento y JSON, menor en código y resúmenes largos).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias: no disponible como artefacto autónomo.
- Estado funcional: **no operativo**. Todas las cabezas fallan al cargar con `missing tensor 'blk.0.hc_attn_norm.weight'` en las builds públicas conocidas.
- Diseñado y probado sobre AMD gfx1151 (Strix Halo) con ROCm 7.2.4.

## Casos de uso

- Investigación en decodificación especulativa: sirve para estudiar el comportamiento de MTP sobre la familia Qwen3.8-Flash-Next y contribuir al cierre del fallo de carga de `blk.0.hc_attn_norm.weight`.
- Benchmarking de aceptación de borradores: medir la tasa de aceptación real del bloque MTP en distintos tipos de prompt (razonamiento, JSON, código, síntesis de documentos largos).
- Desarrollo de parches en motores derivados de llama.cpp: el repo incluye los parches `.patch` que documentan el estado del grafo MTP y sirven como base para forks propios.
- Pruebas de cuantización de heads borrador: comparar Q4_K_M, Q6_K, Q8_0 y BF16 en velocidad y tasa de aceptación sobre AMD Strix Halo.
- Integración futura en pipelines de inferencia local AMD: una vez resuelto el error de carga, el uso previsto es `--spec-type draft-mtp -md <archivo>.gguf` junto al modelo huésped cuantizado.
- Evaluación de ROCmFP4: las variantes ROCmFP4/FAST y ROCmFP4/STRIX exploran el impacto de formatos de 4 bits propietarios en el ancho de banda y la latencia.

## Benchmarks y rendimiento

Datos publicados por el autor el 2026-09-17, con `mtp-Qwen3.8-Flash-Next-Q8_0.gguf`, pesos host Qwen3.8-Flash-Next Uncensored STRIX_LEAN-imatrix, AMD gfx1151, ROCm 7.2.4, decodificación greedy, `cache_prompt:false`, `-c 2048`, 256 tokens generados, mediana de 3 ejecuciones por celda:

| Carga de trabajo | Sin draft (tok/s) | `--spec-draft-n-max 4` | `--spec-draft-n-max 1` |
|---|---:|---:|---:|
| Razonamiento | 23,91 | 30,94 (+29%, acc 0,680) | 31,94 (+34%, acc 0,945) |
| Salida JSON | 23,99 | 28,31 (+18%, acc 0,597) | 27,24 (+14%, acc 0,758) |
| Código | 24,09 | 21,56 (−10%, acc 0,422) | 26,80 (+11%, acc 0,711) |
| Resumen de documento largo | 23,80 | 20,36 (−14%, acc 0,352) | 24,14 (+1%, acc 0,641) |

Cifra adicional citada: en Qwen3.8-27B sobre ROCm, MTP midió 2,03–2,46× en cargas de razonamiento (13,46 → 33,06 tok/s). Es un dato de otro modelo, no de Flash-Next. No hay tablas MMLU, HumanEval, GSM8K ni similares en el repo, ya que no es un modelo generador completo.

## Requisitos de hardware

- El tamaño de las cabezas va de ~1,94 GiB (ROCmFP4 FAST) a 7,24 GiB (BF16); el espacio total en disco del repo es 22,4 GB.
- Como solo cargan junto al modelo huésped, el requisito real de VRAM combina el modelo base flash-net (no disponible aquí) más el archivo de cabezas elegido.
- Hardware de referencia: AMD Strix Halo (gfx1151) con ROCm 7.2.4; no hay pruebas documentadas en NVIDIA.
- Cabe en GPU de consumo en su parte de cabezas (Q4_K_M ~2,8 GB), pero el conjunto modelo host + heads depende de la cuantización del huésped.
- Motores: fork `kingjones30/ROCmFPX` de llama.cpp con el parche `qwen4exp-mtp-graph.patch`; también `charlie12345/ROCmFPX` @ `d3ca537` con `qwen4exp-mtp-graph-d3ca537.patch`. vLLM, TGI, Ollama y llama.cpp upstream no dan soporte a este formato todavía (no disponible).
- Throughput medido (huésped Uncensored, Q8_0 heads, `n-max 1`): 24–32 tok/s según carga; la ganancia típica está entre +1% y +34%.
- Prefill penalizado: las cabezas procesan también el prompt, por lo que MTP añade coste en la fase de prefill.

## Comparativa con modelos similares

| Elemento | Qwen3.8-Flash-Next-MTP-Heads-GGUF | Qwen3.8-Flash-Next (base, cuantizado) | MTP de Qwen3.8-27B |
|---|---|---|---|
| Tipo | Bloque MTP draft heads | Modelo completo | Bloque MTP dentro del modelo |
| Tamaño | 2,07–7,76 GB según archivo | no disponible | no disponible |
| Contexto | ≤32K recomendado con draft-mtp | no disponible | no disponible |
| Licencia | qwen-community-1.0 | licencia de Qwen | no disponible |
| Estado | No carga (tensor faltante) | Operativo | Operativo |
| Rendimiento | 24–32 tok/s vs 23,8–24,1 sin draft | Baseline en las mismas pruebas | 2,03–2,46× con MTP |

No hay comparativa directa con otros repositorios de MTP heads de Qwen en esta categoría (no disponible).

## Limitaciones y advertencias

- **No operativo:** todas las cabezas fallan al cargar (`missing tensor 'blk.0.hc_attn_norm.weight'`) en todas las builds públicas conocidas del autor. Es un artefacto de investigación, no un release.
- Solo cabe usar sobre el modelo huésped Qwen/Qwen3.8-Flash-Next; no es un modelo independiente.
- La ganancia en rendimiento depende del tipo de tarea: con `--spec-draft-n-max 4` se midieron regresiones de −10% en código y −14% en resúmenes largos.
- El autor recomienda `--spec-draft-n-max 1` y limitar a ≤32K de contexto; a ≥64K hay fallos reportados (GPU wedge, incidencia #6).
- La cifra de "+27,7%" proviene de un único prompt de razonamiento; no es universal.
- Riesgo bajo de alucinación indirecto: la verificación se delega en el modelo host; la salida final no cambia.
- Sesgos e idiomas: no disponibles; los hereda del modelo base.
- Licencia `qwen-community-1.0` (etiquetada como `other`): revisar términos antes de uso comercial; el propio autor no garantiza uso en producción.

## Enlaces

- Repositorio: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo host relacionado (ROCmFP4/STRIX GGUF): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF
- Discusión #5 (pérdida del bloque MTP en el conversor): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/discussions/5
- Incidencia #6 (GPU wedge ≥64K): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/discussions/6
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork alternativo (charlie12345): https://github.com/charlie12345/ROCmFPX (commit `d3ca537`)
