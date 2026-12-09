# foobarbif/Qwen4-35B-A3B-B70-GGUF

## Resumen

Qwen4-35B-A3B-B70-GGUF es una suite de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) publicado por Alibaba Qwen y redistribuido por el usuario foobarbif. El paquete no es una cuantización estándar: aplica una asignación de precisión mixta quirúrgica (BF16 y Q8_0 en tensores densos y de enrutamiento, IQ4_NL en las proyecciones de embedding por capa) calibrada con una importance matrix multidominio, y se acompaña de una escalera de drafters DFlash-2 para decodificación especulativa. El objetivo declarado es exprimir una única tarjeta Intel Arc Pro B70 de 32 GB (y también Arc Pro B60 de 24 GB, RTX 3090 o RTX 4090) bajo llama.cpp.

La relevancia del release está en la metodología: en lugar de cuantizar a 4 bits sin imatrix, el autor protege los tensores de mayor impacto (atención QSA, capas recurrentes Gated DeltaNet, expertos compartidos, embeddings y cabecera de salida) y calibra los 256 expertos enrutados con una mezcla de prosa, código y prompts de tool calling. El resultado, según la model card, es una divergencia KL frente a Q8_0 un 51,7 % menor que el Q4_K_M estándar con un tamaño 2,33 GiB inferior, además de un mayor índice de aceptación del drafter especulativo.

El modelo base es un MoE de 35B de parámetros totales con aproximadamente 3B activos por token, licencia Apache 2.0, e incluye una capa MTP (multi-token prediction) preservada en el GGUF. La ficha se centra en el paquete GGUF y en sus cifras de calidad y rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA densa, 30 capas recurrentes Gated DeltaNet (SSM híbrido), Hyper-Connections y 1 capa MTP (nextn) |
| Parametros totales | 35B (modelo base); el repo declara 395.158.784 en safetensors, dato no coherente con el nombre y las cifras de la model card |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | Hasta 320K con KV en f16 y 512K con KV en q8_0 en una Arc Pro B70 de 32 GB |
| Tipos de cuantizacion | BF16, Q8_0, IQ4_NL (PLE en CPU), variantes B70-Compact (4,35 bpw), B70-Pro (4,76 bpw) y B70-Max (5,92 bpw); drafter DFlash-2 en Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); drafter DFlash-2 también en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención densa QSA con un índice disperso (tensores `indexer.*`), 30 capas recurrentes Gated DeltaNet identificadas por los tensores `ssm_out`, mecanismo de Hyper-Connections (`hc_.*`) y un bloque MoE con 256 expertos enrutados más expertos compartidos (`ffn_*_shexp`). Incluye además proyecciones de embedding por capa (`ple_key`/`ple_value`) y una capa de predicción multi-token (`blk.40`/`nextn`) que se conserva en la exportación. El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composición del dataset del modelo base, por lo que esos datos no están disponibles.

La innovación del release es la política de cuantización. Los tensores de Hyper-Connections, el indexador QSA, `ssm_beta_alpha`, `ple_conv1d` y todas las normalizaciones y compuertas de entrada se mantienen en BF16; embeddings de tokens, `lm_head`, atención, `ssm_out`, expertos compartidos, `ple_key`/`ple_value` y `nextn.eh_proj` se fijan en Q8_0. Los expertos enrutados se cuantizan de forma uniforme con una importance matrix calibrada sobre 80 fragmentos (40.960 tokens) de WikiText-2, código C++/Python/Zig y prompts de matemáticas y tool calling en JSON, con cobertura del 98-100 % de los 256 expertos. La matriz de embedding por capa se mantiene en RAM de CPU en IQ4_NL. El paquete se acompaña de la escalera de drafters DFlash-2 para decodificación especulativa, entrenada contra el objetivo BF16, lo que explica que reducir la divergencia KL eleve la tasa de aceptación.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con ventanas de contexto muy largas (hasta 512K con KV cuantizado).
- Razonamiento matemático y resolución de problemas, con aceptación del drafter del 71,0 % en tareas de matemáticas según la model card.
- Generación y comprensión de código en C++, Python y Zig, presente en el corpus de calibración.
- Tool calling y function calling en formato JSON, también incluido en la calibración de la imatrix.
- Flujos agénticos de varios pasos, con una tasa de aceptación del drafter del 36,8 % en carga agéntica.
- Decodificación especulativa mediante el drafter DFlash-2, con ganancia de throughput frente a la decodificación autorregresiva.
- Predicción multi-token integrada (capa MTP) para usuarios que no empleen DFlash-2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: el paquete está calibrado con código C++/Python/Zig y cabe en una RTX 4090 o Arc Pro B60 con la variante Compact, lo que permite autocompletado y refactorización sin salir de la estación de trabajo.
- Agentes autónomos con tool calling: la imatrix incluye prompts JSON de llamadas a herramientas y la carga agéntica muestra la mayor tasa de aceptación del drafter, lo que reduce la latencia en bucles de varios pasos.
- Análisis de documentos extensos: con 320K de contexto en f16 o 512K en q8_0 sobre una sola Arc Pro B70, se pueden procesar contratos, informes o bases de código completas en una única pasada.
- Razonamiento matemático asistido: la variante B70-Pro eleva la aceptación especulativa en matemáticas del 62,7 % al 71,0 %, adecuada para tutoría o verificación de cálculos con latencia baja.
- Despliegue en hardware Intel Arc: es uno de los pocos paquetes GGUF optimizados explícitamente para Vulkan en Arc Pro B70/B60, útil en entornos con GPUs Intel y llama.cpp.
- Servicio de inferencia en una sola GPU de 24 GB: la variante Compact deja 6,6 GiB libres para KV, cómputo y drafter en una RTX 3090/4090, suficiente para prototipos y demos internas.
- Sustitución de Q4_K_M en pipelines existentes: al ocupar 2,33 GiB menos y usar prácticamente la misma VRAM, se puede adoptar sin cambiar la planificación de memoria del servidor.

