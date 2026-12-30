# fovea-cc/Qwen4-35B-A3B-Q4T-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) de 35 000 millones de parametros totales con aproximadamente 3 000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Esta ficha documenta la version cuantizada publicada por el usuario fovea-cc en Hugging Face, derivada del repositorio `unsloth/Qwen4-35B-A3B-GGUF` (formato `Q8_0`).

La aportacion principal de esta publicacion no es el modelo en si, sino el formato de cuantizacion: `GGML_Q4T` (tipo 200, 4,50 bits por peso) y `GGML_Q3T` (tipo 201, 3,50 bits por peso), formatos propios del motor de inferencia Gwenedeg orientados a ejecucion en CPU sobre AVX-512 VNNI y AVX2+F16C. La idea es comprimir unicamente las matrices de expertos MoE con tablas de consulta Lloyd-Max por tensor, manteniendo el trunk sensible (atencion, Gated DeltaNet, expertos compartidos, embeddings y la cabeza MTP) en `Q8_0`/`BF16`/`F32`.

Es relevante ahora porque permite ejecutar un modelo de 35 000 millones de parametros en equipos de 24 a 32 GiB de RAM sin GPU, con reempaquetado MoE de 0 ms en tiempo de carga, decodificacion especulativa MTP integrada y determinismo bit a bit entre diferentes anchos SIMD. La licencia Apache 2.0 y el soporte de contexto de 128 K con cache KV `q8-dot` lo hacen atractivo para despliegues en servidores sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Hyper-Connections y cabeza MTP (multi-token prediction); no se detalla la composicion completa en la informacion disponible |
| Parametros totales | 35B en la nomenclatura del modelo (recuento sin verificar por el autor del repositorio) |
| Parametros activos | 3B aproximados segun la nomenclatura "A3B"; valor exacto no disponible |
| Longitud de contexto | 131 072 tokens (128 K) con cache KV `q8-dot` |
| Tipos de cuantizacion | `Q4T` (GGML_Q4T = 200, 4,50 bpw) y `Q3T` (GGML_Q3T = 201, 3,50 bpw), con trunk preservado en `Q8_0`/`BF16`/`F32`; el modelo base dispone de `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente la estructura ingenieril de la cuantizacion, no el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Si se documenta que el modelo combina atencion estandar con Gated DeltaNet (un mecanismo de estado recurrente lineal), Hyper-Connections, un indexador QSA, expertos compartidos y un bloque de cabecera MTP en `blk.40` destinado a decodificacion especulativa.

El proceso de cuantizacion es el que constituye la innovacion tecnica. En `Q4T-v1` se cuantizan los 123 tensores 3D de expertos MoE (`ffn_{gate,up,down}_exps`) a 4,50 bpw mediante una LUT int8 Lloyd-Max de 16 entradas ajustada por tensor, mas dos iteraciones de refinamiento de escala cada 32 pesos por minimos cuadrados; los 788 tensores sensibles del trunk se conservan sin tocar. En `Q3T-v1` se cuantizan 120 tensores de expertos a 3,50 bpw con LUT int8 de 8 entradas y busqueda multiarranque de escalas FP16 con SQNR medio de 15,58 dB, conservando 791 tensores del trunk y la capa MTP completa. Ambos formatos estan pre-tileados para evitar reempaquetado en carga. El segundo shard contiene una tabla de n-gramas Engram en `Q8_0` (20,27 GiB) paginada bajo demanda desde SSD NVMe; en `Q3T` se reutiliza el mismo shard 2 (SHA-256 identico).

## Capacidades

- Generacion de texto autoregresiva con ventana de 128 K tokens, suficiente para documentos largos y conversaciones multi-turno extensas.
- Decodificacion especulativa mediante la cabeza MTP incluida en `blk.40`: en `Q3T-v1` sobre Zen 2 AVX2 se reporta una tasa de aceptacion del 52,3 % y 2,21 tokens por pasada.
- Inferencia en CPU con tres rutas SIMD: AVX-512 VNNI, AVX2+F16C y escalar, con resultados bit a bit identicos entre todas ellas (0 ULPs de diferencia) y entre distintos tamanos de lote (`-b 1`, `-b 7`, `-b 64`).
- Servidor compatible con la API de OpenAI (`gwenedeg serve`) con endpoints HTTP.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. Tampoco se detallan capacidades multilingues especificas.

## Casos de uso

- Despliegue local de un modelo de 35B en portatiles o servidores de 24-32 GiB de RAM sin GPU: la variante `Q3T-v1` ocupa 16,86 GiB en disco y entre 11,9 y 16,9 GiB de RSS activo, evitando swapping, por lo que sirve para equipos de desarrollo con memoria limitada.
- Inferencia en servidores CPU dedicados con AVX-512 VNNI: el throughput reportado de 49,7 tok/s en `MTP-G4` y 564,4 tok/s de prefill (`PP580`) en 16 vCPU Zen 4 lo hace viable para asistentes de texto en linea sobre infraestructura sin acelerador.
- Recuperacion de texto y analisis de documentos largos: con 131 072 tokens de contexto y cache KV cuantizada `q8-dot`, se pueden procesar informes extensos, contratos o bases de codigo pequenas completas en una sola pasada.
- Generacion de texto en entornos aislados o air-gapped: al ser un GGUF con licencia Apache 2.0 y ejecucion sobre CPU, puede desplegarse dentro de infraestructura cerrada sin dependencias de GPU ni servicios en la nube.
- Evaluacion comparativa de cuantizaciones: los datos de perplejidad (-0,287 de delta PPL en `Q4T` frente a `Q8_0`, +1,175 en `Q3T`) y de divergencia KL permiten usarlo como referencia para medir el impacto de la cuantizacion en modelos MoE.
- Integracion en pipelines de desarrollo con Docker: la imagen `jeko/gwenedeg` descarga y sirve el modelo con dos comandos (`serve qwen4-35b-a3b-q4t` o `q3t`), lo que simplifica entornos de pruebas y prototipado.
- Investigacion sobre cuantizacion sin calibracion: `Q3T-v1` iguala o supera al esquema calibrado con Hessian `ISTA-DASLab GSQ-RCO IQ3_XXS` en divergencia KL (0,4269 frente a 0,4291), lo que lo convierte en un caso interesante para estudios de cuantizacion LUT.

## Benchmarks y rendimiento

Calidad medida en Beagle capitulo 1 (590 posiciones) frente a la referencia `Q8_0`:

| Variante | Tamano shard 1 | Perplejidad | Delta PPL vs `Q8_0` | KL vs `Q8_0` | Top-1 vs `Q8_0` | Coseno medio |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-Q8_0` (ref.) | 35,61 GiB | 9,474 (9,194†) | — | 0,0000 | 100,0 % | 1,00000 |
| `Qwen4-35B-A3B-Q4T-v1` (Lloyd-Max) | 20,23 GiB | 9,187 | -0,287 | 0,2189 | 82,7 % | 0,96341 |
| `Qwen4-35B-A3B-Q3T-v1` (doble LUT, sin calibracion) | 16,86 GiB | 10,369† | +1,175† | 0,4269 | 77,3 % | 0,92590 |
| `ISTA-DASLab GSQ-RCO IQ3_XXS` | 14,47 GiB | 10,149 | +0,675 | 0,4291 | 77,5 % | 0,92879 |

