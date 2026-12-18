# AtomicChat/NemoChonk-Nano-95B-A7B-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AtomicChat. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token, disenado para generacion de texto conversacional. La ficha se centra en los builds GGUF, que permiten ejecutar el modelo en hardware local mediante llama.cpp.

El modelo resuelve el problema de desplegar un MoE de gran tamano en GPUs con memoria limitada: las cuantizaciones van desde IQ1_S (23,91 GB) hasta Q4_K_M (59,05 GB), con presets intermedios que equilibran precision y huella de memoria. Es relevante ahora porque las builds requieren una pull request concreta de llama.cpp (PR #35028 de ngxson) y sacrifican capacidades del modelo original (vision, MTP, atencion dispersa de contexto largo) para priorizar la inferencia en texto con hasta 2.048 tokens por secuencia.

La licencia es mistral-5-ecosystem-open-weight-license, con restricciones que deben revisarse antes de uso comercial. Los builds IQ1_S e IQ2 estan marcados como experimentales o de baja precision, y el autor documenta resultados de calidad limitados en pruebas manuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer con componentes SSM e indexer (segun referencias a proyecciones SSM alpha/beta e indexer en la model card) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (segun el sufijo A7B del nombre) |
| Longitud de contexto | 2.048 tokens por secuencia (limite de estas builds GGUF; el modelo original registra un contexto mayor en metadatos) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tabla de variantes GGUF disponibles:

| Variante | Tamano | Notas |
|---|---:|---|
| IQ1_S | 23,91 GB | Experimental, 50 tensores de expertos en IQ1_S |
| IQ2_XXS | 28,95 GB | Con matriz de importancia |
| IQ2_S | 28,79 GB | Con matriz de importancia |
| IQ2_M | 34,71 GB | Con matriz de importancia |
| Q3_K_M | 47,57 GB | Build de precision media |
| MXFP4_MOE | 53,38 GB | Conserva expertos MXFP4 originales, resto en Q8_0 |
| Q4_K_M | 59,05 GB | Re-cuantiza expertos MXFP4 a Q4_K y Q6_K |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95.192.439.439 parametros con aproximadamente 7.000 millones activos por token, lo que permite un coste computacional por token mucho menor que un modelo denso del mismo tamano. La model card menciona componentes de tipo SSM (proyecciones alpha y beta) y un indexer, lo que apunta a una arquitectura hibrida que combina atencion con mecanismos de estado recurrente o disperso. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Las cuantizaciones de baja precision (IQ1_S, IQ2) se generaron con una matriz de importancia obtenida sobre el checkpoint original con el corpus de calibracion de AtomicChat (192 secuencias de 512 tokens). De los 14.336 pares capa-experto, 14.303 recibieron tokens (99,77%); los 33 restantes no tuvieron datos de calibracion especificos. Los presets IQ2 mantienen el indexer y las proyecciones SSM alpha/beta en Q8_0 cuando la forma lo permite. En IQ1_S, 50 tensores de expertos enrutados usan IQ1_S, las proyecciones down de expertos usan Q2_K en los bloques 3 y 4 e IQ2_XXS en los bloques 5, 7, 36 y 37; los 992 tensores no-expertos se verificaron byte a byte contra el origen MXFP4_MOE, incluidos 402 tensores en Q8_0.

## Capacidades

- Generacion de texto conversacional en modo solo texto.
- Razonamiento y generacion de codigo (capacidad esperable en un MoE de este tamano, aunque no documentada explicitamente en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas soportados no se documentan.
- Vision: no soportada en estas builds GGUF (explicitamente indicado).
- MTP (multi-token prediction): no soportado en estas builds.
- Atencion dispersa de contexto largo: no soportada en estas builds.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente conversacional local en GPU de gama alta: con el preset Q4_K_M (59,05 GB) o MXFP4_MOE (53,38 GB) se puede desplegar un MoE de 95B en una GPU de 80 GB (A100/H100) o en dos GPU de 48 GB, ofreciendo hasta 2.048 tokens por secuencia para dialogos multi-turno moderados.
- Procesamiento por lotes en servidores con memoria limitada: los presets IQ2 (28-35 GB) permiten ejecutar el modelo en GPU de 40-48 GB con una calidad reducida pero funcional, adecuado para tareas de clasificacion, resumen o extraccion de informacion donde no se requiere maxima precision.
- Evaluacion experimental de cuantizaciones extremas: IQ1_S (23,91 GB) sirve para investigar el limite practico de compresion de un MoE de 95B en una sola GPU de 24 GB (como una RTX 4090 o A10), aunque el autor documenta fallos concretos (traduccion incorrecta, ausencia de respuesta en una pregunta de cultura general).
- Pipelines de generacion de texto en entornos air-gapped: al ser GGUF y ejecutarse con llama.cpp, el modelo puede correr sin conexion en infraestructura propia, util para entornos con requisitos de privacidad.
- Prototipado de aplicaciones conversacionales con contexto corto: la ventana de 2.048 tokens es suficiente para tareas de chat de una o dos interacciones, resumen de documentos cortos o generacion de respuestas a partir de prompts estructurados.
- Benchmarking de hardware: las distintas variantes permiten medir throughput y latencia de un MoE de 95B en diferentes configuraciones de GPU y cuantizacion, comparando el compromiso precision-memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas manuales del build IQ1_S: 8 respuestas exactas sobre 10 prompts cortos tanto con limite de generacion de 256 como de 768 tokens; con 768 tokens no dio respuesta final a la capital de Italia y tradujo incorrectamente "good morning" al espanol. El autor indica que estas comprobaciones no miden la precision general.

Datos de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| GPU de prueba | 1x NVIDIA A10 |
| Parametros de ejecucion | `-ngl 99 -c 2048 -np 1 -b 128 -ub 128` |
| Memoria GPU maxima | 22.431 MiB (21,91 GiB) |
| Throughput | No disponible |
| Latencia | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24 GB (IQ1_S, 23,91 GB de pesos) y 60 GB (Q4_K_M, 59,05 GB de pesos), mas la cache de contexto y los buffers de computo. El autor midio 22.431 MiB en una A10 con IQ1_S y contexto de 2.048 tokens.
- GPU recomendadas: A100 80 GB o H100 para Q4_K_M y MXFP4_MOE; A100 40 GB o L40S para Q3_K_M e IQ2_M; RTX 4090 (24 GB) o A10 solo para IQ1_S, con margen muy ajustado.
- Cabe en consumer GPU: solo IQ1_S (23,91 GB) entra en una RTX 4090 de 24 GB, y con muy poco margen para cache y buffers. IQ2_XXS e IQ2_S (28-29 GB) no caben en una consumer GPU de 24 GB.
- Opciones de despliegue: llama.cpp con la PR #35028 de ngxson (commit probado 56489a5). No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota critica: es obligatorio fijar el contexto explicitamente (por ejemplo `-c 2048`), aunque los metadatos GGUF registren el contexto original de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-GGUF (AtomicChat) | 95,19B | ~7B | 2.048 tokens (builds GGUF) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,19B | ~7B | No disponible (mayor que las builds GGUF) | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Otras alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; las pruebas manuales del build IQ1_S muestran errores factuales (capital de Italia sin respuesta) y de traduccion.
- Limitacion de contexto: 2.048 tokens por secuencia en estas builds GGUF, muy por debajo del contexto original del modelo base. Es imprescindible fijar el contexto explicitamente en llama.cpp.
- Capacidades eliminadas: sin vision, sin MTP y sin atencion dispersa de contexto largo.
- Dependencia de una PR no fusionada: requiere llama.cpp PR #35028 de ngxson (commit probado 56489a5); otras versiones pueden no funcionar.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; revisar terminos antes de uso comercial.
- Builds experimentales: IQ1_S esta marcado como experimental y los presets IQ2 intercambian precision por memoria; el autor advierte que los archivos pequenos degradan la calidad.
- Cobertura de calibracion incompleta: 33 de 14.336 pares capa-experto no recibieron datos de calibracion en la matriz de importancia.
- Repo de 388,8 GB: el espacio en disco necesario para descargar todas las variantes es muy elevado.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora/tree/7c6e80da63170ebabb3110800b377309240f79de/builds/mistral-small-4-moe
- llama.cpp PR #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/56489a569ded577e5420cedb839c47f0b338a17a
- Licencia: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/blob/main/LICENSE.md
