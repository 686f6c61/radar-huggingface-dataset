# Aitherium/AitherZeal-35B-Engineer-v1-Mixed

## Resumen

AitherZeal-35B-Engineer-v1-Mixed es una cuantizacion de precision mixta en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, desarrollada por Aitherium. Se trata de una variante orientada a generacion de codigo que combina capas en Q4_K con capas en PTQ1_0 ternario (1,75 bpw con Hadamard-512), logrando un peso efectivo de 3,217 bpw para el bloque MoE y un total de 14,31 GiB en GPU. El modelo se distribuye junto con un LoRA de tool-reach denominado mfl08-v2 y una version body-only para compartir tablas de embeddings externas.

El modelo resuelve el problema de ejecutar un MoE de 35B parametros en GPUs de consumo de 24-32 GB (RTX 5090) o en estaciones de memoria unificada (DGX Spark GB10), manteniendo una calidad de codigo superior a las variantes de menor precision de la misma familia. Segun la model card, alcanza un 75,42% en el benchmark propietario AitherBench de 345 tareas, con 56,58 tok/s y 99,2 ms de TTFT en DGX Spark a batch=1.

La relevancia actual radica en que demuestra una estrategia de cuantizacion selectiva: promueve las 40 capas ffn_down_exps y las 12 capas criticas de gate/up (L00-L03 y L32-L39) a Q4_K, mientras mantiene las 28 capas intermedias en PTQ1_0, equilibrando precision y huella de memoria para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, PTQ1_0 (ternario, 1,75 bpw con Hadamard-512), Q5_0 (PLE embebido), Q8_0/BF16 (sidecars PLE opcionales) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (self-contained y body-only) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B, con 35B parametros totales y aproximadamente 3B activos por token. La cuantizacion aplicada es de precision mixta: las 40 capas ffn_down_exps y 12 capas gate/up (L00-L03 y L32-L39) se mantienen en Q4_K, mientras que las 28 capas intermedias se comprimen a PTQ1_0 ternario con transformada de Hadamard-512, resultando en 3,217 bpw efectivos para el bloque MoE. Los Per-Layer Embeddings (PLE) se almacenan en Q5_0 en RAM del host, con opcion de sidecars externos Q8_0 o BF16 mediante el flag --ple-file.

