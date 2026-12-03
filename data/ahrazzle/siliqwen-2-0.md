# ahrazzle/SiliQwen-2.0

## Resumen

SiliQwen 2.0 es un modelo de generación de texto derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el autor ahrazzle bajo el sello Moissanite Labs / Foundation-0. No se trata de un modelo entrenado desde cero, sino de una compilación cuantizada y un motor de inferencia bare-metal escrito en C++20 y CUDA para arquitecturas `sm_86` (Ampere). El repositorio empaqueta los pesos del modelo base en un formato propietario `.slqw` con cuantización de celosía, junto con kernels CUDA optimizados que evitan el derrame de registros.

La propuesta técnica se centra en tres ejes: una cuantización de 4 bits con transformada de Hadamard de Sloane (`Had.16.3`) y realimentación de error basada en la gramiana de activaciones (`U-1`), una protección de bits de capa `L0`/`L27` en `MXFP8` (`8.25 bpw`), y un motor de decodificación de 49 kernels con gráficos CUDA. Según la model card, esto eleva el SQNR medio de salida a `44.055 dB` a `4.500 bpw` y alcanza `203.89 tok/s` en `B=1` y `1,430.17 tok/s` en `B=16` sobre hardware Ampere.

El modelo es relevante para quienes investigan cuantización extrema, motores de inferencia de bajo nivel y tolerancia a fallos en memoria (SECDED, rollback DED) aplicados a LLM pequeños. El tamaño del repositorio es de 0.9 GB y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas, embeddings atados, vocabulario 151.936 |
| Parametros totales | 1.5B (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens en configuracion `B=1` (arena estatica de 128K); `B=16 @ 8K` |
| Tipos de cuantizacion | `4.500 bpw` `U-1` en `L1..L26` y `lm_head_g32`; `8.25 bpw` `MXFP8` (`E4M3FN` + `UE8M0`) en `L0`/`L27`; payload de archivo `4.7304 bpw` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B-Instruct) |
| Formato de pesos | `.slqw` (archivo propietario de 912.714.688 B), con cabecera CRC-32 y paridad `Hamming(72, 64)` inline |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 28 capas con embeddings atados y vocabulario de 151.936 tokens. Sobre esa arquitectura, SiliQwen 2.0 no reentrena el modelo: aplica una rotacion ortogonal en bloques de 16 elementos mediante la base de Hadamard de Sloane `Had.16.3` (`0.25 * H_{16,3}`, `rot_mode = 1`) y cuantiza a nibbles de complemento a dos de 4 bits con escala `FP16`, resultando en `4.500 bpw` de payload de cable. Las capas interiores `L1..L26` y la cabeza de salida atada (`lm_head_g32`, 183 operadores lineales, 45.312.000 grupos con `g=32`) usan esta ruta `U-1` con realimentacion de error de Cholesky sobre la gramiana de activaciones, con proporcion `(0.9297, 0.0703)`. Las capas de borde `L0` y `L27` (14 operadores lineales, 2.924.544 grupos) se protegen en `MXFP8` (`E4M3FN` + `UE8M0`) a `8.25 bpw` para mitigar valores atipicos.

