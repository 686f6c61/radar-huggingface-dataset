# mradermacher/gemma-4-E2B-pro-40L-GGUF

## Resumen

`mradermacher/gemma-4-E2B-pro-40L-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base `Firworks/gemma-4-E2B-pro-40L`, publicada por el usuario mradermacher, conocido en Hugging Face por distribuir versiones cuantizadas de modelos abiertos para inferencia local. El modelo subyacente parte de la familia Gemma 4 (identificador de arquitectura "gemma4") y anade tecnicas que el autor etiqueta como block-expansion, pro-tune, zero-kv-overhead y loop-regularized, orientadas a razonamiento y a reducir el coste de memoria de la cache KV.

El modelo cuenta con 5.290.916.392 parametros totales segun los pesos en safetensors del repositorio original, lo que lo situa en la gama de 5B, manejable en GPU de consumo. La model card no documenta la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks, por lo que buena parte de las especificaciones tecnicas queda como no disponible.

La relevancia de esta publicacion es practica: ofrece el modelo base en 11 variantes de cuantizacion (desde Q2_K de 3,5 GB hasta f16 de 10,7 GB), lo que permite ejecutarlo en hardware modesto con llama.cpp u Ollama. Esta pensado para un publico que necesita evaluar el modelo rapidamente en local, no para despliegues de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer tipo Gemma 4 (tag "gemma4"), con block-expansion y loop-regularized segun tags del autor |
| Parametros totales | 5.290.916.392 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del autor: "gemma4" como familia, "block-expansion" y "loop-regularized" como posibles modificaciones estructurales, "pro-tune" como metodo de ajuste fino y "zero-kv-overhead" como optimizacion de la cache KV. No se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni el esquema exacto de estas tecnicas. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El repositorio es exclusivamente de cuantizacion: mradermacher aplica cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre el modelo original de Firworks. Existe ademas un repositorio hermano con cuantizaciones ponderadas/imatrix (`mradermacher/gemma-4-E2B-pro-40L-i1-GGUF`), que suele ofrecer mejor calidad por bit que las estaticas. La etiqueta "reasoning" sugiere capacidad de razonamiento explicito, pero no se detalla el mecanismo.

## Capacidades

- Generacion de texto conversacional en ingles (tag "conversational").
- Razonamiento (tag "reasoning"), sin detalle del mecanismo ni de si emplea etiquetas think.
- Ajuste fino tipo "pro-tune" segun el autor, orientado presumiblemente a mejorar el razonamiento.
- Optimizacion de cache KV ("zero-kv-overhead"), que en teoria reduce el coste de memoria en contextos largos.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion local de modelos de razonamiento: descargar la variante Q4_K_M (4,0 GB) y probarla en llama.cpp para comparar su comportamiento en tareas de razonamiento frente a otros modelos de ~5B, con un coste de hardware minimo.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno; la ventana de contexto no esta documentada, por lo que conviene validar el comportamiento con conversaciones largas antes de confiar en el.
- Investigacion sobre tecnicas de eficiencia: las etiquetas "zero-kv-overhead" y "loop-regularized" lo convierten en un candidato para estudiar el impacto de estas optimizaciones en la memoria y la latencia, comparando variantes de cuantizacion.
- Despliegue en equipos sin GPU dedicada: las variantes Q2_K (3,5 GB) y Q3_K_S (3,6 GB) permiten ejecucion en CPU con llama.cpp, util para pruebas de humo o demos internas.
- Generacion de texto offline en portatiles con GPU de consumo: la variante Q5_K_M (4,2 GB) cabe en GPUs de 8 GB de VRAM y permite generar texto sin conexion para tareas de redaccion o resumen en ingles.
- Benchmarking de cuantizaciones: el repositorio incluye 11 variantes, lo que facilita medir la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en un mismo modelo, siguiendo la grafica de ikawrakow enlazada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo GGUF mas overhead de contexto):
  - Q2_K: ~3,5 GB de pesos; ~4-5 GB con contexto moderado.
  - Q3_K_S / Q3_K_M: ~3,6-3,7 GB; ~4-5 GB con contexto.
  - Q4_K_S / Q4_K_M: ~3,9-4,0 GB; ~5-6 GB con contexto.
  - Q5_K_S / Q5_K_M: ~4,2 GB; ~5-6 GB con contexto.
  - Q6_K: ~4,5 GB; ~6 GB con contexto.
  - Q8_0: ~5,8 GB; ~7-8 GB con contexto.
  - f16: ~10,7 GB; ~12 GB con contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para f16 se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 8 GB o mas con cuantizaciones Q4/Q5; las variantes Q2/Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o LM Studio). No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-pro-40L (este) | 5,29B | no disponible | gemma | GGUF | Cuantizaciones de mradermacher; solo ingles |
| Modelo base Firworks/gemma-4-E2B-pro-40L | 5,29B | no disponible | gemma | safetensors | Fuente de las cuantizaciones; sin benchmarks publicos |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Otro modelo cuantizado por el mismo autor; mayor tamano |
| Gemma 4 E2B (familia base) | no disponible | no disponible | gemma | safetensors/GGUF | Referencia de familia; sin datos concretos en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se garantiza un comportamiento correcto en castellano.
- No se documentan sesgos conocidos, pero al ser un modelo derivado de Gemma y ajustado con "pro-tune" sin detalle, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- La licencia "gemma" implica las Gemma Terms of Use; es necesario revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- No se documenta la longitud de contexto, lo que impide planificar cargas de contexto largo con garantias.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para uso real se recomienda Q4_K_M o superior.
- El repositorio es una cuantizacion de terceros, no el modelo oficial; la responsabilidad sobre la calidad del ajuste recae en Firworks.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-E2B-pro-40L-GGUF
- Modelo base: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-E2B-pro-40L-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-E2B-pro-40L-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
