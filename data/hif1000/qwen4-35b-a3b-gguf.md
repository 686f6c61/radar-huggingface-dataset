# hif1000/qwen4-35b-a3b-gguf

## Resumen

`hif1000/qwen4-35b-a3b-gguf` es un repositorio de cuantizaciones GGUF en formato Shifter del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) del que no se publican más detalles arquitectónicos en la model card. Lo desarrolla el usuario hif1000 como derivado cuantizado del modelo base de Qwen y resuelve el problema de desplegar un modelo de 35B parámetros totales (3B activos, a juzgar por la convención de nombre "35B-A3B") en una única GPU NVIDIA, reduciendo el peso efectivo a entre 15,13 GiB y 35,26 GiB según la variante, sin incluir la tabla Engram.

El interés actual reside en que las cuantizaciones Shifter igualan o superan en fidelidad a las de Unsloth en el mismo tamaño: por ejemplo, `SQ3_K_XL` logra una KL de 0,06351 frente a 0,06989 en `UD-Q3_K_XL`, y `SQ4_K_XL` alcanza 92,102% de coincidencia top-1 frente a 91,329%. Además, cada archivo incorpora pesos borrador MTP y una lista corta de propuestas para decodificación especulativa, lo que reduce la latencia de generación. La licencia es Apache 2.0 y el modelo está pensado para inferencia de texto con la herramienta Shifter, no con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); el repositorio no detalla capas ni atención, aunque la model card menciona pesos MTP, tabla Engram y pesos de visión |
| Parametros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B); no se publica el desglose oficial en la información disponible |
| Parametros activos | 3B (según la convención A3B del nombre); no se publica el número exacto de expertos ni top-k |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Shifter: `SQ2_K_XL`, `SQ3_K_XL`, `SQ4_K_S`, además de variantes `SQ4_K_XL`, `SQ5_K_XL`, `SQ6_K_XL` y `SQ8`; borradores especulativos DBlaze-V4 y RadixArk en `SQ4` y `SQ8` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Shifter); carga mediante Shifter, no compatible todavía con llama.cpp estándar |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del base `Qwen/Qwen4-35B-A3B`: no se indican número de capas, dimensión oculta, número de expertos, top-k ni mecanismo de atención. Lo único que se deduce de los metadatos y de la documentación de las cuantizaciones es que es un modelo MoE de 35B parámetros totales con 3B activos, con pesos MTP (multi-token prediction) susceptibles de usarse como borradores especulativos y una tabla Engram que se mantiene en RAM de host o en disco en lugar de cargarse en VRAM.

Las cuantizaciones Shifter se construyeron usando como asignación inicial las decisiones de cuantización por tensor de Unsloth (mapeando `Qx` a `SQx` e `IQx` a `SIQx`) y ajustando los pesos en esos formatos. El proceso de calibración empleó prompts de las trazas EXL3 de ExLlamaV3. Según el autor, Shifter reconstruye operandos enteros para hacer prefilling rápido mediante operaciones nativas de matriz en GPU. La calidad de las variantes se evalúa con las primeras 100 ventanas de test de WikiText-2, midiendo KL y coincidencia top-1 contra BF16. No se proporcionan datos de entrenamiento del modelo base, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional de tipo chat.
- Razonamiento de múltiples pasos (soporte no demostrado con datos específicos en la model card, pero esperable en un MoE tipo Qwen; consignado como no disponible con detalle).
- Generación de código y matemáticas (no disponible detalle específico).
- Tool calling y function calling: no disponible en la información proporcionada.
- Uso en agentes: no disponible; se recomienda verificar la model card del base Qwen/Qwen4-35B-A3B.
- Capacidades multilingües: no disponible; el repositorio no listas idiomas.
- Decodificación especulativa con pesos MTP y lista corta de propuestas, opcional, para reducir latencia.
- Posible soporte de visión al mencionar el autor pesos de visión en el modelo base (no se aportan más datos).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Atención al cliente multilingüe: desplegar `SQ4_K_XL` en una GPU de 24 GiB permite un chat con contexto largo siempre que la KV cache quepa en el presupuesto; la cuantización reduce el peso a 23,03 GiB sin Engram, útil para cargar el modelo junto a la cache en un solo equipo.
- Generación de código y razonamiento en entornos con presupuesto de VRAM limitado: `SQ3_K_XL` (18,26 GiB) deja más margen para la KV cache y el workspace en tarjetas de 24 GiB, manteniendo una fidelidad top-1 del 89,93% respecto a BF16.
- Servicios de inferencia interactiva de baja latencia: cargar los archivos de borrador DBlaze-V4 o RadixArk en `SQ4` o `SQ8` y usar decodificación especulativa con las propuestas incluidas en cada archivo, que reduce el número de pasos de modelo grande cuando el borrador acierta tokens.
- Agentes y pipelines que requieren varias llamadas por turno: el bajo tamaño del peso efectivo permite mantener el modelo residente y reutilizar el proceso Shifter con `--ram-limit-gib 24` para limitar el uso de memoria de host.
- Despliegue en una estación de trabajo con 24 GiB de GPU y 32-64 GiB de RAM: la tabla Engram puede residir en disco mediante `--engram-backing file`, haciendo viable `SQ4_K_S` (34,70 GiB de descarga, 21,29 GiB sin Engram) en una RTX 4090 con offload de parte de los pesos.
- Evaluación comparativa de cuantizaciones en un blog o banco de pruebas interno: el repositorio publica KL y top-1 para siete variantes frente a BF16 y su equivalente Unsloth, lo que facilita comparar fidelidad frente a tamaño sin entrenar nada.
- Experimentación con decodificación especulativa: los borradores DBlaze-V4 y DFlash2 de RadixArk cuantizados permiten medir el impacto de un borrador afinado sobre Qwen4-35B-A3B y replicar la comparativa de latencia.

