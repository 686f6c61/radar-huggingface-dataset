# eightman999/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una distribucion en formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (con los comportamientos de rechazo suprimidos) del Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario eightman999 como cuantizacion lista para llama.cpp, con soporte para la arquitectura dividida del modelo original y decodificacion especulativa MTP.

El modelo base es un MoE de 35B parametros totales con 3B activos por token, compuesto por 40 capas: 30 Gated DeltaNet y 10 de atencion completa QSA. Incluye una tabla de embeddings por capa (PLE/Engram) de 20,5B parametros que se distribuye como fichero separado en Q8_0 para poder mantener el nucleo MoE dentro de una unica GPU de 24 o 32 GB.

La relevancia de esta ficha es practica: demuestra un patron de despliegue que permite ejecutar un MoE de 35B con contexto de hasta 262K tokens en hardware de consumo o GPUs de 32 GB, delegando la tabla PLE a RAM del sistema o NVMe mediante mmap. Incluye ademas borradores MTP que aportan entre un 39% y un 50% de mejora en velocidad de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas QSA full-attention, con tabla PLE (Per-Layer n-gram Embedding / Engram) y modulo MTP |
| Parametros totales | 35B en el nucleo MoE; 20,5B adicionales en la tabla PLE |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 262K tokens segun configuracion (64K, 131K y 262K documentados) |
| Tipos de cuantizacion | IQ4_NL, Q4_K_M, Q5_K_M (nucleo, con imatrix); PLE en Q8_0; MTP en Q4_K_M y Q8_0; tensores residuales en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split: nucleo MoE + PLE + MTP como ficheros separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal Gated DeltaNet (30 capas) con capas de atencion completa QSA (10 capas), un patron hibrido pensado para reducir el coste de atencion en contextos largos. Sobre esa columna vertebral se anade una tabla PLE de 20,5B parametros que actua como embedding n-gram por capa (denominada Engram en la model card), y un modulo MTP (Multi-Token Prediction) que sirve como borrador para decodificacion especulativa.

La variante abliterated de huihui-ai elimina los comportamientos de rechazo del modelo original mediante edicion de pesos; la model card no detalla el metodo exacto ni los datos empleados. La cuantizacion de esta ficha se realizo con llama-imatrix sobre 110 fragmentos de 512 tokens (56.320 tokens en total) procedentes de calibration_datav3.txt, calibrada sobre el modelo Q5_K_M + PLE Q8_0 con llama.cpp en el commit f7c9e79. Los tensores no cuantizados se mantienen en FP16 en lugar de BF16 para evitar el fallback a FP32 en GPUs Volta (sm_70) y Turing (sm_75).

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con solo 3B parametros activos por token.
- Procesamiento de contexto largo: hasta 262K tokens documentados con KV cache cuantizada q8_0/q4_0.
- Decodificacion especulativa MTP con aceptacion del 60-66% y ganancia de velocidad del 39-50%.
- Compatibilidad con llama.cpp mediante las flags --ple, --shard, -md y --spec-draft-n-max.
- Soporte de plantillas de chat via --jinja.
- Al no estar disponible la model card del modelo base, no se confirman capacidades de tool calling, agentes, vision o audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un MoE de 35B en una RTX 3090 o 4090 de 24 GB: usando IQ4_NL como nucleo y la PLE en RAM/NVMe, el modelo completo cabe en una sola GPU de consumo con contexto de 64K y MTP activo.
- Asistente de codigo en contexto largo: con 131K o 262K tokens de ventana se puede cargar un repositorio entero o varios ficheros grandes y mantener conversaciones multi-turno sobre el codigo sin truncar.
- Servidor de inferencia en V100 32GB: la configuracion Q5_K_M + MTP alcanza 114,4 t/s de decodificacion y 1.891 t/s de prefill, adecuada para servir a varios usuarios en un nodo con GPU antigua.
- Procesamiento de documentos extensos: la ventana de 262K permite resumir o extraer informacion de contratos, informes o transcripciones largas en una sola pasada.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como se comporta el modelo sin rechazos y comparar con el original en tareas de evaluacion de sesgos.
- Experimentacion con decodificacion especulativa: los borradores MTP incluidos permiten medir el impacto de la aceptacion especulativa en distintas cargas sin entrenar un draft propio.
- Prototipado en estaciones de trabajo con NVMe: el modo mmap con lazy-mode mantiene un RSS tipico de unos 2,3 GiB, por lo que un equipo con 16-32 GB de RAM puede ejecutar el modelo aunque la PLE no quepa en memoria.

