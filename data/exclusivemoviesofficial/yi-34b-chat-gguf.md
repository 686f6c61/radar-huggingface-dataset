# ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF

## Resumen

Yi-34B-Chat-GGUF es una cuantización en formato GGUF del modelo Yi-34B-Chat desarrollado originalmente por 01.AI, publicada por el usuario ExclusiveMoviesOfficial en Hugging Face. El modelo base es un transformer denso de 34.400 millones de parámetros (34.388.917.248 pesos según los metadatos del Hub) entrenado para conversación, y esta versión GGUF está pensada para su ejecución con llama.cpp y runtimes compatibles, lo que permite desplegarlo en hardware más modesto que los pesos originales en safetensors.

La relevancia de esta ficha es doble. Por un lado, Yi-34B-Chat es un modelo bilingüe inglés-chino con ventana de contexto de 200.000 tokens en su versión original, una de las más amplias de su categoría en el momento de su publicación. Por otro, esta publicación concreta presenta particularidades importantes: la licencia indicada es "proprietary-exclusive-movies-ltd", distinta de la licencia del modelo base, el acceso está restringido (gated) y el repositorio tiene solo 30 descargas y 0 likes, lo que sugiere una republicación no oficial más que una distribución canónica.

Conviene señalar desde el principio que la información verificable sobre esta publicación específica es escasa: no se detallan los métodos de cuantización empleados, no hay benchmarks propios y la licencia declarada no coincide con la del modelo original. El desarrollador del modelo base es 01.AI; el publicador de esta cuantización es un tercero no afiliado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base Yi-34B-Chat de 01.AI |
| Parametros totales | 34.388.917.248 (34,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en esta publicacion (el modelo base Yi-34B-Chat soporta 200.000 tokens) |
| Tipos de cuantizacion | No disponible (el repo GGUF no detalla los niveles incluidos) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | proprietary-exclusive-movies-ltd (distinta de la del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 20,7 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | 01-ai/Yi-34B-Chat |
| Tags | gguf, llama.cpp, quantized, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo base Yi-34B-Chat es un transformer decoder-only denso de 34.400 millones de parámetros desarrollado por 01.AI. La familia Yi se caracteriza por su ventana de contexto extendida de 200.000 tokens y por un entrenamiento bilingüe inglés-chino. El modelo Chat incorpora un ajuste supervisado y optimización de preferencias orientados a conversación, con soporte para diálogo multi-turno. La arquitectura concreta del base (número de capas, dimensión oculta, cabezas de atención) no se detalla en la información proporcionada para esta publicación.

Sobre el proceso de cuantización aplicado en esta republicación no hay información disponible: no se especifica qué niveles GGUF (Q4_K_M, Q5_K_M, Q8_0, etc.) se incluyen, ni qué herramienta se usó (llama.cpp convert, quantize), ni si se aplicó imatrix. El tamaño de 20,7 GB para 34,4 mil millones de parámetros sugiere pesos en torno a 4-5 bits por parámetro de media, pero es una estimación derivada del tamaño del repo, no un dato declarado. No hay información sobre datos de entrenamiento del base (número de tokens, composición del dataset) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones, heredado del ajuste de Yi-34B-Chat.
- Capacidades de código y matemáticas propias del modelo base (sin métricas publicadas en esta publicación).
- Soporte de contexto largo en el modelo base (200.000 tokens), aunque la longitud efectiva en esta cuantización GGUF no está declarada.
- Ejecución mediante llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, servidores compatibles con la API de endpoints).
- No se declara soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se declara capacidad de agentes o multi-step reasoning específica para esta publicación.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en equipos sin GPU de datacenter, cargando los pesos cuantizados en RAM o VRAM según el nivel elegido. Adecuado para prototipado y pruebas offline.
- Asistente conversacional bilingüe inglés-chino: el modelo base está entrenado para ambos idiomas, por lo que sirve para atención al usuario en entornos que requieran alternar entre inglés y chino en la misma conversación.
- Procesamiento de documentos largos: si se confirma la ventana de 200.000 tokens del base en la cuantización, podría usarse para resumir o extraer información de contratos, informes o transcripciones extensas. Requiere verificar la longitud efectiva antes de producción.
- Generación y revisión de código en flujos de desarrollo: el modelo base tiene capacidades de código; puede integrarse en editores o pipelines de revisión, aunque sin tool calling declarado la integración sería mediante prompts directos.
- Investigación y evaluación de cuantizaciones: útil para comparar la degradación de calidad de Yi-34B-Chat en distintos niveles GGUF frente a los pesos originales en safetensors.
- Fine-tuning y experimentación con LoRA sobre GGUF: algunos runtimes permiten adaptar modelos cuantizados; sirve para experimentar con dominios específicos sin necesidad de los 68 GB de pesos en fp16.
- Chatbot de soporte interno con datos sensibles: al ejecutarse on-premise, permite mantener las conversaciones fuera de APIs de terceros, siempre que la licencia lo autorice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La publicación no incluye métricas propias (MMLU, HumanEval, GSM8K ni comparativas de perplejidad tras la cuantización). Cualquier cifra de rendimiento del modelo base Yi-34B-Chat debería consultarse en la model card oficial de 01-ai/Yi-34B-Chat, no en esta republicación.

## Requisitos de hardware

- VRAM estimada: para 34,4 mil millones de parámetros, una cuantización a ~4 bits requiere aproximadamente 18-20 GB de VRAM; a ~5 bits, unos 22-24 GB; a 8 bits, unos 34-36 GB. Estas cifras son estimaciones por tamaño, no declaradas en la publicación.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para carga completa en VRAM. En consumer, una RTX 4090 (24 GB) podría alojar cuantizaciones de 4-5 bits, ajustada.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con cuantizaciones de 4 bits; en GPUs de 16 GB solo con cuantizaciones más agresivas o descarga parcial a RAM (offloading).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de endpoints (el tag endpoints_compatible lo indica) y otros runtimes GGUF.
- Latencia y throughput: no disponibles. Dependen del nivel de cuantización, del hardware y del offloading; no hay mediciones publicadas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Yi-34B-Chat-GGUF (esta publicacion) | 34,4 B | No disponible (base: 200k) | proprietary-exclusive-movies-ltd | GGUF | Gated, 30 descargas |
| 01-ai/Yi-34B-Chat (original) | 34,4 B | 200.000 tokens | Yi License (permite uso comercial con condiciones) | Safetensors | Abierto |
| Qwen1.5-32B-Chat | 32,5 B | 32.768 tokens (extensible) | Apache 2.0 | Safetensors, GGUF | Abierto |
| Llama-3-70B-Instruct | 70 B | 8.192 tokens | Llama 3 Community License | Safetensors, GGUF | Abierto (gated) |

La comparación relevante es con el propio Yi-34B-Chat original: esta publicación no aporta mejoras técnicas, solo una conversión a GGUF con una licencia distinta y acceso restringido. Frente a Qwen1.5-32B-Chat, este último ofrece licencia Apache 2.0 y cuantizaciones GGUF oficiales, lo que lo hace más adecuado para producción. Llama-3-70B-Instruct es de mayor tamaño y contexto menor, pero con ecosistema y licencia más claros.

## Limitaciones y advertencias

- Licencia ambigua y potencialmente incompatible: la licencia declarada ("proprietary-exclusive-movies-ltd") no coincide con la del modelo base Yi-34B-Chat, cuya licencia original impone condiciones propias. Redistribuir o usar comercialmente esta cuantización bajo una licencia distinta puede vulnerar los términos del modelo base. Verificar con 01.AI antes de cualquier uso comercial.
- Publicación no oficial: el autor (ExclusiveMoviesOfficial) no es 01.AI; no hay garantía de integridad de los pesos cuantizados ni de que la conversión se haya realizado con parámetros estándar.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados.
- Sin benchmarks propios: no hay evidencia publicada de la degradación de calidad tras la cuantización.
- Idiomas limitados: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; sin datos de evaluación específicos para esta cuantización.
- Sesgos: no documentados en esta publicación; heredados del dataset de entrenamiento del base, no auditados aquí.
- Contexto efectivo incierto: aunque el base soporta 200.000 tokens, la longitud real en esta cuantización GGUF no está declarada y podría estar truncada por configuración del runtime.
- Sin soporte declarado de tool calling ni agentes: limita su uso en pipelines que requieran function calling estructurado.
- Baja tracción: 30 descargas y 0 likes indican poca validación comunitaria; no hay issues ni discusiones que permitan evaluar su fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF
- Modelo base: https://huggingface.co/01-ai/Yi-34B-Chat
- Repositorio de la familia Yi (01.AI): https://github.com/01-ai/Yi
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime GGUF): https://github.com/ollama/ollama
