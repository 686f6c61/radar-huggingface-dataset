# foobarbif/Qwen4-35B-A3B-B70-GGUF

## Resumen

Qwen4-35B-A3B-B70-GGUF es una suite de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta versión concreta la publica el usuario foobarbif y no es un modelo nuevo, sino una reempaquetado de pesos con asignación de precisión quirúrgica y una matriz de importancia multidominio, pensada para ejecutarse en una única tarjeta Intel Arc Pro B70 de 32 GB (y también en Arc Pro B60 de 24 GB o RTX 3090/4090) bajo llama.cpp.

El problema que resuelve es el de la pérdida de calidad que introduce la cuantización estándar Q4_K_M en arquitecturas MoE con atención densa y capas recurrentes: el autor redistribuye los bits para proteger tensores críticos (atención QSA, capas DeltaNet, expertos compartidos, embeddings) en BF16 o Q8_0, mientras comprime los expertos enrutados con una imatrix calibrada sobre 256 expertos. El resultado, según la model card, es una divergencia KL frente a Q8_0 un 51,7 % menor que el Q4_K_M estándar, con un tamaño de archivo 2,33 GiB inferior.

La relevancia actual está en que demuestra que una cuantización bien diseñada permite servir un MoE de 35B en hardware de consumo profesional con contexto de hasta 512K tokens (KV en q8_0) y decodificación especulativa DFlash-2, alcanzando 92,7 tok/s de media en cuatro cargas de trabajo sobre una sola B70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA densa, 30 capas Gated DeltaNet (SSM) y 1 capa MTP (nextn) |
| Parametros totales | 35B (nombre del modelo); el campo safetensors del repo base reporta 395.158.784, dato inconsistente con el nombre, tratar con cautela |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 320K con KV f16 y 512K con KV q8_0 en una B70 de 32 GB |
| Tipos de cuantizacion | GGUF: B70-Compact (4,35 bpw), B70-Pro (4,76 bpw), B70-Max (5,92 bpw); componentes en BF16, Q8_0, IQ4_NL, Q4_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13077+), más drafter DFlash-2 en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención QSA densa con 30 capas recurrentes Gated DeltaNet (etiquetadas `ssm_out` en los tensores), 256 expertos enrutados más expertos compartidos, y una capa MTP (`blk.40`/`nextn`) para decodificación especulativa nativa. Incluye también mecanismos propios de la familia Qwen4 como Hyper-Connections (`hc_`), un indexador disperso QSA (`indexer`) y proyecciones de embedding por capa (`ple_key`/`ple_value`). El autor preserva la capa MTP exportada con llama.cpp del 8 de diciembre (commit `218c576`).

Esta versión no reentrena el modelo: redistribuye la precisión de los tensores. Los tensores de alto impacto (Hyper-Connections, indexador QSA, `ssm_beta_alpha`, `ple_conv1d`, normas y `gate_inp`) se mantienen en BF16; embeddings, `lm_head`, atención, `ssm_out`, expertos compartidos y proyecciones PLE en Q8_0; los expertos enrutados se cuantizan de forma uniforme con una imatrix calibrada sobre 80 fragmentos (40.960 tokens) que combinan prosa WikiText-2, código C++/Python/Zig y prompts de matemáticas y tool calling en JSON, logrando cobertura del 98-100 % de los 256 expertos. El PLE (`per_layer_token_embd`) se cuantiza a IQ4_NL y reside en RAM de CPU. La suite se acompaña de un drafter DFlash-2 (Q4_K_M de 229,2 MiB) entrenado contra el objetivo BF16, cuya tasa de aceptación mejora al reducirse la divergencia KL.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, según la etiqueta `conversational` del repo.
- Razonamiento matemático (la model card reporta tasas de aceptación del drafter en la carga "Math" del 71,0 %).
- Generación de código en C++, Python y Zig (usados en la calibración de la imatrix).
- Tool calling y function calling con salidas JSON (incluidos en el conjunto de calibración).
- Razonamiento agéntico multi-paso (carga "Agentic" evaluada con el drafter).
- Decodificación especulativa mediante DFlash-2 y MTP integrado.
- Contexto largo de hasta 512K tokens con KV q8_0.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 512K tokens de ventana en KV q8_0 sobre una B70, puede mantener hilos de conversación con documentación extensa adjunta sin truncar.
- Generación de código en producción: el soporte de tool calling y la calibración sobre C++/Python/Zig lo hacen adecuado para pipelines de CI/CD que invocan al modelo vía API compatible con endpoints.
- Razonamiento matemático asistido: útil en entornos educativos o de análisis donde se requiere resolver problemas paso a paso con contexto de enunciados largos.
- Agentes autónomos multi-paso: la carga "Agentic" evaluada y el soporte de function calling permiten orquestar herramientas externas en flujos de automatización.
- Despliegue en estación de trabajo con GPU de consumo: la variante B70-Compact (17,39 GiB de VRAM) cabe en RTX 3090, RTX 4090 o Arc Pro B60 de 24 GB, habilitando inferencia local de un MoE de 35B.
- Servicio de inferencia de bajo coste por token: con 92,7 tok/s de media en una B70 y decodificación especulativa, es viable para prototipos y cargas internas que no justifican GPUs de datacenter.
- Procesamiento de repositorios de código completos: la combinación de contexto largo y calibración sobre código permite resumir, revisar o buscar en bases de código extensas.

