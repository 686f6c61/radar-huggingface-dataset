# mradermacher/Olmo-3-7B-Think-heretic-GGUF

## Resumen

Olmo-3-7B-Think-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3-7B-Think-heretic, que a su vez deriva del Olmo 3 de 7B parametros de AI2 en su variante Think. El modelo base ha sido sometido a un proceso de "abliteration" o eliminacion de rechazos (refusal-removed), una tecnica que modifica los pesos para reducir la tendencia del modelo a negarse a responder determinadas peticiones. El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF de numerosos modelos para su uso con llama.cpp y herramientas compatibles.

El modelo cuenta con 7.298.011.136 parametros totales y esta disenado para conversacion y razonamiento en ingles, con soporte para modo "thinking" (etiquetas think) heredado del entrenamiento del Olmo 3 Think. La cuantizacion permite ejecutar el modelo en hardware de consumo, desde configuraciones de 3 GB en Q2_K hasta 14,7 GB en f16.

Es relevante porque combina un modelo abierto de AI2 con licencia Apache 2.0, cuantizado para despliegue local, y con las restricciones de seguridad eliminadas, lo que lo hace util para investigacion en seguridad de IA y red-teaming, aunque tambien conlleva riesgos importantes para uso en produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Olmo 3 7B, variante Think) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Olmo 3 7B Think de AI2, un transformer decoder-only de 7.298 millones de parametros. La variante Think incorpora un modo de razonamiento explicito mediante etiquetas think, entrenado con el dataset allenai/Dolci-Think-RL-7B, que combina datos de razonamiento con aprendizaje por refuerzo. Sobre esta base, el autor richardyoung aplico tecnicas de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante heretic, que reduce sistematicamente las negativas del modelo ante peticiones que el modelo original rechazaria.

La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), generada con llama.cpp. El repositorio incluye tanto cuantizaciones estaticas como una variante con imatrix (i1) publicada por separado. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento del modelo original ni sobre la composicion exacta del dataset mas alla de la referencia a Dolci-Think-RL-7B.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento explicito mediante modo thinking (etiquetas think), heredado del entrenamiento con Dolci-Think-RL-7B.
- Razonamiento matematico y logico basico propio de un modelo de 7B.
- Generacion de codigo en ingles (capacidad estandar de los modelos Olmo 3).
- Respuestas sin rechazo (refusal-removed): el modelo no aplica las negativas tipicas de seguridad del modelo original.
- Compatible con endpoints y herramientas de inferencia local (llama.cpp, Ollama, etc.).
- No se ha documentado soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como responde un LLM sin capas de rechazo ante prompts adversarios, util para analizar mecanismos de seguridad y desarrollar defensas.
- Red-teaming y evaluacion de robustez: se puede emplear para generar ataques y contraejemplos en pruebas de sistemas de moderacion, aprovechando su ausencia de negativas.
- Experimentacion personal en local: con cuantizaciones Q4_K_M (4,6 GB) se puede ejecutar en una GPU de consumo o incluso en CPU, ideal para pruebas de concepto sin infraestructura cloud.
- Analisis de sesgos y alucinaciones: al no filtrar respuestas, facilita estudiar la distribucion de salidas del modelo base sin la capa de rechazo que enmascara ciertos comportamientos.
- Docencia y cursos sobre LLMs: permite a estudiantes ejecutar un modelo de 7B cuantizado en sus propios equipos para practicar inferencia, prompting y evaluacion.
- Generacion de texto creativo sin restricciones: util para experimentacion con narrativa o guiones donde el modelo original podria negarse a tratar ciertos temas, siempre con revision humana.
- Pruebas de pipelines de cuantizacion: sirve como caso de estudio de como afecta la cuantizacion (Q2 a Q8) a la calidad y coherencia en un modelo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~3,0 GB; Q4_K_M ~4,6 GB; Q5_K_M ~5,3 GB; Q6_K ~6,1 GB; Q8_0 ~7,9 GB; f16 ~14,7 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4-Q8; RTX 4090 para f16 o Q8 con contexto largo; A100/H100 para despliegues concurrentes o contextos extensos.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (Q4_K_S) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Tambien es posible usar el modelo base en safetensors con vLLM o TGI si se dispone de la version sin cuantizar.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Think-heretic-GGUF (este) | 7,3B | no disponible | Apache 2.0 | GGUF | Refusal-removed, solo ingles |
| Olmo-3-7B-Think (AI2) | 7,3B | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de seguridad |
| Mistral-7B-Instruct (v0.3) | 7,2B | 32k | Apache 2.0 | safetensors, GGUF | Multilingue, con alineamiento estandar |
| Llama-3.1-8B-Instruct | 8,0B | 128k | Llama 3.1 Community | safetensors, GGUF | Multilingue, con filtros de seguridad |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo refusal-removed: no aplica las negativas de seguridad del modelo original, por lo que puede generar contenido danino, ilegal o eticamente problematico. No apto para produccion sin filtros externos.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S) y en tareas de razonamiento largo.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Acceso restringido en el modelo base (gated): el autor original requiere solicitud manual y compromiso de uso licito; la cuantizacion GGUF hereda la licencia Apache 2.0 pero el uso responsable recae en el usuario.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas; se recomienda revision legal y humana.
- No se ha documentado soporte de tool calling ni de contexto largo; verificar antes de integrar en agentes.
- Las cuantizaciones IQ y Q2-Q3 degradan notablemente la coherencia en modelos de razonamiento; se recomienda Q5_K_M o superior para tareas exigentes.
- El modelo deriva de Olmo 3, cuyos sesgos de entrenamiento (datos en ingles, sesgos de web) se heredan y pueden amplificarse al eliminar la capa de rechazo.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Olmo-3-7B-Think-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Olmo-3-7B-Think-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Olmo-3-7B-Think-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Olmo-3-7B-Think-heretic-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- CV del autor del modelo base: https://cv.deepneuro.ai
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Think-RL-7B
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
