# mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF

## Resumen

Qwen4-27B-A3B-Coder-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo i1 (imatrix), del modelo ManniX-ITA/Qwen4-27B-A3B-Coder, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a programacion y flujos de trabajo agenticos. El modelo base deriva de la familia Qwen4 y ha sido sometido a una poda de expertos (expert pruning), lo que explica la discrepancia entre los 48.116.926.336 parametros totales registrados en los metadatos del Hub y la nomenclatura "27B-A3B" (aproximadamente 27.000 millones de parametros totales y unos 3.000 millones activos por token). El autor de la cuantizacion es mradermacher, conocido por publicar versiones GGUF de modelos populares para su uso con llama.cpp, Ollama y otros motores locales.

La relevancia de esta ficha radica en que ofrece un modelo de codigo con arquitectura MoE y capacidad de vision, distribuido bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Al estar disponible en cuantizaciones que van desde 18,5 GB (i1-IQ1_S) hasta 45,0 GB (i1-Q6_K), el modelo puede desplegarse en estaciones de trabajo con GPU de consumo de gama alta o en servidores con GPU profesionales, manteniendo un equilibrio entre calidad y requisitos de memoria. El repositorio ocupa 600,5 GB en total y acumula 6.335 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con poda de expertos (expert pruning) |
| Parametros totales | 48.116.926.336 (metadatos del Hub); nomenclatura del modelo: 27B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas de fichero imatrix |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) de tipo transformer, con una poda de expertos aplicada sobre el modelo base Qwen4-27B-A3B-Coder. La nomenclatura "27B-A3B" indica aproximadamente 27.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad representacional de un modelo de mayor tamano. Los metadatos del Hub reportan 48.116.926.336 parametros totales, cifra que probablemente incluye componentes adicionales (por ejemplo, el proyector de vision o embeddings) o refleja el estado tras la poda; no se dispone de desglose detallado.

El modelo incorpora capacidad de vision (la model card indica explicitamente "This is a vision model" y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico de cuantizaciones). Las etiquetas del modelo incluyen "agentic-coding", "coding", "pruned", "expert-pruning", "imatrix" y "conversational". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 utiliza un fichero imatrix (0,4 GB) para ponderar la importancia de las matrices durante el proceso de cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de codigo y asistencia a la programacion, con enfasis en flujos agenticos (agentic-coding).
- Razonamiento multi-paso y soporte para agentes, segun las etiquetas del modelo.
- Capacidad de vision: el modelo base es multimodal (proyector mmproj disponible en el repositorio estatico).
- Conversacion multi-turno (etiqueta "conversational").
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE local: el modelo puede integrarse en extensiones de editor mediante llama.cpp u Ollama, aprovechando su arquitectura MoE (unos 3B activos) para mantener latencias bajas en estaciones de trabajo con una sola GPU de consumo.
- Generacion de codigo en pipelines de CI/CD: su orientacion a "agentic-coding" permite usarlo en tareas de revision, generacion de tests o correccion automatica de parches, siempre que se valide la salida antes de aplicarla.
- Agentes autonomos de desarrollo: la combinacion de razonamiento multi-paso y etiqueta agentica lo hace adecuado para bucles de planificacion-ejecucion en entornos controlados, con contexto gestionado por el orquestador.
- Analisis de capturas y diagramas tecnicos: al ser un modelo de vision, puede procesar imagenes de interfaces, diagramas de arquitectura o capturas de errores para generar explicaciones o codigo asociado.
- Chat tecnico bilingue ingles-chino: util en equipos con documentacion o incidencias en ambos idiomas, con conversaciones multi-turno.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede embeberse en productos comerciales sin obligaciones copyleft, lo que facilita su uso en herramientas internas o SaaS.
- Prototipado rapido de asistentes de codigo en local: las cuantizaciones Q4_K_M (31,7 GB) o Q5_K_M (35,7 GB) permiten probar el modelo en una RTX 4090 o A6000 sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion y tamano del fichero GGUF):
  - i1-IQ1_S: 18,5 GB (calidad muy baja, "for the desperate").
  - i1-IQ2_M: 21,7 GB.
  - i1-IQ3_M: 24,6 GB.
  - i1-Q4_K_M: 31,7 GB (recomendada por el autor como rapida).
  - i1-Q5_K_M: 35,7 GB.
  - i1-Q6_K: 45,0 GB.
  - A estas cifras hay que sumar el espacio para la cache KV, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) solo admite cuantizaciones IQ1/IQ2 con contexto corto; RTX 5090 o GPUs con 32 GB permiten Q4_K_S/Q4_K_M con margen limitado.
  - Profesional: A6000 (48 GB), A100 40/80 GB, H100 80 GB permiten cuantizaciones Q5/Q6 con contexto amplio.
  - Multi-GPU: necesaria para Q5_K_M y Q6_K si se requiere contexto largo.
- Cabe en consumer GPU: si, en cuantizaciones IQ1/IQ2 en GPUs de 24 GB; Q4_K_M requiere al menos 32 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base (transformers/safetensors) puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder-i1-GGUF (este) | ~27B totales / ~3B activos (48,1B en metadatos Hub) | no disponible | Apache 2.0 | GGUF (i1) | Vision, agentic-coding, poda de expertos |
| ManniX-ITA/Qwen4-27B-A3B-Coder (base) | ~27B totales / ~3B activos | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar |
| mradermacher/Qwen4-27B-A3B-Coder-GGUF | ~27B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas sin imatrix |
| Otros modelos de codigo MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse principalmente en ingles y chino, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar codigo o explicaciones plausibles pero incorrectas; es imprescindible validar la salida en produccion.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada. El soporte de castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin obligacion de compartir derivados; no obstante, el modelo base debe verificarse por si tuviera terminos adicionales.
- Caveats para produccion:
  - Las cuantizaciones IQ1/IQ2 tienen calidad degradada segun el propio autor ("for the desperate", "mostly desperate").
  - El modelo ha sufrido poda de expertos; no se documenta el impacto de la poda en tareas fuera de codigo.
  - El repositorio ocupa 600,5 GB, por lo que la descarga selectiva de un unico fichero GGUF es imprescindible.
  - La presencia de vision requiere descargar el fichero mmproj desde el repositorio estatico, no incluido en este repositorio i1.
  - No hay benchmarks publicados que permitan estimar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-27B-A3B-Coder-i1-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
