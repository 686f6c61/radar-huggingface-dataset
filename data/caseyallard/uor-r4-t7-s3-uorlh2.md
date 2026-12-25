# caseyallard/uor-r4-t7-s3-uorlh2

## Resumen

UOR-R4 T7 Pure-S³ (`.uorlh2`) es un checkpoint experimental de arquitectura y velocidad publicado por el usuario caseyallard en Hugging Face. No es un modelo de lenguaje convencional en el sentido habitual: se trata de una arquitectura de armónicos esféricos multi-nivel `S³` con computación puramente entera, diseñada para demostrar un formato de servicio (`.uorlh2`) con una huella de memoria DRAM muy reducida (113,65 KiB/token en modo completo, 33,25 KiB/token en modo rápido) y ejecución en CPU multi-núcleo y en navegador mediante WASM SIMD128.

El propio autor lo etiqueta como "early Phase-A preview" y advierte explícitamente de que no es coherente ni comparable a modelos como Qwen4-35B. Fue entrenado con 200 millones de tokens de profesor y alcanza un `val_nll` de 2,6812 con 0/30 en coding pass@1. Su relevancia es fundamentalmente arquitectónica: prueba un formato de checkpoint entero (INT5) sin punto flotante ni softmax, con paridad exacta entre GPU, CPU y WASM.

