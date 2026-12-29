# Gavin-chen/Muse-Glimmer-1.5-30B-Q3_8-Q2_8-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Q3_8-Q2_8-GGUF es un repositorio de checkpoints GGUF pre-cuantizados de Muse-Glimmer-1.5-30B, un modelo conversacional de aproximadamente 27.850 millones de parametros (27,85B) publicado por el usuario Gavin-chen. Los pesos se derivan de la version nativa en BF16 alojada por Unsloth (unsloth/Muse-Glimmer-1.5-30B-GGUF, 51,90 GiB) y se cuantizan con la matriz de importancia imatrix de Unsloth, evitando la perdida de una recuantizacion intermedia en 4 bits.

El repositorio distribuye cuatro variantes de una familia de cuantizacion asimetrica por microbloques denominada Q3_8, Q3_16, Q2_8 y Q2_16, con bloques de 256 elementos (QK = 256) y precision mixta estatica sin dependencias de kernels IQ. La variante mas grande ocupa 12,21 GiB y la mas pequena 8,66 GiB, lo que situa la inferencia al alcance de GPU de consumo de 8 a 12 GB de VRAM.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de casi 28B parametros en hardware modesto, aunque exige un fork especifico de llama.cpp (Gavin0725/llama.cpp-q3_8) cuyos tipos de cuantizacion aun no han sido integrados en el repositorio principal de llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye evaluaciones de perplejidad ni de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base conversacional; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (27,85B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw), Q3_16 (3,3125 bpw), Q2_8 (2,5625 bpw), Q2_16 (2,3125 bpw); bloques QK = 256, 2x SoA, alineacion de 2 bytes, precision mixta estatica |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16 nativo con imatrix de Unsloth) |

Detalle de los ficheros incluidos:

| Fichero | Formato | Tamano | BPW efectivo | Prueba de generacion |
|---|---|---:|---:|---|
| Muse-Glimmer-1.5-30B-Q3_8.gguf | Q3_8 | 12,21 GiB | 3,7654 | PASS |
| Muse-Glimmer-1.5-30B-Q3_16.gguf | Q3_16 | 11,30 GiB | 3,4860 | PASS (cabe en 12 GB de VRAM) |
| Muse-Glimmer-1.5-30B-Q2_8.gguf | Q2_8 | 9,30 GiB | 2,8684 | PASS |
| Muse-Glimmer-1.5-30B-Q2_16.gguf | Q2_16 | 8,66 GiB | 2,6704 | PASS |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones del estado oculto. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

El proceso de cuantizacion si esta descrito con detalle. Los cuatro checkpoints GGUF se generan directamente desde los pesos BF16 nativos de unsloth/Muse-Glimmer-1.5-30B-GGUF (51,90 GiB) empleando la matriz de importancia imatrix_unsloth.gguf_file, lo que evita la perdida asociada a recuantizar desde una representacion intermedia de 4 bits. La familia de cuantizacion utiliza microbloques de QK = 256 elementos con codificacion de espejo asimetrica sin sesgo, disposicion 2x SoA, alineacion de 2 bytes y precision mixta estatica por defecto, sin dependencias de kernels IQ. Las cuatro variantes superaron una prueba de humo de generacion determinista con llama-completion -ngl 16 --temp 0.

Existe una propuesta de RFC (Discussion #35883) y un PR orientado a CPU (PR #35964) en el repositorio principal de llama.cpp para integrar estos tipos de cuantizacion; en el momento de la consulta, la carga exige el fork Gavin0725/llama.cpp-q3_8. El autor no ha ejecutado evaluaciones completas de perplejidad (WikiText-2) ni de divergencia KL en el modelo de 30B por disponer de una GPU de portatil con 8 GB de VRAM, y solicita informes de la comunidad en GPU de 12 a 24 GB o Apple Silicon.

## Capacidades

- Generacion de texto de caracter conversacional (etiqueta conversational en el Hub), con modo de conversacion compatible mediante la bandera -cnv de llama-cli.
- Ejecucion local en llama.cpp a traves de un fork especifico que implementa los tipos Q3_8, Q3_16, Q2_8 y Q2_16.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), pensada para despliegues con API compatible con el esquema de endpoints.
- Razonamiento, generacion de codigo, matematicas, vision, tool calling, capacidades de agente, modo thinking, audio y multilingueismo: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion en portatil con GPU de 8 GB: la variante Q2_16 (8,66 GiB) es la unica de la familia que se aproxima al presupuesto de una GPU de portatil de 8 GB, permitiendo probar un modelo de 27,85B en local con el fork de llama.cpp y la bandera -ngl 16 usada en las pruebas de humo.
- Despliegue en GPU de 12 GB: la variante Q3_16 (11,30 GiB) cabe en 12 GB de VRAM segun la model card, lo que la convierte en la opcion de mayor calidad razonable para tarjetas de gama media como la RTX 3060 de 12 GB o la RTX 4070.
- Servicio conversacional con llama-cli en modo -cnv: el modelo se distribuye con etiqueta conversational y la verificacion del autor emplea llama-completion en modo conversacion, por lo que es directamente utilizado como asistente de chat local sin plantilla adicional documentada.
- Offline y entornos sin conectividad: al ser pesos GGUF de un unico fichero y ejecutarse con llama.cpp, el modelo puede correr en estaciones de trabajo aisladas, lo habitual en entornos de investigacion con restricciones de red o de confidencialidad de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (de 2,6704 a 3,7654 bpw efectivos) generados desde el mismo BF16 con la misma imatrix, lo que permite medir la degradacion de calidad frente al tamano de forma controlada.
- Pruebas de integracion con endpoints compatibles: la etiqueta endpoints_compatible sugiere su uso en servidores de inferencia que exponen una API de endpoints; conviene validar la compatibilidad del fork antes de integrarlo en produccion.
- Investigacion sobre esquemas de cuantizacion: el PR #35964 y la Discussion #35883 en llama.cpp permiten a desarrolladores de sistemas validar el rendimiento de la familia Q3_8/Q2_8 en CPU y reportar metricas de throughput y perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ejecuto evaluaciones completas de perplejidad WikiText-2 ni de divergencia KL para el modelo de 30B, y que la unica verificacion realizada fue una prueba de humo de generacion determinista (PASS en las cuatro variantes). El informe de benchmarks referenciado (BENCHMARK_REPORT.md) cubre modelos de 230M, 1,8B, 9B y 12B, no el de 30B.

