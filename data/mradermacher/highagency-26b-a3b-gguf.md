# mradermacher/HighAgency-26B-A3B-GGUF

## Resumen

HighAgency-26B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenAsym y orientado a tareas de agencia: uso de herramientas (tool calling), razonamiento multi-paso y despliegue como agente personal. El modelo cuenta con 26.070.385.152 parametros totales (aproximadamente 26B) y, segun la nomenclatura A3B, activa del orden de 3B parametros por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. La model card lo etiqueta explicitamente con los descriptores agent, personal-agent, tool-use, moe, nvfp4, mxfp8, strata, basalt, dflash2 e inkling2.

Esta ficha documenta la version cuantizada en GGUF publicada por mradermacher, que ofrece los cuantizadores estaticos habituales (Q2_K a Q8_0, mas los suplementos multimodales mmproj) a partir del modelo base OpenAsym/HighAgency-26B-A3B. La relevancia actual del modelo radica en su enfoque declarado hacia flujos de agente y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, si bien la documentacion tecnica publica es muy escasa.

La informacion disponible no incluye detalles sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que muchos apartados de esta ficha se marcan como no disponibles. El repositorio GGUF ocupa 190,5 GB e incluye 12 ficheros de cuantizacion mas dos suplementos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | Aproximadamente 3B por token (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La arquitectura declarada es Mixture of Experts (MoE), con 26B parametros totales y una denominacion A3B que sugiere unos 3B parametros activos por token. Los tags de la model card incluyen terminos tecnicos como nvfp4, mxfp8, strata, basalt, dflash2 e inkling2, que apuntan a formatos de cuantizacion de baja precision y posibles componentes propietarios del stack de entrenamiento o inferencia de OpenAsym, pero no se aporta documentacion que los describa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones de atencion o decodificacion especulativa. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica realizado por mradermacher a partir del modelo base, sin detallar el entrenamiento original. Los cuantizadores con imatrix no estan disponibles segun el autor en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas y function calling, segun los tags agent y tool-use.
- Razonamiento multi-paso orientado a agentes personales (personal-agent).
- Capacidades multimodales parciales: el repositorio incluye suplementos mmproj-Q8_0 y mmproj-f16, lo que sugiere soporte de entrada de imagen en el modelo base, aunque no se detalla en la model card.
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan modos de razonamiento extendido (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Agente personal con acceso a herramientas: el modelo puede integrarse en un asistente que invoque APIs, calendarios o busquedas web mediante tool calling, aprovechando su entrenamiento declarado para agentes.
- Automatizacion de flujos multi-paso: adecuado para pipelines donde el modelo encadena varias llamadas a herramientas antes de dar una respuesta final, gracias a su orientacion a razonamiento agentico.
- Despliegue en hardware de consumo: al ser MoE con unos 3B parametros activos, las cuantizaciones Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB) permiten ejecucion en GPU consumer de gama alta con 24 GB de VRAM.
- Prototipado de asistentes conversacionales en ingles: la licencia Apache 2.0 facilita su uso en productos comerciales sin obligaciones de atribucion adicionales.
- Servicio de inferencia local con llama.cpp u Ollama: los ficheros GGUF estan listos para estos runners, lo que simplifica el despliegue en entornos sin infraestructura de datacenter.
- Experimentacion con cuantizaciones de baja precision: la disponibilidad de Q2_K (11,0 GB) permite probar el modelo en equipos con VRAM limitada, aceptando perdida de calidad.
- Entrada multimodal en prototipos: los suplementos mmproj permiten experimentar con entrada de imagen si el runner lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 11,0 GB; Q3_K_S 12,7 GB; Q4_K_S 16,2 GB; Q4_K_M 17,6 GB; Q5_K_M 20,0 GB; Q6_K 23,6 GB; Q8_0 27,9 GB. Los suplementos mmproj anaden 0,4 GB (Q8_0) o 0,7 GB (f16).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q8_0 y para servir varias peticiones concurrentes.
- Cabe en GPU consumer: si, en tarjetas con 24 GB para cuantizaciones hasta Q5_K_M; Q6_K y Q8_0 requieren 24 GB o mas y dejan poco margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de los pesos transformers.
- Latencia y throughput: no disponibles; al tratarse de un MoE con unos 3B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas MoE de tamano similar.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HighAgency-26B-A3B | 26B | aprox. 3B (inferido) | no disponible | Apache 2.0 | GGUF y transformers |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | amplia |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | amplia |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | licencia propia | amplia |

La comparacion se limita a parametros y licencia porque no hay benchmarks publicados de HighAgency-26B-A3B.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad.
- Longitud de contexto desconocida, lo que impide garantizar conversaciones largas o documentos extensos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad, especialmente en tareas de tool calling donde la precision del formato es critica.
- Aunque la licencia es Apache 2.0, conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de un uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No hay cuantizaciones imatrix disponibles, que suelen ofrecer mejor relacion calidad/tamano que las estaticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HighAgency-26B-A3B-GGUF
- Modelo base: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
- Pagina de descargas del autor: https://hf.tst.eu/model#HighAgency-26B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
