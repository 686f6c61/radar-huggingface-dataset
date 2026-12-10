# mradermacher/ArchyCore-Msirda-9B-GGUF

## Resumen

ArchyCore-Msirda-9B-GGUF es la distribucion en formato GGUF del modelo ArchyCore-Msirda-9B, un modelo multimodal de 9.197 millones de parametros desarrollado por medismera y cuantizado por mradermacher. Se presenta como un modelo de la serie Msirda orientado a "soberania de IA" (sovereign-ai), sin censura (uncensored, abliterated, zero-refusal) y con enfasis en agentes autonomos, tool calling, ciberseguridad y razonamiento multilingue (ingles y arabe). La model card lo etiqueta como derivado de la familia Qwen 3.5 y con capacidades de vision (VLM), OCR y GUI grounding.

El modelo resuelve el problema de disponer de un modelo de ~9B con capacidades multimodales y de agente en un unico paquete, pensado para despliegues locales y soberanos donde el control sobre el modelo es prioritario. La version GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama y otros motores compatibles, con un abanico amplio de cuantizaciones desde Q2_K (4,1 GB) hasta f16 (18,5 GB).

La relevancia actual radica en su combinacion de tamano contenido (9B), soporte multimodal (mmproj separado), etiquetas de tool calling y agentes, y su orientacion explicita a casos de uso de red team y ciberseguridad. No obstante, la informacion publica es escasa: no hay datos de benchmarks, licencia ni composicion de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivada de la familia Qwen 3.5 segun etiquetas; detalles no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y arabe (ar) segun la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que la asocian a la familia Qwen 3.5 y la describen como un modelo multimodal (vision, VLM, image-text-to-text) con soporte de OCR y GUI grounding. El modelo base se distribuye en safetensors y en bfloat16, y esta version es una conversion estatica a GGUF realizada por mradermacher, con un fichero mmproj separado (Q8_0 de 0,7 GB o f16 de 1,0 GB) para las capacidades multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o abliteration (aunque las etiquetas "abliterated", "uncensored" y "zero-refusal" sugieren un proceso de eliminacion de rechazos). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Existe una version con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/ArchyCore-Msirda-9B-i1-GGUF.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales: procesamiento de imagen y texto (image-text-to-text), OCR y GUI grounding.
- Tool calling y function calling, orientado a integrarse en agentes.
- Razonamiento agentico multi-paso y comportamiento de agente autonomo.
- Generacion de codigo y tareas de ciberseguridad y red team (segun etiquetas del autor).
- Multilingue: ingles y arabe.
- Modo sin censura / zero-refusal (comportamiento declarado por el autor, no verificado).
- Compatibilidad con motores de inferencia: vLLM, SGLang, Ollama, llama.cpp y transformers.

## Casos de uso

- Agente autonomo de automatizacion de tareas: el modelo puede encadenar llamadas a herramientas (tool calling) y razonamiento multi-paso para resolver flujos de trabajo, gracias a su soporte declarado de function calling y agentes.
- Asistente de ciberseguridad y red team: en entornos controlados y con autorizacion, puede emplearse para generar hipotesis de ataque, analisis de configuraciones y apoyo a pruebas de penetracion, dado su enfoque declarado en cybersecurity y red-team.
- Procesamiento de documentos con OCR: la capacidad multimodal y de OCR permite extraer texto de imagenes y documentos escaneados en pipelines de digitalizacion.
- Automatizacion de interfaces (GUI grounding): puede localizar elementos en capturas de pantalla para automatizar interacciones con aplicaciones de escritorio o web.
- Atencion al cliente bilingue (ingles/arabe): conversaciones multi-turno en ambos idiomas, con la salvedad de que la longitud de contexto no esta documentada.
- Despliegue local soberano: al distribuirse en GGUF y caber en GPUs de consumo en cuantizaciones Q4, es adecuado para entornos donde los datos no pueden salir de la infraestructura propia.
- Asistencia a la programacion: generacion y revision de codigo integrada en editores o pipelines, apoyandose en tool calling para consultar documentacion o ejecutar pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB (Q2_K), ~5,6-5,9 GB (Q4_K_S/Q4_K_M), ~7,7 GB (Q6_K), ~9,9 GB (Q8_0), ~18,5 GB (f16). Anadir ~0,7-1,0 GB si se usa el mmproj multimodal.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4/Q5 con margen; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues concurrentes con vLLM o SGLang.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M o inferiores con 8 GB o mas de VRAM; Q8_0 requiere ~12 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-9B-GGUF | ~9,2B | no disponible | Si (VLM) | no disponible | GGUF y safetensors |
| Qwen2.5-VL-7B | ~7B | 128K (segun familia) | Si | Apache 2.0 (segun familia) | safetensors, GGUF comunitario |
| Llama 3.1 8B | ~8B | 128K | No | Llama Community License | safetensors, GGUF oficial |

La comparativa se limita a modelos de tamano y categoria similares; los datos de contexto y licencia de ArchyCore-Msirda-9B no estan disponibles en la informacion proporcionada, por lo que la comparacion cuantitativa no puede completarse.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede confirmar el uso comercial permitido; verificar antes de produccion.
- Modelo "uncensored" y "abliterated": el comportamiento sin rechazos puede generar contenido inapropiado, peligroso o ilegal; requiere filtros y supervision en produccion.
- Riesgo de alucinacion no cuantificado: sin benchmarks publicados no hay evidencia de fiabilidad.
- Cobertura idiomatica limitada a ingles y arabe segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en contextos largos.
- Informacion de entrenamiento y dataset ausente: dificulta evaluar sesgos y calidad.
- Etiquetas de ciberseguridad y red team: uso debe limitarse a entornos autorizados y con fines legitimos.
- Fecha de creacion futura (2026-12-07) en los metadatos: tratar con cautela la procedencia y verificar el repositorio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ArchyCore-Msirda-9B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
