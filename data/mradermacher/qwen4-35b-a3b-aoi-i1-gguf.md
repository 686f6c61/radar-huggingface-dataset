# mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF` es una cuantizacion en formato GGUF del modelo `Kandandan/Qwen4-35B-A3B-Aoi`, publicada por el usuario mradermacher, conocido en Hugging Face por distribuir versiones cuantizadas (imatrix y ponderadas) de modelos abiertos. El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni informacion detallada sobre su entrenamiento o procedencia. La nomenclatura sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque este dato no se confirma en la model card.

El modelo base parece derivarse de la familia Qwen, si bien la designacion "Qwen4" no corresponde a ninguna familia oficial publicada por Alibaba, por lo que su origen exacto no esta verificado. El sufijo "Aoi" tampoco se explica en la informacion disponible. El repositorio tiene un tamano de 89,3 GB y, segun el campo de parametros reales en safetensors, el modelo contaria con 56.376.690.560 parametros, cifra que no concuerda con la denominacion "35B-A3B" y que conviene tratar con cautela.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantizacion sin documentacion tecnica propia, con cero descargas y cero likes en el momento de la consulta, y sin licencia ni idiomas declarados. Se recomienda precaucion antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura "A3B"); no confirmada en la model card |
| Parametros totales | 56.376.690.560 (campo safetensors); la denominacion indica 35B |
| Parametros activos | ~3B (inferido de "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix y ponderadas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original mas alla de lo que sugiere su nombre: una mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos. El campo de parametros safetensors del repositorio (56.376.690.560) contradice esa cifra y podria corresponder a otra variante o a un error de metadatos. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La unica informacion tecnica verificable es el proceso de cuantizacion: mradermacher ha generado las versiones GGUF a partir de `Kandandan/Qwen4-35B-A3B-Aoi` usando cuantizacion con imatrix (matriz de importancia) y variantes ponderadas. La model card incluye metadatos de la herramienta de conversion (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), lo que indica una conversion desde pesos Hugging Face a GGUF. No se documentan innovaciones arquitectonicas adicionales.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio sugiere un ajuste orientado a dialogo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 24-32 GB de VRAM, aunque el rendimiento real no esta verificado.
- Experimentacion con modelos MoE cuantizados: util para investigadores que quieran comparar el comportamiento de distintas cuantizaciones (Q2 a Q6) sobre la misma base sin necesidad de infraestructura de datacenter.
- Prototipado de asistentes conversacionales: la orientacion conversacional del modelo base permite probar dialogos multi-turno en entornos de desarrollo antes de comprometerse con un modelo con licencia clara.
- Evaluacion de calidad de cuantizacion: el amplio conjunto de variantes (IQ1 a Q6) facilita estudios sobre la degradacion de calidad segun el nivel de compresion.
- Servicio de inferencia autoalojado: mediante llama.cpp server o vLLM (con soporte GGUF), para entornos donde no se desea depender de APIs externas.
- Pruebas de integracion en pipelines de Hugging Face: la etiqueta `endpoints_compatible` permite desplegarlo en Inference Endpoints para validar flujos de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Para un modelo de ~35B totales, las variantes Q4_K_M rondarian los 20-22 GB; Q6_K se acercaria a 28-30 GB; las variantes Q2/IQ2 quedarian por debajo de 15 GB. Estas cifras son estimaciones basadas en el tamano nominal, no en mediciones del repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores y para servicio concurrente; RTX 4090 (24 GB) para Q4_K_M e inferiores; RTX 3090 (24 GB) en el mismo rango.
- GPU de consumo: si cabe en RTX 4090, RTX 3090 y, con cuantizaciones agresivas (IQ2/Q2), en GPUs de 12-16 GB, aunque con perdida de calidad probable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF. vLLM solo si soporta la arquitectura concreta, lo cual no esta confirmado.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos (segun nomenclatura), el throughput por token podria ser relativamente alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi-i1-GGUF (este) | ~35B totales / ~3B activos (segun nombre); 56,4B en safetensors | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Qwen3-30B-A3B (familia Qwen oficial) | 30,5B totales / 3,3B activos | 32K-128K segun variante | Apache 2.0 | safetensors, GGUF | Amplia disponibilidad |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Amplia disponibilidad |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | DeepSeek License | safetensors, GGUF | Amplia disponibilidad |

La comparativa es orientativa: el modelo de esta ficha carece de licencia e idiomas declarados, lo que lo situa en desventaja frente a las alternativas oficiales para uso en produccion.

## Limitaciones y advertencias

- Origen no verificado: la designacion "Qwen4" no corresponde a una familia oficial publicada por Alibaba; el modelo base `Kandandan/Qwen4-35B-A3B-Aoi` no esta documentado en la informacion disponible.
- Inconsistencia de parametros: el nombre indica 35B totales, pero el campo safetensors registra 56,4B; conviene validar el modelo antes de confiar en sus especificaciones.
- Licencia no declarada: sin licencia explicita no se puede garantizar el uso comercial; se debe contactar con el autor o consultar el modelo base antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas no se puede estimar su magnitud.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Cuantizaciones agresivas (IQ1, IQ2, Q2): degradacion de calidad esperable; no recomendadas para tareas de razonamiento o codigo.
- Repositorio de 89,3 GB: requiere espacio en disco considerable y descarga lenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-i1-GGUF
- Modelo base: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Ejemplo de cuantizacion previa del autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
