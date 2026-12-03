# ahrazzle/SiliSphere-2.0

## Resumen

SiliSphere-2.0, también denominado HoloSphere-V6 15M, es un modelo de lenguaje de generación de texto desarrollado por el usuario ahrazzle dentro del ecosistema HoloSphere (repositorio Moissanite-Labs/holosphere). Se trata de un modelo entrenado desde cero, de arquitectura recurrente a nivel de byte, con 1.630.750 parámetros totales (etiquetado comercialmente como "15M"), dimensión oculta D=512, 16 cabezas y 6 capas. Su propuesta diferencial es operar con 0 bytes de caché KV y 0 bytes de tablas de embedding/unembedding en HBM, inyectando los bytes mediante vectores analíticos ortogonales.

El modelo incorpora una pila técnica poco habitual: inyección de bytes H_2 x (H_256 x bent4) con 260 vectores mutuamente ortogonales, cabeza Monarch-3 en memoria compartida por CTA, geometría SO(4) de dos lados (holonomía Cayley-SU(2) a la izquierda y rotor Clifford-Hopf a la derecha), cota de estabilidad MesaNet, enrutado residual cruzado 2-DCA con k=2 y corrección de errores SECDED Hamming(72,64) junto con capas Hamming extendidas A_16. Parte del stack requiere kernels CUDA personalizados para sm_86.

Es relevante ahora porque se publica como checkpoint de investigación con verificación parcial: cuatro de los cinco grupos preregistrados pasan (calidad retenida, QAT/ECC, geometría SO(4) y correcciones de kernels bare-metal), mientras que el grupo de throughput y VRAM pico de entrenamiento no alcanza sus objetivos. El autor lo declara explícitamente como Partial-Gate Research Checkpoint, con verificación que falla en modo cerrado salvo que se pase la bandera `--allow-partial-gates`. Está entrenado sobre 39,32M tokens de un corpus open source estrictamente disjunto a nivel de documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente a nivel de byte con geometria SO(4) de dos lados (Cayley-SU(2) + Clifford-Hopf), cota MesaNet, enrutado 2-DCA k=2 y ECC SECDED |
| Parametros totales | 1.630.750 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite declarado; evaluado con T=8192 y tail=1024 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo byte-level, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (artifact adicional `silisphere_v2_15m.slhs`) |
| Dimension oculta (D) | 512 |
| Cabezas (H) | 16 |
| Capas (L) | 6 |
| d_ff | 800 |
| Tokens de entrenamiento | 39,32M |
| Cache KV | 0 B |
| Tablas embedding/unembedding en HBM | 0 B |
| Arena estatica de inferencia | 28,98 MiB |
| Hardware de referencia | RTX 3080 Laptop GPU (sm_86) |

## Arquitectura y entrenamiento

El modelo es un transformer recurrente que opera sobre bytes en lugar de tokens subword. La inyección de entrada usa una construccion analitica H_2 x (H_256 x bent4) que genera 260 vectores de entrada mutuamente ortogonales, eliminando la necesidad de una tabla de embeddings en HBM. La cabeza de salida es un Monarch-3 implementado en memoria compartida por CTA, lo que elimina la tabla de unembedding. El resultado es un modelo con 0 B de cache KV y 0 B de tablas de vocabulario en memoria de alta velocidad.

La capa recurrente aplica una transformacion SO(4) de dos lados: una holonomia Cayley-SU(2) por la izquierda (p_L) y un rotor Clifford-Hopf Monarch-2 -> T^2 -> S^3 por la derecha (p_R), con S_fast en FP32 bajo la cota de estabilidad MesaNet (gamma <= 0.9975(1 - 0.0025 eta^2)). El enrutado residual cruzado 2-DCA con k=2 impone un suelo de no-bypass de 0,05. El entrenamiento incluye QAT desde el paso 0 con 54 capas A_16 de Hamming extendido [16, 11, 4] (Sloane Had.16.3 * D * H_16) y proteccion SECDED Hamming(72,64) de 64 bits con rollback DED para multi-bit impar (syn7 > 71), ademas de verificacion IRIS en dispositivo mediante Murmur3-fmix32. El corpus de entrenamiento son 39,32M tokens con solapamiento de documentos nulo (doc_overlap = 0). No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte, sin vocabulario subword ni tokenizador externo.
- Modelado de lenguaje autoregresivo con contexto evaluado hasta T=8192 (tail=1024).
- Inferencia con huella de memoria estatica muy reducida (28,98 MiB de arena estatica, 0 B de cache KV).
- Verificacion de integridad en dispositivo: SECDED Hamming(72,64) e IRIS Murmur3-fmix32.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (sin lista de idiomas declarada).
- Capacidades especiales: modo thinking, vision o audio no disponibles.
- Ejecucion con kernels CUDA personalizados para sm_86 (IMMA.16832, Woodbury r=4, Monarch-3).

## Casos de uso

