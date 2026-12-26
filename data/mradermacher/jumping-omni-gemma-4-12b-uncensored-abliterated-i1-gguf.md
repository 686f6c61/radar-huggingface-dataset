# mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF en formato i1 (imatrix) del modelo Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated, publicado por el usuario mradermacher. El modelo base es un fine-tune sin censura y con "abliteracion" (eliminacion de direcciones de rechazo en los pesos) derivado de la familia Gemma 4 de 12B de Google, orientado a generacion conversacional multilingue. La abliteracion busca que el modelo no rechace peticiones por politicas de seguridad, lo que lo hace atractivo para investigación sobre desbloqueo de modelos, pero tambien problematico para producción.

La contribucion de este repositorio es unicamente la cuantizacion: ofrece una bateria amplia de niveles GGUF (desde IQ1_S hasta Q6_K y Q4_1) generados con imatrix, permitiendo ejecutar un modelo de ~11,9B de parametros en hardware de consumo. El repo pesa 4,8 GB en total y no incluye resultados de benchmarks, idiomas ni licencia declarados, por lo que la evaluacion debe partir del modelo base.

Es relevante ahora porque la cuantizacion i1/imatrix reduce el error de los niveles de baja precision (IQ2, IQ3), haciendo viable un modelo de esta escala en GPUs de 8-16 GB, aunque la falta de documentacion tecnica y de licencia expone al usuario a riesgos legales y de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, derivado y abliterado); detalles completos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, small-IQ4_NL, Q4_0, Q4_1, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponibles en el repo (el modelo base Gemma 4 es multilingue, pero no se documenta aqui) |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix/i1) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de que pertenece a la familia Gemma 4 de 12B y de que el peso total es de 11,9B parametros. La model card del repositorio no describe capas, atencion, ventana de contexto, regimen de entrenamiento ni datos de pretraining o post-entrenamiento (RLHF, DPO, etc.). Tampoco se documenta el proceso de abliteracion aplicado en el modelo base.

La unica innovacion tecnica documentada en este repositorio es el uso de cuantizacion con imatrix (etiquetada como i1), un metodo que ajusta los factores de cuantizacion por tensor para reducir el error en niveles de baja precision, lo que permite ofrecer variantes IQ1/IQ2/IQ3 y Q2/Q3 con calidad superior a las cuantizaciones uniformes. Se incluyen comentarios con metadatos del proceso: quantize_version 2, output_tensor_quantised 1, convert_type hf.

## Capacidades
- Generacion de texto y conversacion multi-turno (tag "conversational").
- El modelo base es de proposito general, por lo que se asume razonamiento, codigo y matematicas, aunque no hay verificacion en el repo.
- "Omni" en el nombre sugiere capacidades multimodales en el base, sin documentar en este repositorio.
- Compatible con endpoints (tag "endpoints_compatible") para despliegue como API.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento.

## Casos de uso
- Evaluacion de seguridad y red-teaming: investigadores pueden cargar las variantes GGUF en llama.cpp u Ollama para medir como responde el modelo sin rechazos a peticiones sensibles y documentar riesgos.
- Investigacion sobre abliteracion: analizar en que difieren las respuestas de este fine-tune frente a Gemma 4 original, usando las cuantizaciones como banco de pruebas en entornos academicos.
- Asistentes conversacionales personales locales: al ejecutarse en hardware de consumo (8-16 GB), sirve para prototipos de chat sin depender de la nube.
- Generacion de texto creativo sin filtros en entornos de investigación literaria o de contenido adulto controlado, asumiendo responsabilidad manual en la revision.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ2/IQ3 permiten inferencia en CPU con RAM moderada.
- Pruebas de robustez de cuantizaciones: comparar la calidad de IQ1/IQ2/IQ3 frente a Q5_K_M sobre una misma tarea de generacion para decidir el nivel de compresion adecuado.
- Integracion en pipelines experimentales de NLP: usar el tag endpoints_compatible para montar un servidor HTTP local con llama.cpp server y consumirlo desde scripts.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia, ~11,9B parametros):
  - Q2_K/IQ2: aproximadamente 4,5-5,5 GB.
  - Q3_K_M/IQ3_M: aproximadamente 5,5-7 GB.
  - Q4_K_M/IQ4_XS: aproximadamente 7-8,5 GB.
  - Q5_K_M: aproximadamente 8,5-9,5 GB.
  - Q6_K: aproximadamente 10-11 GB.
  (estimaciones orientativas basadas en el tamano de pesos; no hay dato explicito en el repo)
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 SUPER, RTX 4090 y A100/H100 para mayor throughput; con cuantizaciones Q2/Q3 cabe tambien en RTX 3060 8 GB, RTX 4060 8 GB y portatiles con 8 GB.
- Cabe en GPU de consumo si se elige Q4_K_M o inferior en 12-16 GB; Q5/Q6 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), llama-cpp-python, text-generation-webui y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI soportan GGUF de forma parcial; no hay confirmacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF (este) | ~11,9B | no disponible | GGUF (i1/imatrix) | no disponible | Fine-tune abliterado de Gemma 4 12B, 23 cuantizaciones |
| Gemma 4 12B original (familia) | ~11,9B | no disponible en la info | safetensors / GGUF oficiales | licencia de Google (no confirmada aqui) | Base sin abliterar; se comporta segun politicas de seguridad |
| Llama 3.1 8B Instruct | ~8B | 128K (segun documentacion de Llama) | safetensors, GGUF | licencia Llama 3.1 | Menor tamano, ampliamente probado, con filtros de seguridad |
| Qwen 2.5 14B Instruct | ~14B | 128K (segun documentacion de Qwen) | safetensors, GGUF | Apache 2.0 | Mayor tamano y contexto, con soporte tool calling documentado |

La comparativa se basa en datos publicos de las familias mencionadas; el repositorio no aporta benchmarks para corroborar rendimiento frente a estas alternativas.

## Limitaciones y advertencias
- Ausencia de licencia declarada: no se especifica permiso de uso comercial ni redistribucion; hay que remitirse al modelo base Gemma 4 y a los terminos de Google antes de usarlo en producción.
- Modelo "uncensored" y "abliterated": diseñado para no rechazar peticiones, por lo que puede generar contenido danado, ilegal o peligroso sin salvaguardas; no es apto para chatbots publicos sin filtros externos.
- Riesgo de alucinacion no cuantificado: sin benchmarks, no hay evidencia de calidad en razonamiento, codigo o matematicas.
- Cuantizaciones IQ1/IQ2/Q2 degradan notablemente la calidad; solo recomendables en escenarios de investigación o cuando la memoria es muy limitada.
- No se documentan idiomas; la capacidad multilingue debe verificarse empiricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria, sin issues ni mantenedor activo conocido.
- Sin pipeline ni metadatos de origen completos (autor del fine-tune: master-is-six); trazabilidad limitada del proceso de abliteracion y de los datos usados.
- No hay informacion sobre contexto maximo; usar ventanas largas sin verificar puede producir salidas pobres.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF
- Modelo base del fine-tune: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