## Benchmarks y rendimiento

Calidad frente a Q8_0 (WikiText-2, 32 chunks, 16.384 tokens, RTX 3090, llama.cpp CUDA b13043):

| Modelo | Tamano | VRAM GPU | bpw | PPL WikiText-2 | KLD media vs Q8_0 | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 referencia | 55,87 GiB | 38,6 GiB | 8,50 | 6,0402 ± 0,1724 | 0,0000 | 100,00 % |
| Q4_K_M estándar | 33,60 GiB | 19,96 GiB | 5,12 | 6,1308 ± 0,1736 | 0,1277 ± 0,0036 | 86,35 % |
| B70-Compact | 28,55 GiB | 17,39 GiB | 4,35 | 6,2031 ± 0,1794 | 0,1158 (-9,3 %) | 87,24 % |
| B70-Pro | 31,27 GiB | 20,05 GiB | 4,76 | 6,0748 ± 0,1729 | 0,0616 (-51,7 %) | 90,78 % |
| B70-Max | 38,86 GiB | 25,12 GiB | 5,92 | 6,0467 ± 0,1727 | 0,0380 (-70,2 %) | 92,46 % |

Rendimiento de decodificación especulativa (B70, Vulkan, contexto 256K):

| Configuración | tok/s medio (4 cargas) |
|---|---:|
| B70-Pro + DFlash-2 Q4_K_M | 92,7 |
| Q4_K_M estándar + DFlash-2 Q8_0 | 87,0 |
| Q4_K_M estándar + DFlash-2 Q4_K_M | 90,6 |

Tasas de aceptación del drafter DFlash-2 (B70-Pro frente a Q4_K_M estándar): Math 71,0 % vs 62,7 %; Explain 30,1 % vs 27,0 %; Agentic 36,8 % vs 34,6 %.

## Requisitos de hardware

- VRAM GPU: B70-Compact 17,39 GiB; B70-Pro 20,05 GiB; B70-Max 25,12 GiB (más KV y cómputo).
- RAM de CPU: 10,73 GiB (Compact y Pro) o 13,11 GiB (Max) para el PLE residente en CPU.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB (objetivo principal), Intel Arc Pro B60 de 24 GB, RTX 3090 y RTX 4090 (estas dos últimas con la variante Compact).
- Cabe en GPU de consumo: sí, la variante Compact en 24 GB; las variantes Pro y Max requieren 32 GB.
- Opciones de despliegue: llama.cpp b13077+ (Vulkan en Windows para Arc; CUDA en RTX), endpoints compatibles con API.
- Rendimiento: 92,7 tok/s de media con B70-Pro + DFlash-2 Q4_K_M a 256K de contexto; el resto de latencias no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-B70-GGUF (esta ficha) | 35B totales, 3B activos | hasta 512K (KV q8_0) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors en HF |
| foobarbif/Qwen4-35B-A3B-DFlash2-GGUF | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | no disponible | no disponible | HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita a las cifras de la sección anterior.

## Limitaciones y advertencias

- El campo de parámetros totales del repo base (395.158.784) es incoherente con el nombre del modelo (35B); conviene verificar el dato antes de dimensionar despliegues.
- La model card no documenta sesgos conocidos ni evaluación de alucinación; se recomienda validación humana en producción.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera de los idiomas usados en la calibración.
- La calidad depende del hardware y del backend: las métricas se midieron en RTX 3090 (CUDA) y B70 (Vulkan); otros backends pueden variar.
- El PLE reside en RAM de CPU, por lo que el rendimiento depende del ancho de banda de memoria del sistema y de la configuración de offload.
- El uso de contexto de 512K requiere KV en q8_0 y deja poco margen de VRAM; en cargas concurrentes puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DFlash-2 deben cumplir sus propias condiciones (no verificadas aquí).
- La variante B70-Max (25,12 GiB de pesos) deja apenas 7 GiB para KV y cómputo en una B70 de 32 GB, limitando el contexto práctico.

## Enlaces

- Hugging Face: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Release previa del autor: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
