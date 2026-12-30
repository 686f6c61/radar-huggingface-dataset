# felix86lee/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2 es un drafter cuantizado para decodificacion especulativa, derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` (licencia Apache 2.0) y comprimido en formato FITQ 1.0 con calibracion LDLQ (`t2`). No es un modelo generativo completo, sino el componente borrador (drafter) que acelera la inferencia del modelo de 30B mediante decodificacion especulativa con la familia de borradores DFlash-2.

El repositorio es un espejo (mirror) del original `pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2`, que fue retirado o hizo privado por su autor (HDLab Lightning). El objetivo del mirror es preservar la reproducibilidad para usuarios del motor `DS_SM86` en GPUs de 12, 16 y 24 GB. Consta de un unico fichero binario de 857.106.816 bytes (0,798 GiB) con SHA-256 verificado.

Su relevancia radica en el tamano reducido del borrador (un 43 % menor que la variante `t4`) manteniendo la misma tasa de aceptacion greedy, lo que permite elevar el throughput en GPUs de gama media. El repositorio no incluye pesos completos del modelo base, solo el borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter para decodificacion especulativa (DFlash-2) sobre base Muse-Glimmer-1.5; detalle de capas no disponible |
| Parametros totales | No disponible (solo se indica el tamano en disco del binario, no el conteo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el drafter (depende del modelo base y de la configuracion del motor) |
| Tipos de cuantizacion | FITQ 1.0, esquema `t2` con trellis, calibracion LDLQ, tensores auxiliares 2D `plain8` sin rotar (0 matmuls 2D BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (`LICENSE` y `USAGE_POLICY.md` incluidos sin modificar) |
| Formato de pesos | `drafter.fitq` (formato propietario FITQ 1.0, `TP=1`) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 cuantizado, componente de un sistema de decodificacion especulativa: se apoya en el modelo base Muse-Glimmer-1.5-30B para validar borradores y reduce el numero de pasos por token generado. La cuantizacion FITQ 1.0 en modo `t2` combina un esquema trellis con calibracion LDLQ y tensores auxiliares `plain8` sin rotacion, eliminando por completo los matmuls 2D en BF16 y la dependencia de `cuBLAS`/`cuBLASLt`.

El emparejamiento indicado por el autor es con la base `muse_glimmer` (`config_sha256=31b40c168a3f00c9`, genérico). En las pruebas se emplea profundidad de borrador 15, `host_codebooks=1` y modo greedy. No se disponga de informacion detallada sobre datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO, por lo que no es posible valorarlo.

## Capacidades

- Aceleracion de inferencia: drafter para decodificacion especulativa que incrementa el throughput de modelos Muse-Glimmer-1.5-30B.
- Compatibilidad de ejecucion con el motor `DS_SM86` (v3.3.0 o superior) y con HDLab Lightning.
- Aceptacion greedy verificada equivalente a la variante `t4`, con `mean_acc` de 6,875 (C=1) en RTX 3060 y 9,500 en RTX 5080.
- Concurrencia multi-usuario: probado hasta C=8 en RTX 5080 (`mean_acc` decreciente segun concurrencia).
- Uso eficiente de memoria: 0,798 GiB en disco, sin paging WDDM en las pruebas indicadas.
- No ejecuta generacion autonoma: no tiene capacidad de respuesta sin un modelo base emparejado.
- Soporte de tool calling, agentes, vision y audio: no aplica al drafter (no disponible como modelo autonomo).

## Casos de uso

- Aceleracion de chat en produccion sobre GPUs de 12 GB: emparejando este drafter con una cuantizacion FITQ2 (`2.45bpw` o `3.8bpw`) del modelo base de 30B, se consigue atencion conversacional con baja latencia y sin paginacion de memoria (0 bytes de WDDM paging en ejecucion con C=8 sobre RTX 5080).
- Servicios multi-usuario en una sola RTX 5080 16 GB: con `mean_acc` de 8,692-9,500 y hasta 1.215,4 tok/s agregados en C=8, resulta util para servidores de chat con varios referencias concurrentes.
- Investigacion sobre decodificacion especulativa: es un binario reproducible (SHA-256 verificado) para validar configuraciones de profundidad de borrador 15, `host_codebooks`, y comparar `t2-ldlq` frente a `t3` y `t4`.
- Entornos con Windows 11 nativo y GPU Blackwell (`sm_120`): las cifras publicadas muestran la viabilidad del drafter con paging cero, un caso de despliegue poco frecuente en otros stack de inferencia.
- Despliegue en Linux con GPU `sm_86` (RTX 3060 12 GB): es el escenario con mayores restricciones de VRAM documentado y donde `t2-ldlq` aporta la mayor ganancia frente a `t4` (`267,63` tok/s a C=4 frente a `252,94` con `cb1`, y `12,8x` frente a `cb1`/`cb0` de `t4`).
- Benchmarking y test de regresion de motores de inferencia: el binario actua como referencia fija para verificar el comportamiento del motor `DS_SM86` sin cambios de pesos entre builds.

## Benchmarks y rendimiento

Los resultados corresponden al rendimiento del sistema (base + drafter) en decodificacion especulativa, no al modelo aislado.

**RTX 3060 12 GB (Linux, `sm_86`) + `t3`:**

| Drafter + modo | GPU total | C=1 (tok/s / acc / KV) | C=2 (tok/s / acc) | C=3 (tok/s / acc) | C=4 (tok/s / acc) |
|---|---|---|---|---|---|
| `t2-ldlq` (`cb1`, este repo) | 10.369 MiB | 166,70 / 6,875 / 107.776 | 222,68 / 6,412 | 228,90 / 6,269 | 267,63 / 6,000 |
| `t2` sin LDLQ (`cb1`) | 10.369 MiB | 122,30 / 5,300 | 158,17 / 5,000 | 170,32 / 4,906 | 199,82 / 4,727 |
| `t4` (`cb1`, RAM CB) | 10.980 MiB | 159,13 / 6,875 / 43.264 | 211,44 / 6,412 | 217,56 / 6,269 | 252,94 / 6,000 |
| `t4` (`cb0`, VRAM CB) | 11.080 MiB | 159,55 / 6,875 / 16.704 | 211,75 / 6,412 | 217,96 / 6,269 | OOM |

**RTX 5080 16 GB (Windows 11 nativo, `sm_120`) + `t4` (`cb1`, `t2-ldlq`):**

| Concurrencia | KV compartido | Total (tok/s) | Por usuario (tok/s) | `mean_acc` | Tokens/paso | Match greedy |
|---|---|---|---|---|---|---|
| C=1 | 82.304 tok | 403,75 | 403,75 | 9,500 | 10,500 | 64/64 |
| C=2 | 82.304 tok | 755,91 | 377,95 | 9,500 | 10,500 | 128/128 |
| C=4 | 82.304 tok | 880,39 | 220,10 | 8,692 | 9,692 | 256/256 |
| C=6 | 57K+ | 952,90 | 158,82 | 8,000 | 9,000 | 384/384 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el artefacto es un drafter y no un modelo evaluable de forma aislada.

## Requisitos de hardware

- VRAM estimada del drafter: 0,798 GiB en disco; en ejecucion depende del motor y de los `codebooks`. En configuracion `cb1` sobre RTX 3060, el total del sistema con base `t3` ocupa 10.369 MiB.
- GPUs soportadas segun el autor: RTX 3060 12 GB (Linux, `sm_86`), RTX 5080 16 GB (Windows 11 nativo, `sm_120`). Tambien se mencionan GPUs de 24 GB para el modelo base emparejado.
- Cabe en GPU consumer: si, en RTX 3060 12 GB (Linux) y RTX 5080 16 GB, ademas de GPUs de 24 GB.
- Opciones de despliegue: motor `DS_SM86` (v3.3.0+) mediante `ds-server --require-gpu --model-path ... --drafter-path ... --bind 127.0.0.1:8096`, y HDLab Lightning (github.com/pora1245/hdlab-Lightning). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput observed: hasta 403,75 tok/s en C=1 y 1.215,4 tok/s en C=8 en RTX 5080; 166,70 tok/s en C=1 en RTX 3060.
- Requisitos adicionales: `cuBLAS`/`cuBLASLt` no se emplean; se indica `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1` y `post_seal_alloc_calls=0`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `felix86lee/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2` (este) | Drafter DFlash-2 `t2-ldlq` | 0,798 GiB | FITQ 1.0 | Apache 2.0 | Mirror del original; 0 matmuls BF16; sin `cuBLASLt` |
| `pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4` | Drafter DFlash-2 `t4` | ≈1,393 GiB (inferido: 43 % mayor) | FITQ 1.0 | Apache 2.0 | Misma tasa de aceptacion greedy, mas VRAM |
| `pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t3` | Drafter DFlash-2 `t3` | No disponible | FITQ 1.0 | Apache 2.0 | Usado en pruebas RTX 3060 |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` | Modelo base completo | No disponible | No disponible | Apache 2.0 | Modelo generativo emparejado |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere emparejamiento con el modelo base Muse-Glimmer-1.5-30B y con el motor `DS_SM86` o HDLab Lightning; no funcionaria con vLLM, llama.cpp, Ollama ni TGI.
- El repositorio original del que procede el binario fue retirado o hecho privado (`pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2`), lo que reduce la capacidad de trazabilidad completa de la cuantizacion. La integridad se asegura solo mediante el SHA-256 publicado (`2982fab5...4326`).
- Las metricas de rendimiento son del sistema completo base+drafter y dependen fuertemente de la GPU, del sistema operativo y de los parametros del motor; no son extrapolables sin pruebas propias.
- La tasa de aceptacion `mean_acc` decrece con la concurrencia (de 9,500 en C=1 a 8,000 en C=6 en RTX 5080), lo que reduce la ganancia efectiva en escenarios muy concurrentes.
- El repositorio incluye un `USAGE_POLICY.md` del autor original cuya politica de uso conviene revisar antes de un despliegue comercial, pese a la licencia Apache 2.0.
- El modelo base presenta limitaciones habituales de generacion (sesgos, alucinacion) que no han sido evaluadas en esta ficha; no hay datos de benchmarks ni de idiomas.
- No se proporcionan datos sobre cuantizacion soportada para el drafter fuera del formato FITQ 1.0.
- Uso y descargas del repositorio son 0 en la fecha de consulta, por lo que existe poca validacion comunitaria independiente del espejo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio original (retirado o privado): https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Variante `t3`: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t3
- Variante `t4`: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Modelo base emparejado 2,45 bpw: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-2.45bpw
- Modelo base emparejado 3,8 bpw: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw
- Motor DS_SM86: https://github.com/Felix-lee86/DS_SM86
- Motor HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Benchmarks completos: https://github.com/pora1245/hdlab-Lightning/blob/main/docs/BENCHMARKS.md
