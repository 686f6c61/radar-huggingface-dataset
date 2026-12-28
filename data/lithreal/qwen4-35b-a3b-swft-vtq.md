# Lithreal/Qwen4-35B-A3B-SWFT-VTQ

## Resumen

Lithreal/Qwen4-35B-A3B-SWFT-VTQ es un paquete de dos cuantizaciones GGUF en formato VTQ 1.0 del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo base de Qwen4-35B-A3B (arquitectura MoE de 35B de parametros totales y 3B activos, segun la nomenclatura del identificador). El publicador es Lithreal, y el trabajo consiste en recomprimir el checkpoint BF16 original mediante la tecnica VTQ (perfiles de 4.0 y 3.4 bits por peso efectivos) manteniendo intactos los pesos PLE (per-layer embedding) cuantizados en IQ4_NL procedentes de la release GGUF de UkisAI.

El problema que resuelve es el de ejecutar un modelo MoE de 35B en hardware limitado sin perder excesiva calidad: los ficheros ocupan 17,96 GB (nucleo) + 11,52 GB (PLE) en el perfil 4.0 bpw, y 15,26 GB + 11,52 GB en el 3.4 bpw, frente a los 56.376.690.560 parametros del checkpoint completo. Segun el autor, ambos perfiles caben en dos V100 PCIe de 16 GB con los expertos enrutados en VRAM y la tabla PLE en la cache de paginas del host.

Es relevante ahora porque introduce un formato de cuantizacion (VTQ) no soportado por los runtimes GGUF habituales, probado exclusivamente con CUDAXceed 1.0.1 y orientado a GPUs Volta (V100). El modelo es textual conversacional y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B del identificador; dato no verificado en la model card) |
| Longitud de contexto | 8.192 tokens en la configuracion de ejemplo del autor; maximo nativo no disponible |
| Tipos de cuantizacion | VTQ 1.0 en 4.0 bpw y 3.4 bpw (nucleo); PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por perfil) |

Detalle de los perfiles:

| Perfil | Bits por peso medidos (nucleo) | Shard nucleo | Shard PLE |
| --- | ---: | ---: | ---: |
| 4.0 bpw | 4,001295 | 17,96 GB | 11,52 GB |
| 3.4 bpw | 3,399308 | 15,26 GB | 11,52 GB |

El tamano total del repositorio es de 44,7 GB e incluye ambos perfiles.

## Arquitectura y entrenamiento

La cuantizacion se ha generado a partir del checkpoint BF16 original de ukisai/Swift-Qwen4-35B-A3B (revision 1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f), que a su vez deriva de Qwen4-35B-A3B. El modelo es de tipo mixture of experts con 56,4B de parametros totales; la model card no documenta el numero de expertos, el ratio de activacion, la profundidad ni la composicion del dataset de entrenamiento del modelo base, por lo que esos datos no estan disponibles.

De la informacion proporcionada solo se conoce el tratamiento de cuantizacion: el autor aplica VTQ 1.0 al nucleo de tensores con dos objetivos de bits por peso (4,001295 y 3,399308), mientras que la tabla PLE reutiliza los pesos IQ4_NL de la release GGUF de UkisAI (revision 13978aa0c053a7fc10fd10b8e68daf6bb4627f10), preservando el payload y actualizando unicamente los metadatos GGUF. No se indica si hubo ajuste fino, calibracion especifica ni evaluacion de degradacion de calidad tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Razonamiento y codigo: no disponible; la model card no documenta capacidades especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Modo de razonamiento o etiquetas think: no disponible.
- Capacidades de vision o audio: no disponibles; el paquete contiene solo pesos de texto.

## Casos de uso

- Inferencia de un MoE de 35B en GPUs Volta de segunda mano: con dos V100 de 16 GB y CUDAXceed en modo pipeline parallel (`--gpu-mode pp --stages 0,1`), el autor reporta todos los expertos enrutados en VRAM y la PLE en cache de paginas del host, lo que permite desplegar el modelo sin GPU de 80 GB.
- Servidor HTTP local de bajo coste: la propia receta del autor levanta un endpoint compatible con OpenAI (`vx serve ... --port 8080 --slots 1 --max-active 1`) para un unico slot y contexto de 8192, adecuado para pruebas internas o prototipos.
- Evaluacion comparativa de formatos de cuantizacion: disponer de dos perfiles del mismo modelo con bits por peso medidos (4,001295 frente a 3,399308) y el mismo shard PLE permite medir la degradacion de calidad por bit de forma controlada.
- Despliegue efimero en entornos con RAM de host amplia: el reparto entre VRAM (expertos) y page cache del host (PLE) encaja en maquinas con mucha memoria de sistema y pocas GPU de 16 GB.
- Generacion interactiva de un solo usuario: las cifras de decodificacion medidas (64,13 tok/s en 4.0 bpw y 66,39 tok/s en 3.4 bpw) son suficientes para un asistente conversacional monousuario con contexto de 8192.
- Experimentacion academica con arquitecturas MoE cuantizadas fuera de los formatos estandar (Q4_K_M, etc.), siempre que se disponga de un runtime que entienda los tipos de tensor VTQ.
- Casos generales de generacion de texto, atendiendo al tag conversacional, aunque la model card no documenta tareas especificas ni benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta metricas de throughput medidas con un unico request de 4.214 tokens de entrada no cacheados y 160 tokens generados, sobre dos V100 PCIe de 16 GB:

