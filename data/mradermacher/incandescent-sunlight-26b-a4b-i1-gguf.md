# mradermacher/Incandescent-Sunlight-26B-A4B-i1-GGUF

## Resumen

Incandescent-Sunlight-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Incandescent-Sunlight-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi la nomenclatura A4B). La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF optimizadas de modelos populares, en este caso utilizando cuantizacion con imatrix (importance matrix) para preservar la calidad del modelo original.

El modelo original fue publicado por Sorihon, y esta version GGUF esta pensada para su despliegue en entornos de inferencia local y servidores compatibles con llama.cpp y derivados. La disponibilidad de multiples niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ variantes) permite ajustar el modelo a diferentes presupuestos de memoria y capacidad de computo, desde GPUs de consumo hasta hardware mas limitado.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo MoE de tamano medio con cuantizaciones GGUF listas para produccion, aunque la informacion publicada sobre el modelo original y sobre esta cuantizacion es muy limitada, lo que se refleja en los campos marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (no confirmado explicitamente en la model card) |
| Parametros totales | 25.971.339.550 (aproximadamente 26B) |
| Parametros activos | Aproximadamente 4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts (MoE), segun indica la nomenclatura "26B-A4B": 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token. Esta configuracion permite un rendimiento computacional cercano al de un modelo denso de 4B mientras se dispone de la capacidad representacional de un modelo de 26B, lo que reduce el coste de inferencia frente a un modelo denso equivalente.

La model card de esta cuantizacion no proporciona detalles sobre la arquitectura exacta (numero de capas, dimensiones, numero de expertos, mecanismo de routing), ni sobre el dataset de entrenamiento, el numero de tokens procesados, ni si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se especifica si el modelo original emplea innovaciones tecnicas como atencion lineal, decodificacion especulativa o tecnicas de thinking mode. La cuantizacion GGUF ha sido generada con imatrix (importance matrix), una tecnica que pondera los tensores segun su importancia para reducir la perdida de calidad en cuantizaciones agresivas (especialmente en IQ2 e IQ3).

## Capacidades

- Generacion de texto conversacional, segun indica el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el modelo puede desplegarse en infraestructuras compatibles con la API de endpoints de Hugging Face.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en entornos de soporte, aprovechando su naturaleza conversacional y su arquitectura MoE para mantener costes de inferencia reducidos frente a modelos densos de tamano similar.
- Despliegue local en estaciones de trabajo: gracias a las multiples cuantizaciones GGUF (desde Q2_K hasta Q6_K), el modelo puede ejecutarse en GPUs de consumo con llama.cpp u Ollama, lo que permite prototipar aplicaciones conversacionales sin depender de la nube.
- Generacion de texto en pipelines de bajo presupuesto: la combinacion de 4B parametros activos y cuantizaciones agresivas (IQ2, Q3) permite ejecutar el modelo en hardware con VRAM limitada, adecuado para entornos de desarrollo o pruebas.
- Prototipado de agentes conversacionales: el tag "endpoints_compatible" facilita integrar el modelo en infraestructuras de inferencia gestionada, util para validar flujos de agentes antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion: la disponibilidad de 24 variantes de cuantizacion con imatrix permite estudiar el impacto de la precision en la calidad de salida de un modelo MoE, comparando Q2_K frente a Q6_K en tareas conversacionales.
- Evaluacion comparativa de MoE frente a densos: al ser un modelo de 26B con 4B activos, sirve para medir en la practica la relacion calidad-coste de esta arquitectura frente a modelos densos de 4B o 7B en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para Q4_K_M, aproximadamente 15-17 GB; para Q2_K, aproximadamente 9-10 GB; para Q6_K, aproximadamente 21-22 GB. Estas cifras son estimaciones basadas en el tamano de 26B parametros y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, se recomienda una GPU con al menos 16-24 GB de VRAM (RTX 4090, RTX 3090, A10G). Para cuantizaciones Q2/Q3, podria ejecutarse en GPUs de 12 GB (RTX 3060 12GB, RTX 4070).
- Cabe en consumer GPU: si, en funcion de la cuantizacion elegida; las variantes Q2 y Q3 son las mas adecuadas para GPUs de consumo con 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El tag "endpoints_compatible" sugiere compatibilidad con infraestructuras de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Incandescent-Sunlight-26B-A4B (esta ficha) | ~26B | ~4B | no disponible | no disponible | GGUF en HF |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | GGUF, safetensors |
| Qwen2-57B-A14B | ~57B | ~14B | 32K | Apache 2.0 | GGUF, safetensors |
| DeepSeek-V2-Lite | ~15.7B | ~2.4B | 32K | MIT | GGUF, safetensors |

La comparativa se ofrece como referencia de categoria (modelos MoE de tamano medio), pero no se dispone de datos de rendimiento del modelo de esta ficha para establecer comparaciones cuantitativas. Los datos de los modelos alternativos son de conocimiento general y no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se ha publicado informacion sobre sesgos del modelo original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de lenguaje, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan especificados, lo que impide garantizar su uso en escenarios multilingues o de contexto largo.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; se recomienda contactar con el autor del modelo original (Sorihon) antes de usarlo en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. La cuantizacion con imatrix puede degradar la calidad en niveles muy agresivos (IQ1, IQ2). No hay benchmarks publicados que permitan estimar su rendimiento real.
- La model card no incluye informacion sobre el proceso de entrenamiento, datos utilizados ni metodos de alineacion, lo que limita la evaluacion de su robustez y seguridad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-i1-GGUF
- Modelo original: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
