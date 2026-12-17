# mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF

## Resumen

`mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `WarCollarIndustries/Nanbeige4.3-3B-Chiseled`. No se trata de un modelo entrenado desde cero, sino de una redistribucion en formatos comprimidos (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ1, IQ2, IQ3, IQ4 y Q4_0/Q4_1) pensada para ejecucion en CPU y GPU de consumo mediante llama.cpp y derivados.

El modelo base pertenece a la familia Nanbeige 4.3 y tiene aproximadamente 3.000 millones de parametros segun el nombre del repositorio, aunque los metadatos del Hub indican 1.421.266 parametros de pesos completos, dato inconsistente que conviene verificar antes de usarlo en produccion. La variante "Chiseled" hace referencia a un ajuste fino o poda realizada por WarCollarIndustries sobre el modelo original de Nanbeige.

La relevancia de este repositorio es practica: permite desplegar un modelo de 3B en hardware modesto con cuantizaciones de 1 a 6 bits, incluyendo variantes IQ (importancia basada en imatrix) que preservan mejor la calidad en regimenes de baja precision. La informacion disponible es muy limitada: no hay model card tecnica, ni licencia declarada, ni idiomas, ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige 4.3; presumiblemente transformer decoder-only) |
| Parametros totales | ~3B segun el nombre del repositorio; metadatos del Hub indican 1.421.266 (dato inconsistente, no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Nanbeige 4.3 ni sobre el proceso de ajuste "Chiseled" realizado por WarCollarIndustries. Los unicos metadatos tecnicos del repositorio son los comentarios de cabecera de la model card: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y una lista de cuantizaciones generadas. Esto indica que las cuantizaciones se produjeron con la herramienta de cuantizacion de llama.cpp en su version 2, partiendo de pesos en formato Hugging Face.

El autor indica que se trata de cuantizaciones "weighted/imatrix", es decir, generadas usando una matriz de importancia (imatrix) para ponderar los tensores durante la cuantizacion. Este procedimiento reduce la perdida de calidad en cuantizaciones de baja precision (especialmente IQ1 e IQ2) frente a la cuantizacion uniforme. No se especifica que corpus se uso para calcular la imatrix ni el numero de tokens de calibracion.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre tecnicas de alineacion como RLHF, DPO o SFT.

## Capacidades

- Generacion de texto autoregresiva (capacidad inferida del formato GGUF y del pipeline de llama.cpp; no confirmada por documentacion del autor).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base Nanbeige se asocia habitualmente a chino e ingles, pero no hay confirmacion en este repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado local en equipos sin GPU dedicada: las variantes Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~3B en CPU con 4-8 GB de RAM, adecuado para pruebas de concepto y desarrollo de aplicaciones de generacion de texto.
- Despliegue en portatiles y mini-PC: con cuantizaciones Q3_K_M o Q4_K_S el modelo cabe en 2-3 GB de VRAM o RAM, lo que permite ejecutarlo en GPUs integradas o en equipos con 8 GB de memoria unificada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir empiricamente la degradacion de calidad entre Q6_K, Q4_K_M, IQ3_M e IQ1_M sobre una misma tarea.
- Generacion de texto en aplicaciones embebidas: la variante IQ2_XXS o IQ1_M, aunque con perdida de calidad, reduce el peso a menos de 1,5 GB, util para entornos con restricciones severas de memoria.
- Filtrado y clasificacion de texto en pipelines offline: un modelo de 3B cuantizado a Q4 puede procesar lotes de documentos en servidores sin GPU, con latencia aceptable para tareas no interactivas.
- Base para ajuste fino ligero o destilacion: al estar disponible en GGUF y derivar de un modelo Hugging Face, puede servir como referencia para comparar el efecto de la cuantizacion frente al modelo original en tareas de evaluacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de ~3B y cuantizacion):
  - Q6_K: ~2,5-3,0 GB
  - Q5_K_M: ~2,2-2,5 GB
  - Q4_K_M: ~1,8-2,2 GB
  - IQ4_XS: ~1,7-2,0 GB
  - Q3_K_M: ~1,5-1,8 GB
  - IQ2_M: ~1,1-1,4 GB
  - IQ1_M: ~0,8-1,0 GB
  - Estas cifras son estimaciones basadas en el tamano nominal del modelo; no hay datos oficiales del repositorio.
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, el modelo cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090, A10, L4 y A100, aunque en GPUs de gama alta quedara infrautilizada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, koboldcpp y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-i1-GGUF (este) | ~3B | no disponible | no disponible | GGUF | Cuantizaciones imatrix de un ajuste de Nanbeige 4.3 |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo de referencia de 3B con licencia permisiva y amplio soporte |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de 3B con contexto largo y ecosistema amplio |
| Phi-3.5-mini | 3,8B | 128K (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Modelo de Microsoft orientado a razonamiento y codigo |

La comparativa se basa en datos publicos de los modelos alternativos; para este repositorio no hay datos de rendimiento ni de contexto que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; no se puede asumir uso comercial sin consultar la licencia del modelo base `WarCollarIndustries/Nanbeige4.3-3B-Chiseled` y del Nanbeige 4.3 original.
- Los metadatos del Hub indican 1.421.266 parametros de pesos, lo que contradice el nombre del repositorio (3B); es necesario verificar el tamano real antes de planificar recursos.
- No hay model card tecnica, ni descripcion de arquitectura, ni idiomas soportados, ni contexto maximo documentado.
- Las cuantizaciones IQ1 e IQ2 introducen degradacion notable de calidad; no son recomendables para tareas que requieran precision (codigo, matematicas, razonamiento).
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicadas, no se puede caracterizar el comportamiento del modelo en tareas factuales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Al ser una cuantizacion de terceros, no hay garantia de que el proceso de imatrix se haya realizado con un corpus representativo del dominio de uso previsto.
- No se documenta soporte de tool calling ni de agentes; si se necesita, conviene verificar directamente con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Chiseled-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