† Medido con `long_ctx -A` sobre los primeros 591 tokens de `bench/ppl_beagle_ch1.txt` con cache KV `f16`, comparado contra la misma referencia `Q8_0` (9,194).

Rendimiento:

| Plataforma | Variante | Configuracion | Resultado |
|---|---|---|---|
| Zen 2 AVX2 (EPYC 7502P, 24 hilos) | `Q3T-v1` | `--repack -k q8-dot`, sin MTP | 23,2 tok/s (tg64) |
| Zen 2 AVX2 (EPYC 7502P, 24 hilos) | `Q3T-v1` | `-D mtp -G 6 --tau 0.5` | 31,8 tok/s; carga en frio 0,2 s |
| Zen 4 AVX-512 VNNI (16 vCPU) | `Q3T` | `nb=5` | 1 509 GOPS (1,14x frente a `Q4T`) |
| Zen 4 AVX-512 VNNI (16 vCPU) | `Q3T` | `nb=7` | 2 242 GOPS (1,50x frente a `Q4T`) |
| Zen 4 AVX-512 VNNI (16 vCPU) | `Q3T` | prefill | 564,4 tok/s (`PP580`) |
| Zen 4 AVX-512 VNNI (16 vCPU) | `Q3T` | `MTP-G4` | 49,7 tok/s |
| Haswell AVX2 (Xeon E5-1650, 6C/12T) | `Q4T-v1` | — | dato truncado en la informacion disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- RAM para `Q4T-v1`: shard 1 de 20,23 GiB, RSS activo aproximado de 20 GiB; recomendado un equipo con 32 GiB o mas de RAM dedicada.
- RAM para `Q3T-v1`: shard 1 de 16,86 GiB, RSS activo entre 11,9 y 16,9 GiB; pensado para portatiles y servidores de 24-32 GiB sin necesidad de swap.
- El shard 2 (tabla Engram de 20,27 GiB) se pagina bajo demanda desde SSD NVMe, por lo que conviene disponer de almacenamiento NVMe y enlazar o copiar el fichero junto al shard 1 con el prefijo correspondiente.
- CPU: AVX-512 VNNI (Zen 4 o superior) ofrece el mayor rendimiento; AVX2+F16C (Zen 2, Haswell) es la alternativa documentada. No es un modelo ejecutable en GPU con este formato.
- No cabe en GPU consumer con este formato; la informacion disponible no documenta rutas CUDA ni ROCm.
- Opciones de despliegue: CLI nativa `gwenedeg` (chat interactivo o servidor HTTP compatible con OpenAI), imagen Docker `jeko/gwenedeg` con atajos `qwen4-35b-a3b-q4t` y `qwen4-35b-a3b-q3t`, y compilacion de `gwenedeg` v0.13 o superior para las variantes `Q3T`. `llama.cpp` estandar NO es compatible: reporta tipos de tensor desconocidos 200 y 201.
- Latencia y throughput: consultar la tabla de benchmarks; la carga en frio en Zen 2 es de 0,2 s con reempaquetado desactivado en disco, y el reempaquetado MoE en arranque es de 0 ms gracias al pre-tileado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (Beagle Ch.1) | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B `Q8_0` (ref.) | 35B (MoE) | 128 K | 9,194 | Apache 2.0 | CPU/GPU con motor compatible |
| **Qwen4-35B-A3B Q4T-v1** (esta ficha) | 35B (MoE, 4,50 bpw) | 128 K | 9,187 | Apache 2.0 | CPU Gwenedeg AVX-512/AVX2 |
| **Qwen4-35B-A3B Q3T-v1** (esta ficha) | 35B (MoE, 3,50 bpw) | 128 K | 10,369 | Apache 2.0 | CPU Gwenedeg v0.13+ AVX-512/AVX2 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B (MoE, 14,47 GiB) | no disponible | 10,149 | Apache 2.0 (derivado) | CPU con `llama.cpp` |

