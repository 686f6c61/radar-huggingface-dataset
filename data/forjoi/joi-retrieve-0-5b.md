# forJoi/Joi-Retrieve-0.5B

## Resumen

Joi-Retrieve-0.5B es un modelo ligero de extraccion de spans (span extraction) disenado para localizar respuestas literales en documentos en ingles y chino. Lo desarrolla el usuario forJoi y se publica como version preliminar v1. A diferencia de los modelos generativos, no produce texto token a token: realiza una unica pasada hacia delante y devuelve los desplazamientos exactos de caracteres `[char_start, char_end)` del texto fuente, junto con una probabilidad calibrada de presencia (`found_prob`) y una puntuacion de confianza. Cuando la respuesta no aparece en el documento, el modelo se abstiene devolviendo `status: "not_found"`.

El modelo parte de Qwen/Qwen3-0.6B (530.834.574 parametros reales segun safetensors) y anade una cabeza de red de punteros (pointer network) sobre el backbone causal. Esta orientado a tareas de question answering extractivo, information extraction y span extraction, con etiquetas como `zero-generation` y `joi_pointer`. Su propuesta de valor es eliminar la parafrasis y los valores fabricados en pipelines de recuperacion documental, devolviendo siempre texto verbatim del origen.

Es relevante porque ofrece un coste de inferencia muy bajo (511 MB en ONNX INT8 para CPU sin PyTorch) y soporte de prefix caching para multi-query: codifica un documento de 20.000 caracteres una vez (337 ms en A100) y ejecuta 20 consultas en 56,5 ms (2,83 ms por consulta). La licencia es Apache 2.0 y el repo ocupa 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen3) con cabeza de red de punteros (joi_pointer) |
| Parametros totales | 530.834.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos de 20.000+ caracteres segun la model card) |
| Tipos de cuantizacion | BF16 (1,0 GB), INT8 ONNX (511 MB) |
| Idiomas soportados | chino (zh), ingles (en); extraccion bilingue y cross-lingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un backbone causal de Qwen3-0.6B con una cabeza de red de punteros que predice los limites de inicio y fin del span sobre el texto de entrada. La model card indica explicitamente que la v1 usa un backbone causal de izquierda a derecha, lo que la hace fiable en manuales estructurados, contratos, logs y notas de reunion donde los encabezados de tema preceden a las respuestas, pero puede fallar en busquedas inversas o en maquetaciones PDF muy fragmentadas. La v2 planea lectura bidireccional completa.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el diseno zero-generation: una unica pasada devuelve offsets de caracteres exactos en lugar de generar texto, lo que elimina el riesgo de parafrasis y de valores fabricados. Ademas, incluye calibracion de probabilidades (ECE = 0,0106) para permitir umbrales de confianza fiables y abstencion, y soporte de prefix caching para reutilizar la codificacion del documento en multiples consultas paralelas.

## Capacidades

- Extraccion verbatim de spans: devuelve offsets exactos `[char_start, char_end)` del texto fuente, sin generacion.
- Question answering extractivo bilingue (chino e ingles), incluyendo consultas parafraseadas coloquialmente y extraccion cross-lingual.
- Resolucion de documentos largos y anulaciones entre paginas: procesa documentos de 20.000+ caracteres e identifica adendas posteriores que sustituyen clausulas anteriores.
- Abstencion calibrada: devuelve `status: "not_found"` cuando la respuesta no esta presente, con probabilidad de presencia calibrada (ECE = 0,0106) y 99,18% de precision de abstencion con conf ≥ 0,95 (cubre el 81,2% de las consultas de evaluacion).
- Multi-query con prefix caching: codifica el documento una vez y ejecuta consultas independientes en paralelo (2,83 ms por consulta en A100).
- Despliegue en CPU sin PyTorch mediante el paquete ONNX INT8 (solo requiere onnxruntime, tokenizers y numpy).
- No soporta generacion de texto libre, tool calling ni razonamiento multi-paso; su funcion es exclusivamente extractiva.

## Casos de uso

