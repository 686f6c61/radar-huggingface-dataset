# dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una compilacion cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion con el comportamiento de rechazo eliminado (abliterated) del Qwen/Qwen4-35B-A3B original de Alibaba. El autor de la cuantizacion es dsif2012, que la ha generado con el cuantizador oMLX v0.8.5 en nivel oQ4e (enhanced) y ha conservado la cabeza MTP (multi-token prediction) nativa, lo que permite decodificacion especulativa en Apple Silicon.

El modelo es un MoE (mixture of experts) multimodal de tipo image-text-to-text, con 56.823.261.843 parametros totales en safetensors y, segun la nomenclatura del nombre, 3B de parametros activos por token. Su interes practico es doble: por un lado, ofrece inferencia local eficiente en Macs con memoria unificada; por otro, mantiene la cabeza MTP, algo que segun el autor no ofrecian otras builds MLX del mismo modelo base en la fecha de publicacion.

La relevancia actual radica en que combina tres cosas poco frecuentes en un solo artefacto: cuantizacion de alta calidad (imatrix oQe con refinamiento por error de salida sobre 40 capas), decodificacion especulativa funcional en Apple Silicon y eliminacion del comportamiento de rechazo. Todo ello bajo licencia Apache 2.0, aunque heredada del modelo Qwen original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit oQ4e (enhanced), grupo 64, ~4,96 bits/peso, 753 overrides de precision mixta por capa |
| Idiomas soportados | no disponible (set de calibracion `oqe_code_multilingual`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,2 GB en disco |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture of experts con atencion multimodal (procesa imagen y texto), disenado por Qwen y publicado como Qwen4-35B-A3B. La variante Uncensored procede de OpenUncensored, que aplico una ablacion de rechazo (refusal ablation) sobre los pesos BF16 originales (113,6 GB) mediante un fichero de edicion que ya esta fusionado en los pesos, por lo que no se distribuye en este repo. La cuantizacion la realizo dsif2012 con oMLX v0.8.5 mediante `quantize_oq_streaming` en nivel 4, modo oQe, con `preserve_mtp=True` y `trust_remote_code=True`.

El proceso de cuantizacion incluyo calibracion con imatrix oQe sobre 1024 muestras de 512 tokens del conjunto `oqe_code_multilingual`, seguido de un refinamiento por error de salida sobre las 40 capas del modelo. El resultado son aproximadamente 4,96 bits por peso, 33 GB en disco y 7 shards, con precision mixta repartida en 753 overrides por capa. Se conserva la cabeza MTP (76 tensores) y se incluye la tabla n-gram (PLE) en los pesos, lo que habilita la ruta "Lightning MTP" de oMLX para decodificacion especulativa. El autor verifico los 36 safetensors del modelo fuente contra sus SHA-256 publicados y comprobo que el codigo custom (`*_qwen4.py`, `qwen4_detector.py`, tokenizer y config) es byte-identico al del Qwen4-35B-A3B original comparando hashes de blobs git. La cuantizacion tardo 8,9 minutos en un Mac Studio M5 Max con 128 GB e imatrix cacheada.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, acepta imagenes y texto como entrada.
- Razonamiento multi-paso y modo thinking: el modelo base soporta modo de razonamiento (en las pruebas del autor se desactivo explicitamente el thinking).
- Codigo y matematicas: el conjunto de calibracion `oqe_code_multilingual` sugiere enfasis en codigo y multilingue, aunque no se documentan benchmarks.
- Tool calling / function calling: no documentado en la informacion disponible, aunque es esperable en la familia Qwen4.
- Capacidades de agente: no documentadas explicitamente en la model card.
- Multilingue: no se detalla la lista de idiomas soportados.
- Decodificacion especulativa MTP: cabeza multi-token prediction conservada, con ganancia medida de 139 a 175 tok/s en decode.
- Comportamiento sin rechazo: responde a peticiones que el modelo original declina (abliterated).

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 35,2 GB en disco y 34 GB de footprint medido, cabe en Macs de 64 GB o mas (limite GPU por defecto ~48 GB) y permite servir el modelo con `omlx serve` sin GPU dedicada.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de captioning, VQA o analisis de documentos en local antes de pasar a produccion.
- Generacion de codigo en flujos de desarrollo: el set de calibracion orientado a codigo y multilingue lo hace adecuado para autocompletado y refactorizacion en entornos donde no se quiere enviar codigo a la nube.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, permite estudiar el comportamiento del modelo sin el sesgo de rechazo, comparando respuestas frente al Qwen4 original.
- Evaluacion de cuantizacion y decodificacion especulativa: la build conserva la cabeza MTP, por lo que es util para medir el impacto de oQ4e frente a oQ3e/oQ5e en throughput y aceptacion del draft (139 → 175 tok/s con MTP activo).
- Despliegue de agentes con contexto largo en hardware Apple: la tabla n-gram (PLE) se mantiene residente y el autor advierte que si el guard de memoria la mueve a SSD el decode se ralentiza ~2,5x, por lo que conviene dejar varios GB de margen.
- Experimentacion con contenido sin filtros en entornos controlados: util para pruebas de robustez y red teaming, siempre con salvaguardas propias y cumplimiento legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta pruebas internas de velocidad y una verificacion funcional de 9 casos (9/9, 0 rechazos) en todas las builds.

| Metrica | oQ4e-mtp (esta build) | oQ3e-mtp | oQ5e-mtp | Heretic-oQ4e-mtp | Heretic-oQ6e-mtp |
|---|---:|---:|---:|---:|---:|
| Disco | 35,2 GB | 30,9 GB | 41,9 GB | 35,2 GB | 48,5 GB |
| Memoria sirviendo | 34 GB (medido) | ~30 GB (est.) | ~41 GB (est.) | ~34 GB (est.) | 47 GB (medido) |
| Decode MTP off (tok/s) | 139 | 143 | 129 | 134 | 122 |
| Decode MTP on (tok/s) | 175 | 160 | 156 | 174 | 151 |
| Mac sugerido | 64 GB+ | 48 GB+ | 64 GB+ | 64 GB+ | 96 GB+ |

Medido en Mac Studio M5 Max 128 GB, macOS 27.2, oMLX v0.8.5, una peticion a la vez, contextos cortos, thinking off, mediana de 3 prompts x 2 ejecuciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34 GB de footprint medido en oMLX con tabla n-gram residente y contexto corto; contextos largos requieren mas para la KV cache.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor probo en Mac Studio M5 Max 128 GB. No se documenta soporte CUDA en esta build (formato MLX).
- Cabe en consumer GPU: si, en Macs con 64 GB o mas de RAM (limite GPU por defecto ~75% de la RAM, es decir ~48 GB utiles). En 48 GB solo cabe la build oQ3e.
- Opciones de despliegue: oMLX v0.8.5 (`omlx serve --model-dir`), con Trust Remote Code y MTP activados. El autor no probo mlx-lm ni mlx-vlm estandar.
- Latencia y throughput: 139 tok/s con MTP off y 175 tok/s con MTP on en oQ4e; con kernels nativos compilados (`make kernels`, requiere Metal Toolchain de Xcode) se activa la ruta "Lightning MTP".
- Advertencia: si el guard de memoria de oMLX esta por debajo de lo que necesita la build, la tabla n-gram se mueve a SSD y el decode se ralentiza ~2,5x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales / 3B activos | no disponible | 4-bit oQ4e MLX | apache-2.0 | MTP conservado, abliterated |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp | idem | no disponible | 4-bit oQ3e MLX | apache-2.0 | Menos disco (30,9 GB), mas lento con MTP (160 vs 175 tok/s) |
| dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp | idem | no disponible | 5-bit oQ5e MLX | apache-2.0 | Mas memoria (41,9 GB), decode 156 tok/s con MTP |
| dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp | idem | no disponible | 4-bit oQ4e MLX | apache-2.0 | Ablacion Heretic en lugar de OpenUncensored; 174 tok/s con MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | idem | no disponible | BF16 (113,6 GB) | apache-2.0 | Modelo fuente sin cuantizar |
| Qwen/Qwen4-35B-A3B | idem | no disponible | BF16 | apache-2.0 | Modelo original con rechazo intacto |

## Limitaciones y advertencias

- Eliminacion del rechazo: el modelo responde a peticiones que el original declina; el autor advierte que no debe desplegarse para usuarios finales sin salvaguardas propias y que el uso debe cumplir la ley y la licencia Qwen.
- Sesgos: no documentados en la informacion disponible, pero hereda los del modelo Qwen4 original y los de la ablacion.
- Alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion 4-bit, cabe esperar degradacion adicional frente al BF16.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no estan disponibles en la ficha; el set de calibracion es multilingue pero no se detalla cobertura.
- Licencia: Apache 2.0 heredada del Qwen4 original, con enlace a la licencia de Qwen; conviene revisar terminos de uso comercial del modelo base.
- Compatibilidad: solo probado con oMLX v0.8.5; no verificado en mlx-lm ni mlx-vlm estandar.
- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python incluido en el repo; implica riesgo de seguridad si no se confia en la fuente.
- Memoria: si el guard de oMLX es demasiado bajo, la tabla n-gram se descarga a SSD y el rendimiento cae ~2,5x; hay que dejar margen.
- Precaucion sobre el contenido de la model card: parte de la informacion citada esta truncada y no cubre todos los detalles tecnicos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Build oQ3e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ3e-mtp
- Build oQ5e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Build Heretic oQ4e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Build Heretic oQ6e: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Heretic-oQ6e-mtp
