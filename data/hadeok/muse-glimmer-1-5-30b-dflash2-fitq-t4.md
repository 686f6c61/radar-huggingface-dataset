# hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4 es una cuantizacion en formato FITQ 1.0 del drafter DFlash-2 extraido del modelo base meta-models/Muse-Glimmer-1.5-30B-assistant. No es un modelo generativo autonomo, sino un componente de decodificacion especulativa disenado para acelerar la inferencia del modelo objetivo emparejandolo con la variante t3 del mismo linaje dentro del motor HDLab Lightning. El artefacto pesa 1,496,082,624 bytes (1.393 GiB) y se distribuye como un unico fichero `drafter.fitq` con 81 tensores fuente y 724.608 escalas FP16.

Su relevancia practica reside en la eficiencia: al eliminar todas las matmuls 2D en BF16 y evitar dependencias de cuBLASLt, permite co-localizar el modelo objetivo (9.424 GiB) y el drafter (1.393 GiB) en una GPU de 12 GB, algo inviable con stacks convencionales de PyTorch o vLLM. El autor reporta un footprint de runtime de 61.4 MiB en disco frente a los 6-8 GB tipicos de un stack completo, y una sobrecarga de GPU no asociada a pesos o KV de 78-205 MiB.

La licencia es Apache-2.0, heredada del modelo base, y el proyecto se publica bajo el paraguas del repositorio HDLab Lightning, tambien Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (5 capas + `fc`, 36 tensores empaquetados) |
| Parametros totales | no disponible (el repo pesa 1.393 GiB en disco; no se declara el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0: `exact:32` (32 tensores), `packed:36 (t4)`, `plain8:13`, `signs:36`; 724.608 escalas FP16 |
| Idiomas soportados | no disponible (la model card menciona chat interactivo en coreano y razonamiento, sin lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (`drafter.fitq`, TP=1) |

Datos adicionales de almacenamiento: `packed:t4` 1,219.3 MiB (5L + `fc`, 36 tensores), `plain8` 206.7 MiB (13 tensores, `rot=(1,1)`), `exact:BF16` 0.7 MiB (32 norms/biases). SHA-256 del fichero: `67df2b7552c681ba6f85c99d345ed8c1f03b63ed6f3f4f3a0a3babc5d9f7ff7c`. `weights_sha256`: `a4169939342e9dae318ee4f2c6254eefdb6e6d305a23f8dc19a3e5cc15481989`.

## Arquitectura y entrenamiento

El artefacto corresponde a un drafter DFlash-2, un modelo auxiliar de pequeno tamano que propone tokens candidatos para que el modelo objetivo los verifique en paralelo durante la decodificacion especulativa. La estructura declarada incluye 5 capas mas una proyeccion `fc`, con 36 tensores empaquetados en `packed:t4`, 13 tensores en `plain8` con rotacion `(1,1)` y 32 tensores de normas y sesgos mantenidos en BF16 exacto. El drafter se empareja con el objetivo mediante la configuracion `muse_glimmer` (`config_sha256=31b40c168a3f00c9`, generica) y opera con `TP=1`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es el propio formato FITQ 1.0: cuantizacion que elimina por completo las matmuls 2D en BF16 y las llamadas a cuBLASLt, reduciendo el footprint del runtime a `libcudart` y `libcublasLt` sin Python, PyTorch, Triton, cuDNN ni NCCL. El tensor auxiliar `predecessor_codebook` (forma `[202048, 256]`) alcanza 41.73 dB de SQNR con coseno 0.999966, y `successor_codebook` 38.53 dB con coseno 0.999930, lo que indica una degradacion controlada respecto a la linea base BF16.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo verifica por coincidencia exacta de token-ID en modo greedy.
- Verificacion lossless: el autor reporta `C=1..3` sin perdida en RTX 3060 12 GB y `C=1..4` sin perdida en RTX 5080 16 GB.
- Soporte de profundidad de borrador configurable (draft depth 15 en las mediciones).
- Integracion con el motor HDLab Lightning mediante `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1` y `HDLAB_GLIMMER_GRAPH=1`.
- Chat interactivo en coreano y razonamiento con `temperature > 0` (observado en las mediciones del autor).
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo thinking propias del drafter; estas dependen del modelo objetivo emparejado.
- Multiples idiomas: no disponible como lista oficial; solo se menciona coreano en las pruebas del autor.

## Casos de uso

- Aceleracion de inferencia en GPU de 12 GB: emparejando este drafter con `t3` (9.424 GiB) se consigue co-localizar ambos en una RTX 3060 12 GB, con `C=1` a 159.89 tokens/s (5.47x) y `mean_acc=6.875` tokens aceptados por paso.
- Despliegue de bajo footprint en entornos con restricciones de disco: el runtime de 61.4 MiB frente a 6-8 GB de un stack PyTorch/vLLM permite instalar el motor en imagenes de contenedor minimas o sistemas embebidos con CUDA.
- Servicio de chat interactivo con verificacion greedy: en produccion con `temperature > 0` se observa `ema_accept` de 1.18-1.37 tok/step para `t4`, util para estimar el ahorro real frente al benchmark sintetico.
- Benchmarking de decodificacion especulativa: el par `t3` + `t4` sirve como referencia reproducible para medir aceptacion y throughput en distintas profundidades de borrador (`C=1..12`).
- Investigacion en cuantizacion extrema: los tensores `plain8` y sus metricas SQNR/coseno/relRMSE documentadas permiten estudiar el impacto de la cuantizacion en codebooks y proyecciones convolucionales.
- Integracion en pipelines de generacion de codigo o razonamiento de baja latencia: al reducir el coste por token del modelo objetivo, el par es adecuado para tareas de generacion larga donde el cuello de botella es la decodificacion autoregresiva.
- Validacion de formatos FITQ: el fichero incluye `fitq verify PASS` (TP=1) y hash SHA-256, lo que facilita su uso en pipelines de integridad de artefactos.

## Benchmarks y rendimiento

| GPU / OS | `C=1` | `C=2` | `C=3` | `C=4` | `C=8` | `C=12` |
|---|---|---|---|---|---|---|
| RTX 3060 12 GB (Linux, `sm_86`) | 159.89 tok/s (5.47x, `mean_acc=6.875`) | 193.03 tok/s (96.52/u) | 195.67 tok/s (65.22/u, 192/192, max 12 GB) | — | — | — |
| RTX 5080 16 GB (WSL2, `sm_120`) | 288.93 tok/s (`mean_acc=6.875`) | 423.32 tok/s (211.66/u) | — | 466.05 tok/s (116.51/u) | 382.49 tok/s (47.81/u) | 348.21 tok/s (29.02/u, 768/768) |

Mediciones realizadas con HDLab Lightning, `RhtInt8Kv`, `HDLAB_GLIMMER_HOST_EMBED=1`, `HDLAB_GLIMMER_GRAPH=1`, draft depth 15, 64 tokens generados por usuario y verificacion greedy por coincidencia exacta.

Calidad de tensores auxiliares `plain8` frente a BF16:

| Grupo | Count | Shape | SQNR (dB) | Cosine | relRMSE |
|---|---:|---|---:|---:|---:|
| `predecessor_codebook` | 1 | `[202048, 256]` | 41.73 | 0.999966 | 0.00819 |
| `successor_codebook` | 1 | `[202048, 256]` | 38.53 | 0.999930 | 0.01185 |
| `conv.kernel_projection.weight` | 10 | `[1664, 6656]` | 38.24–39.56 | 0.999925–0.999945 | 0.01052–0.01225 |
| `hidden_projection.weight` | 1 | `[256, 6656]` | 36.62 | 0.999891 | 0.01475 |

En chat interactivo real con `temperature > 0` en coreano y razonamiento, el autor observa `ema_accept` de 1.18-1.37 tok/step para `t4` (y 2.17-3.25 tok/step para `t3`), aproximadamente 18-23% de aceptacion, por debajo de los 6.0-6.9 tok/step de los benchmarks sinteticos greedy.

## Requisitos de hardware

- VRAM del drafter: 1,426.8 MiB (1.393 GiB) de pesos activos en GPU; 1,219.3 MiB en `packed:t4`, 206.7 MiB en `plain8` y 0.7 MiB en `exact:BF16`.
- VRAM combinada: el par `t3` (9.424 GiB) + `drafter.fitq` (1.393 GiB) cabe en 12 GB de VRAM con el runtime de HDLab Lightning.
- Sobrecarga no asociada a pesos/KV: 78-205 MiB de arena `F` (aproximadamente 200-350 MiB incluyendo contexto CUDA, `post_seal_calls = 0`), frente a 1.0-4.0 GiB de un stack PyTorch/vLLM.
- GPU recomendadas segun mediciones: RTX 3060 12 GB (Linux, `sm_86`) y RTX 5080 16 GB (WSL2, `sm_120`). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM.
- Opciones de despliegue: exclusivamente HDLab Lightning (requiere `libcudart` y `libcublasLt`); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 159.89-195.67 tok/s con `C=1..3` en RTX 3060 12 GB; 288.93-466.05 tok/s con `C=1..4` en RTX 5080 16 GB (segun la tabla del autor).
- Instalacion: 61.4 MiB en disco frente a 6-8 GB de un stack tipico (reduccion aproximada del 99%).

## Comparativa con modelos similares

No se dispone de una comparativa directa con otros drafters publicados en la informacion proporcionada. La unica referencia interna es la variante `t3` del mismo linaje, con la que se empareja:

| Aspecto | `t4` (este artefacto) | `t3` (variante emparejada) |
|---|---|---|
| Peso en disco | 1.393 GiB | 9.424 GiB |
| `ema_accept` en chat interactivo | 1.18-1.37 tok/step | 2.17-3.25 tok/step |
| `mean_acc` en benchmark greedy | 6.875 tok/step | no disponible en esta ficha |
| Funcion | Drafter (propone tokens) | Objetivo (verifica) |
| Licencia | Apache-2.0 | Apache-2.0 (heredada) |

No se identifican en la informacion disponible alternativas comparables de otros autores (por ejemplo, drafters de EAGLE, Medusa o Lookahead) con datos publicados aqui.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `t3` y el motor HDLab Lightning no puede generar texto; su uso aislado no tiene sentido.
- Aceptacion en produccion inferior al benchmark: en chat interactivo con `temperature > 0` se observa `ema_accept` de 1.18-1.37 tok/step (18-23% de aceptacion) frente a 6.0-6.9 tok/step en greedy sintetico, por lo que las cifras de aceleracion de la tabla no deben extrapolarse a cargas reales.
- Verificacion limitada: actualmente comprueba coincidencia exacta de token-ID en lugar de rechazo-remuestreo probabilistico, lo que puede afectar a la fidelidad de la distribucion en modo no greedy.
- Idiomas: no hay lista oficial de idiomas soportados; las pruebas del autor se limitan a coreano y razonamiento.
- Contexto: la longitud de contexto no esta declarada para el drafter.
- Dependencia de un motor concreto: solo se documenta HDLab Lightning; el stack tipico de PyTorch/vLLM no es compatible segun la model card.
- Licencia: Apache-2.0 para el drafter y el motor, pero el uso queda sujeto al `USAGE_POLICY.md` del lanzamiento upstream.
- Riesgo de alucinacion: no aplica directamente al drafter, pero hereda las limitaciones del modelo objetivo al que acompana.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las cifras reportadas.
- Fecha de creacion y actualizacion: 2026-12-20; el ecosistema puede haber evolucionado desde entonces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante emparejada `t3`: https://huggingface.co/hadeok/Muse-Glimmer-1.5-30B-FITQ-t3
- Motor HDLab Lightning: https://github.com/pora1245/hdlab-lightning
- Politica de uso (referenciada en la model card): `USAGE_POLICY.md` del lanzamiento upstream (no se proporciona URL directa en la informacion disponible)
