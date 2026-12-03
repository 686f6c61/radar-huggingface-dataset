# midagedev/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview es un modelo de lenguaje de gran escala desarrollado por Baidu, publicado originalmente en Hugging Face bajo el identificador `baidu/ERNIE-5.5-Flash-Preview`. Se trata de un modelo con arquitectura Mixture-of-Experts (MoE) de aproximadamente 279.600 millones de parametros totales, orientado a generacion de texto y disponible en ingles y chino. Esta ficha concreta documenta la version cuantizada en GGUF publicada por el usuario `midagedev`, un repack sin perdida (lossless) pensado exclusivamente para el motor de inferencia bloomery.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de casi 280.000 millones de parametros en hardware de consumo mediante una estrategia de offload: los pesos densos permanecen en FP8 con escalas de bloque de 128, mientras que los expertos enrutados se almacenan en MXFP4. El resultado es un archivo de 155,08 GB repartido en cuatro shards, que puede servirse con una unica GPU de 32 GB dejando la mayor parte de los expertos en la CPU del host.

El modelo base emplea un cabezal de borrador DSpark (`model.mtp.*`) para decodificacion especulativa, aunque ese componente no se incluye en esta cuantizacion. La licencia es Apache-2.0, lo que facilita su uso comercial, si bien el formato GGUF propietario de bloomery limita la portabilidad a otros runners.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 279.591.527.903 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con escalas de bloque de 128 (pesos densos) y MXFP4 (expertos enrutados); formato propietario `FP8_B128` de bloomery |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (propietario de bloomery, no compatible con llama.cpp), 4 shards, 155.077.929.376 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts: los pesos densos se almacenan en FP8 con escalas de bloque de 128 elementos y los expertos enrutados en MXFP4. El checkpoint original incluye un cabezal de borrador DSpark (`model.mtp.*`, 11 GB) que presumiblemente habilita decodificacion especulativa multi-token, pero no se ha incluido en esta cuantizacion. El repack conserva los 1.552 tensores tal cual, sin recuantizar ningun peso, mediante la herramienta `bloomery-quantize` con la opcion `--tensor-type-file '\.weight$=fp8_b128'`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del repack no documenta el proceso de entrenamiento del modelo original, solo el proceso de conversion a GGUF.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y resolucion de problemas, evidenciado por un 69,3 % en KMMLU (muestra de 300 preguntas).
- Generacion de codigo de alta calidad: 98,8 % en HumanEval y 93,9 % en HumanEval+ sobre 164 problemas.
- Arquitectura MoE con enrutamiento de expertos, lo que permite activar solo una fraccion de los parametros por token.
- Soporte de decodificacion especulativa mediante el cabezal DSpark en el checkpoint original (no incluido en esta cuantizacion).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: con un 98,8 % en HumanEval, el modelo es adecuado para autocompletado y sintesis de funciones en pipelines de CI/CD, aunque requiere un host con ~150 GB de RAM y una GPU de 32 GB para servirse.
- Asistencia de programacion en entornos con GPU unica: el offload de expertos a CPU permite desplegar un modelo de 280.000 millones de parametros en una estacion de trabajo con una RTX 5090 y 256 GB de RAM, sin necesidad de clúster multi-GPU.
- Procesamiento de documentacion tecnica en chino e ingles: el modelo cubre ambos idiomas y puede emplearse para traduccion, resumen y extraccion de informacion en corpus bilingues.
- Evaluacion de modelos MoE a gran escala en investigacion: el repack facilita experimentos de serving con offload CPU/GPU sin requerir el checkpoint oficial completo.
- Generacion de codigo en lote (batch): con un throughput de prefilling de ~117 tok/s y decodificacion de ~35 tok/s en el hardware de referencia, es viable para tareas offline de generacion masiva.
- Prototipado de asistentes conversacionales bilingues: la ventana de contexto no esta documentada, por lo que se recomienda validar la longitud efectiva antes de desplegar conversaciones multi-turno largas.
- Benchmarking de motores de inferencia: al ser un GGUF especifico de bloomery, sirve para comparar el rendimiento de este motor frente a alternativas en cargas MoE con offload.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 5090 de 32 GB con host de 32 nucleos AVX2 y 256 GB de RAM, bloomery 0.3.17 con archivo `sm120a` y valores por defecto de serving (medias de dos rondas):

