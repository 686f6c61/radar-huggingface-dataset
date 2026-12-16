# eightb/smart-tree

## Resumen

`eightb/smart-tree` no es un modelo de lenguaje en el sentido habitual, sino un motor de inferencia en Rust para redes neuronales con pesos ternarios ({-1, 0, +1}) codificados en el formato GGUF `I2_S` (tipo de cuantizacion 36). Lo desarrolla el usuario `eightb` (repositorio en GitHub `peterlodri-sec/smart-tree`) y se distribuye como binario `st` y como libreria Rust publicada en Hugging Face con licencia MIT.

El proyecto resuelve un problema concreto de infraestructura: ejecutar modelos BitNet 1.58-bit y GGUF I2_S con aceleracion SIMD (NEON en AArch64, SSE2/AVX2 en x86_64 y un backend portable SWAR) sin dependencias de FP en el camino critico. Incluye utilidades de validacion y empaquetado de trits, conversion entre la representacion interna `BitNetWave64` y `I2_S`, y un perfilador de sensibilidad por capa para cuantizacion de precision mixta.

Es relevante ahora porque el ecosistema de modelos ternarios (BitNet 1.58, Falcon3-3B-I2_S) carece de motores ligeros y portables escritos en Rust que se integren como dependencia en pipelines de edge AI. El repositorio ocupa 0,2 GB y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (motor de inferencia, no modelo). Soporta redes con pesos ternarios en formato GGUF I2_S (tipo 36) |
| Parametros totales | No disponible (el motor no tiene parametros; depende del GGUF cargado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo GGUF que se ejecute) |
| Tipos de cuantizacion | Ternaria I2_S (4 trits por byte, tipo 36 de GGUF); soporta analisis de precision mixta (2, 3, 4, 8 bits) en el perfilador |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF con tensores I2_S (tipo 36); representacion interna BitNetWave64 (dos railes u64 + balance + norma) |

## Arquitectura y entrenamiento

`smart-tree` es un motor de inferencia escrito en Rust, no un modelo entrenado. Su nucleo tecnico es la implementacion del formato `I2_S` de GGUF: 4 trits por byte, codificacion MSB-first (`00=-1`, `01=0`, `10=+1`, `11=pad→0`) y layout de byte `[trit0:bits6-7][trit1:bits4-5][trit2:bits2-3][trit3:bits0-1]`. Declara compatibilidad con Falcon3-3B-I2_S, BitNet.cpp y llama.cpp.

La innovacion principal es el motor SIMD ternario (denominado FELIX SIMD hot-path) con tres backends: NEON en AArch64 (8 carriles, ~4 ciclos por 64 trits), SSE2/AVX2 en x86_64 (8 carriles, ~6 ciclos por 64 trits) y SWAR portable (4 carriles, ~20 ciclos por 64 trits). El camino critico es zero-allocation (buffers en pila para hasta 256 trits), con chunking alineado a linea de cache (64 trits = 16 bytes = 1 linea L1), hints de prefetch y aritmetica entera exacta sin coma flotante.

Incluye ademas un perfilador de precision mixta (Experiment 5) que ejecuta calibracion, captura activaciones post-residuales por capa, simula cuantizacion a multiples anchos de bit y calcula metricas de sensibilidad (similitud coseno, divergencia KL, SNR) para producir una frontera de Pareto de asignacion optima de bits por capa.

## Capacidades

- Validacion y roundtrip de tensores GGUF I2_S (`gguf validate`, `gguf pack-test`).
- Empaquetado y desempaquetado de trits (`I2SPacker::pack_trits`, `unpack_trits`).
- Conversion bidireccional entre `BitNetWave64` y `I2_S` (`GgufI2SBridge::wave64_to_i2s`, `i2s_to_wave64`).
- Inspeccion de ficheros GGUF para localizar tensores I2_S (`gguf inspect`).
- GEMM ternario acelerado por SIMD (`simd_ternary_gemm_i2s`) y fila autoregresiva de baja latencia (`simd_ternary_row_i2s`).
- Deteccion automatica de backend SIMD (`simd_backend()`).
- Tres estrategias de escala para dequantizacion: `Sidecar` (escala embebida por tensor), `Global(f32)` (variable de entorno `PZ_I2S_SCALE` o override por CLI) y `Strict` (error si no hay escala).
- Perfilador de sensibilidad por capa con salida en tabla, JSON y CSV (`st profile`).
- No dispone de generacion de texto propia, tool calling, agentes, vision ni capacidades multilingues: esas funciones pertenecen al modelo GGUF que se ejecute sobre el motor.

## Casos de uso