El repositorio ocupa 0,1 GB e incluye el checkpoint `t7_tiled_int5.uorlh2` (74,77 MiB), un tokenizador BPE de 32.768 tokens y un fixture de paridad de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Armonicos esfericos multi-nivel S³ (L = 1 → 2 → 4 → 8 + Sobolev), MoE ultra-disperso SO(2) 2I×2I, memoria asociativa entera O(1) V11-F, readout CSR de 256 celdas, cabezas especulativas MTP-4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, pero no se indica el numero) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT5 (Tile4, one-pass tiling); sin punto flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.uorlh2` (checkpoint entero propio); tokenizador en JSON |

## Arquitectura y entrenamiento

La arquitectura combina armónicos esféricos multi-nivel sobre `S³` con niveles `L = 1 → 2 → 4 → 8` más una componente Sobolev, un MoE ultra-disperso basado en `SO(2)` con estructura `2I×2I`, y tiling INT5 `Tile4` en una sola pasada. Incorpora una memoria asociativa entera `V11-F` de coste O(1), un bloque `Stage 3B` `R4-on-R4`, un readout `CSR` de 256 celdas y cabezas especulativas `MTP-4`. Un rasgo distintivo es la ausencia total de punto flotante y de softmax: el binario WASM SIMD128 tiene `fp_opcodes = 0`.

El entrenamiento se realizó sobre 200 millones de tokens de un modelo profesor (destilación), sin que la model card detalle composición del dataset ni si hubo RLHF o DPO. El resultado de validación es `val_nll = 2,6812`. El autor lo describe como una prueba de concepto de arquitectura y velocidad, no como un modelo listo para producción.

## Capacidades

- Generación de tokens en modo autoregresivo con cabezas especulativas MTP-4 (verificación de especulación con `SPEC_EQ_AR 0/64`).
- Ejecución puramente entera con paridad exacta entre GPU, CPU y navegador (`PARITY 0/32`).
- Inferencia en CPU multi-núcleo a alta velocidad: 5.466,5 tok/s en Ryzen 9 9950X (`W=12`) y 3.165,5 tok/s en Apple M1 (`W=4`) en modo `STAGE3A_G1`.
- Ejecución en navegador mediante WASM SIMD128 con `SharedArrayBuffer` multi-núcleo.
- Huella de memoria DRAM reducida: 113,65 KiB/token en modo `FULL` y 33,25 KiB/token en `STAGE3A_FAST`.
- Capacidad de generación de código: no demostrada (0/30 pass@1 en el checkpoint actual).
- Tool calling, agentes, visión, audio y multilingüismo: no disponible.

## Casos de uso

- Investigación en arquitecturas enteras: sirve como banco de pruebas para validar formatos de checkpoint sin punto flotante y sin softmax, comparando paridad numérica entre GPU, CPU y WASM.
- Despliegue en navegador: el formato `.uorlh2` con WASM SIMD128 permite cargar el modelo (74,77 MiB) en un navegador y ejecutarlo en CPU multi-núcleo mediante `SharedArrayBuffer`, útil para demos de inferencia local sin servidor.
- Inferencia en dispositivos con memoria muy limitada: la huella de 33,25 KiB/token en modo rápido lo hace apto para entornos embebidos o con presupuesto de DRAM restringido, siempre que no se requiera calidad lingüística.
- Evaluación de decodificación especulativa: las cabezas MTP-4 y la métrica `SPEC_EQ_AR 0/64` permiten estudiar técnicas de especulación en un entorno controlado y reproducible.
- Benchmarking de motores de inferencia: los datos de throughput en Ryzen 9 9950X y Apple M1 sirven como referencia para comparar motores (WASM, CPU nativa) en tareas de decodificación entera.
- Validación de tokenizadores BPE: el tokenizador de 32.768 tokens con `bos=32764` y `eos=32765` y el fixture de paridad permiten verificar pipelines de tokenización en distintos backends.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_nll | 2,6812 |
| Coding pass@1 | 0/30 |
| Paridad de tokens (GPU == CPU == WASM SIMD128) | 0/32 mismatch |
| Paridad de especulacion (SPEC_EQ_AR) | 0/64 |
| DRAM read/token (FULL) | 113,65 KiB |
| DRAM read/token (STAGE3A_FAST) | 33,25 KiB |
| Throughput Ryzen 9 9950X (W=12, STAGE3A_G1) | 5.466,5 tok/s |
| Throughput Apple M1 (W=4, STAGE3A_G1) | 3.165,5 tok/s |
| Throughput Apple M1 (W=4, FULL_G1) | 1.124,9 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 74,77 MiB en disco y la huella de DRAM es de 113,65 KiB/token (FULL) o 33,25 KiB/token (STAGE3A_FAST).
- GPU recomendadas: no disponible; el autor reporta paridad GPU == CPU == WASM SIMD128, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: no disponible; por tamaño (74,77 MiB) cabe en cualquier GPU moderna, pero no hay datos de rendimiento en GPU.
- Opciones de despliegue: motor WASM SIMD128 multi-núcleo con `SharedArrayBuffer` (integrado en UOR-R4 WebStudio); ejecución en CPU nativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.466,5 tok/s en Ryzen 9 9950X (`W=12`, `STAGE3A_G1`) y 3.165,5 tok/s en Apple M1 (`W=4`, `STAGE3A_G1`); 1.124,9 tok/s en M1 en modo `FULL_G1`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (arquitecturas enteras con armónicos esféricos y formato `.uorlh2`). El autor menciona Qwen4-35B únicamente para advertir de que este checkpoint no es comparable en inteligencia.

## Limitaciones y advertencias

- Calidad lingüística muy limitada: el propio autor advierte de que el modelo no es coherente y no es comparable a modelos de producción; `val_nll = 2,6812` y 0/30 en coding pass@1.
- Es un preview de Fase A entrenado con solo 200 millones de tokens; no debe usarse en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: alto por la baja calidad del checkpoint; no hay evaluación específica.
- Limitaciones de contexto e idioma: no disponible; no se indica longitud de contexto ni idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del modelo hace desaconsejable su despliegue en producción.
- Dependencia de un formato propietario (`.uorlh2`) y de un motor específico (WASM SIMD128 con `SharedArrayBuffer`), lo que limita la portabilidad a otros ecosistemas de inferencia.
- No hay datos de parámetros totales ni activos, lo que dificulta estimar coste computacional en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/caseyallard/uor-r4-t7-s3-uorlh2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