## Benchmarks y rendimiento

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni similares. Sí publica métricas de fidelidad de las cuantizaciones frente al modelo BF16 sobre las primeras 100 ventanas de WikiText-2:

| Variante | Tamano Shifter excl. Engram | KL (vs BF16) | Top-1 | Equivalente Unsloth | Tamano Unsloth excl. Engram | KL Unsloth | Top-1 Unsloth |
|---|---:|---:|---:|---|---:|---:|---:|
| SQ2_K_XL | 15,13 GiB | 0,09928 | 87,68% | UD-Q2_K_XL | 15,05 GiB | 0,11789 | 86,02% |
| SQ3_K_XL | 18,26 GiB | 0,06351 | 89,93% | UD-Q3_K_XL | 18,03 GiB | 0,06989 | 89,37% |
| SQ4_K_S | 21,29 GiB | 0,04630 | 91,28% | UD-Q4_K_S | 21,10 GiB | 0,05627 | 90,46% |
| SQ4_K_XL | 23,03 GiB | 0,038427 | 92,102% | UD-Q4_K_XL | 23,02 GiB | 0,046872 | 91,329% |
| SQ5_K_XL | 25,98 GiB | 0,028033 | 93,471% | UD-Q5_K_XL | 25,93 GiB | 0,034823 | 92,682% |
| SQ6_K_XL | 28,22 GiB | 0,025145 | 93,800% | UD-Q6_K_XL | 28,36 GiB | 0,031116 | 93,020% |
| SQ8 | 35,26 GiB | 0,021738 | 94,243% | Q8_0 | 35,61 GiB | 0,029312 | 93,176% |

