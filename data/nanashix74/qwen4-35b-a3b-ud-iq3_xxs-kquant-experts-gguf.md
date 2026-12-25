# nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), con 56.376.690.560 parámetros totales según los metadatos del Hub y, por su nomenclatura, aproximadamente 3.000 millones de parámetros activos por token. Esta ficha corresponde a una cuantización GGUF modificada publicada por el usuario nanashix74, orientada a ejecutar el modelo en llama.cpp sobre GPU pequeñas manteniendo los expertos MoE en RAM del sistema mediante `--n-cpu-moe`.

La modificación concreta respecto al archivo original de Unsloth (`UD-IQ3_XXS`) afecta únicamente a los tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`), que pasan de formatos IQ a K-quants (Q3_K y Q4_K). El objetivo es acelerar la decodificación cuando los expertos se ejecutan en CPU, ya que los formatos IQ requieren tablas de búsqueda lentas en x86 mientras que los K-quants disponen de kernels AVX2 rápidos. El coste es un archivo un 0,8 GB más grande (29,54 GB frente a 28,74 GB del original en dos fragmentos).

Su relevancia práctica es alta para desarrolladores con hardware modesto: permite ejecutar un modelo MoE de 56B parámetros totales con contexto de 64K en un portátil con GPU de 8 GB, a costa de sacrificar velocidad de prefill y con pérdidas de calidad mínimas (divergencia KL media de 0,044, perplejidad +0,9 %). El archivo suma 7.791 descargas y 1 like desde su creación el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos compartidos y cabeza MTP; arquitectura base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | No disponible en la informacion proporcionada (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | 65.536 tokens (64K, configurado en las pruebas del autor) |
| Tipos de cuantizacion | GGUF UD-IQ3_XXS con expertos enrutados en K-quants: Q3_K (88 tensores: 48 de IQ3_XXS + 40 de IQ3_S) y Q4_K (24 tensores de IQ4_XS) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen4-35B-A3B-UD-IQ3_XXS-q3k-q4k.gguf`, 29,54 GB / 27,51 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 56,4 mil millones de parámetros totales y una cabeza MTP (multi-token prediction) que puede usarse para decodificacion especulativa en llama.cpp. La cuantizacion modificada conserva sin cambios todos los tensores no expertos: atencion, expertos compartidos, cabeza MTP y una tabla n-gram `per_layer_token_embd` de 11,5 GB empleada para el borrador n-grama en decodificacion especulativa.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica de esta version es exclusivamente de cuantizacion: la conversion de los 112 tensores de expertos de formatos IQ a K-quants para aprovechar kernels AVX2 en CPU cuando se usa offload de expertos con `--n-cpu-moe`. Segun las mediciones del autor, esto incrementa la velocidad de decodificacion un 16 % (de 27,9-28,9 a 32,8 tok/s) con un coste de prefill de aproximadamente -12 % y una perdida de perplejidad del 0,9 %.

## Capacidades

- Generacion de texto conversacional en ingles principalmente (el autor indica que el modelo a veces se niega a revelar frases secretas encontradas en documentos largos, comportamiento observado en pruebas de recall).
- Razonamiento con modo "thinking": el autor evalua con etiquetas think activadas y desactivadas, con un presupuesto de 4.096 tokens en modo thinking.
- Generacion y edicion de codigo: las pruebas del autor incluyen tareas de Python con tests unitarios ocultos y reescritura de archivos de codigo.
- Ventana de contexto larga de 64K tokens, con recall verificado en pruebas needle-in-a-haystack a 32K y 60K (6/6 aciertos).
- Decodificacion especulativa via n-gram drafting y MTP (2 tokens), soportada en llama.cpp b13598.
- Compatible con endpoints (`endpoints_compatible`), pensado para servirse con llama-server.
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion de un MoE de 56B en portatiles con GPU de 8 GB: cargando atencion y KV en VRAM y expertos en RAM con `--n-cpu-moe`, el autor obtiene 33-46 tok/s de escritura en una RTX 4060 Laptop, lo que hace viable un modelo de esta escala sin GPU de datacenter.
- Edicion asistida de codigo en local: las mediciones de reescritura de archivos con n-gram drafting alcanzan 56-77 tok/s, adecuado para herramientas de edicion estilo asistente en IDE con privacidad total.
- Procesamiento de prompts largos (12K-53K tokens): el prefill de 1.100-1.480 tok/s permite digerir documentos extensos, util para resumen de repositorios o contratos antes de generar respuestas.
- Servidor de chat local conversacional: llama-server con 2 slots a 64K de contexto ofrece 33-46 tok/s de escritura, suficiente para uso interactivo individual en windows/linux.
- Recall sobre documentos largos: la ventana de 64K con 6/6 en needle-in-a-haystack permite buscar datos en manuales extensos, aunque el autor advierte que el modelo puede negarse a revelar datos con ciertas formulaciones ("passphrase").
- Razonamiento por pasos con presupuesto controlado: el modo thinking con presupuesto de 4.096 tokens alcanza 85,6-88,9 % en tareas de codigo Python del benchmark del autor, util para depuracion automatica.
- Investigacion en cuantizacion y offload de MoE: el repositorio documenta mediciones controladas (interleaved runs) de K-quants vs IQ, con y sin parches de llama.cpp, como referencia reproducible para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor son de cuantizacion y velocidad en hardware concreto:

