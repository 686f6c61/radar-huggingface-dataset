# amd/Qwen4-35B-A3B-DFlash2-MTP-Router-Quark-hip-ep

## Resumen

AMD publica un paquete experimental de decodificación especulativa que combina dos borradores distintos sobre un único grafo objetivo de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El repositorio integra el borrador por bloques DFlash2 (con taps Loom `hc_mixed`) y la cabeza MTP encadenada del modelo base, ambos ejecutándose sobre el mismo target con el execution provider `hip-ep` de ONNX Runtime para GPUs AMD (gfx1151, Strix Halo).

La cuantización es W4A16 en formato ONNX (int4 en pesos, fp16 en activaciones), con posiciones habilitadas hasta 262.144 tokens y ventanas de atención efectivas de 2.048 a 2.304 filas para los borradores. El objetivo declarado es permitir enrutar cada petición o cada paso de verificación a uno de los dos borradores según el modo de razonamiento.

La conclusión del propio autor es negativa en cuanto al enrutado: en los seis fixtures del tablero de velocidad de Strix Halo la cadena MTP supera a DFlash2 en todos los prompts, por lo que un router por petición no tiene nada que elegir. Lo que sí aporta la combinación es una elección por modo: DFlash2 con thinking activado (141 tok/s) y MTP con thinking desactivado (133 tok/s). Es un artefacto de investigación privado, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet y hyper-connections (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (MoE, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 262.144 posiciones en el grafo; ventana efectiva de borradores de 2.048 a 2.304 filas |
| Tipos de cuantizacion | W4A16 (int4 en pesos, fp16 en activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime, execution provider `hip-ep`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B totales y 3B activos que, según los tags y el perfilado del repositorio, incorpora capas GatedDeltaNet (atención lineal híbrida) junto a atención dispersa y hyper-connections. Sobre ese target, AMD añade dos mecanismos de decodificación especulativa en un único grafo: el borrador por bloques DFlash2 de RadixArk, con taps Loom (`hc_mixed`), y la cabeza MTP encadenada de la revisión del 7 de diciembre de 2026 de Qwen4-35B-A3B.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica del repositorio es de inferencia, no de entrenamiento: un grafo objetivo compartido con posiciones hasta 262.144, rollback del estado recurrente tras aceptaciones parciales (`:b`), compuertas de confianza por borrador (`:t0.5`, `:t0.8`) y un router opcional por paso (`step:<policy>`) que decide qué borrador alimenta la siguiente verificación. El perfilado de un chunk de prefill de 2.048 filas reparte el coste en QMoE 48%, matmuls int4 28%, lm_head + TopK 7%, atención dispersa 6% y GatedDeltaNet 5%.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa (hasta 7 borradores por llamada de verificación).
- Modo de razonamiento (thinking) activable y desactivable, con rendimiento óptimo distinto por borrador en cada modo.
- Contexto largo: posiciones hasta 262.144 tokens, con fixtures medidos de hasta 175.533 tokens de prompt.
- Ejecución en GPUs AMD mediante ONNX Runtime y el execution provider `hip-ep` (ROCm 7.2, gfx1151).
- Enrutado opcional por petición (`--route CODE_ARM,PROSE_ARM`) basado en la proporción de líneas tipo código del último mensaje de usuario.
- Enrutado por paso (`step:<policy>`) entre los dos borradores.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en decodificación especulativa: banco de pruebas para comparar dos familias de borradores (bloque DFlash2 frente a MTP encadenada) sobre el mismo grafo objetivo, con métricas de tokens aceptados por verificación (E) y tok/s.
- Evaluación de hardware AMD Strix Halo: el repositorio incluye harness en proceso y fixtures de 3,7k a 176k tokens que permiten reproducir curvas de prefill y decode en Ryzen AI Max+ 395 (Radeon 8060S).
- Experimentación con contexto largo en iGPU: los fixtures `prose_128k` y `code_128k` (126.126 y 175.533 tokens) sirven para medir el coste de atención y el rendimiento sostenido más allá de 128k tokens.
- Estudio de enrutado de borradores: el router por paso y el router por petición permiten analizar cuándo un segundo borrador aporta aceptación y cuándo el coste de mantenerlo sincronizado penaliza la velocidad (3-4% en el prompt de la pelota).
- Prototipado de inferencia cuantizada int4 en ONNX Runtime: útil para equipos que necesitan validar kernels W4A16 y el camino `hip-ep` antes de integrarlos en un servidor.
- Análisis de compromiso precisión-velocidad en MoE: el perfilado por operación (QMoE, matmuls int4, lm_head, atención dispersa) sirve para priorizar optimizaciones de kernel en hardware AMD.

## Benchmarks y rendimiento

Fixtures del tablero de velocidad de Strix Halo (thinking off, greedy, 128 tokens nuevos, prefill chunk 2048, mediana de 3 ejecuciones):

| Fixture | Tokens de prompt | Prefill s (tok/s) | Solo target (tok/s) | MTP `q7p:5:t0.8:m1:b` (E) | DFlash2 `dflp:7:t0.6:m1:b` (E) |
|---|---:|---:|---:|---:|---:|
| code_4k | 5.079 | 4,9 (1.027) | 64,9 | 106,0 (2,89) | 102,6 (2,82) |
| prose_4k | 3.669 | 3,8 (962) | 65,3 | 83,9 (2,02) | 71,3 (1,84) |
| code_32k | 43.441 | 40,9 (1.062) | 62,3 | 101,9 (2,89) | 95,5 (2,76) |
| prose_32k | 31.269 | 29,3 (1.069) | 62,8 | 80,1 (1,95) | 72,3 (1,92) |
| prose_128k | 126.126 | 124,3 (1.014) | 57,1 | 74,8 (1,98) | 67,0 (1,90) |
| code_128k | 175.533 | 176,9 (992) | 52,7 | 88,6 (2,95) | 76,6 (2,40) |

Prompt de la pelota (256 tokens nuevos, grafo de enrutado):

| Brazo | Thinking on, tok/s (E) | Thinking off, tok/s (E) |
|---|---:|---:|
| Solo target | 67,96 | 67,78 |
| DFlash2 solo | 141,08 (4,47) | 129,84 (3,75) |
| MTP solo | 119,29 (3,27) | 133,14 (3,93) |

Otros datos medidos: el router por paso sube los tokens aceptados por verificación de 3,93 a 4,12-4,23 con thinking off, pero pierde 3-4% de velocidad; con thinking on reduce la aceptación. La ventana MTP de 2.048 tokens no cuesta aceptación (E 1,95 frente a 1,95 a 31k tokens) y mejora la velocidad de 74,1 a 80,1 tok/s. El prefill se mantiene en torno a 1.000 tok/s en todas las longitudes (828/927/1.007/1.058 tok/s con chunks de 256/512/1024/2048 en code_32k). El coste de una fila de verificación es de unos 2,1 ms a partir de la primera. Como referencia, el tablero público del 20 de diciembre de 2026 lista motores a 150-200 tok/s en decode y 3.600-4.250 tok/s en prefill sobre los fixtures de código.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,1 GB en disco con cuantización W4A16; no se indica la VRAM exacta necesaria en la información disponible.
- GPU medidas: AMD Ryzen AI Max+ 395 con iGPU Radeon 8060S (gfx1151, Strix Halo), memoria unificada.
- GPU recomendadas: no disponible; el artefacto está orientado específicamente a gfx1151 y al execution provider `hip-ep`.
- No cabe en GPUs de consumo NVIDIA: el formato es ONNX con `hip-ep` y kernels compilados con ROCm 7.2.
- Despliegue: ONNX Runtime con `hip-ep` (`main` en el commit `7734500c2`), variables `HIPDNN_EP_STRICT=1` y `HIPDNN_EP_MATMUL_DP4A_MAX_M=8`, harness `--fast` con rollback de estado (`:b`).
- Latencia y throughput: prefill de 962 a 1.069 tok/s según longitud; decode de 52,7 a 106,0 tok/s en los fixtures del tablero y hasta 141,08 tok/s en el prompt de la pelota con thinking on y DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/Qwen4-35B-A3B-DFlash2-MTP-Router-Quark-hip-ep | 35B totales / 3B activos | Hasta 262.144 posiciones | 141 tok/s (thinking on, DFlash2), 133 tok/s (thinking off, MTP) | Apache 2.0 | Hugging Face, experimental privado |
| amd/Qwen4-35B-A3B-DFlash2-Loom-hip-ep | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| amd/Qwen4-35B-A3B-MTP-1207-hip-ep | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |

Los tres primeros son variantes del mismo trabajo de AMD sobre el mismo modelo base; la diferencia está en qué borrador integran y si incluyen el router. No se dispone de datos de benchmarks de las variantes individuales en la información proporcionada.

## Limitaciones y advertencias

- Artefacto experimental y privado según la propia model card; no está pensado para producción.
- El enrutado entre borradores no aporta ganancia en los fixtures medidos: MTP gana en todos los prompts del tablero, y el router por paso pierde 3-4% de velocidad con thinking off y reduce la aceptación con thinking on.
- El rendimiento está muy por debajo de los motores del tablero público (150-200 tok/s en decode, 3.600-4.250 tok/s en prefill); la brecha se atribuye a la aceptación (E ≈ 3 en código, 2 en prosa), al coste de fila de verificación y al prefill.
- Dependencia estricta de hardware y software: gfx1151, ROCm 7.2, `hip-ep` en el commit `7734500c2` y variables de entorno concretas; no hay garantía de funcionamiento en otras GPUs.
- Los resultados se obtuvieron con harness en proceso (una sola ejecución, mediana de 3), no con el cliente HTTP del tablero, por lo que no son entradas comparables del tablero.
- Repositorio de 43,1 GB con cuantización int4; el peso en disco y la memoria unificada necesaria pueden ser un cuello de botella en equipos con menos RAM.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni datos de entrenamiento del modelo base.
- Licencia Apache 2.0 en el artefacto, pero el uso comercial debe verificarse también contra las condiciones del modelo base Qwen4-35B-A3B y del borrador DFlash2 de RadixArk.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-DFlash2-MTP-Router-Quark-hip-ep
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante DFlash2 Loom hip-ep: https://huggingface.co/amd/Qwen4-35B-A3B-DFlash2-Loom-hip-ep
- Variante MTP hip-ep: https://huggingface.co/amd/Qwen4-35B-A3B-MTP-1207-hip-ep
- Tablero de velocidad Strix Halo: https://github.com/JohannesBertens/strix-benchmarks
- Tablero público de motores: https://strix.jreb.nl