- Despliegue de modelos BitNet 1.58-bit en dispositivos edge: el motor ejecuta pesos ternarios con aritmetica entera y cero FP en el hot path, lo que reduce el consumo energetico (~12x menos energia por MAC segun la model card) y permite correr modelos de 3B en hardware con poca memoria.
- Integracion como dependencia Rust en servidores de inferencia propios: el crate expone `simd_ternary_gemm_i2s` y `simd_ternary_row_i2s`, de modo que un servicio de generacion autoregresiva puede llamar directamente a la fila ternaria sin pasar por un runtime externo.
- Validacion de ficheros GGUF antes de distribuirlos: `st gguf inspect --file modelo.gguf --verbose` localiza tensores I2_S y `st gguf validate` comprueba el roundtrip de empaquetado, util en pipelines de CI que verifican artefactos cuantizados.
- Conversion de formatos en cadenas de cuantizacion: `st gguf convert` transforma representaciones `BitNetWave64` a hex I2_S de 16 bytes, lo que permite interoperar con herramientas que esperan el layout de GGUF tipo 36.
- Cuantizacion de precision mixta guiada por sensibilidad: `st profile --model modelo.gguf --samples 128 --max-seq-len 512 --output json` genera una frontera de Pareto por capa para decidir que capas mantener a mayor precision y cuales comprimir agresivamente.
- Investigacion en eficiencia de inferencia: el backend SWAR portable y los benchmarks de ciclos por 64 trits permiten comparar NEON, AVX2 y SWAR en el mismo modelo y cuantificar el impacto de cada instruction set.
- Ejecucion en Apple Silicon: al detectar NEON en AArch64, el motor aprovecha los 8 carriles nativos y el chunking de 16 bytes alineado a L1, adecuado para portatiles con memoria unificada.
- Analisis de capas para depuracion de calidad: las metricas de similitud coseno, KL y SNR por capa permiten identificar que capas degradan mas la salida tras cuantizar, informando ajustes del proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta cifras de rendimiento del motor SIMD:

| Backend | Instruction set | Carriles | Throughput declarado |
|---|---|---|---|
| AArch64 | NEON | 8 | ~4 ciclos por 64 trits |
| x86_64 | SSE2/AVX2 | 8 | ~6 ciclos por 64 trits |
| Portable | SWAR | 4 | ~20 ciclos por 64 trits |

La model card tambien afirma, sin datos de medicion adjuntos, que los pesos ternarios son 8x mas pequenos que FP16 y consumen ~12x menos energia por MAC.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra propia del motor; depende del GGUF cargado. Con pesos ternarios I2_S (4 trits por byte, ~2 bits por peso) un modelo de 3B ocupa del orden de 0,75 GB en pesos, mas activaciones y escalas.
- GPU recomendadas: no disponible. El motor esta orientado a CPU con SIMD (NEON, SSE2/AVX2, SWAR); no se menciona soporte CUDA, ROCm ni Metal.
- Cabe en GPU consumer: no aplica directamente; el despliegue previsto es en CPU. En Apple Silicon se usa el backend NEON.
- Opciones de despliegue: binario `st` descargable desde Hugging Face (`curl -LO https://huggingface.co/eightb/smart-tree/resolve/main/st`), compilacion desde fuente con `cargo build --release`, o como dependencia Rust via `smart-tree = { git = "https://github.com/peterlodri-sec/smart-tree" }`. Declara compatibilidad con GGUF generado por llama.cpp y BitNet.cpp.
- Latencia y throughput: solo los ciclos por 64 trits de la tabla anterior; no hay tokens por segundo publicados.

## Comparativa con modelos similares

| Herramienta | Lenguaje | Backends SIMD | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| smart-tree | Rust | NEON, SSE2/AVX2, SWAR | GGUF I2_S (tipo 36) | MIT | Motor + perfilador de precision mixta |
| BitNet.cpp | C++ | x86_64, ARM | BitNet ternario | MIT (segun proyecto) | Referencia de Microsoft para BitNet 1.58 |
| llama.cpp | C/C++ | AVX2, NEON, CUDA, Metal | GGUF (multiples tipos) | MIT | Soporte amplio de cuantizaciones, no solo ternaria |

La comparativa se basa en la informacion disponible; no se han encontrado cifras de rendimiento comparativas publicadas para `smart-tree` frente a BitNet.cpp o llama.cpp.

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo; requiere un GGUF con tensores I2_S (por ejemplo Falcon3-3B-I2_S) para producir salidas.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta; el proyecto es muy reciente (creado el 27 de noviembre de 2026) y no tiene validacion externa.
- El soporte de aceleracion se limita a CPU con SIMD; no se menciona CUDA, ROCm ni Metal.
- La estrategia de escala `Global(f32)` depende de la variable de entorno `PZ_I2S_SCALE` o de un override por CLI, lo que puede provocar errores de dequantizacion si no se configura correctamente.
- El perfilador de precision mixta es una utilidad experimental (etiquetada "Experiment 5") y no se documentan resultados de calidad tras aplicar la asignacion de bits.
- La licencia MIT permite uso comercial, pero el usuario debe verificar la licencia del modelo GGUF que ejecute sobre el motor.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica porque el motor no tiene comportamiento linguistico propio.
- La model card incluye emojis y afirmaciones de rendimiento sin mediciones adjuntas; conviene tratarlas como declaraciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/eightb/smart-tree
- Repositorio GitHub: https://github.com/peterlodri-sec/smart-tree
- Paper BitNet 1.58: https://arxiv.org/abs/2402.17764
- Modelo de referencia Falcon3-3B-Instruct-GGUF: https://huggingface.co/tiiuae/Falcon3-3B-Instruct-GGUF
- Referencia enthea (enlace truncado en la model card): no disponible