En todas las variantes comparadas, Shifter obtiene KL más baja y mayor coincidencia top-1 que la cuantización Unsloth del mismo tamaño aproximado. No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- Tamaño de descarga GGUF por variante: entre 26,15 GiB (`SQ2_K_XL`) y 54,63 GiB (`SQ8`), de los cuales la tabla Engram ocupa entre 11,03 GiB y 19,37 GiB y puede permanecer en RAM de host o en disco.
- Peso en VRAM excluyendo Engram: 15,13 GiB (`SQ2_K_XL`) a 35,26 GiB (`SQ8`). A eso hay que sumar KV cache y workspace, que no se detallan.
- GPU recomendadas: para `SQ2_K_XL`, `SQ3_K_XL` y `SQ4_K_S` son razonables tarjetas de 24 GiB como RTX 4090 o L40S (siempre ajustando el offload de RAM). Para `SQ4_K_XL` y `SQ5_K_XL`, 24-32 GiB. `SQ6_K_XL`, `SQ8` y modelos con contexto largo requieren A100 40/80 GiB o H100 80 GiB.
- Compatibilidad con GPU de consumo: sí, al menos `SQ2_K_XL` y `SQ3_K_XL` caben en una RTX 4090 de 24 GiB dejando margen para KV cache y workspace; tiempos de prefill se beneficiarán del backend Shifter.
- Motores de despliegue: Shifter (obligatorio; `pip install shifter-launcher` y `shifter serve ...`). llama.cpp estándar no soporta todavía estos archivos. Se desconoce soporte en vLLM, TGI u Ollama.
- Parámetros habituales de ejecución: `--ram-limit-gib 24` para limitar la RAM gestionada por el motor y `--engram-backing file` para leer Engram desde disco.
- Latencia y throughput: no se publican. El principal coste de prefill se acelera con las operaciones matriciales nativas de GPU descritas por Shifter y la decodificación se puede acelerar con los borradores especulativos incluidos.
- Tamaño del repositorio: 521,9 GB en total, lo que incluye todas las variantes y borradores; al descargar, seleccionar un único archivo.

## Comparativa con modelos similares

| Modelo / variante | Parametros totales / activos | Contexto | Fidelidad KL vs BF16 | Tamano (excl. Engram) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen4-35B-A3B Shifter `SQ4_K_XL` (este repo) | 35B / 3B (según nombre) | no disponible | 0,038427 | 23,03 GiB | Apache 2.0 | Hugging Face, requiere Shifter |
| Qwen4-35B-A3B Unsloth `UD-Q4_K_XL` | 35B / 3B (según nombre) | no disponible | 0,046872 | 23,02 GiB | Apache 2.0 (según repo base) | Hugging Face, llama.cpp |
| Qwen4-35B-A3B Shifter `SQ3_K_XL` | 35B / 3B (según nombre) | no disponible | 0,06351 | 18,26 GiB | Apache 2.0 | Hugging Face, requiere Shifter |
| Qwen4-35B-A3B Unsloth `UD-Q3_K_XL` | 35B / 3B (según nombre) | no disponible | 0,06989 | 18,03 GiB | Apache 2.0 (según repo base) | Hugging Face, llama.cpp |

No se dispone de comparativas directas con otros modelos de 30-40B MoE (por ejemplo de la familia Qwen o Mistral) en la información proporcionada, solo con las cuantizaciones Unsloth del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos GGUF usan un formato Shifter que llama.cpp estándar no puede cargar todavía. El despliegue depende de una herramienta concreta y de la versión con soporte Qwen4 GGUF.
- El tamaño de 35B parámetros totales proviene del nombre del modelo; los metadatos advierten que el recuento de parámetros no está verificado y no se debe inferir de él el tamaño de los pesos en VRAM.
- La tabla Engram (11,03-19,37 GiB) se mantiene fuera de VRAM (RAM o disco). Si no se configura `--engram-backing file` y no cabe en RAM, el motor podría fallar o degradar el rendimiento.
- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), solo fidelidad respecto a BF16 en WikiText-2. La fidelidad de la cuantización no garantiza capacidades equivalentes en tareas abiertas.
- Idiomas y contexto real no están documentados; usar en producción exige validar el comportamiento multilingüe y las longitudes máximas empíricas.
- Riesgo de alucinación no cuantificado: no hay estudios de seguridad en la información disponible.
- Los borradores especulativos DBlaze-V4 y RadixArk son pesos modificados con derechos propios (Copyright 2026 Niluthon y RadixArk) distribuidos bajo Apache 2.0; revisar la atribución y los archivos `LICENSE-*` antes de redistribuir.
- La calidad de cuantización se ha evaluado sobre las primeras 100 ventanas de WikiText-2; las veces que se supere ese dominio no hay garantías de mantener el orden de magnitud de las KL publicadas.
- Avatares de sesgo: no disponibles; el modelo base Qwen no detalla su composición de datos, por lo que no se puede evaluar sesgo o toxicidad a partir de esta model card.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/hif1000/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Shifter: https://github.com/yufenghuang/shifter
- Artículo Shifter Quantization: https://arxiv.org/abs/2611.33080
- Borrador DBlaze-V4: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-DBlaze-V4
- Borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantizaciones Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tazas EXL3 de ExLlamaV3 usadas en calibración: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