## Benchmarks y rendimiento

Calidad medida con `llama-perplexity --kl-divergence` sobre WikiText-2 (32 fragmentos, 16.384 tokens, `-c 512 -b 512 -fa on`, referencia Q8_0):

| Modelo | Tamano | VRAM GPU | RAM CPU (PLE) | bpw | PPL WikiText-2 | KLD media vs Q8_0 | KLD mediana | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 referencia | 55,87 GiB | 38,6 GiB | 16,4 GiB | 8,50 | 6,0402 ± 0,1724 | 0,0000 | 0,0000 | 100,00 % |
| Q4_K_M estándar | 33,60 GiB | 19,96 GiB | 13,11 GiB | 5,12 | 6,1308 ± 0,1736 | 0,1277 ± 0,0036 | 0,0431 | 86,35 % |
| B70-Compact | 28,55 GiB | 17,39 GiB | 10,73 GiB | 4,35 | 6,2031 ± 0,1794 | 0,1158 ± 0,0036 (-9,3 %) | 0,0332 | 87,24 % |
| B70-Pro | 31,27 GiB | 20,05 GiB | 10,73 GiB | 4,76 | 6,0748 ± 0,1729 | 0,0616 ± 0,0017 (-51,7 %) | 0,0185 | 90,78 % |
| B70-Max | 38,86 GiB | 25,12 GiB | 13,11 GiB | 5,92 | 6,0467 ± 0,1727 | 0,0380 ± 0,0012 (-70,2 %) | 0,0108 | 92,46 % |

Tasa de aceptación del drafter DFlash-2 (B70-Pro frente a Q4_K_M estándar): matemáticas 71,0 % frente a 62,7 %; explicación 30,1 % frente a 27,0 %; agéntico 36,8 % frente a 34,6 %.

Throughput en una sola Arc Pro B70 (Vulkan, Windows, `b13077`, contexto de 256K): 92,7 tok/s de media en cuatro cargas de trabajo con B70-Pro más DFlash-2 Q4_K_M, frente a 87,0 tok/s con Q4_K_M estándar más DFlash-2 Q8_0 y 90,6 tok/s con Q4_K_M estándar más DFlash-2 Q4_K_M.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 17,39 GiB (B70-Compact), 20,05 GiB (B70-Pro) y 25,12 GiB (B70-Max) de pesos en GPU, más el espacio para KV y cómputo.
- RAM de CPU adicional: 10,73 GiB (Compact y Pro) o 13,11 GiB (Max) para las proyecciones de embedding por capa en IQ4_NL.
- GPU recomendadas: Intel Arc Pro B70 de 32 GB para las tres variantes; Arc Pro B60 de 24 GB, RTX 3090 y RTX 4090 para la variante Compact.
- Cabe en GPU de consumo: sí, la variante Compact en RTX 3090/4090 de 24 GB con 6,6 GiB de margen; Pro y Max requieren 32 GB.
- Opciones de despliegue: llama.cpp mainline (build `b13077` o superior), con backend CUDA o Vulkan; compatible con endpoints según los tags del repo.
- Latencia y throughput: 92,7 tok/s de media con B70-Pro más DFlash-2 Q4_K_M a 256K de contexto en una Arc Pro B70.
- El drafter DFlash-2 Q4_K_M ocupa 229,2 MiB adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B B70-Pro (este) | 35B totales, ~3B activos | 320K f16 / 512K q8_0 | 0,0616 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B Q4_K_M estándar | 35B totales, ~3B activos | Depende del KV disponible | 0,1277 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B Q8_0 | 35B totales, ~3B activos | Depende del KV disponible | 0,0000 (referencia) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B DFlash2-GGUF (release previo del autor) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF en HF |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El dato de parámetros en safetensors del repo (395.158.784) no concuerda con el nombre del modelo ni con las cifras de la model card; conviene verificar el tamaño real antes de planificar el despliegue.
- Los benchmarks de calidad son de divergencia KL y perplejidad, no evaluaciones de tareas; no hay MMLU, HumanEval ni GSM8K publicados.
- El rendimiento de la decodificación especulativa depende del drafter DFlash-2; sin él, el throughput será inferior al reportado.
- Las cifras de throughput se midieron en Windows con Vulkan sobre una Arc Pro B70; en CUDA o en otras GPUs pueden variar.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; no se documentan evaluaciones de sesgo en la información disponible.
- El soporte de idiomas no está declarado; el castellano no está verificado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de las cuantizaciones en producción.
- El paquete requiere llama.cpp `b13077` o superior; versiones anteriores pueden no cargar correctamente los tensores MTP o la imatrix.
- La variante Max deja poco margen de VRAM en una B70 de 32 GB (25,12 GiB de pesos), lo que limita el contexto efectivo y el tamaño de lote.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Release previo del autor: https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
