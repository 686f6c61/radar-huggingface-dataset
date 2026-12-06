# batteryphil/Inkling-2-Mini-OO-48E-PRIME-Quant

## Resumen

Inkling-2-Mini-OO-48E-PRIME-Quant es una release cuantizada y podada de Inkling-2-Mini (Thinking Machines Lab, licencia Apache-2.0), empaquetada por el autor batteryphil para ejecutarse dentro de una maquina virtual QEMU de 4 GB como un "Operating Organism" en C99 freestanding. El modelo combina una arquitectura Mixture-of-Experts (MoE) con 24 capas, 48 expertos enrutados por capa y top-8 en cada token, y ha sido comprimido mediante la tecnica propietaria PRIME-Quant (cuantizacion de 2 bits con esquema P2_G32/P4_G32) y podado con REAP para retener solo los expertos mas relevantes de codigo y chat.

El problema que resuelve es concreto: permitir que un modelo de lenguaje especializado en codigo se ejecute en un entorno con restricciones severas de memoria (menos de 1,82 GiB de RAM para los pesos) sin perder calidad de forma catastrofica. Segun la model card, el podado puro a 24 expertos cruzaba un "acantilado" de rendimiento en codigo (3/8 en pass@1), mientras que mantener 48 expertos con un paginador LRU de expertos en disco logra preservar 7/8 (87,5%) de pass@1 ejecutable y un 99,40% de acuerdo Top-5 en tokens frente al modelo completo de 8,22 GiB.