El repositorio incluye un LoRA denominado mfl08-v2 de tipo attn_norm_only no enrutado (100 pares: 10x4 QSA + 30x2 DeltaNet, 13,97M parametros entrenables, 0 expertos enrutados), descrito como Mini-Frontier-Lab (arXiv:2612.17333). Segun la model card, este LoRA aporta +2,24 puntos en AitherBench (6,2x MDE). No se dispone de informacion sobre el dataset de entrenamiento, tokens utilizados ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en tareas de programacion.
- Soporte de tool calling / function calling, reforzado por el LoRA mfl08-v2 de tool-reach.
- Capacidad de razonamiento multi-paso y uso en agentes (segun la orientacion del modelo a tareas de ingenieria).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se declaran capacidades de vision, audio ni modo thinking en la informacion disponible.
- Compatible con endpoints (tag endpoints_compatible) y con el runtime awzeal-d para carga de sidecars PLE.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletado y revision de codigo, aprovechando su cuantizacion Q4_K en capas criticas de codigo (L00-L03, L32-L39) que preservan precision en las fases tempranas y tardias del transformer.
- Asistente de programacion local en estacion de trabajo: con 14,31 GiB en GPU cabe en una RTX 5090 o en DGX Spark GB10, permitiendo un asistente de codigo sin dependencia de la nube a 56,58 tok/s.
- Tool calling y agentes automatizados: el LoRA mfl08-v2 de tool-reach (+2,24 puntos en AitherBench) lo hace adecuado para agentes que invocan funciones y APIs en entornos de desarrollo.
- Despliegue multi-modelo con PLE compartido: la variante body-only (14,32 GiB) permite compartir una tabla PLE Q8_0 o BF16 en disco entre varios troncos de 35B mediante --ple-file --ple-mode mmap, util en entornos con varios modelos servidos simultaneamente.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de precision mixta frente a variantes de menor precision (8,81 GiB, 5,49 GiB) de la misma familia para medir el impacto en calidad de codigo.
- Prototipado de investigacion en cuantizacion ternaria: el uso de PTQ1_0 con Hadamard-512 en capas intermedias lo convierte en un caso de estudio para investigar el equilibrio precision/memoria en MoE.
- Servicio de generacion de texto en ingles para documentacion tecnica y explicacion de codigo en entornos locales con GPU de 24-32 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 75,42% | Modelo completo; +2,24 pts con LoRA mfl08-v2 |
| AitherBench (65 items, k=16 Eq. 4) | 0,8894 | Dato de la variante v2.1 de la familia, no de este modelo |
| Throughput DGX Spark GB10 (batch=1) | 56,58 tok/s | TTFT 99,2 ms |
| Throughput RTX 5090 (variante v2) | 148-179 tok/s | Dato de la variante v2, no de este modelo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de AitherBench son de un benchmark propietario del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,31 GiB en GPU para los pesos del modelo (self-contained: 27,43 GiB totales incluyendo PLE Q5_0 en RAM del host; body-only: 14,32 GiB).
- GPU recomendadas: RTX 5090 (24-32 GB) para el modelo completo; DGX Spark GB10 (memoria unificada) con 56,58 tok/s a batch=1.
- Cabe en GPU de consumo: si, en RTX 5090 (24-32 GB) y en estaciones de memoria unificada; no cabe en GPUs de 12 GB sin reducir precision.
- Opciones de despliegue: runtime awzeal-d (con soporte --ple-file y --ple-mode mmap), GGUF compatible con llama.cpp y Ollama (formato estandar GGUF); endpoints compatibles segun tag endpoints_compatible.
- Latencia y throughput: 56,58 tok/s y 99,2 ms de TTFT en DGX Spark GB10 a batch=1; no se dispone de datos para RTX 5090 en este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Huella GPU | Contexto | AitherBench | Licencia |
|---|---|---|---|---|---|
| AitherZeal-35B-Engineer-v1-Mixed | 35B (3B activos) | 14,31 GiB | no disponible | 75,42% (345 tareas) | Apache-2.0 |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B (3B activos) | 8,81 GiB | 1M | 73,8% (345 tareas) | Apache-2.0 |
| AitherZeal-35B-v2-128E | 35B (3B activos) | 5,49 GiB | no disponible | 66,7% (228/345) | Apache-2.0 |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (3B activos) | 8,81 GiB | no disponible | 0,8894 (65 items) | Apache-2.0 |

Todas las alternativas comparten el mismo modelo base Qwen/Qwen4-35B-A3B y licencia Apache-2.0. La variante Engineer-v1-Mixed sacrifica huella de memoria (14,31 GiB frente a 8,81 GiB) a cambio de mayor precision en capas criticas de codigo y el mejor resultado en AitherBench de la familia 35B. La variante v2 ofrece contexto de 1M y vision, ausentes en Engineer-v1-Mixed segun la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: no se cuantifica; como modelo de generacion de texto en codigo, puede producir APIs o funciones inexistentes.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible (la variante v2 de la familia soporta 1M, pero no se confirma para este modelo).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado (tambien Apache-2.0 segun la model card).
- Caveats para produccion: los resultados de AitherBench son de un benchmark propietario del autor y no validados externamente; el recuento de parametros no esta verificado; el despliegue optimo depende del runtime awzeal-d para sidecars PLE, lo que puede limitar la portabilidad a otros motores GGUF; el LoRA mfl08-v2 es necesario para el +2,24 puntos reportado.
- La cuantizacion ternaria PTQ1_0 en capas intermedias puede degradar tareas fuera del dominio de codigo; no hay datos de evaluacion general.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2 Flagship: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante 128E: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE/blob/main/AitherZeal-35B-v2-128E-PTQ1_0-MoTE.gguf
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Paper Mini-Frontier-Lab: arXiv:2612.17333
- Variante WebGPU: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Variante 4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Flagship 552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
