# higa2515/Qwen3.8-27B-QSA-DFly2-GGUF

## Resumen

Qwen3.8-27B-QSA-DFly2-GGUF es un paquete de artefactos auxiliares (sidecars) en formato GGUF para `llama.cpp` que implementa mecanismos de decodificacion especulativa sobre una variante con atencion dispersa del modelo Qwen3.8-27B. Lo publica el usuario higa2515 y no contiene pesos completos del modelo: incluye un indexer de Qwen Sparse Attention (QSA) y un drafter DFly2, que deben combinarse con un GGUF denso de Qwen3.8-27B descargado por separado y con un fork especifico de `llama.cpp` (kuraneko1/llama.cpp-qsa-sidecar).

El objetivo es acelerar la inferencia en decodificacion sin reentrenar el modelo base: QSA reduce el coste de atencion en contextos largos y DFly2 anade un borrador ligero que propone tokens candidatos, aceptados o rechazados por el modelo principal. El autor lo etiqueta explicitamente como "research preview" y reconoce que el MTP integrado del modelo base sigue siendo mas rapido (1,68x-1,76x frente a 1,46x-1,52x de DFly2).

La relevancia practica esta en que permite alcanzar 262k tokens de contexto en una unica GPU de 32 GB con cuantizacion Q4_K_M, algo que el modelo denso sin QSA no consigue con comodidad. La ficha tecnica de los pesos base no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Qwen Sparse Attention (QSA) + decodificacion especulativa DFly2 / DMTP sobre Qwen3.8-27B |
| Parametros totales | 2.149.995.905 (dato de safetensors del repo; corresponde a los sidecars, no al modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (262k) con `-c 262144 -b 2048 -ub 1024` |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16, F32 (indexer) |
| Idiomas soportados | en, ja (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Artefactos incluidos en el repositorio:

| Fichero | Tamano | Uso recomendado |
|---|---:|---|
| `qsa-indexer-v2-q8_0.gguf` | 55,7 MB | Indexer recomendado |
| `dfly2-p6c-Q4_K_M.gguf` | 1,26 GB | Drafter recomendado (GPU de 24-32 GB) |
| `dfly2-p6c-Q8_0.gguf` | 2,28 GB | Drafter sin perdida de `tau` frente a BF16 (32 GB+) |
| `dfly2-p6c-BF16.gguf` | 4,30 GB | Archivado / recuantizacion |
| `qsa-indexer-v2.gguf` | 210 MB | Indexer F32 de archivado |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: aplica tres tecnicas sobre Qwen3.8-27B. Qwen Sparse Attention (QSA, arXiv:2608.30320) sustituye la atencion densa por una atencion dispersa guiada por un indexer externo de 55,7 MB, lo que reduce el coste por token en contextos largos. DFly2 (arXiv:2611.34776) es un drafter de decodificacion especulativa que, segun el autor, opera con 0 MiB de KV cache de borrador y 0 ms de prefill de borrador. DMTP (arXiv:2611.37561) es una variante opcional que se activa con la variable de entorno `LLAMA_DFLY2_DMTP=1`.

El modelo base Qwen3.8-27B incorpora su propio MTP integrado (bloque `blk.64`), que el autor mide como mas rapido que DFly2 sin necesidad de pesos adicionales de drafter. Los detalles de entrenamiento del checkpoint base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. El repositorio incluye sumas de verificacion SHA256 (`SHA256SUMS`) para validar la integridad de las descargas.

## Capacidades

- Generacion de texto con decodificacion especulativa acelerada sobre Qwen3.8-27B.
- Razonamiento matematico y generacion de codigo (el autor mide por separado las tasas en `math` y `code`).
- Soporte multilingue limitado a ingles y japones segun la model card.
- Contexto largo de hasta 262k tokens con atencion dispersa QSA.
- Recuperacion en contexto largo: el test needle `AURORA-9421` pasa en todas las configuraciones medidas, y la ablacion reporta 9/9 (100%) de recall en 32k, 64k y 120k.
- Tres modos de aceleracion intercambiables: DFly2, DMTP (opt-in) y MTP integrado del modelo base.
- No se documentan tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 262k tokens de contexto en una sola GPU de 32 GB, el modelo puede ingerir varios ficheros de codigo y responder preguntas cruzadas entre ellos usando QSA para mantener la latencia.
- Procesamiento de documentacion tecnica extensa: manuales o especificaciones de decenas de miles de tokens caben en la ventana, y el test needle confirma recuperacion fiable en 32k, 64k y 120k.
- Asistentes de codigo autoalojados: el paquete se integra con `llama-server` del fork `llama.cpp-qsa-sidecar` y permite servir un modelo de 27B cuantizado en Q4_K_M con aceleracion especulativa.
- Despliegue en hardware modesto: una unica V100 de 32 GB ejecuta el modelo a 262k de contexto, lo que habilita entornos de investigacion sin clústeres multi-GPU.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye ablaciones de cuantizacion y sparsity que sirven como referencia para comparar DFly2, DMTP y MTP.
- Procesamiento de texto en japones e ingles: la model card declara ambos idiomas y las mediciones separan explicitamente la tasa en `ja`, lo que permite orientar el modelo a corpus en esos idiomas.
- Archivado y recuantizacion: los artefactos BF16 y F32 permiten regenerar cuantizaciones propias sin depender de los ficheros Q4_K_M o Q8_0 publicados.

## Benchmarks y rendimiento

Mediciones del autor en una unica V100 de 32 GB, Q4_K_M + `qsa-indexer-v2-q8_0.gguf`, `-ngl 99 -np 1 -fa on`, decodificacion greedy, parches 0016-0019:

| Configuracion | 8k medio (`math / code / ja`) | Aceleracion 8k | 27,4k (`-c 40960`, KV `q8_0`) | Aceleracion 27,4k | Needle `AURORA-9421` |
|---|---:|---:|---:|---:|:---:|
| QSA baseline | 37,83 t/s (`37,85 / 37,79 / 37,85`) | 1,00x | 33,22 t/s | 1,00x | PASS |
| QSA + DFly2 `n_max=3` | 57,49 t/s (`65,70 / 58,91 / 47,86`) | 1,52x | 48,60 t/s (`51,71 ms/rnd`, `tau=2,53`) | 1,46x | PASS |
| QSA + DFly2 `n_max=6` | 52,14 t/s (`62,83 / 47,32 / 46,26`) | 1,38x | 45,40 t/s (`60,11 ms/rnd`, `tau=2,74`) | 1,37x | PASS |
| QSA + DMTP `n_max=3` | 57,96 t/s (`66,62 / 57,97 / 49,29`) | 1,53x | 46,76 t/s (`53,74 ms/rnd`, `tau=2,53`) | 1,41x | PASS |
| QSA + MTP integrado `n_max=3` | 63,68 t/s (`71,42 / 64,93 / 54,68`, `44,87 ms/rnd`) | 1,68x | 58,63 t/s (`54,30 ms/rnd`, `tau=3,20`) | 1,76x | PASS |

Ablaciones adicionales reportadas por el autor:

- QSA frente a atencion densa en decodificacion de un solo token: +4,5% a 32k (34,52 frente a 33,04 t/s) y +22,7% a 64k (33,56 frente a 27,36 t/s).
- `dfly2-p6c-Q8_0.gguf` iguala el `tau` de BF16 (`code 2,53`, `math 3,01`, `ja 1,90`) y supera ligeramente a Q4_K_M en `code`/`math` (56,37 frente a 55,56 t/s en `code`; 67,66 frente a 66,32 t/s en `math`).
- Q4_K_M pierde solo -0,04 de `tau` en `code` y la sparsity de QSA pierde solo -0,03 de `tau` frente a atencion densa.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor valida el conjunto en una unica V100 de 32 GB con Q4_K_M, KV `q8_0` y 262k de contexto.
- GPUs recomendadas: V100 32 GB (medida por el autor), A100 40/80 GB, H100; en consumer, RTX 3090/4090 de 24 GB quedan por debajo del escenario de 262k validado y solo cubririan contextos menores.
- Drafter segun VRAM: Q4_K_M (1,26 GB) para 24-32 GB; Q8_0 (2,28 GB) para 32 GB o mas; BF16 (4,30 GB) solo para archivado.
- El indexer Q8_0 ocupa 55,7 MB y es obligatorio en todos los modos; el MTP integrado solo necesita el indexer.
- Opciones de despliegue: `llama-server` del fork `kuraneko1/llama.cpp-qsa-sidecar`; no se documenta soporte en vLLM, TGI ni Ollama.
- Parametros de ejecucion clave: `--spec-draft-n-max 3`, `-ctk q8_0 -ctv q8_0 -fa on -np 1 -ngl 99`; para 262k, `-c 262144 -b 2048 -ub 1024`; para MTP/DMTP a 262k, anadir `--spec-draft-n-ubatch 128` (ahorra 567 MiB) y mantener KV de borrador en F16.
- Throughput medido: 37,83 t/s de baseline a 8k y 33,22 t/s a 27,4k; con DFly2 `n_max=3`, 57,49 t/s y 48,60 t/s respectivamente.
- Latencia de borrador: 0 ms de prefill y 0 MiB de KV de borrador con DFly2.

## Comparativa con modelos similares

| Modelo / configuracion | Parametros | Contexto | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3.8-27B + QSA + DFly2 (este repo) | 27B (base) | 262k | 1,46x-1,52x sobre QSA | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B + QSA + MTP integrado | 27B (base) | 262k | 1,68x-1,76x sobre QSA | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B + QSA + DMTP (opt-in) | 27B (base) | 262k | 1,41x-1,53x sobre QSA | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B denso (sin QSA) | 27B (base) | no disponible | referencia (sin aceleracion) | Apache 2.0 | `unsloth/Qwen3.8-27B-GGUF` |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye mediciones frente a otras familias. El propio autor senala que el MTP integrado es la opcion mas rapida y que DFly2 aporta valor principalmente por su bajo coste en memoria y prefill de borrador.

## Limitaciones y advertencias

- Estado "research preview": el autor no lo presenta como listo para produccion y los parches de `llama.cpp` son especificos (0016-0019, 0026).
- No es un modelo autonomo: requiere un GGUF denso de Qwen3.8-27B descargado por separado y un fork concreto de `llama.cpp`; no funciona con `llama.cpp` upstream ni con otras herramientas.
- El MTP integrado del modelo base supera a DFly2 en todas las mediciones (1,68x-1,76x frente a 1,46x-1,52x), por lo que DFly2 no es la opcion mas rapida.
- Idiomas limitados a ingles y japones segun la model card; el castellano no esta declarado.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- El dato de parametros totales de safetensors (2.149.995.905) corresponde a los sidecars, no al modelo de 27B; no debe usarse como tamano del modelo.
- El escenario de 262k solo esta validado en una V100 de 32 GB; en GPUs de 24 GB hay que reducir contexto o cuantizacion del KV.
- El uso comercial esta permitido por Apache 2.0, pero la ausencia de garantias y el estado experimental trasladan al integrador la responsabilidad de validar el comportamiento.
- La latencia y el throughput dependen de los parches del fork; actualizaciones de `llama.cpp` pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2-GGUF
- Checkpoint BF16 y entrenamiento: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- Runtime `llama.cpp` con sidecar: https://github.com/kuraneko1/llama.cpp-qsa-sidecar
- Verificacion del runtime: https://github.com/kuraneko1/llama.cpp-qsa-sidecar/blob/main/VERIFICATION.md
- Repositorio de entrenamiento: https://github.com/kuraneko1/qsa-dfly2
- Evaluacion: https://github.com/kuraneko1/qsa-dfly2/blob/main/docs/EVALUATION.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF denso de referencia: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante QSA BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Variante QSA GGUF: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Paper QSA: https://arxiv.org/abs/2608.30320
- Paper DMTP: https://arxiv.org/abs/2611.37561
