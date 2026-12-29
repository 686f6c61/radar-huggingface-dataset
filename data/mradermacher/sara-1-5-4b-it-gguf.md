# mradermacher/Sara-1.5-4B-it-GGUF

## Resumen
Sara-1.5-4B-it-GGUF es la distribucion en formato GGUF del modelo Nadhari/Sara-1.5-4B-it, una variante de instrucciones de 4B orientada a sector sanitario (EHR, FHIR, agentes clinicos) realizada por el usuario mradermacher. El repositorio ofrece cuantizaciones estaticas listas para usar en motores basados en llama.cpp y Ollama, con 13 variantes de pesos (desde Q2_K a f16) mas dos complementos multimodales (mmproj en Q8_0 y f16). El modelo base cuenta con 3.880.263.168 parametros segun los metadatos del Hub.

Su principal proposito es la llamada a herramientas (tool calling) en entornos clinicos y de salud, tal y como indican las etiquetas del repositorio (tool-calling, FHIR, EHR, medical, healthcare, agents) y el unico dataset declarado, Nadhari/MedToolCalling. Frente a los pesos originales en transformers (formato safetensors), la version GGUF permite ejecutar inferencia local en hardware modesto, lo que hace viable probar un asistente clinico con llamadas estructuradas a APIs FHIR/EHR sin infraestructura de GPU dedicada.

