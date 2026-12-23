# mradermacher/brain-hacker-agentic-3b-GGUF

## Resumen

`mradermacher/brain-hacker-agentic-3b-GGUF` es la coleccion de cuantizaciones en formato GGUF del modelo `imonetizeitbd/brain-hacker-agentic-3b`, un modelo de 3.085.938.688 parametros orientado a ciberseguridad, hacking etico y uso agentico con soporte de tool calling. El modelo base esta construido sobre la familia Qwen2.5, segun las etiquetas de la model card, y esta publicado bajo licencia Apache 2.0. El trabajo de cuantizacion lo realiza mradermacher, que ofrece 12 variantes GGUF desde Q2_K (1,4 GB) hasta f16 (6,3 GB).

El modelo resuelve el problema de desplegar un asistente especializado en tareas de seguridad ofensiva y defensiva en entornos con recursos limitados: al estar cuantizado en GGUF, puede ejecutarse en GPU de consumo, CPU o entornos embebidos mediante llama.cpp u Ollama. Su relevancia actual radica en la combinacion de tamano reducido (3B), enfoque agentico con tool calling y una especializacion vertical en ciberseguridad, un nicho poco cubierto por modelos generalistas del mismo tamano.

La ficha se centra en la version GGUF distribuida por mradermacher; los datos de arquitectura, contexto y entrenamiento del modelo base no estan detallados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, segun tags; detalles no disponibles) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |
| Tamano del repo | 27,9 GB |
| Descargas | 542 |
| Likes | 0 |
| Creado | 2026-12-20 |
| Actualizado | 2026-12-20 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `imonetizeitbd/brain-hacker-agentic-3b`. Las etiquetas indican que deriva de Qwen2.5, lo que sugiere un transformer decoder-only con atencion causal estandar, pero no se proporcionan datos sobre numero de capas, dimensiones ocultas, mecanismos de atencion ni innovaciones especificas. Tampoco se documenta el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni metodos de especializacion en ciberseguridad.

La contribucion tecnica de esta publicacion es la cuantizacion estatica a GGUF realizada por mradermacher, que convierte los pesos originales en 12 variantes con distintos niveles de compresion. Segun la model card, las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion. Las variantes Q4_K_S y Q4_K_M se marcan como "fast, recommended", Q6_K como "very good quality" y Q8_0 como "fast, best quality"; f16 se describe como "overkill" con 16 bits por peso.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominios de ciberseguridad y hacking etico.
- Soporte de tool calling y function calling, segun las etiquetas `agentic` y `tool-calling`.
- Uso en flujos agenticos multi-paso, segun la etiqueta `agentic`.
- Especializacion declarada en ciberseguridad, hacking etico y "brain-hacker".
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento general, codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Asistente de reconocimiento en auditorias de seguridad: el modelo puede integrarse en un pipeline agentico que invoque herramientas de escaneo (nmap, nuclei, etc.) mediante tool calling y resuma los hallazgos en lenguaje natural, aprovechando su especializacion en ciberseguridad.
- Analisis de vulnerabilidades y generacion de informes: dado un conjunto de resultados de un escaner o un CVE, el modelo puede redactar explicaciones tecnicas y recomendaciones de remediacion en ingles, reduciendo el trabajo manual del analista.
- Automatizacion de tareas de bug bounty: como agente de bajo coste, puede priorizar hallazgos, sugerir vectores de ataque a partir de la superficie expuesta y encadenar llamadas a herramientas externas en flujos multi-paso.
- Formacion y concienciacion en seguridad: el modelo puede generar escenarios de phishing simulado, explicaciones de tecnicas de ataque y ejercicios practicos para equipos de seguridad, siempre en entornos controlados.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S (1,9 GB) y Q4_K_M (2,0 GB), puede ejecutarse en portatiles, mini-PC o contenedores sin GPU dedicada mediante llama.cpp u Ollama, lo que facilita laboratorios de seguridad aislados.
- Integracion en pipelines de CI/CD de seguridad: el modelo puede actuar como revisor automatizado de configuraciones, scripts o cambios de infraestructura, invocando herramientas de analisis estatico mediante function calling y devolviendo un veredicto estructurado.
- Prototipado de agentes de pentesting en entornos air-gapped: al ser un GGUF de 3B ejecutable localmente, permite construir agentes que no envian datos sensibles a APIs externas, requisito habitual en auditorias con confidencialidad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K), 1,9-2,0 GB (Q4_K_S / Q4_K_M), 2,6 GB (Q6_K), 3,4 GB (Q8_0) y 6,3 GB (f16), sin contar el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano. El modelo es pequeno para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4090 24 GB) e incluso en iGPU con memoria unificada para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Para un modelo de 3B en Q4_K_M sobre una RTX 4090 se espera un throughput alto, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas genericas de 3B en GGUF.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| brain-hacker-agentic-3b (este) | 3,09 B | no disponible | Ciberseguridad, agentic, tool calling | Apache 2.0 | Si (12 cuantizaciones) |
| Qwen2.5-3B-Instruct | 3,09 B (aproximado) | no disponible en esta ficha | Generalista, multilingue | Apache 2.0 | Si (comunidad) |
| Llama-3.2-3B-Instruct | 3,21 B (aproximado) | no disponible en esta ficha | Generalista | Llama 3.2 Community License | Si (comunidad) |
| Phi-3.5-mini-instruct | 3,8 B (aproximado) | no disponible en esta ficha | Generalista, razonamiento | MIT | Si (comunidad) |

Nota: los datos de los modelos comparables son aproximados y no provienen de la informacion proporcionada en esta busqueda; se incluyen solo como referencia de categoria. No hay benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar especializado en ciberseguridad y entrenado presumiblemente con datos de dominios ofensivos, puede presentar sesgos hacia respuestas tecnicas de ataque y requerir filtros de seguridad en produccion.
- Riesgo de alucinacion: no cuantificado. Los modelos de 3B suelen alucinar en tareas de razonamiento complejo y en la generacion de comandos o exploits; es imprescindible validar sus salidas antes de ejecutarlas.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; el contexto maximo no esta documentado, lo que impide planificar tareas de contexto largo con garantias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso del modelo para actividades de hacking no autorizado puede infringir legislacion aplicable independientemente de la licencia.
- Caveats para produccion: la model card no documenta evaluaciones de seguridad, alineamiento ni robustez frente a jailbreaks; las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad y no se recomiendan para tareas criticas. Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y no hay garantia de que se publiquen.
- El modelo tiene 0 likes y 542 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/brain-hacker-agentic-3b-GGUF
- Modelo base: https://huggingface.co/imonetizeitbd/brain-hacker-agentic-3b
- Pagina de conveniencia de cuantizaciones: https://hf.tst.eu/model#brain-hacker-agentic-3b-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa responsable de la infraestructura de cuantizacion: https://www.nethype.de/
