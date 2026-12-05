# KissMyShinyArse/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una cuantizacion experimental del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario KissMyShinyArse. No se trata de un modelo nuevo ni de un ajuste fino, sino de una conversion a formato GGUF que sustituye los pesos de la capa Q8 del cuantizado UD-Q8_K_XL de Unsloth por pesos Q8_CR (ConvRot), una variante de cuantizacion con rotacion de convolucion que requiere un parche especifico en llama.cpp.

El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 31,5 GB y acumula 303 descargas en el momento de la consulta, con una actualizacion reciente en noviembre de 2026.

La relevancia de esta publicacion es fundamentalmente metodologica: el autor la presenta explicitamente como una prueba de concepto para validar la viabilidad de Q8_CR como esquema de cuantizacion, comparando su perplejidad y divergencia KL frente a UD-Q8_K_XL y Q8_0. No esta pensada como sustituto de produccion del modelo original, sino como material de investigacion para quienes experimentan con tecnicas de cuantizacion en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_CR (ConvRot), con variantes Q5_CR, Q6_CR y Q8_CR en el repositorio de llama.cpp TurboQuant; el repo incluye pesos BF16 para recuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q8_CR) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27B en la documentacion proporcionada. El repositorio unicamente documenta el proceso de cuantizacion, no el entrenamiento del modelo original. Se sabe que el punto de partida es el cuantizado UD-Q8_K_XL publicado por Unsloth, sobre el que se sustituyen los pesos Q8 por Q8_CR (ConvRot).

La innovacion tecnica del repositorio es el esquema Q8_CR, que aplica una rotacion de convolucion a los pesos antes de la cuantizacion a 8 bits. Segun los datos del autor, esta transformacion reduce la divergencia respecto al modelo de referencia: el KLD medio baja a 0,00037 frente a 0,00083 de UD-Q8_K_XL y 0,00095 de Q8_0, y el porcentaje de coincidencia en top-p sube al 99,263 % frente al 98,992 % y 98,742 % respectivamente. El coste es un incremento minimo de perplejidad (6,9565 frente a 6,9537 del baseline), pero con mejor fidelidad distribucional global.

El proceso de cuantizacion requiere compilar llama.cpp en el commit 749f688fcaa4c472ec034b08cb8a907c45cfaa02, aplicar el parche q8_cr.patch incluido en el repositorio y usar el binario llama-quantize modificado. La inferencia es exclusiva para CUDA: en sistemas sin GPU NVIDIA el modelo falla al cargar con el error "failed to find a compatible buffer type". Para velocidad completa es necesario offload de todas las capas (-ngl 99); el offload parcial funciona pero resulta extremadamente lento porque cada matmul rotado se ejecuta en GPU con copia de activaciones y pesos por capa.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica uso previsto para dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades del modelo base: no disponibles en la informacion proporcionada; al tratarse de un cuantizado de Qwen3.8-27B, heredaria las del original, pero no se documentan aqui.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en cuantizacion: el caso de uso principal y explicito del repositorio. Sirve para reproducir los experimentos de KLD y perplejidad del autor y evaluar si Q8_CR mejora la fidelidad frente a Q8_0 en cargas de trabajo reales.
- Validacion de pipelines llama.cpp personalizados: util para equipos que mantienen forks de llama.cpp y necesitan un caso de prueba con un parche no upstream, comprobando que la compilacion con GGML_CUDA y el commit fijado funciona correctamente.
- Benchmarking de fidelidad distribucional: el modelo permite medir top-p agreement y divergencia KL contra el BF16 de referencia en tareas de generacion libre, como paso previo a adoptar Q8_CR en otros modelos.
- Despliegue conversacional en GPU dedicada: con licencia Apache 2.0 y 27,3 mil millones de parametros, puede servir como backend de chat en una unica GPU con suficiente VRAM, siempre que se acepte la dependencia del parche y de CUDA.
- Comparacion de esquemas de cuantizacion en produccion: util para decidir entre Q8_0, UD-Q8_K_XL y Q8_CR segun el equilibrio entre tamano en disco (27,05 GiB frente a 29,30 GiB) y calidad medida.
- Formacion y docencia: ejemplo practico de como una transformacion lineal (rotacion) afecta al error de cuantizacion, adecuado para explicar tecnicas de cuantizacion post-entrenamiento con metricas concretas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de cuantizacion del autor, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Cuantizacion | Tamano (GiB) | PPL | Ratio PPL | Delta PPL | KLD medio | RMS delta p (%) | Same top-p (%) |
|---|---|---|---|---|---|---|---|
| UD-Q8_K_XL-Q8_to_Q8_CR (este repo) | 29,30 | 6,9565 | 1,00089 | 0,0062 | 0,00037 | 0,587 | 99,263 |
| Q8_CR | 27,05 | 6,9585 | 1,00118 | 0,0082 | 0,00043 | 0,598 | 99,099 |
| UD-Q8_K_XL (Unsloth, baseline) | 29,30 | 6,9537 | 1,00049 | 0,0034 | 0,00083 | 0,823 | 98,992 |
| Q8_0 | 27,05 | 6,9560 | 1,00082 | 0,0057 | 0,00095 | 0,942 | 98,742 |

