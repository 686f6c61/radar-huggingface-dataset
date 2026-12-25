# cheurteen/Qwen4-35B-A3B-Experimental-H-ExpertsPLE4-GGUF

## Resumen

Este repositorio contiene un artefacto de investigación experimental publicado por el usuario cheurteen: una cuantización GGUF híbrida del modelo Qwen4-35B-A3B (arquitectura Mixture-of-Experts de Alibaba Cloud, licencia Apache 2.0). El artefacto, denominado "H", combina por copia de bytes dos ficheros GGUF distintos de AtomicChat: el cuerpo, router, experto compartido, proyecciones PLE y tabla del fichero `AD-IQ2-Quality-v3` con los 120 tensores de expertos enrutados del fichero `AD-IQ1-PLE4-Mixed-v1`. No se recodifica ningún tensor; se sustituyen 120 tensores completos de un shard y se mantienen los otros 791 sin cambios.

El objetivo del experimento era comprobar si expertos cuantizados a menor precisión (PLE4, mezcla de IQ2_XXS, IQ1_S, IQ2_XS e IQ1_M) mantienen la calidad del fichero servido de referencia cuando se insertan en su cuerpo y su tabla. El veredicto preregistrado fue `MUR`: la precisión cayó 6,14 puntos en un proxy de MMLU de 570 preguntas (de 82,46% a 76,32%), con divergencia de distribución KL de 0,295 nat respecto a la referencia, aunque el rendimiento en tokens por segundo mejoró.

