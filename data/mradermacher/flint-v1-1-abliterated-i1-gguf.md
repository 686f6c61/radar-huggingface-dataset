# mradermacher/Flint-v1.1-abliterated-i1-GGUF

## Resumen

Flint-v1.1-abliterated-i1-GGUF es una colección de cuantizaciones GGUF, generadas mediante imatrix, del modelo orcarouter/Flint-v1.1-abliterated. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF de modelos abiertos. El modelo subyacente es un transformer de tipo MoE (mixture of experts) orientado a razonamiento, generación de código, uso agéntico y conversación, con un total de 39.785.287.456 parámetros según los pesos en safetensors del modelo base.

La variante "abliterated" indica que el modelo base ha sido modificado para eliminar o atenuar los mecanismos de rechazo (refusals) mediante técnicas de abliteración, lo que lo orienta a casos de red teaming y evaluación de seguridad. El repositorio incluye cuantizaciones con y sin imatrix en una amplia gama de tipos (Q2_K hasta Q6_K, pasando por IQ1_S, IQ2, IQ3, IQ4 y Q5), lo que permite desplegarlo en hardware muy diverso.

Es relevante ahora porque ofrece una vía práctica de ejecutar localmente un modelo MoE de casi 40.000 millones de parámetros en formato GGUF, con licencia Apache 2.0 y soporte para inglés y chino. No obstante, conviene señalar que el repositorio no documenta arquitectura detallada, datos de entrenamiento ni benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles internos no disponibles |
| Parametros totales | 39.785.287.456 (39,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; versiones imatrix y estaticas |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es de tipo MoE (etiqueta "moe" en el repositorio) y que emplea una arquitectura transformer, pero no se detallan el número de expertos, el número de parámetros activos por token, la dimensión oculta ni el esquema de enrutamiento. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias.

La innovación destacable de esta ficha no está en el modelo base sino en el proceso de cuantización: mradermacher publica versiones con imatrix, un método que calibra la cuantización con datos representativos para preservar mejor la calidad en bits bajos, especialmente útil en cuantizaciones de 2 a 4 bits. El repositorio también incluye el fichero imatrix (0,6 GB) para que terceros puedan generar sus propias cuantizaciones. La variante "abliterated" del modelo base implica una modificación post-entrenamiento orientada a suprimir los rechazos, sin que se detallen los métodos exactos empleados.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento (etiqueta "reasoning" en el repositorio).
- Generación y asistencia en código (etiqueta "coding").
- Uso agéntico y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento "abliterated"/"uncensored": menor tendencia a rechazar peticiones, orientado a red teaming y evaluación de seguridad (etiqueta "ai-red-team").
- Soporte de tool calling / function calling: no disponible (no documentado).
- Modo de razonamiento extendido (thinking mode): no disponible (no documentado).
- Visión o audio: no disponible (no documentado).

## Casos de uso

- Evaluación de seguridad y red teaming: la variante abliterated permite a equipos de seguridad probar la robustez de filtros y salvaguardas frente a un modelo con menor tasa de rechazos, en entornos controlados.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones IQ2/IQ3, el modelo puede ejecutarse en GPUs de consumo con VRAM limitada, útil para prototipado sin dependencia de la nube.
- Asistencia de código en local: con etiqueta "coding" y formato GGUF, puede integrarse en editores o pipelines mediante llama.cpp u Ollama para autocompletado y revisión de código.
- Experimentación con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de ~40 B en cuantizaciones bajas y comparar la degradación de calidad entre tipos de quant.
- Generación de datos sintéticos en inglés y chino: su naturaleza menos restrictiva facilita la producción de corpus diversos para entrenamiento, con la debida revisión posterior.
- Chat conversacional autoalojado: despliegue en servidores propios con vLLM o llama.cpp para conversaciones multi-turno sin enviar datos a terceros.
- Flujos agénticos experimentales: la etiqueta "agentic" sugiere uso en pipelines de razonamiento multi-paso, aunque la ausencia de documentación sobre tool calling exige validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia orientativa, un modelo de ~40 B en GGUF ocupa aproximadamente entre 10 y 12 GB en cuantizaciones IQ1/IQ2, entre 16 y 20 GB en Q3/IQ3, entre 22 y 26 GB en Q4, y entre 30 y 35 GB en Q5/Q6. Estas cifras son estimaciones por tamaño de fichero, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar uso en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) con Q4_K_M o inferiores, y en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requerirían los pesos originales en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas directamente comparables en la información proporcionada. A continuación se ofrece una comparación estructural mínima basada únicamente en datos verificables del repositorio.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Flint-v1.1-abliterated (i1-GGUF) | 39,8 B (MoE) | no disponible | Apache 2.0 | GGUF |
| Flint-v1.1-abliterated (base) | 39,8 B (MoE) | no disponible | Apache 2.0 | safetensors |
| Alternativas de ~40 B MoE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante abliterated está diseñada para reducir rechazos; esto implica un mayor riesgo de generar contenido dañino, ofensivo o inseguro. No es adecuada para producción orientada al público sin salvaguardas adicionales.
- Riesgo de alucinación: no cuantificado en la documentación disponible; todo modelo generativo lo presenta.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- No se documentan la longitud de contexto ni el comportamiento en contextos largos.
- Las cuantizaciones de 1 y 2 bits (IQ1_S, IQ2_XXS) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin censura recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- No se dispone de información sobre sesgos específicos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Flint-v1.1-abliterated-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