## Requisitos de hardware

- VRAM estimada: 12,21 GiB para Q3_8, 11,30 GiB para Q3_16, 9,30 GiB para Q2_8 y 8,66 GiB para Q2_16, solo para el peso del modelo; hay que anadir el espacio de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay datos especificos del autor para este modelo. Por tamano de pesos, Q3_16 se declara apta para 12 GB de VRAM; Q3_8 encaja en 16 GB sin margen amplio para contexto largo; Q2_8 y Q2_16 apuntan a 10-12 GB con contexto reducido.
- GPU de consumo: si, segun los tamanos. Una RTX 4090 (24 GB) aloja cualquiera de las cuatro variantes con margen para cache KV; una RTX 3060 de 12 GB admite Q3_16, Q2_8 y Q2_16; una GPU de 8 GB solo admite Q2_16 si se limita estrictamente el contexto.
- Opciones de despliegue: llama.cpp, exclusivamente mediante el fork Gavin0725/llama.cpp-q3_8 (requerido para cargar los tipos Q3_8, Q3_16, Q2_8 y Q2_16). Compatibilidad con vLLM, Ollama y TGI: no disponible; estos motores no implementan los tipos de cuantizacion propietarios del fork.
- Compilacion indicada por el autor: cmake con -DGGML_CUDA=ON y -DCMAKE_CUDA_ARCHITECTURES=native, seguida de llama-cli -m <fichero> -ngl 99 -cnv.
- Latencia y throughput: no disponible. El autor solicita reportes de la comunidad en GPU de 12-24 GB y Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este repo, GGUF Q3_16) | 27,85B | no disponible | solo prueba de humo PASS | apache-2.0 | 0 descargas, 0 likes |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (BF16 base) | 27,85B | no disponible | no disponible | apache-2.0 | repositorio base de Unsloth |
| Otras cuantizaciones del mismo modelo (Q4/Q5/Q6/Q8 estandar) | 27,85B | no disponible | no disponible | apache-2.0 | compatibles con llama.cpp principal |

Comparativa de tamano dentro de la propia familia:

| Variante | BPW efectivo | Tamano | Fichero |
|---|---:|---:|---|
| Q3_8 | 3,7654 | 12,21 GiB | 12,21 GiB |
| Q3_16 | 3,4860 | 11,30 GiB | 11,30 GiB |
| Q2_8 | 2,8684 | 9,30 GiB | 9,30 GiB |
| Q2_16 | 2,6704 | 8,66 GiB | 8,66 GiB |

No se dispone de datos de modelos comparables de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork: los ficheros GGUF no se cargan en el llama.cpp oficial; es obligatorio usar Gavin0725/llama.cpp-q3_8 hasta que se acepten el RFC #35883 y el PR #35964. Esto complica el mantenimiento y las actualizaciones de seguridad.
- Ausencia total de evaluaciones de calidad: no hay perplejidad, ni KLD, ni benchmarks de tarea para el modelo de 30B. La unica evidencia de funcionamiento son pruebas de humo de generacion determinista con temperatura 0.
- Cuantizaciones de 2 bits: Q2_8 y Q2_16 operan por debajo de 3 bpw efectivos, un regimen historicamente asociado a degradacion notable en razonamiento y codigo. No hay datos publicados que cuantifiquen esa perdida en este modelo.
- Advertencia sobre la matriz de importancia: la imatrix_unsloth.gguf_file no se distribuye en este repositorio; el proceso de cuantizacion no es reproducible solo con los ficheros publicados.
- Riesgo de alucinacion: no evaluado por el autor; no hay informes de fiabilidad factologica ni de tasas de alucinacion.
- Idiomas: no se declaran idiomas soportados en los metadatos, por lo que el rendimiento en castellano u otros idiomas distintos del ingles es desconocido.
- Contexto: no se documenta la longitud de contexto nativa; el consumo de VRAM de la cache KV es incierto y puede inviabilizar contextos largos en GPU de 8-12 GB.
- Licencia: apache-2.0 en los metadatos, lo que en principio permite uso comercial. Conviene verificar la licencia efectiva del modelo base de Unsloth antes de un despliegue comercial, ya que este repositorio solo contiene derivados cuantizados.
- Madurez: 0 descargas y 0 likes, creado y actualizado el 28 de diciembre de 2026 en un margen de pocos minutos. No existe validacion de la comunidad ni soporte del autor.
- Riesgo de integracion: la etiqueta endpoints_compatible no viene acompanada de documentacion sobre el formato de servidor ni de pruebas de carga; debe validarse antes de cualquier uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gavin-chen/Muse-Glimmer-1.5-30B-Q3_8-Q2_8-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Fork de llama.cpp para Q3_8/Q3_16/Q2_8/Q2_16: https://github.com/Gavin0725/llama.cpp-q3_8
- Informe de benchmarks (modelos 230M, 1,8B, 9B y 12B): https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
- Discusion/RFC en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/35883
- PR orientado a CPU en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35964