## Requisitos de hardware

- VRAM estimada: el fichero Q8_CR ocupa 29,30 GiB y el Q8_CR puro 27,05 GiB; con overhead de contexto y cache KV se recomienda al menos 32-40 GB de VRAM para offload completo.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S 48 GB. En consumer, RTX 4090 (24 GB) no permite offload completo del Q8_CR; seria necesario offload parcial, que el autor advierte que resulta extremadamente lento.
- Cabe en consumer GPU: no de forma completa en 24 GB. Solo con cuantizaciones menores (Q5_CR o Q6_CR, disponibles en llama-cpp-turboquant) o con offload parcial aceptando latencia alta.
- Opciones de despliegue: exclusivamente llama.cpp compilado con el parche q8_cr.patch y GGML_CUDA activado, en el commit 749f688fcaa4c472ec034b08cb8a907c45cfaa02. No es compatible con vLLM, TGI, Ollama ni llama.cpp estandar sin el parche.
- Latencia y throughput: no disponibles. El autor solo indica que el offload completo (-ngl 99) es necesario para velocidad plena y que el parcial es "extremadamente lento".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (este repo) | 27,3 B | no disponible | GGUF Q8_CR / BF16 | Apache 2.0 | Requiere parche y CUDA; prueba de concepto |
| Qwen3.8-27B UD-Q8_K_XL (Unsloth) | 27,3 B | no disponible | GGUF Q8_K_XL | Apache 2.0 | Baseline sin parche; KLD 0,00083 |
| Qwen3.8-27B Q8_0 (Unsloth) | 27,3 B | no disponible | GGUF Q8_0 | Apache 2.0 | Estandar, compatible con llama.cpp upstream; KLD 0,00095 |
| Qwen3.8-27B BF16 (Unsloth) | 27,3 B | no disponible | GGUF BF16 | Apache 2.0 | Referencia de maxima fidelidad; mayor tamano |

## Limitaciones y advertencias

- Prueba de concepto: el propio autor la etiqueta como tal; no esta pensada para produccion sin validacion adicional.
- Dependencia de CUDA: en sistemas sin GPU NVIDIA la carga falla con "failed to find a compatible buffer type".
- Dependencia de un parche no upstream: requiere el commit 749f688fcaa4c472ec034b08cb8a907c45cfaa02 y q8_cr.patch; cualquier actualizacion de llama.cpp puede romper la compatibilidad.
- Offload parcial inviable en la practica: el rendimiento se degrada drasticamente porque cada matmul rotado copia activaciones y pesos a la GPU.
- Perplejidad ligeramente superior al baseline UD-Q8_K_XL (6,9565 frente a 6,9537), aunque con mejor KLD y top-p agreement.
- Sin datos de benchmarks de tareas: no hay MMLU, HumanEval, GSM8K ni evaluaciones de seguridad publicadas para esta cuantizacion.
- Idiomas y sesgos: no documentados en el repositorio; se desconocen los sesgos heredados del modelo base y las limitaciones linguisticas.
- Riesgo de alucinacion: no evaluado especificamente para esta cuantizacion; la cuantizacion a 8 bits suele preservar el comportamiento del original, pero no hay mediciones.
- Licencia Apache 2.0 permite uso comercial, pero la obligacion de mantener el aviso de licencia y la falta de garantias del autor se aplican igualmente.
- Repositorio con 0 likes y 303 descargas: comunidad muy reducida, sin soporte ni issues documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KissMyShinyArse/Qwen3.8-27B-GGUF
- Documento de investigacion: https://huggingface.co/KissMyShinyArse/Qwen3.8-27B-GGUF/raw/main/RESEARCH.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizados de referencia Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- UD-Q8_K_XL (baseline): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/main/Qwen3.8-27B-UD-Q8_K_XL.gguf
- Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/main/Qwen3.8-27B-Q8_0.gguf
- Pesos BF16 para recuantizar: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/main/BF16
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Fork con soporte Q5_CR, Q6_CR y Q8_CR: https://github.com/TheTom/llama-cpp-turboquant