Es relevante ahora precisamente por su carácter negativo: documenta con metodología preregistrada y trazabilidad completa (hashes SHA-256, verificación tensor a tensor, intervalos de confianza, test de McNemar) que una sustitución aparentemente inocua de expertos degrada la calidad. No es un fichero de servicio adoptado ni una versión oficial de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, según el modelo base Qwen4-35B-A3B; 120 expertos enrutados, router, experto compartido y proyecciones PLE |
| Parámetros totales | 56.376.690.560 según metadatos del Hub (el nombre del modelo indica 35B-A3B; no disponible la explicación de la discrepancia) |
| Parámetros activos | No disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, pero la cifra exacta no se indica en la información disponible) |
| Longitud de contexto | No disponible en la información del modelo; los experimentos se ejecutaron con `-c 8192` y `-c 2048` |
| Tipos de cuantización | GGUF mixto: IQ2_XXS (49 tensores de experto), IQ1_S (46), IQ2_XS (9), IQ1_M (16), más Q2_0 para la tabla n-gram del shard 2; el cuerpo procede de `AD-IQ2-Quality-v3` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`), 15.702.424.032 bytes (14,62 GiB) en total |

Detalles de los ficheros:

| Fichero | Bytes | GiB | SHA-256 |
|---|---:|---:|---|
| `Qwen4-35B-A3B-AD-H-ExpertsPLE4-00001-of-00002.gguf` | 9.942.294.816 | 9,26 | `b55c72c759ae409e2cbf4d0fbb9a70c436c600aa8d68802b2dfec5d1ab11807f` |
| `Qwen4-35B-A3B-AD-H-ExpertsPLE4-00002-of-00002.gguf` | 5.760.129.216 | 5,36 | `e7e7b2af14b9009b420b13f3818c7304644482188b6bd83efaf20ae4260998bb` |

## Arquitectura y entrenamiento

El artefacto no es el resultado de un entrenamiento, sino de una composición determinista de dos ficheros GGUF existentes. La arquitectura subyacente corresponde a Qwen4-35B-A3B, un modelo Mixture-of-Experts con 120 expertos enrutados, router, experto compartido y proyecciones PLE, tal y como refleja la lista de tensores manipulados. El shard 1 contiene 911 tensores en total: 120 expertos enrutados (7,44 GB, 6,93 GiB) sustituidos desde `AD-IQ1-PLE4-Mixed-v1` y 791 tensores (cuerpo, router, experto compartido, proyecciones PLE y metadatos de la tabla) tomados de `AD-IQ2-Quality-v3`. El shard 2 es una copia byte a byte del segundo shard de `AD-IQ2-Quality-v3`, que contiene la tabla n-gram Q2_0.

La procedencia de los expertos es distinta a la del cuerpo: los expertos PLE4 provienen de un pipeline de cuantización con Unsloth/imatrix sobre 93 chunks, mientras que la referencia v3 usa imatrix con 9412 chunks. Todos los tensores del shard 1 se verificaron uno a uno contra las fuentes previstas, con cero diferencias, y la carga en CPU se confirmó antes de las mediciones. El autor advierte explícitamente que esta diferencia de pipelines impide atribuir causalmente la caída de calidad al ancho de bits de los expertos, ya que no se dispuso del modelo fuente en F32 para separar ambos efectos. No se documenta en la información disponible ningún proceso de RLHF, DPO ni datos de preentrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional: el fichero declara `pipeline_tag: text-generation` y la etiqueta `conversational`; es compatible con servidores de la familia llama.cpp con plantilla jinja.
- Razonamiento con esfuerzo configurable: los experimentos usan el flag `--reasoning-effort off`, lo que implica que el formato soporta control de esfuerzo de razonamiento (etiquetas think del modelo base).
- Ejecución con expertos en CPU: soporta `--cpu-moe` y `--moe-cache-mib`, lo que permite descargar los tensores de expertos a memoria del sistema con caché parcial en GPU.
- Inferencia con atención rápida: los experimentos se ejecutaron con `-fa on` (flash attention de llama.cpp).
- Capacidades habituales del modelo base (código, multilingüismo, matemáticas, tool calling): no verificadas en la información disponible; las pruebas solo cubren conocimiento general mediante un proxy de MMLU.

## Casos de uso

- Reproducción de experimentos de cuantización: el artefacto sirve como ejemplo completo de metodología preregistrada (reglas de decisión congeladas antes de medir, hashes verificados, 570 preguntas emparejadas, test de McNemar) para investigadores que quieran auditar cómo se evalúa una sustitución de tensores.
- Estudios de sensibilidad de expertos MoE a la precisión: permite comparar contra `AD-IQ2-Quality-v3` y `AD-IQ1-PLE4-Mixed-v1` en las mismas 570 preguntas para medir el impacto de sustituir expertos IQ2 por expertos IQ1/IQ2 mixtos.
- Validación de pipelines de cuantización mixta: las diferencias entre el pipeline de 93 chunks y el de 9412 chunks permiten a ingenieros de cuantización estudiar la compatibilidad entre expertos y cuerpo producidos por pipelines distintos.
- Pruebas de rendimiento en GPU de gama media: con 14,62 GiB de pesos y 73,55 tok/s en una RTX 3070 de 8 GB usando `--cpu-moe`, es un caso práctico de referencia para medir throughput offloading de expertos en hardware consumer.
- Aprendizaje sobre desglose de decisión en evaluación de modelos: los veredictos separados `MUR` (calidad) y `DEBIT_TENU` (rendimiento) con umbrales predefinidos sirven como plantilla de informe para equipos de evaluación.
- Referencia negativa de publicación de artefactos: el repositorio documenta tamaño, SHA-256 y manifiesto de cada fichero, útil como plantilla para publicar artefactos de investigación reproducibles con trazabilidad completa.

## Benchmarks y rendimiento

Evaluación con un proxy de MMLU de 570 preguntas (10 por asignatura, 5-shot, greedy), en una RTX 3070 de 8 GB con `-np 1 -ngl 99 --jinja --reasoning-effort off -c 8192 --cpu-moe --moe-cache-mib 4000`:

| Variante | Correctas | MMLU proxy | KL respecto a v3 | Acuerdo de argmax con v3 |
|---|---:|---:|---:|---:|
| `AD-IQ2-Quality-v3` (referencia) | 470/570 | 82,46% | - | - |
| AtomicChat `AD-IQ1-PLE4-Mixed-v1` (contexto) | 451/570 | 79,12% | 0,195 nat | 474/570 |
| H (este repositorio) | 435/570 | 76,32% | 0,295 nat | 464/570 |

Estadísticos adicionales:

| Métrica | Valor |
|---|---|
| Diferencia emparejada H − v3 | -6,14 puntos, IC 95% [-9,23, -3,05], McNemar exacto p = 0,000155 |
| Concordancia de aciertos (570 preguntas) | Ambos correctos 411; solo H 24; solo v3 59; ninguno 76; 106 respuestas difieren |
| KL(H \|\| v3) sobre las cuatro opciones | 0,295 nat (SEM 0,026, t = 11,5) |
| KL en las 464 preguntas con argmax coincidente | 0,150 nat |
| Desplazamiento del margen de la respuesta correcta | -0,891 ± 0,074 nat (t = -12,0) |
| Desplazamiento del log-prob de la respuesta correcta | -0,128 ± 0,030 nat |
| Diferencia emparejada H − PLE4 | -2,81 puntos, IC 95% [-5,42, -0,20], p = 0,0479 (solo H 21, solo PLE4 37) |
| Veredicto de calidad (regla: MUR si precisión ≤ 451 o KL ≥ 0,15 nat) | `MUR` (ambas condiciones cumplidas) |
| Throughput | 73,55 tok/s de mediana en tres pasadas, dispersión del 1,1%, con `-np 1 -ngl 99 -c 2048 -ub 512 -t 12 -fa on --cpu-moe --moe-cache-mib 4900` |
| Veredicto de rendimiento (límite preregistrado 60 tok/s) | `DEBIT_TENU` (por encima del límite) |
| Decisión final | `MUR` |

## Requisitos de hardware

- Los pesos ocupan 14,62 GiB en GGUF; no caben en una GPU consumer de 8 GB, por lo que la ejecución medida usó offloading de expertos a CPU con `--cpu-moe` y caché parcial de 4000 o 4900 MiB en GPU.
- Hardware de referencia de las mediciones: una RTX 3070 de 8 GB, con 12 hilos de CPU (`-t 12`).
- No se proporcionan datos de VRAM para otras configuraciones (por ejemplo, carga completa en A100, H100 o RTX 4090) ni de despliegue sin offloading.
- Opciones de despliegue: llama.cpp / llama-server, con soporte de GGUF dividido (requiere ambos shards), plantilla jinja, flash attention y expertos en CPU.
- Rendimiento conocido: 73,55 tok/s de mediana en decodificación (tres pasadas, 1,1% de dispersión) en la configuración descrita; la latencia no se reporta.
- No se dispone de estimaciones para vLLM, Ollama, TGI ni otros motores.

## Comparativa con modelos similares

| Modelo | Contexto | Calidad MMLU proxy | Licencia | Disponibilidad |
|---|---|---|---|---|
| H (este repositorio) | No disponible (ejecutado a 8192) | 76,32% (435/570) | Apache 2.0 | GGUF, 14,62 GiB, 0 descargas |
| AtomicChat `AD-IQ2-Quality-v3` | No disponible | 82,46% (470/570) | Apache 2.0 | GGUF de AtomicChat |
| AtomicChat `AD-IQ1-PLE4-Mixed-v1` | No disponible | 79,12% (451/570) | Apache 2.0 | GGUF de AtomicChat |
| Qwen/Qwen4-35B-A3B (base en F32) | No disponible | No disponible | Apache 2.0 | Modelo base oficial |

Los tres GGUF comparados comparten arquitectura y proceden del mismo modelo base, por lo que la diferencia relevante es la calidad medida y el origen de los tensores. No se dispone de comparación frente a cuantizaciones de terceros (por ejemplo, Unsloth o QuantFactory) ni frente a modelos OpenAI.

## Limitaciones y advertencias

- El artefacto no es una versión oficial de Qwen ni de AtomicChat y no está adoptado para servicio; la decisión preregistrada fue `MUR` por caída de calidad de 6,14 puntos y KL de 0,295 nat.
- Aunque el throughput mejora (73,55 tok/s frente a 60 de límite), el autor deja claro que la velocidad no cambia el veredicto de calidad.
- La atribución causal al ancho de bits de los expertos es inválida: los expertos PLE4 vienen de un pipeline distinto (93 chunks) que el cuerpo (9412 chunks), y no se dispone del modelo F32 para aislar el motivo de la degradación.
- La evaluación cubre solo conocimiento general con 570 preguntas; no se midieron código, francés, razonamiento ni contexto largo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la caída de log-prob de la respuesta correcta (-0,128 nat) y del margen (-0,891 nat) sugiere menor fiabilidad en opciones correctas.
- Los requisitos exactos de VRAM para carga completa no se detallan; en un equipo sin CPU con RAM suficiente y caché MoE configurada, la inferencia puede no ser viable.
- Licencia Apache 2.0 del modelo base y de las cuantizaciones; no se indica ninguna restricción adicional de uso comercial, pero al ser un artefacto de investigación no se recomienda su uso en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/cheurteen/Qwen4-35B-A3B-Experimental-H-ExpertsPLE4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Datasets del autor: `Cheurteen/bonsai2-information-cliff-records`, `Cheurteen/bonsai2-ternary-subbit-records`, `Cheurteen/bonsai2-ternary-weight-editing-records`, `Cheurteen/bonsai2-ternary-serving-records`, `Cheurteen/bonsai2-subbit-artifacts`, `Cheurteen/bonsai2-qwen4-records`, `Cheurteen/bonsai2-campaign-records` (perfiles en https://huggingface.co/Cheurteen)
