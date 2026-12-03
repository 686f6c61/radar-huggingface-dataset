# MistVVK/Qwen3.8-Flash-Next-Twindex

## Resumen

Qwen3.8-Flash-Next-Twindex no es un modelo de lenguaje en sentido estricto, sino un artefacto de calibración offline en formato `.twx` (TWX1 v1) destinado al motor de inferencia XeStrata. Lo publica el usuario MistVVK y está diseñado para funcionar con Qwen/Qwen3.8-Flash-Next y variantes que compartan los mismos pesos del indexador QSA (atención dispersa), incluidas las cuantizaciones GSQ-RCO y Swift 1.5 en GGUF. El fichero permite mantener una caché de índice comprimida en VRAM junto a una caché dinámica en caliente en GPU, habilitando selección gruesa-a-fina en contextos largos.

El artefacto contiene, por cada una de las 12 capas QSA, un vector medio y dos matrices de proyección de 64 x 128 ajustadas mediante PCA sobre la métrica de consulta con equilibrado de Hadamard (D = 128 -> 64, reg = 1e-6). El repositorio pesa 0,0 GB (el único fichero ocupa 792.640 bytes) y no contiene pesos del modelo base. Es relevante porque permite reducir el coste de la selección de bloques en atención dispersa de contexto largo sin reentrenar ni modificar los pesos originales, con verificación de igualdad exacta en la selección de bloques frente a la implementación nativa en GPU.

La licencia del artefacto queda sujeta a la Qwen Community License 1.0 del modelo base, y el método está descrito en el paper arXiv:2611.25078. El motor XeStrata (LGPL-3.0-or-later) y el script de calibración `twindex_fit.py` (0BSD) son las herramientas asociadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de calibración para atención dispersa QSA (no es un modelo); base Qwen3.8-Flash-Next |
| Parametros totales | no disponible (el artefacto no contiene pesos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Probado hasta 262K tokens en las comprobaciones del motor |
| Tipos de cuantizacion | El artefacto es independiente de la cuantización; validado con IQ3_XXS, IQ3_S (Swift 1.5) y NVFP4 en el motor |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en el repo) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | `.twx` (formato TWX1 v1); un único fichero de 792.640 bytes |

## Arquitectura y entrenamiento

El artefacto se genera mediante un ajuste PCA sobre la métrica de consulta con equilibrado de Hadamard, proyectando de D = 128 a 64 dimensiones con regularización 1e-6. Se ajusta sobre 131.072 tokens (32.766 bloques agrupados × 15.872 consultas de cabeza por capa, en 12 capas QSA). Cada capa almacena un vector medio y dos matrices de proyección de 64 x 128, indexadas por el SHA-256 de los pesos del indexador (`3ea7ca8401224dce460a0f9d87eeb6cb558da21e23442b0460ee87f1c8f187e4`). La reproducibilidad está garantizada: el fichero se generó dos veces con `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` y ambas copias se compararon byte a byte con `cmp`, verificándose además contra los metadatos LFS del Hub.

Los resultados del ajuste reportan una energía compartida media del 41,0% (rango 30,7%–56,2%) y una varianza explicada media del PCA sobre la métrica de consulta del 96,12%. En evaluación held-out (M = 1.280), la selección exacta de bloques (`sel_blocks`) coincide al 100,0000% con la implementación nativa en GPU sobre 1.416 + 1.536 + 1.536 consultas. La masa de atención a 1280 bloques se mantiene en el 99,58% (fp16/int8) y 99,51% (nvfp4) en 128K, el 99,70%/99,67% en 64K, y el 99,63%/99,60% en la prueba cruzada de variante con Swift 1.5 IQ3_S a 64K.

## Capacidades

- Proporciona una caché de índice comprimida en VRAM para la selección gruesa-a-fina de bloques en atención dispersa QSA de contexto largo.
- Compatible con Qwen3.8-Flash-Next y variantes que compartan el SHA-256 del indexador, incluidas GSQ-RCO y Swift 1.5 GGUF.
- Mantiene la coincidencia exacta de selección de bloques (`sel_blocks`) frente a la implementación nativa en GPU (100,0000% en las pruebas reportadas).
- Soporta modos de cuantización de caché fp16, int8 y nvfp4.
- Funciona con decodificación especulativa MTP (`spec = 1` y `spec = 4`) en el motor XeStrata.
- No aporta capacidades generativas propias: hereda las del modelo base Qwen3.8-Flash-Next, que no se detallan en la información disponible.

## Casos de uso