## Benchmarks y rendimiento

Resultados de referencia medidos en una Tesla V100-PCIE-32GB (sm_70), Core i7-13700F, llama.cpp f7c9e79, prompt de 4.216 tokens y decodificacion de 256 tokens, con PLE Q8_0 en Optane P4800X:

| Configuracion (todas con PLE Q8_0) | VRAM | RSS host | Prefill (t/s) | Decode (t/s) | Aceptacion MTP |
|---|---:|---:|---:|---:|---:|
| Q5_K_M + mtp-Q4_K_M (n=3) + 131K (KV q8_0) | 30,1 GiB | 2,3 GiB | 1.891 | 114,4 | 66,3% |
| Q5_K_M + mtp-Q4_K_M (n=3) + 64K (KV f16) | 28,7 GiB | 2,2 GiB | 1.896 | 108,4 | 61,0% |
| Q4_K_M + mtp-Q4_K_M (n=3) + 64K (KV q8_0) | 23,9 GiB | no disponible | 1.830 | 108,7 | 62,3% |
| Q4_K_M + mtp-Q4_K_M (n=3) + 262K (KV q8_0/q4_0) | 28,1 GiB | no disponible | 1.847 | 105,8 | 60,3% |
| Q4_K_M sin MTP + 64K (KV q8_0, ub=512) | 22,2 GiB | no disponible | 1.679 | 78,7 | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,2 GiB para Q4_K_M sin MTP con 64K de contexto; 23,9 GiB para Q4_K_M + MTP con 64K; 28,1 GiB para Q4_K_M + MTP con 262K; 30,1 GiB para Q5_K_M + MTP con 131K.
- GPU de 24 GB: RTX 3090 o RTX 4090 con IQ4_NL o Q4_K_M; cabe con MTP y contexto de 64K, y en el caso de Q4_K_M hasta 262K.
- GPU de 32 GB: Tesla V100 32GB o RTX 5090 con Q5_K_M, MTP y 131K de contexto.
- La tabla PLE (21,76 GB en Q8_0) no ocupa VRAM: se carga en RAM del sistema o por mmap desde NVMe con --load-mode mmap --lazy-mode on y -ot per_layer_token_embd=CPU.
- RAM del sistema: 16-32 GB son suficientes en la practica gracias al lazy-mode; el RSS residente tipico es de unos 2,3 GiB.
- Almacenamiento: se recomienda SSD NVMe; la model card cita un Optane P4800X en las pruebas.
- Despliegue: llama.cpp con soporte de Qwen4 (PR #33626) y --ple (PR #31185); no se documentan otras opciones como vLLM, TGI u Ollama.
- Throughput medido: 1.679-1.896 t/s de prefill y 78,7-114,4 t/s de decode en V100 32GB; no hay datos para GPUs mas modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B + 20,5B PLE | 3B | hasta 262K | Apache 2.0 | GGUF split | Variante abliterated con MTP y PLE separada |
| Qwen4-35B-A3B (original) | 35B + 20,5B PLE | 3B | no disponible | Apache 2.0 | safetensors | Modelo base con rechazos intactos; sin cuantizaciones GGUF oficiales documentadas aqui |
| Huihui-Qwen4-35B-A3B-abliterated | 35B + 20,5B PLE | 3B | no disponible | Apache 2.0 | safetensors | Version abliterated sin cuantizar; requiere ~70 GB en FP16/BF16 |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento relativo con estas alternativas.

## Limitaciones y advertencias

- Modelo abliterated: los comportamientos de rechazo han sido suprimidos, por lo que puede generar contenido que el modelo original rechazaria. No es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para esta variante.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles y el chino sin pruebas propias.
- La licencia Apache 2.0 cubre los pesos, pero el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y de cumplimiento que conviene evaluar.
- Requiere una build especifica de llama.cpp con soporte de Qwen4 y --ple; no funciona en versiones antiguas ni en la mayoria de runtimes alternativos.
- El despliegue depende de dos ficheros obligatorios (nucleo + PLE); olvidar la PLE o no aplicar el offload a CPU provoca fallos de memoria.
- El rendimiento medido corresponde a una V100; en GPUs mas modernas las cifras pueden variar y no estan documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eightman999/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- PR de soporte --ple en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31185
- Dataset de calibracion: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