La ficha se centra en la distribucion cuantizada de mradermacher; los detalles de arquitectura, longitudes de contexto y datos de entrenamiento del modelo base no se pueden reconstruir solo a partir de este repositorio y se indican como no disponibles cuando corresponda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Nadhari/Sara-1.5-4B-it; no consta familia transformer, MoE o hibrida en la informacion facilitada) |
| Parametros totales | 3.880.263.168 (≈3,88 B, segun metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no hay indicacion de MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; complementos mmproj Q8_0 y f16; versiones i1 (imatrix) en repositorio separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mitnc-1.0-with-upstream-terms` (etiquetada como "other" en el Hub; sujeta a terminos upstream del modelo base) |
| Formato de pesos | GGUF (tambien existe el modelo base en transformers, presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento
Este repositorio solo distribuye cuantizaciones estaticas del modelo base Nadhari/Sara-1.5-4B-it, no describe la arquitectura interna ni el proceso de entrenamiento del original. Por los metadatos se conoce el numero de parametros (3.880.263.168) y el dataset declarado de fine-tuning: Nadhari/MedToolCalling, orientado a tool calling medico. El modelo es de tipo "it" (instrucciones), lo que implica una fase de ajuste sobre el modelo preentrenado para seguir instrucciones y conversar (tag `conversational`).

No se dispone de informacion sobre la composicion del dataset (tokens, proporciones, si hubo RLHF, DPO o uso de sintesis), ni sobre innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos think. La presencia de archivos mmproj Q8_0 y f16 sugiere que el modelo base o su tokenizador admiten entradas multimodales (probablemente vision), aunque el README citado no lo confirma con detalle ni indica que tipo de modalidad.

## Capacidades
- Generacion de texto en ingles con perfil de asistente conversacional (`conversational`).
- Llamada a herramientas (tool calling) orientada a dominios sanitarios, avalada por las etiquetas FHIR, EHR, medical y agents.
- Uso potencial como agente en pipelines clinicos (multi-paso) integrando APIs de registros medicos electronicos.
- Posible soporte multimodal via archivos mmproj (Q8_0, f16); la modalidad concreta no se detalla.
- No se documentan capacidades de razonamiento formal, matematicas, codigo ni modos de pensamiento en la informacion facilitada.
- Solo ingles declarado; no se garantiza calidad multilingue.

## Casos de uso
- Orquestacion de llamadas a APIs FHIR: el modelo puede emitir tool calls estandarizados para consultar recursos FHIR (Patient, Observation, Condition) en un servidor HAPI, gracias a su ajuste sobre MedToolCalling.
- Asistente de registro clinico: integrar en un EHR para que interprete instrucciones del profesional sanitario y ejecute acciones como crear una nota o lanzar una consulta estructurada.
- Agentes multi-paso para triaje administrativo: encadenar lecturas de historial y escrituras de formularios mediante function calling en un entorno controlado.
- Procesamiento de documentos clinicos multimodal: usando los mmproj Q8_0/f16, extraer informacion de imagenes o formularios escaneados y desencadenar llamadas a herramientas.
- Prototipado en local sobre portatil: ejecutar con Q4_K_M (2,6 GB) en llama.cpp u Ollama para pruebas de concepto sin GPU dedicada en entornos con requisitos de privacidad.
- Evaluacion comparativa de modelos de tool calling medico: usar el rango de cuantizaciones (Q2_K…f16) para medir el impacto de la precision en la tasa de exito de tool calling, optimizando despliegue en hospitales con recursos limitados.
- Investigacion en agentes clinicos: servir como baseline de 4B parametros en experimentos academicos sobre integracion LLM-FHIR sin necesidad de clústeres GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de tool calling medico o FHIR.

## Requisitos de hardware
- VRAM estimada (solo pesos GGUF; suma adicional para KV cache y contexto): Q2_K ≈1,8 GB; Q3_K_M ≈2,2 GB; IQ4_XS ≈2,4 GB; Q4_K_M ≈2,6 GB; Q5_K_M ≈2,9 GB; Q6_K ≈3,3 GB; Q8_0 ≈4,2 GB; f16 ≈7,9 GB. Con mmproj anadir 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 12 GB, RTX 4090 24 GB) ejecuta comodamente cuantizaciones Q4_K_M-Q8_0. En servidor, A100, H100, L40S o L4 son sobredimensionadas para el tamano de pesos pero utiles para servir en paralelo o con contextos largos.
- Cabe en consumer GPU: si, incluso en GPUs de 6-8 GB con Q4_K_M o inferiores y contexto moderado; en CPU con llama.cpp es viable con Q4_K_M o menores (2,5-3 GB de RAM).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp (todos con GGUF); el modelo base en transformers puede servirse con vLLM o TGI pero esta ficha no los cubre directamente. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference.
- Latencia y throughput: no disponibles en la informacion facilitada. A modo orientativo (no garantizado por el autor), un Q4_K_M de 4B suele ejecutarse por encima de 50 tokens/s en RTX 4090 y en decenas de tokens/s en GPUs de gama media.

## Comparativa con modelos similares
No se facilitan datos comparativos de rendimiento entre este modelo y alternativas. Tabla meramente indicativa de disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento comparado |
|---|---|---|---|---|---|
| Nadhari/Sara-1.5-4B-it | ≈3,88 B | no disponible | mitnc-1.0-with-upstream-terms | transformers | referencia |
| mradermacher/Sara-1.5-4B-it-GGUF (este) | ≈3,88 B | no disponible | mitnc-1.0-with-upstream-terms | GGUF | identico al base, cuantizado |
| Alternativas genericas de tool calling medico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos comparables con benchmark publico en tool calling clinico; se recomienda consultar evaluaciones externas del modelo base Nadhari/Sara-1.5-4B-it cuando existan.

## Limitaciones y advertencias
- Solo ingles soportado; cualquier interfaz o dato en castellano o en otras lenguas no esta garantizado y puede degradar la calidad de las tool calls.
- No hay benchmarks publicados: no es posible calibrar fiabilidad de extraccion de argumentos ni de razonamiento clinico.
- Riesgo de alucinacion: en tool calling medico, un argumento incorrecto (por ejemplo, un identificador de paciente) puede derivar en acciones erroneas sobre sistemas EHR/FHIR. Requiere validacion estricta de esquemas y confirmacion humana en produccion.
- La licencia `mitnc-1.0-with-upstream-terms` es "other" en el Hub y remite a terminos upstream: antes de uso comercial o implicaciones regulatorias en salud, es necesario revisar el fichero LICENSE del modelo base Nadhari/Sara-1.5-4B-it.
- Documentacion insuficiente del base: se desconocen contexto maximo, datos de entrenamiento y posibles modos multimodales reales, lo que dificulta dimensionar recursos y planificar integraciones.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precision de argumentos; en herramientas clinicas se recomienda Q4_K_M o superior, o mejor Q5_K_M/Q6_K si el hardware lo permite.
- La presencia de mmproj sugiere multimodalidad pero no se documenta su uso; no asuma vision sin verificar en la documentacion del modelo base.
- No sustituye juicio clinico ni validacion regulatoria (MDR/FDA) para dispositivos medicos; cualquier despliegue en entorno sanitario real debe someterse a las pruebas y certificaciones pertinentes.

## Enlaces
- Repositorio GGUF (este): https://huggingface.co/mradermacher/Sara-1.5-4B-it-GGUF
- Modelo base: https://huggingface.co/Nadhari/Sara-1.5-4B-it
- Variante i1 (imatrix): https://huggingface.co/mradermacher/Sara-1.5-4B-it-i1-GGUF
- Listado conveniente de cuantizaciones: https://hf.tst.eu/model#Sara-1.5-4B-it-GGUF
- Dataset de entrenamiento: Nadhari/MedToolCalling (referenciado en la model card)
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Reflexiones sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