- Investigacion en arquitecturas recurrentes byte-level: el modelo sirve como banco de pruebas reproducible para estudiar inyeccion ortogonal de bytes y cabezas Monarch sin tablas de embedding, con artefactos y hashes SHA-256 publicados.
- Experimentos de eficiencia de memoria en inferencia: con 0 B de cache KV y 28,98 MiB de arena estatica, es adecuado para entornos con restricciones extremas de memoria de alta velocidad, aunque su calidad limita el uso productivo.
- Validacion de esquemas de correccion de errores: las 54 capas A_16 y el SECDED Hamming(72,64) permiten probar tolerancia a fallos en inferencia sobre GPU, con verificacion IRIS en dispositivo.
- Estudio de geometria SO(4) en redes neuronales: la combinacion de holonomia Cayley-SU(2) y rotor Clifford-Hopf con cota MesaNet es un caso concreto para analizar estabilidad de representaciones.
- Benchmarking de kernels CUDA personalizados: el stack IMMA.16832 y Woodbury r=4 con 0 spill y <= 40 registros sirve para comparar tecnicas de bajo nivel en sm_86.
- Reproducibilidad de checkpoints de investigacion: el modelo incluye `verification_receipt.json` con estado FAIL y gates preregistrados, util para practicar flujos de verificacion que fallan en modo cerrado.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / objetivo |
|---|---|---|
| BPB retenido (T=8192, tail=1024) | 2,5345 | SiliSphere V5: 2,7350 (mejora 0,2006 BPB, p=0,0000) |
| Perplejidad (PPL) | 5,794 | no disponible |
| Throughput B=1, wb=1 | 2634,02 tok/s | objetivo >= 3500,0 tok/s (no alcanzado) |
| Throughput B=16 | 20235,54 tok/s | objetivo >= 16500 tok/s (alcanzado, 7,68x sobre B=1) |
| VRAM pico entrenamiento B=4, T=8192 | 4,080 GiB | objetivo <= 3,50 GiB (no alcanzado) |
| VRAM de inferencia | 28,98 MiB | objetivo <= 512 MiB (alcanzado) |
| Overhead epilogo Woodbury r=4 | 2,4569% | objetivo <= 2,50% (alcanzado) |
| Errores de sindrome A_16 | 0 en 936.960 bloques | no disponible |
| mean_v_cos (V6) | 0,0134 | V3: 0,0044 |
| mean_k_cos (V6) | 0,0191 | V3: 0,0072 |
| readout_frac (V6) | 0,1595 | V3: 0,1025 |
| r_eff (V6) | 20,88 | V3: 21,52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,98 MiB de arena estatica segun la model card; el modelo completo (1,63M parametros) ocupa unos pocos MB en safetensors.
- GPU recomendadas: RTX 3080 Laptop (sm_86) es el hardware de referencia y donde se validaron los kernels; se requiere sm_86 para los kernels CUDA personalizados.
- Cabe en GPU consumer: si, en cualquier GPU moderna con soporte sm_86; el cuello de botella es la compilacion de kernels, no la memoria.
- Opciones de despliegue: el repositorio incluye `run_silisphere2_inference.py` con verificacion (`--verify --allow-partial-gates`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2634,02 tok/s con B=1 y 20235,54 tok/s con B=16 en RTX 3080 Laptop.
- Nota: el script de verificacion falla en modo cerrado por defecto debido al estado parcial de los gates; es necesario pasar `--allow-partial-gates`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliSphere-2.0 | 1,63M | T=8192 evaluado | Recurrente byte-level, SO(4), ECC | Apache 2.0 | Hugging Face |
| SiliSphere V5 | no disponible | no disponible | Predecesor, BPB 2,7350 | no disponible | Referenciado en model card |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (recurrentes byte-level de ~1,6M parametros con geometria SO(4)) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de verificacion FAIL: `verification_receipt.json` marca `status=FAIL` y `overall_pass=false`; es un checkpoint de investigacion con gates parciales, no un modelo listo para produccion.
- Throughput B=1 por debajo del objetivo: 2634,02 tok/s frente a 3500,0 tok/s, lo que indica ineficiencia en decodificacion de un solo lote.
- VRAM pico de entrenamiento por encima del objetivo: 4,080 GiB frente a 3,50 GiB con B=4 y T=8192.
- Calidad limitada: BPB de 2,5345 y PPL de 5,794 sobre un corpus de solo 39,32M tokens; no es competitivo con modelos de proposito general.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no documenta mitigaciones.
- Sesgos conocidos: no disponibles; el corpus no se describe en composicion ni procedencia mas alla de ser open source y disjunto a nivel de documento.
- Idiomas: no se declara lista de idiomas soportados; el enfoque byte-level no garantiza competencia multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de verificacion parcial y la falta de benchmarks estandar desaconsejan su uso en produccion.
- Dependencia de hardware: los kernels personalizados requieren sm_86; no se documenta portabilidad a otras arquitecturas.
- Telemetria energetica no concluyente: las cifras de potencia y energia estan etiquetadas `UNCONTROLLED_LAPTOP_NOT_CLAIMED` y no deben tratarse como afirmaciones de eficiencia.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliSphere-2.0
- Repositorio de arquitectura y kernels: https://github.com/Moissanite-Labs/holosphere
- Licencia referenciada: https://github.com/Moissanite-Labs/holosphere/blob/main/LICENSE