El motor de inferencia es un binario C++20/CUDA `sm_86` con 49 kernels que fusionan GEMV `int32_t` de 3 limbs radix-128 `dp4a22` para `B=1` y GEMM de Tensor Core `mma.sync.aligned.m16n8k16` con split `FP16` para `B=16`, junto con decodificacion de nibbles de 14 bits y dequantizacion `MXFP8`. Todos los kernels estan limitados a `<= 48` registros, con `0 B` de pila, `0 B` de memoria local y `0 B` de derrame, verificado con `compute-sanitizer --tool memcheck` sin errores. La integridad se cubre con `Hamming(72, 64)` SECDED inline, rollback DED para `(B, t)` arbitrario y verificacion `Murmur3-fmix32` `IRIS` con cobertura del 100%. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento, tokens vistos, RLHF o DPO del modelo base mas alla de su procedencia Qwen2.5.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento de multiples pasos y respuesta a instrucciones del modelo base.
- Generacion de codigo y matematicas basicas (el modelo base esta evaluado en GSM8K en la model card de SiliQwen para medir degradacion por cuantizacion).
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card de SiliQwen).
- Capacidades multilingues limitadas al ingles segun el campo `language` del repositorio.
- Decodificacion de alto rendimiento con graficos CUDA y atencion a contextos largos (hasta 128K en `B=1`).
- Tolerancia a fallos de memoria: correccion SECDED y rollback DED en pesos y estados KV.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion en cuantizacion extrema: el modelo sirve como banco de pruebas reproducible para comparar `U-1` a `4.500 bpw` frente a `Block-H4` y `Had.16.3`, con metricas de SQNR y NLL documentadas.
- Inferencia de baja latencia en GPU de consumo Ampere: con `203.89 tok/s` en `B=1`, es adecuado para asistentes interactivos en una unica RTX con arquitectura `sm_86`.
- Despliegue por lotes en servidores Ampere: los `1,430.17 tok/s` en `B=16` y `17.775 tok/J` permiten servir cargas de generacion moderadas con buena eficiencia energetica.
- Procesamiento de documentos largos: la arena estatica de 128K tokens en `B=1` habilita resumen y extraccion sobre entradas extensas sin reasignacion dinamica de VRAM.
- Sistemas con requisitos de integridad de memoria: la paridad `Hamming(72, 64)` SECDED y el rollback DED resultan utiles en entornos donde los errores de bit en VRAM deben detectarse y corregirse.
- Educacion y divulgacion tecnica: el codigo y la documentacion del motor de 49 kernels sirven como referencia para estudiar GEMV `dp4a22`, GEMM de Tensor Core y graficos CUDA.
- Prototipado de agentes conversacionales en ingles: el modelo base soporta instrucciones y conversacion multi-turno, y el motor mantiene el estado KV en una arena pre-dimensionada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SQNR medio de salida (`4.500 bpw`, `U-1`) | `44.055 dB` |
| Mejora SQNR vs. `Block-H4` | `+4.893 dB` (28/28 capas positivas, `p = 0.00025`) |
| Mejora SQNR vs. `Had.16.3` | `+4.778 dB` |
| NLL en GSM8K (cuantizado) | `1.3276` |
| NLL en GSM8K (BF16 denso) | `1.3222` |
| NLL en GSM8K (`SiliQwen 1.0`) | `1.4623` |
| Degradacion NLL GSM8K eliminada | `96.1%` |
| Throughput `B=1`, `t=128` | `203.89 tok/s` (`4.905 ms/tok`) |
| Throughput `B=1`, `t=1024` | `187.01 tok/s` |
| Throughput `B=16`, `t=128` | `1,430.17 tok/s` (`11.187 ms`) |
| Eficiencia energetica `B=1` | `0.3550 J/tok` @ `71.46 W` |
| Eficiencia energetica `B=16` | `0.0563 J/tok` (`17.775 tok/J`) @ `79.93 W` |
| NLL held-out CUDA (`16 x 64`) | `3.0808` (vs. `3.0852` PyTorch `.slqw`, `|dNLL| = 0.0044`) |
| Coseno `B=1` (64 tokens) | `0.999972` |
| Coseno `B=16` | `0.999971` |
| Coseno vs. BF16 denso | `0.994237` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible; las cifras anteriores son metricas de fidelidad numerica y rendimiento del motor.

## Requisitos de hardware

- VRAM estimada: arena estatica de `4,584.44 MiB` de layout y `4,986.06 MiB` en `cudaMemGetInfo` para `B=1 @ 128K` y `B=16 @ 8K`; presupuesto de `5,939.20 MiB`. La configuracion `B=16 @ 128K` (`58,344.44 MiB`) se rechaza de forma fail-closed.
- GPU recomendadas: arquitectura Ampere `sm_86` (RTX 30xx, A10, A40, A100). El motor esta compilado especificamente para `sm_86`; no se documenta soporte para Ada, Hopper ni otras arquitecturas.
- Cabe en GPU de consumo: si, en tarjetas Ampere con al menos 6 GB de VRAM para `B=1 @ 128K` segun el presupuesto declarado.
- Opciones de despliegue: binario standalone C++20/CUDA, objeto `.o` y biblioteca compartida `.so` del proyecto `Moissanite-Labs/siliqwen`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `4.905 ms/token` en `B=1, t=128`; `11.187 ms` por paso en `B=16, t=128`; sin crecimiento dinamico de VRAM en 1.000 pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen 2.0 | 1.5B | 128K (`B=1`) | `4.500 bpw` `U-1` + `MXFP8` | Apache 2.0 | Hugging Face, GitHub |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun model card de Qwen) | BF16 | Apache 2.0 | Hugging Face |
| SiliQwen 1.0 | 1.5B | no disponible | `4.500 bpw` `Block-H4` | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos de cuantizacion de 1.5B con motores bare-metal comparables. Frente a Qwen2.5-1.5B-Instruct en BF16, SiliQwen 2.0 reduce el peso a `4.7304 bpw` de archivo y anade tolerancia a fallos, a costa de requerir hardware `sm_86` y un runtime propietario.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language` del repositorio; no se garantiza calidad en castellano ni en otros idiomas.
- El motor esta compilado exclusivamente para `sm_86`; no funciona en GPU no Ampere ni en CPU sin recompilacion.
- El formato `.slqw` y la libreria `custom-cuda` no son compatibles con el ecosistema estandar de Hugging Face (transformers, vLLM, llama.cpp); la integracion requiere el runtime propio.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base; se heredan los riesgos de Qwen2.5-1.5B-Instruct.
- El modelo base es de 1.5B parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el binario CUDA ni sobre la correccion de los mecanismos SECDED/DED en produccion.
- El repositorio tiene 153 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.
- La fecha de creacion indicada (`2026-11-28`) es posterior a la fecha actual; conviene verificar la procedencia y vigencia del repositorio antes de usarlo en produccion.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval) para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-2.0
- Coleccion SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- GitHub del proyecto: https://github.com/Moissanite-Labs/siliqwen
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version anterior: https://huggingface.co/ahrazzle/SiliQwen-1.0
