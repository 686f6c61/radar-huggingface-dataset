# basecompute/Qwen4-35B-A3B-BaseQuant-V1

## Resumen

Qwen4-35B-A3B-BaseQuant-V1 es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario basecompute. El modelo base es un transformer de tipo Mixture of Experts (MoE) de Qwen, con 35B parametros nominales y 3B parametros activos por token (de ahi el sufijo A3B), segun la convencion de nombrado del autor original. Esta version concreta no es un modelo nuevo entrenado desde cero, sino un artefacto de inferencia optimizado para llama.cpp que reproduce el comportamiento del modelo BF16 con la mayor fidelidad posible dado un presupuesto de VRAM.

La relevancia de esta publicacion reside en su metodologia de cuantizacion: el autor afirma que, sobre texto de validacion retenido, su build esta un 11% mas cerca del modelo BF16 que la cuantizacion equivalente de unsloth con la misma huella de GPU. El repositorio incluye una tabla de divergencia KL por categoria (agentic coding, chat, codigo, contexto largo, matematicas, multilingue, prosa, investigacion, ciencia y uso de herramientas) que permite evaluar el impacto de la cuantizacion de forma granular.

El artefacto principal, `Qwen4-35B-A3B-BaseQuant-V1-Medium.gguf`, ocupa 48,98 GB en disco y requiere 24,48 GB de VRAM en GPU, un tamano comparable a la cuantizacion UD-Q4_K_XL de unsloth (24,72 GB). El modelo es solo texto, conserva la capa MTP (multi-token prediction) del modelo base para decodificacion especulativa y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4B, dato de safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B (indicado en el nombre A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | GGUF Medium (48,98 GB en disco, 24,48 GB en GPU); bundle `.base` para baseRT |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y bundle `.base` (baseRT) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts en el que solo una fraccion de los parametros (3B) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. Segun el nombre y los metadatos, el modelo base tiene 35B parametros nominales, aunque el recuento real de safetensors del repositorio cuantizado asciende a 56,4B, discrepancia habitual entre el naming comercial y el conteo efectivo de tensores.

Esta publicacion no ha sido entrenada: es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B. El autor no detalla el algoritmo de cuantizacion empleado, mas alla de indicar que el resultado se evalua mediante divergencia KL frente al modelo BF16 en llama.cpp y baseRT. La innovacion tecnica destacable es la preservacion de la capa MTP del modelo original, que permite usar decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp (version b13005 o posterior), acelerando la generacion sin sacrificar fidelidad. El autor reporta que su build Medium queda un 11% mas cerca del BF16 que la cuantizacion UD-Q4_K_XL de unsloth con huella de GPU equivalente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas, con divergencia KL especialmente baja en la categoria Math (0,01285).
- Generacion de codigo, incluida la categoria agentic coding evaluada por el autor.
- Uso de herramientas (tool use), con KL de 0,00917, el mejor de las tres cuantizaciones GGUF comparadas en esa categoria.
- Capacidades multilingues, con KL de 0,01293, tambien el mejor de las tres GGUFs comparadas.
- Manejo de contexto largo (categoria long context evaluada con 2.048 tokens).
- Decodificacion especulativa mediante la capa MTP conservada en el GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modelo solo texto: no se anuncia soporte de vision ni audio.

## Casos de uso

- Despliegue en servidores con una sola GPU de 24 GB: el artefacto Medium requiere 24,48 GB de VRAM, por lo que encaja en GPUs como la RTX 4090 (24 GB) o la A10G (24 GB) para servir el modelo con llama.cpp en entornos de desarrollo y prototipado.
- Asistencia de codigo en produccion: la baja divergencia en la categoria Code (0,01916) y agentic coding (0,00912) permite integrar el modelo en pipelines de generacion y revision de codigo donde se necesita fidelidad al modelo BF16 con menor coste de memoria.
- Agentes con uso de herramientas: el KL de 0,00917 en tool use, el mejor de las GGUFs comparadas, lo hace adecuado para flujos de function calling y agentes multi-paso ejecutados en llama.cpp.
- Atencion al cliente automatizada: el modelo conserva la capacidad conversacional del base y puede gestionar dialogos multi-turno con contexto de hasta 32.768 tokens segun el ejemplo de lanzamiento del autor.
- Razonamiento matematico y cientifico: las categorias Math (0,01285) y Science (0,01408) muestran divergencias bajas, lo que respalda su uso en tutoria o resolucion de problemas tecnicos donde la precision es critica.
- Procesamiento de documentos multilingues: la mejor KL en multilingue entre las GGUFs comparadas (0,01293) permite tareas de traduccion, resumen y extraccion sobre corpus en varios idiomas.
- Inferencia de bajo coste con decodificacion especulativa: el uso de `--spec-type draft-mtp` con la capa MTP conservada reduce la latencia en despliegues llama.cpp con GPUs de gama alta.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, reporta divergencia KL de la distribucion del siguiente token frente al modelo BF16 sobre 58 prompts y 31.235 tokens en diez categorias, medida en llama.cpp (excepto el bundle `.base`, medido en baseRT). Menor valor indica mayor fidelidad al BF16.

| Categoria | Tokens | BaseQuant `.gguf` | unsloth UD-Q4_K_XL | unsloth UD-Q4_K_M | BaseQuant `.base` |
|---|---:|---:|---:|---:|---:|
| Agentic coding | 2.081 | 0,00912 | **0,00740** | 0,00775 | 0,00582 |
| Chat | 2.819 | **0,03718** | 0,04434 | 0,04201 | 0,03856 |
| Code | 2.877 | **0,01916** | 0,02267 | 0,02200 | 0,01723 |
| Long context | 2.048 | 0,01990 | 0,02033 | **0,01820** | 0,02134 |
| Math | 4.608 | 0,01285 | **0,01240** | 0,01347 | 0,01210 |
| Multilingual | 4.260 | **0,01293** | 0,01798 | 0,01577 | 0,01333 |
| Prose | 3.988 | **0,07123** | 0,07647 | 0,07346 | 0,06323 |
| Research | 1.844 | **0,00967** | 0,01125 | 0,01292 | 0,00952 |
| Science | 4.025 | **0,01408** | 0,01751 | 0,01683 | 0,01287 |
| Tool use | 2.685 | **0,00917** | 0,01115 | 0,01411 | 0,01419 |
| **Total** | 31.235 | **0,02296** | 0,02584 | 0,02519 | 0,02197 |

La negrita marca el menor KL entre las tres GGUFs. El bundle `.base` obtiene el mejor KL global (0,02197), pero se mide en un runtime distinto (baseRT), por lo que no es directamente comparable con las cifras de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,48 GB para el artefacto Medium en GPU.
- Tamano en disco: 48,98 GB para el GGUF Medium; el repositorio completo ocupa 97,5 GB.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM, como RTX 4090, A10G, L4 (24 GB) o superiores como A100 y H100 para mayor margen y throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con el artefacto Medium, aunque el margen es ajustado y puede requerir offload parcial segun el contexto configurado.
- Opciones de despliegue: llama.cpp (version b12969 o posterior; probado con b13023), llama-server, SuperFluid 0.2.7 con runtime llamacpp, y baseRT para el bundle `.base`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de `--spec-type draft-mtp` con la capa MTP conservada esta orientado a reducir la latencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BaseQuant Qwen4-35B-A3B-BaseQuant-V1 (Medium) | 35B nominales / 3B activos | No disponible | GGUF (48,98 GB), 24,48 GB en GPU | Apache 2.0 | Mejor KL global entre las GGUFs comparadas (0,02296) |
| unsloth Qwen4-35B-A3B-GGUF UD-Q4_K_XL | 35B nominales / 3B activos | No disponible | GGUF (24,72 GB en GPU) | Apache 2.0 | Mejor en agentic coding y math; peor KL global (0,02584) |
| unsloth Qwen4-35B-A3B-GGUF UD-Q4_K_M | 35B nominales / 3B activos | No disponible | GGUF | Apache 2.0 | Mejor en long context; KL global 0,02519 |
| Qwen4-35B-A3B (BF16) | 35B nominales / 3B activos | No disponible | safetensors | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade una divergencia adicional respecto al BF16, con KL global de 0,02296 y picos en prosa (0,07123) y chat (0,03718).
- El rendimiento en agentic coding (0,00912) y math (0,01285) es ligeramente peor que el de la cuantizacion UD-Q4_K_XL de unsloth, por lo que en esas tareas conviene evaluar ambas opciones.
- Solo texto: no soporta vision ni audio.
- Idiomas soportados no declarados en la model card; la evaluacion multilingue existe pero no se especifica la lista de idiomas.
- Requiere llama.cpp b12969 o posterior; la decodificacion especulativa con MTP exige b13005 o posterior. Versiones anteriores pueden no cargar el modelo correctamente.
- El bundle `.base` se mide en baseRT, un runtime distinto de llama.cpp, por lo que sus cifras de KL no son directamente comparables con las de las GGUFs.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B.
- Modelo con muy pocas descargas (8) y sin likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre las cifras reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/basecompute/Qwen4-35B-A3B-BaseQuant-V1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de llama.cpp b13023: https://github.com/ggml-org/llama.cpp/releases/tag/b13023
- Instalador de SuperFluid: https://superfluid.sh/install.sh
