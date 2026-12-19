# mradermacher/pasqualina-b2-4b-GGUF

## Resumen

`mradermacher/pasqualina-b2-4b-GGUF` es una republicacion en formato GGUF de cuantizaciones estaticas del modelo `marinarosa/pasqualina-b2-4b`, alojado en Hugging Face por el usuario `marinarosa`. El repositorio lo mantiene `mradermacher`, un autor conocido por generar y distribuir versiones cuantizadas GGUF de modelos de terceros para su uso con llama.cpp y derivados.

El modelo base tiene, segun el nombre del repositorio, del orden de 4.000 millones de parametros (sufijo `4b`), aunque no se dispone de la model card original ni de especificaciones tecnicas detalladas. La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo mediante cuantizacion, pero la informacion publicada es muy limitada: no consta licencia, idiomas, arquitectura ni datos de entrenamiento.

La ficha se completa con los datos disponibles (identificador, autor, cuantizaciones ofrecidas y enlace al modelo base) y marca explicitamente como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 4.000 millones (inferido del sufijo `4b` del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con `convert_type: hf`, `quantize_version: 2`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `marinarosa/pasqualina-b2-4b` en los datos disponibles. El nombre sugiere un modelo de aproximadamente 4.000 millones de parametros, pero se desconoce si emplea un transformer denso, una arquitectura MoE u otra variante, asi como el numero de capas, dimensiones de atencion o tipo de tokenizador.

Tampoco constan datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion tecnica verificable procede de los metadatos del proceso de cuantizacion: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que las cuantizaciones se generaron a partir de pesos en formato Hugging Face mediante la herramienta de conversion de llama.cpp.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje de este tipo, aunque no se documenta en la informacion disponible.
- Razonamiento, codigo, matematicas y vision: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio o multimodalidad: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: al ofrecerse en GGUF con cuantizaciones desde Q2_K hasta Q8_0, el modelo puede cargarse en llama.cpp, Ollama o LM Studio en portatiles y equipos de sobremesa con GPU modestas o incluso solo CPU, siempre que se valide primero su calidad real.
- Prototipado rapido de aplicaciones de texto: util para experimentar con un modelo de ~4B en entornos de desarrollo sin acceso a GPUs de datacenter, aunque la ausencia de benchmarks obliga a evaluar manualmente su comportamiento.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 12 variantes (desde F16 hasta Q2_K), lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre el mismo modelo base.
- Integracion en pipelines de generacion de texto offline: para tareas de resumen, clasificacion o extraccion de informacion en entornos sin conectividad, una vez verificada la calidad del modelo.
- Experimentacion academica con modelos pequenos: como punto de partida para estudiar tecnicas de cuantizacion o fine-tuning sobre un checkpoint de ~4B.
- Despliegue en dispositivos con memoria limitada: las variantes Q3_K_S y Q2_K permiten ajustar el modelo en entornos con menos de 4 GB de RAM o VRAM, a costa de una degradacion de calidad no cuantificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~4B en GGUF: F16 requiere aproximadamente 8 GB; Q8_0 alrededor de 4,5 GB; Q4_K_M alrededor de 2,5-3 GB; Q2_K alrededor de 1,5-2 GB. Estas cifras son estimaciones generales para modelos de ese tamano y no han sido verificadas para este checkpoint concreto.
- GPU recomendadas: no disponible. Por tamano, un modelo de ~4B cuantizado en Q4_K_M puede ejecutarse en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); las variantes F16 y Q8_0 encajan en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones Q4 y menores, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales con alternativas de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Rendimiento publicado |
|---|---|---|---|---|---|
| pasqualina-b2-4b-GGUF | ~4B (inferido) | no disponible | no disponible | Si | no disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Si | Si (MMLU, HumanEval, etc.) |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Si | Si |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Si | Si |

La comparativa refleja que las alternativas citadas cuentan con licencia explicita, contexto documentado y benchmarks publicados, mientras que para `pasqualina-b2-4b` ninguno de esos datos esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se ha documentado el dataset de entrenamiento ni analisis de sesgos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no puede estimarse su fiabilidad.
- Limitaciones de contexto o idioma: no disponible; se desconocen la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta declarada en los metadatos del repositorio, por lo que no puede asumirse su uso comercial sin consultar al autor del modelo base (`marinarosa/pasqualina-b2-4b`).
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-19; se trata de una publicacion sin validacion comunitaria.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad; no se han publicado mediciones de perplejidad para estas variantes.
- La ausencia de model card original impide verificar el origen de los pesos, los datos de entrenamiento y posibles restricciones de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/pasqualina-b2-4b-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-b2-4b