No hay informacion disponible sobre otros modelos de 35B MoE comparables en el momento de redactar esta ficha. La comparacion con `GSQ-RCO IQ3_XXS` se limita a metricas de calidad de cuantizacion: `Q3T-v1` ocupa 16,86 GiB frente a 14,47 GiB, obtiene una perplejidad 0,22 puntos peor, pero mejora ligeramente la divergencia KL (0,4269 frente a 0,4291) y ofrece reempaquetado MoE de 0 ms y 52,3 % de aceptacion MTP.

## Limitaciones y advertencias

- Formatos experimentales: `Q4T-v1` y `Q3T-v1` pueden cambiar antes de la version v1.1; se recomienda conservar los pesos fuente y la receta de conversion para poder regenerar los ficheros.
- Incompatibilidad con `llama.cpp` estandar: los tipos de tensor 200 y 201 solo los entiende Gwenedeg; `Q3T` exige Gwenedeg v0.13 o superior.
- Dependencia de SSD NVMe: el shard 2 (tabla Engram, 20,27 GiB) se pagina bajo demanda; sin almacenamiento rapido el rendimiento se degrada de forma notable.
- Perdida de calidad en `Q3T-v1`: delta PPL de +1,175 y 77,3 % de coincidencia top-1 frente a `Q8_0`; aceptable para generacion general pero no para tareas que exijan maxima fidelidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; al tratarse de un modelo generativo de 35B cuantizado, debe validarse en el dominio de aplicacion antes de produccion.
- Idiomas soportados: no disponibles en la informacion; no asumir cobertura multilingue sin prueba previa.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribucion y aviso deben respetarse tanto en el modelo base como en las cuantizaciones derivadas.
- El recuento de parametros no ha sido verificado por el autor del repositorio; no debe inferirse VRAM ni tamano de pesos a partir de la etiqueta "35B-A3B".
- El benchmark de calidad se limita a 590 posiciones de un unico texto (Beagle capitulo 1), por lo que las cifras de perplejidad tienen alcance limitado.
- La informacion disponible sobre rendimiento en Haswell AVX2 esta truncada; no debe extrapolarse a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fovea-cc/Qwen4-35B-A3B-Q4T-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Gwenedeg: https://fovea.cc/gwenedeg/
- Imagen Docker: `jeko/gwenedeg` (atajos `qwen4-35b-a3b-q4t` y `qwen4-35b-a3b-q3t`)