La relevancia actual es de nicho pero tecnica: demuestra una via para desplegar modelos MoE en entornos embebidos, bare-metal o VMs de recursos muy limitados mediante paginacion de expertos en disco y kernels SIMD en C99, sin dependencia de frameworks de inferencia convencionales como PyTorch o vLLM en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), 24 capas, 48 expertos enrutados por capa, top-8 por token |
| Parametros totales | no disponible |
| Parametros activos | top-8 de 48 expertos por capa (no se especifica el numero absoluto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PRIME-Quant 2-bit (esquemas P2_G32 y P4_G32), F16 para gates y routers |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.primebin` (binario plano alineado a 64 bytes, cabecera `PQOO0001` con CRC32); no usa safetensors ni GGUF |
| Tamano del repo | 3,5 GB |
| Tamano en disco de pesos | 3.273,31 MB (3,197 GiB) |
| RAM del modelo en ejecucion | 1.858,98 MB (1,815 GiB) con configuracion por defecto (pin=16, lru=172) |
| Vocabulario | 49.152 tokens (podado desde 200.057) |
| Tensor count | 887 tensores |
| Modelo base | batteryphil/Inkling-2-Mini-PRIME-Quant (a su vez derivado de Inkling-2-Mini de Thinking Machines Lab) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 24 capas, 48 expertos enrutados por capa y seleccion top-8 por token. Los pesos no expertos (embeddings, lm_head, bloques de atencion, short_conv, gates de mensaje y routers) se almacenan de forma contigua al principio del fichero `.primebin` y se cuantizan con el esquema P4_G32, mientras que los expertos enrutados se cuantizan con P2_G32 y se ordenan por relevancia REAP dentro de cada capa. El modelo base Inkling-2-Mini procede de Thinking Machines Lab y se distribuye bajo Apache-2.0; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado y la ejecucion: PRIME-Quant aplica cuantizacion de 2 bits con grupos de 32 elementos y kernels SIMD especificos (`pq_quant_x_q8_g32`, `pq_gemv_p2_g32_q8`, `pq_gemv_p4_g32_q8`) con soporte para AVX-512BW, AVX2, ARM NEON y fallback escalar. El paginador de expertos (`pqoo_paged_t`) implementa una cache LRU de slab estatico sin `malloc`, con 16 expertos fijados por capa (384 slots, 910,4 MB) y 172 slots dinamicos (409,0 MB) que se sirven desde disco mediante `pread` o `virtio-blk` con latencias de milisegundos o sub-milisegundos. El arranque completo del modelo medido en un Xeon Gold 6136 es de 731,6 ms.

## Capacidades

- Generacion de texto y codigo: el modelo esta especializado en codigo (tag `coding`), con pass@1 ejecutable del 87,5% segun la model card.
- Razonamiento conversacional: incluye expertos de chat y codigo (Chat+Code REAP experts) y plantilla de chat (`chat_template.jinja`).
- Inferencia bare-metal: se ejecuta sin sistema operativo convencional mediante un loader C99 freestanding que solo requiere `<stddef.h>`, `<stdint.h>` y `<string.h>`.
- Ejecucion en VM QEMU de 4 GB: disenado explicitamente para un presupuesto de RAM de 4.096 MB con 2.185 GiB libres para kernel, drivers, stack, activaciones y KV cache.
- SIMD portable: kernels optimizados para AVX-512BW, AVX2, ARM NEON y escalar.
- Paginacion de expertos en disco: soporta servir expertos "frios" desde almacenamiento con cache LRU y pinning configurable.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision / audio: no disponible (el pipeline tag es `text-generation`, aunque el tag de HF incluye `image-text-to-text` sin documentacion adicional).

## Casos de uso

- Despliegue en entornos embebidos o bare-metal: el modelo se integra mediante un unico callback de lectura de bloque (`pqoo_read_fn`) que puede envolver un driver `virtio-blk` o `pread`, lo que permite ejecutarlo sobre un kernel propio o un "Operating Organism" sin sistema operativo generalista. Es adecuado porque el loader no usa `malloc` y cabe en 1,815 GiB de RAM.
- Asistente de codigo en VM de 4 GB: dentro de una QEMU con 4 GB, el modelo deja 2,185 GiB libres para el resto del sistema, lo que permite mantener un asistente de codigo con contexto y KV cache sin superar el presupuesto de memoria.
- Investigacion en cuantizacion extrema: sirve como banco de pruebas para estudiar el impacto de la cuantizacion a 2 bits (P2_G32) y del podado REAP sobre la calidad de generacion de codigo, comparando contra el modelo completo de 8,22 GiB.
- Sistemas con almacenamiento rapido y RAM escasa: la paginacion LRU de expertos desde disco (con `cache=writeback` en virtio-blk) permite ejecutar el modelo en hardware donde los pesos no caben enteros en RAM, a costa de latencia variable en expertos "frios".
- Educacion y demos de arquitecturas MoE: el formato `.primebin` plano y el loader C99 documentado facilitan explicar y experimentar con enrutamiento top-8, pinning de expertos y caches LRU sin depender de PyTorch.
- Integracion en pipelines de CI/CD para generacion de codigo: si se valida el rendimiento en el entorno objetivo, el modelo puede generar parches o tests en un runner con recursos limitados, aunque la ausencia de datos sobre tool calling limita su uso como agente autonomo.
- Prototipado de "operating organisms": el modelo se presenta como componente de un sistema operativo experimental en C99, util para investigacion sobre IA integrada a nivel de kernel.

## Benchmarks y rendimiento

Los datos disponibles en la model card son parciales y se refieren a metricas internas de fidelidad y de ejecucion, no a benchmarks academicos estandar.

| Metrica | Resultado | Contexto |
|---|---|---|
| Coding pass@1 ejecutable | 7/8 (87,5%) | vs modelo completo de 8,22 GiB |
| Top-5 token agreement | 99,40% | vs modelo completo de 8,22 GiB |
| RAM total del modelo | 1.858,98 MB (1,815 GiB) | config pin=16, lru=172 |
| RAM libre en VM de 4 GB | ~2.237 MB (~2,185 GiB) | para OS + KV cache |
| Tamano en disco | 3.273,31 MB (3,197 GiB) | fichero `.primebin` |
| Tiempo de arranque | 731,6 ms | Xeon Gold 6136 |
| Latencia `pread` experto frio | 1,153 ms | cold_e=40, lru_hits=1, misses=1 |
| GEMV P2_G32 Expert [2304x2304] | 0,144 ms | Xeon Gold 6136 |
| GEMV P4_G32 O_proj [2304x3072] | 0,325 ms | Xeon Gold 6136 |
| Embedding norm | 47,87337 | verificacion de carga |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1.815 GiB de RAM para los pesos con la configuracion por defecto (pin=16, lru=172); 1,52 GiB con pin=12, lru=128; 3,20 GiB si se cargan todos los expertos en RAM (pin=48, lru=0 o `mmap` completo).
- RAM total del sistema: el caso de uso declarado es una VM QEMU con 4.096 MB, dejando ~2,185 GiB para el resto del sistema. Con 6 GB o mas se puede cargar el modelo completo en RAM.
- GPU recomendadas: no se documenta uso de GPU; la ejecucion de referencia es en CPU (Xeon Gold 6136) y en una RX 9060 XT segun `eval_summary.json` (no se detallan resultados).
- Cabe en GPU consumer: no disponible; el diseno es para CPU bare-metal y VM QEMU, no para inferencia en GPU convencional.
- Opciones de despliegue: loader C99 freestanding propio (`c99/inkling2_oo_loader.h`), QEMU con `virtio-blk` y KVM, y compilacion con `gcc -O3 -march=native -std=c99`. No se soportan vLLM, llama.cpp, Ollama ni TGI porque el formato `.primebin` es propietario.
- Aceleracion SIMD: AVX-512BW, AVX2, ARM NEON y fallback escalar.
- Latencia y throughput: latencias de GEMV de 0,144 ms y 0,325 ms por operacion en Xeon Gold 6136; latencia de paginacion de expertos frios de 1,153 ms por `pread`. No se proporciona throughput agregado (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-OO-48E-PRIME-Quant | MoE 24 capas, 48 expertos, top-8 | no disponible | `.primebin` 2-bit | Apache-2.0 | 1,815 GiB RAM, pass@1 87,5% vs base |
| Inkling-2-Mini-PRIME-Quant (modelo base) | MoE equivalente | no disponible | PRIME-Quant | Apache-2.0 | Referencia de cuantizacion, sin podado OO |
| Inkling-2-Mini (original, Thinking Machines Lab) | MoE, 8,22 GiB | no disponible | safetensors/transformers | Apache-2.0 | Modelo completo de referencia, 100% pass@1 |
| Modelos MoE de codigo comparables (p. ej. DeepSeek-Coder, Qwen-Coder) | no disponible en la informacion | no disponible | safetensors/GGUF | varía | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks estandar para establecer una comparativa cuantitativa con alternativas de la misma categoria; la comparacion disponible se limita a las variantes del propio Inkling-2-Mini.

## Limitaciones y advertencias

- Formato propietario: los pesos en `.primebin` no son compatibles con transformers, vLLM, llama.cpp ni Ollama en tiempo de ejecucion, a pesar del tag `transformers` y `endpoints_compatible`; se requiere el loader C99 incluido.
- Calidad reducida respecto al modelo completo: el pass@1 ejecutable baja al 87,5% y el acuerdo Top-5 al 99,40%, lo que implica un 12,5% de fallos adicionales en tareas de codigo frente al modelo de 8,22 GiB.
- Cuantizacion agresiva a 2 bits: el esquema P2_G32 puede degradar tareas de razonamiento y matematicas no medidas en la model card.
- Vocabulario podado: se reduce de 200.057 a 49.152 tokens, lo que puede afectar a la cobertura linguistica y a la tokenizacion de textos con caracteres poco frecuentes; los idiomas soportados no estan documentados.
- Dependencia de almacenamiento: los expertos frios se sirven desde disco; un almacenamiento lento degrada la latencia de forma significativa (1,153 ms por `pread` en el hardware de referencia).
- Sin datos de sesgos, alucinacion ni evaluaciones de seguridad: la model card no documenta sesgos conocidos, tasas de alucinacion ni pruebas de red teaming.
- Proyecto de autor individual: el modelo lo publica `batteryphil` con 0 descargas y 0 likes en el momento de la consulta; no hay garantias de mantenimiento ni soporte.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-06, lo que debe tratarse con cautela respecto a la madurez y validacion externa del artefacto.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el modelo base Inkling-2-Mini debe verificarse tambien bajo Apache-2.0 y las dependencias del loader C99 no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/Inkling-2-Mini-OO-48E-PRIME-Quant
- Modelo base: https://huggingface.co/batteryphil/Inkling-2-Mini-PRIME-Quant
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Thinking Machines Lab (origen del modelo Inkling-2-Mini): no disponible
- Paper o blog de PRIME-Quant: no disponible
- Repositorio del loader C99: incluido en el propio repo de Hugging Face (`c99/inkling2_oo_loader.h`, `c99/prime_simd_cpu.h`, `c99/test_oo_loader.c`)
- Resultados de benchmark: `eval_summary.json` dentro del repositorio de Hugging Face