| Metrica | Valor |
|---|---|
| Prefill 512 tokens (pp 512) | 117,78 tok/s |
| Prefill 4096 tokens (pp 4096) | 115,80 tok/s |
| Decodificacion a profundidad 512 | 35,40 tok/s |
| Decodificacion a profundidad 4096 | 32,11 tok/s |

Calidad (misma maquina y build, medida con toktape, intervalos de confianza al 95 %):

| Benchmark | Resultado |
|---|---|
| KMMLU (primeras 300) | 69,3 % [63,9; 74,3] |
| HumanEval (164) | 98,8 % [95,7; 99,7] |
| HumanEval+ (164) | 93,9 % [89,1; 96,7] |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM: se necesita una GPU de 32 GB para alojar los pesos densos, las tiendas KV y los expertos que quepan. En una tarjeta de 32 GB entran 1.369 de 21.504 expertos; los 20.135 restantes (134,6 GB) residen en la CPU.
- RAM del host: aproximadamente 150 GB para cargar el archivo completo.
- GPU recomendadas: RTX 5090 de 32 GB (unica configuracion documentada por el autor). No se documenta soporte para A100, H100 ni otras GPU.
- GPU de consumo: si, cabe en una RTX 5090 de 32 GB con offload a CPU. No se documenta su funcionamiento en tarjetas de menor VRAM.
- Sistema operativo: Linux con tarjeta NVIDIA.
- Motor de despliegue: exclusivamente bloomery 0.3.17 o superior (`bloomery-serve`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que usa el tipo `FP8_B128` propietario.
- Latencia y throughput: 117,78 tok/s en prefill de 512 tokens, 35,40 tok/s en decodificacion a profundidad 512 y 32,11 tok/s a profundidad 4096, segun las mediciones del autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables (parametros, contexto, rendimiento o licencia) en la informacion proporcionada. El modelo base `baidu/ERNIE-5.5-Flash-Preview` seria el termino de comparacion natural, pero no se han facilitado sus especificaciones ni sus resultados de benchmarks. Tampoco se documentan alternativas MoE de tamano similar en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (GGUF, midagedev) | 279,6 B | no disponible | Apache-2.0 | GGUF bloomery | Hugging Face |
| baidu/ERNIE-5.5-Flash-Preview | 279,6 B | no disponible | Apache-2.0 | safetensors | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `FP8_B128` solo lo lee bloomery; llama.cpp y otros lectores GGUF no cargaran el archivo.
- Requisito de hardware elevado: ~150 GB de RAM en el host ademas de una GPU de 32 GB, lo que excluye la mayoria de estaciones de trabajo convencionales.
- Cobertura linguistica limitada a ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones multi-turno largas o tareas de retrieval con documentos extensos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de sesgos.
- El cabezal de decodificacion especulativa DSpark no esta incluido, por lo que se pierde la aceleracion que aportaria en el checkpoint original.
- El autor declara haber usado un asistente de IA (Claude Code) para preparar la subida, lo que conviene tener en cuenta al auditar la reproducibilidad del repack.
- Licencia Apache-2.0 permisiva para uso comercial, pero sujeta a las condiciones del modelo base de Baidu; conviene revisar la licencia del checkpoint original.
- Solo 1 like y 2.256 descargas en el momento de la consulta: comunidad pequena y poca validacion externa del repack.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/midagedev/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base en Hugging Face: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Motor de inferencia bloomery: https://github.com/midagedev/bloomery