| Perfil | Prefill (tok/s) | Decode (tok/s) |
| --- | ---: | ---: |
| 4.0 bpw | 1.002 | 64,13 |
| 3.4 bpw | 1.035 | 66,39 |

No hay datos de MMLU, HumanEval, GSM8K ni de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM minima estimada: con dos V100 PCIe de 16 GB (32 GB totales) el autor confirma que los expertos enrutados caben en VRAM en ambos perfiles; no se han publicado requisitos minimos para una sola GPU.
- Peso en disco: 29,48 GB por perfil 4.0 bpw (17,96 + 11,52 GB) y 26,78 GB por perfil 3.4 bpw (15,26 + 11,52 GB); el repositorio completo ocupa 44,7 GB.
- Memoria de host: la PLE (tabla de embeddings, 11,52 GB) se mantiene en la cache de paginas del host en la configuracion probada, por lo que se recomienda RAM del sistema holgada y suficiente como para retener 11,52 GB en cache.
- GPU recomendadas: V100 PCIe de 16 GB (unica configuracion validada, dos tarjetas en pipeline parallel); no hay informacion sobre A100, H100, RTX 4090 ni otras.
- GPU de consumo: no confirmado; el shard de nucleo (15,26 GB en 3.4 bpw) mas parte de la PLE no cabe en tarjetas de 16 GB de una sola pieza en su totalidad, y el despliegue depende del reparto VRAM/host.
- Runtimes: exclusivamente CUDAXceed 1.0.1 (commit fddef87dca41) segun el autor; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI, ya que los tipos de tensor VTQ no son GGUF estandar.
- Opciones de lanzamiento documentadas: `vx serve` con `--stages 0,1 --gpu-mode pp --ctx 8192 --kv f16 --slots 1 --max-active 1 --no-drafter --no-relax --ple-map`.
- Latencia y throughput: 1.002/1.035 tok/s de prefill y 64,13/66,39 tok/s de decode en la configuracion citada; la decodificacion especulativa aparece desactivada (`--no-drafter`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Lithreal/Qwen4-35B-A3B-SWFT-VTQ | 56,4B totales, 3B activos (segun nombre) | 8.192 en la receta del autor | Sin benchmarks; 64,13-66,39 tok/s decode en 2x V100 16 GB | Apache 2.0 | GGUF VTQ, solo previa peticion y con CUDAXceed |
| ukisai/Swift-Qwen4-35B-A3B | No disponible (mismo base) | No disponible | No disponible | Apache 2.0 (heredada) | BF16 original, pesos estandar |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | No disponible (mismo base) | No disponible | No disponible | Apache 2.0 (heredada) | GGUF con PLE en IQ4_NL, compatible con runtimes GGUF |
| Qwen/Qwen4-35B-A3B | 35B en el identificador | No disponible | No disponible | Apache 2.0 | Modelo oficial de Qwen |

La comparativa de rendimiento con alternativas no puede completarse porque ninguno de los modelos citados tiene benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado; no hay datos de calidad ni de evaluaciones tras la cuantizacion.
- Idiomas: el campo de idiomas del Hub esta vacio y la model card no los especifica, por lo que el soporte multilingue no puede darse por supuesto.
- Contexto: la receta de ejemplo usa 8192 tokens; el maximo nativo del modelo base no esta documentado.
- Compatibilidad: los GGUF emplean tipos de tensor VTQ no estandar. Hay que usar un runtime compatible (CUDAXceed 1.0.1) y no se garantiza su carga en llama.cpp, Ollama o vLLM.
- Empaquetado: cada perfil se compone de dos shards que deben descargarse juntos del mismo directorio; mezclarlos puede provocar errores de carga.
- Hardware: la unica configuracion validada son dos V100 de 16 GB; el despliegue depende de mantener la PLE en cache de paginas del host, lo que exige RAM suficiente y puede degradar la latencia si la cache se purga.
- Calidad de cuantizacion: no se publican evaluaciones comparativas entre 4.0 bpw y 3.4 bpw ni frente al BF16 original; el impacto en precision es desconocido.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo dia, por lo que es un artefacto sin validacion de terceros.
- Licencia: Apache 2.0, permisiva para uso comercial, pero orientada a software; el autor no documenta restricciones adicionales. Conviene verificar tambien las condiciones del modelo base y de la release GGUF original de UkisAI.
- Parametros activos: el dato "3B" se dedujo del identificador y no esta confirmado en la model card ni en los metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ
- Perfil 4.0 bpw: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ/tree/main/Swift-Qwen4-35B-A3B-VTQ-4.0bpw
- Perfil 3.4 bpw: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ/tree/main/Swift-Qwen4-35B-A3B-VTQ-3.4bpw
- Modelo base (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint BF16 original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f
- Release GGUF de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/13978aa0c053a7fc10fd10b8e68daf6bb4627f10
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime CUDAXceed: https://github.com/whguswka/CUDAXceed
- Checksums y manifiesto en el repositorio: SHA256SUMS y manifest.json
- Hoja de licencia: LICENSE