| Metrica | Original UD-IQ3_XXS | Este archivo | Diferencia |
|---|---|---|---|
| Perplejidad (16x512 tokens mixtos) | 2,970 | 2,997 | +0,9 % |
| Divergencia KL media | – | 0,044 | – |
| Mismo token top-1 | – | 92,9 % | – |
| Coding (30 tareas Python, thinking off) | 76,7 % | 78,9 % | +2,2 pts [IC 95 %: -11,1, +14,4] |
| Coding (30 tareas Python, thinking on 4.096) | 88,9 % | 85,6 % | -3,3 pts [IC 95 %: -11,1, +4,4] |
| Needle in a haystack (32K y 60K) | 6/6 | 6/6 | – |
| Decodificacion (`tg128`, 64K, RTX 4060 Laptop) | 27,9-28,9 tok/s | 32,8 tok/s | +16 % |
| Prefill 12K (64K, RTX 4060 Laptop) | 886-1.006 tok/s | 733-882 tok/s | -12 % |

Comparativa de configuraciones (llama.cpp b13598, 64K, 2 slots, misma maquina):

| Configuracion | Escritura | Edicion de codigo | Lectura 12K |
|---|---|---|---|
| b13598 stock + n-gram drafting | 33,4 tok/s | 64 tok/s | 1.200-1.330 tok/s |
| b13598 + parche de balanceo + n-gram | 36,0 tok/s | 77 tok/s | 1.190-1.480 tok/s |
| b13598 + balanceo + MTP 2 + n-gram | 46,2 tok/s | 77 tok/s | 1.130-1.470 tok/s |

## Requisitos de hardware

- VRAM: el autor ejecuta con 64K de contexto, `-fa on`, KV en q8_0 y `-np 1` en 8 GB de VRAM, variando `--n-cpu-moe` entre 31 y 37 para ajustar cuantos expertos quedan en GPU; con `--n-cpu-moe 36` y MTP se agota la VRAM en b13598.
- RAM del sistema: el archivo pesa 29,54 GB (27,51 GiB); el autor dispone de 24 GB DDR5-4800 y mantiene los expertos en RAM, por lo que se necesita del orden de 24-32 GB de RAM libre en funcion de los expertos offloadeados.
- GPUs probadas: RTX 4060 Laptop 8 GB, CUDA 12.9, i7-13650HX (6P+8E), Windows 11. No hay datos de A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con MoE offload a CPU; el modelo completo no cabe en una GPU de consumo sin offload.
- Despliegue: llama.cpp (b12973 y b13598 recomendados) y llama-server; el autor tambien menciona un parche propio de handoff GPU-CPU no upstream (no recomendado para produccion) y el parche de balanceo de CPU PR #34600, no fusionado aun.
- Latencia y throughput (RTX 4060 Laptop): escritura 33-46 tok/s; edicion de codigo 60-78 tok/s; lectura de 12K a 1.100-1.480 tok/s; con prompt de 53K y MTP: prefill 1.143 tok/s y escritura 43,2 tok/s consumiendo 7,4 GB de VRAM.
- Otros motores (vLLM, Ollama, TGI) no estan evaluados en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (nanashix74, GGUF K-quant experts) | 56,4B | 64K | GGUF, 29,54 GB | Apache-2.0 | Optimizado para `--n-cpu-moe` en llama.cpp |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ3_XXS | 56,4B | 64K | GGUF, 28,74 GB (2 fragmentos) | Apache-2.0 | Original; +16 % escritura a favor de este, mejor prefill ~12 % |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4B | 64K | safetensors (presumible) | Apache-2.0 | Pesos completos sin cuantizar; requiere mucha mas VRAM |

No se dispone de datos de otros modelos comparables de 35B-56B MoE en la informacion proporcionada para una comparativa de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluaciones formales de factualidad en la informacion disponible; el autor observa que el modelo puede negarse a revelar informacion encontrada en documentos largos con ciertas formulaciones ("secret passphrase"), lo que puede confundir pruebas de recall.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Idiomas: no se especifica lista de idiomas soportados; el autor indica "ingles principalmente" en el comportamiento observado.
- Prefill mas lento: la conversion a K-quants penaliza el prefill en torno al 12 % (12K tokens: 886-1.006 vs 733-882 tok/s), relevante si el caso de uso es RAG o procesamiento masivo de documentos.
- Dependencia de versiones: los mejores resultados (MTP a 64K, 1 GB menos de VRAM) requieren llama.cpp b13598; el parche de balanceo PR #34600 no esta fusionado y el parche de handoff GPU-CPU es una compilacion propia no upstream. No verificado para produccion.
- Restriccion de hardware: con `--n-cpu-moe 36` y MTP en GPU de 8 GB se agota la VRAM; no hay margen para aumentar el contexto mas alla de lo medido sin ajustar parametros.
- Cuantizacion de 3 bits: la perdida de calidad medida es minima (+0,9 % perplejidad, -3,3 pts en coding thinking on), pero no hay benchmarks de razonamiento profundo que confirmen la robustez en tareas complejas.
- Licencia Apache-2.0 permite uso comercial, pero la ficha del modelo cuantizado es un derivado de terceros y deberia verificarse la licencia del modelo base y de la fuente original (Unsloth) antes de uso comercial.
- No se ha evaluado en vLLM, Ollama ni TGI; el soporte de esas rutas es incierto.

## Enlaces

- Repositorio del modelo: https://huggingface.co/nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de balanceo de CPU para llama.cpp (no fusionado): https://github.com/ggml-org/llama.cpp/pull/34600
