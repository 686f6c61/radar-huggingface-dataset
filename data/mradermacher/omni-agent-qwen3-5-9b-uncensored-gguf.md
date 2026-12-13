# mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored es un modelo de lenguaje multimodal de aproximadamente 9.200 millones de parametros, derivado de la familia Qwen 3.5 y publicado por el usuario master-is-six. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteracion, lo que da lugar a un comportamiento de "zero-refusal" (el modelo no se niega a responder). Esta ficha documenta la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo esta orientado a tareas de agente y uso de herramientas (tool-use), con soporte multimodal (vision-lenguaje) segun las etiquetas de la model card, y declara idiomas ingles y chino. Su relevancia actual radica en que combina un tamano contenido (9B) con capacidades de agente y vision, empaquetado en cuantizaciones que van desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), lo que permite desplegarlo en GPUs de consumo.

No obstante, la informacion publicada es escasa: no se detallan la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks. La model card del repositorio GGUF es fundamentalmente una guia de cuantizaciones generada automaticamente por la herramienta de mradermacher, sin documentacion tecnica adicional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), basada en Qwen 3.5; detalles no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su adscripcion a la familia Qwen 3.5 y su caracter multimodal (etiquetas "multimodal" y "vlm"). El modelo base fue sometido a un proceso de abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) y a un post-entrenamiento orientado a agentes y uso de herramientas, segun las etiquetas "abliterated", "post-trained", "agent" y "tool-use". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El repositorio documentado aqui es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizada por mradermacher. Incluye ficheros mmproj separados para el proyector multimodal, lo que confirma que el modelo conserva capacidad de procesamiento de imagenes en formato GGUF. Existe tambien una variante con cuantizaciones ponderadas por imatrix publicada en un repositorio aparte.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal de imagenes (vision-lenguaje) mediante el proyector mmproj incluido.
- Uso de herramientas y function calling (etiqueta "tool-use").
- Comportamiento orientado a agentes y razonamiento multi-paso (etiqueta "agent").
- Modo "uncensored" con zero-refusal: el modelo no aplica rechazos ante peticiones que un modelo alineado convencional rechazaria.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de audio ni modo de razonamiento explicito (thinking mode) mas alla de lo implicito en Qwen 3.5.

## Casos de uso

- Agentes autonomas con tool calling: el modelo puede encadenar llamadas a funciones y APIs en flujos multi-paso, adecuado para orquestacion de tareas donde se requiere un modelo de 9B desplegable en local.
- Procesamiento de documentos con imagenes: gracias al componente mmproj, puede extraer informacion de capturas, formularios o diagramas en pipelines de digitalizacion.
- Asistentes de codigo en local: su tamano permite ejecutarlo en una GPU de consumo para autocompletado y generacion de codigo sin enviar datos a la nube.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como caso de estudio para analizar el comportamiento de modelos sin capas de rechazo y evaluar riesgos.
- Generacion de contenido creativo sin restricciones editoriales: util en entornos controlados donde se necesita explorar tematicas que modelos alineados declinarian.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse via llama.cpp/Ollama en hardware propio, permite procesar datos sensibles sin salida a servicios externos.
- Prototipado rapido de aplicaciones multimodales: las cuantizaciones Q4_K_M (5,9 GB) permiten iterar en portatiles con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,1 GB; Q3_K_M ~4,9 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Sumar ~0,7-1,0 GB adicionales si se usa el proyector multimodal.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues de alta concurrencia con f16.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4_K_M) hasta tarjetas de 8 GB con cuantizaciones Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored (este) | ~9,2B | no disponible | apache-2.0 | Multimodal, abliterated, agent/tool-use |
| Qwen 2.5 7B Instruct | ~7,6B | 128K (segun documentacion oficial de Qwen) | apache-2.0 (variantes) | Sin abliteracion, sin vision en la variante base |
| Llama 3.1 8B Instruct | ~8B | 128K | licencia comunitaria Llama | Alineado, sin vision |
| Gemma 2 9B | ~9B | 8K | licencia Gemma | Alineado, sin vision |

La comparativa con alternativas concretas no puede completarse con datos de rendimiento porque no se han publicado benchmarks de este modelo; los datos de contexto de los competidores provienen de su documentacion oficial y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica rechazos, lo que implica riesgo elevado de generar contenido danino, ilegal o sesgado. No apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks que permitan estimar su fiabilidad.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- La model card del repositorio GGUF no documenta el proceso de entrenamiento ni evaluaciones; la trazabilidad tecnica es limitada.
- Las cuantizaciones Q2_K y Q3 degradan la calidad de forma notable; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