- Servicio de contexto largo en producción: el artefacto permite mantener una caché de índice comprimida en VRAM junto a una caché dinámica en caliente, reduciendo el coste de selección de bloques en ventanas de 64K a 262K tokens.
- Despliegue de Qwen3.8-Flash-Next en GPUs con VRAM limitada: las pruebas en AMD Radeon RX 9060 XT reportan +330,3 MiB de VRAM libre (+199 slots de expertos) al usar el artefacto con IQ3_XXS.
- Aceleración de decodificación especulativa MTP: con `spec = 4`, la ronda de verificación baja de 73,4 a 58,2 ms a 64K y de 56,3 a 49,5 ms (+13,7%) a 262K.
- Inferencia de contexto largo con calidad controlada: el modo `--spec-follow` a 128 filas mantiene un KL medio de 0,002924 a 32K (99,22% de coincidencia top-1) y 0,005005 a 128K (98,44% top-1).
- Reutilización entre variantes cuantizadas: al indexarse por el SHA-256 del indexador, el mismo `.twx` sirve para Qwen3.8-Flash-Next IQ3_XXS y para SC117 Swift 1.5 IQ3_S sin recalibrar.
- Validación de pipelines de atención dispersa: los scripts `qsa_scan_bench` y las comprobaciones de selección exacta permiten verificar la paridad con la implementación nativa antes de desplegar.

## Benchmarks y rendimiento

| Prueba | Contexto | Resultado |
|---|---|---|
| Selección exacta `sel_blocks` vs GPU nativa | 1.416 + 1.536 + 1.536 consultas | 100,0000% |
| Masa de atención @1280 (fp16/int8) | 128K | 99,58% |
| Masa de atención @1280 (nvfp4) | 128K | 99,51% |
| Masa de atención @1280 (fp16/int8) | 64K | 99,70% |
| Masa de atención @1280 (nvfp4) | 64K | 99,67% |
| Masa de atención @1280, variante cruzada Swift 1.5 IQ3_S (fp16/int8) | 64K | 99,63% |
| Masa de atención @1280, variante cruzada Swift 1.5 IQ3_S (nvfp4) | 64K | 99,60% |
| `qsa_scan_bench --twindex 25` (nq = 1) | 32K | 0,799 ms (0,90x) |
| `qsa_scan_bench --twindex 25` (nq = 1) | 128K | 1,155 ms (1,36x) |
| `qsa_scan_bench --twindex 25` (nq = 1) | 262K | 1,478 ms (1,82x) |
| IQ3_XXS, `spec = 1` | 64K | 22,03 -> 22,37 tok/s (+1,5%, 48/48 greedy) |
| IQ3_XXS, `spec = 1` | 128K | 20,06 -> 21,75 tok/s (+8,4%) |
| MTP `spec = 4`, ronda de verificación | 64K | 73,4 -> 58,2 ms (48/48 match) |
| MTP `spec = 4`, ronda de verificación | 262K | 56,3 -> 49,5 ms (+13,7%) |
| `--spec-follow`, KL/PPL vs baseline | 32K | KL medio 0,002924; 99,22% top-1; PPL -0,231% |
| `--spec-follow`, KL/PPL vs baseline | 128K | KL medio 0,005005; 98,44% top-1; PPL -0,555% |

Todas las pruebas de motor se realizaron en AMD Radeon RX 9060 XT con `build/free` y NVFP4 frente a QSA nativa.

## Requisitos de hardware

- El artefacto ocupa 792.640 bytes en disco; en VRAM añade una caché de índice comprimida cuyo tamaño no se detalla.
- Las pruebas reportadas se ejecutaron en una AMD Radeon RX 9060 XT, lo que confirma viabilidad en GPU de consumo para el motor XeStrata.
- El uso con IQ3_XXS liberó +330,3 MiB de VRAM (+199 slots de expertos) en el escenario medido.
- Motor de despliegue: XeStrata (LGPL-3.0-or-later), con variables `XESTRATA_TWINDEX` y `XESTRATA_TWINDEX_DIR`.
- No se reportan requisitos para vLLM, llama.cpp, Ollama o TGI; el artefacto es específico de XeStrata.
- Throughput medido: 22,37 tok/s a 64K y 21,75 tok/s a 128K con IQ3_XXS y `spec = 1` en la GPU citada.

## Comparativa con modelos similares

| Artefacto | Modelo base | Formato | Método | Licencia |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Twindex | Qwen3.8-Flash-Next | `.twx` (TWX1 v1) | PCA con equilibrado de Hadamard sobre métrica de consulta | Qwen Community License 1.0 |
| Alternativas de calibración para atención dispersa | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros artefactos de calibración comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autónoma: requiere el modelo base Qwen3.8-Flash-Next y el motor XeStrata.
- Solo es válido para modelos cuyo indexador QSA coincida con el SHA-256 indicado; otras variantes requerirán recalibración.
- Es un artefacto no oficial, según declara el propio autor, y queda sujeto a la Qwen Community License 1.0.
- Las ganancias de rendimiento son modestas en algunos escenarios: +1,5% a 64K con `spec = 1` y 0,90x en `qsa_scan_bench` a 32K (es decir, ligeramente más lento que la referencia en ese punto).
- La evaluación de calidad se limita a KL/PPL y coincidencia top-1 sobre 128 filas; no se reportan benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.
- El repositorio no declara idiomas soportados ni pipeline; estos dependen íntegramente del modelo base.
- No se detallan sesgos, riesgos de alucinación ni restricciones adicionales más allá de la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MistVVK/Qwen3.8-Flash-Next-Twindex
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper Twindex: arXiv:2611.25078
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de calibración: https://github.com/MistVVK/llm-weight-tools