- Extraccion de clausulas en contratos: el modelo localiza la clausula vigente exacta en contratos de 20.000+ caracteres y resuelve adendas posteriores que anulan clausulas previas, devolviendo el texto literal sin riesgo de reformulacion.
- Atencion al cliente sobre manuales tecnicos: dado un manual estructurado con encabezados de tema, responde consultas de usuarios devolviendo el fragmento verbatim relevante, con abstencion cuando la respuesta no esta documentada.
- Analisis de logs y notas de reunion: extrae valores concretos (codigos de error, decisiones, responsables) de registros y actas donde la informacion sigue una estructura predecible.
- Pipelines de RAG con grounding estricto: sustituye o complementa al generador para devolver citas literales verificables, eliminando alucinaciones en dominios regulados donde se exige trazabilidad exacta al texto fuente.
- Procesamiento masivo en CPU: el paquete ONNX INT8 de 511 MB permite desplegar extraccion documental en servidores sin GPU con solo 2+ nucleos de CPU, util para backends de bajo coste.
- Extraccion cross-lingual: recuperar un span en chino a partir de una consulta en ingles (o viceversa) en documentacion bilingue, gracias al soporte cross-lingual declarado.
- Escaneo multi-consulta de un mismo documento: con prefix caching, lanzar decenas de preguntas sobre un unico documento codificado una vez, adecuado para auditoria o revision de contratos con muchos campos a extraer.

## Benchmarks y rendimiento

La model card proporciona metricas de calibracion y latencia, pero no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| ECE (error de calibracion esperado) | 0,0106 |
| Precision de abstencion con conf ≥ 0,95 | 99,18% |
| Cobertura de consultas de evaluacion con conf ≥ 0,95 | 81,2% |
| Codificacion de documento de 20.000 caracteres (A100) | 337 ms |
| 20 consultas en paralelo tras cache (A100) | 56,5 ms (2,83 ms/consulta) |
| Paridad de probabilidad ONNX INT8 vs BF16 | ±0,0002 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en BF16 para GPU/Apple Silicon; el paquete ONNX INT8 ocupa 511 MB y esta pensado para CPU.
- GPU recomendadas: A100 para las cifras de latencia reportadas (337 ms de codificacion y 2,83 ms por consulta); cualquier GPU con al menos 1-2 GB de VRAM libre puede ejecutar la version BF16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) por el reducido tamano del modelo.
- Opciones de despliegue: transformers (safetensors, BF16), onnxruntime (paquete ONNX INT8 en `onnx/`, sin PyTorch, con tokenizers y numpy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 337 ms para codificar un documento de 20.000 caracteres en A100; 2,83 ms por consulta con prefix caching; en CPU con 2+ nucleos mediante ONNX INT8, con paridad de probabilidad de ±0,0002 frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana | Enfoque | Licencia | Notas frente a Joi-Retrieve-0.5B |
|---|---|---|---|---|---|
| Joi-Retrieve-0.5B | 530M | 20.000+ caracteres (documentos) | Red de punteros zero-generation, offsets verbatim | Apache 2.0 | Bilingue zh/en, prefix caching multi-query, abstencion calibrada |
| GLiNER 2.5 | 74M-340M | ≤ 4K | Encoder (mDeBERTa), boundary pointers | no disponible | Mas rapido en CPU y ecosistema maduro; peor en chino coloquial, requiere chunking en documentos largos, sin prefix caching |
| Verbatim-RAG Extractor | ~149M | 8K | ModernBERT, seleccion verbatim | no disponible | Diseno verbatim similar; enfocado a ingles/codigo, sin soporte chino fuerte, seleccion a nivel de frase en vez de offsets exactos |
| NuExtract 2.0 | 2B-8B | no disponible | Generativo multimodal (Qwen-VL/InternVL) | no disponible | Lee imagenes y tablas visuales y emite JSON anidado; orden de magnitud mas lento y pesado, con riesgo de edicion generativa |

## Limitaciones y advertencias

- Version preliminar v1: el backbone causal de izquierda a derecha puede fallar en busquedas inversas y en maquetaciones PDF muy fragmentadas; la lectura bidireccional se pospone a la v2.
- Solo extractivo: no genera texto, no resume, no normaliza fechas ni calcula campos derivados; para esas tareas hace falta un modelo generativo adicional.
- Idiomas limitados a chino e ingles; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion estructuralmente bajo por el diseno verbatim, pero la seleccion de offsets puede ser incorrecta si el documento no sigue la estructura esperada (encabezado antes de la respuesta).
- El modelo se abstiene con `not_found`; en produccion conviene calibrar el umbral de confianza segun el dominio, ya que con conf ≥ 0,95 solo cubre el 81,2% de las consultas de evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-0.6B y sus terminos asociados.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; no debe emplearse como sustituto de un LLM generalista.
- No se han publicado datos de sesgos, composicion del dataset de entrenamiento ni evaluacion en dominios distintos de los citados (manuales, contratos, logs, notas de reunion).

## Enlaces

- Hugging Face: https://huggingface.co/forJoi/Joi-Retrieve-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios o demos adicionales.
