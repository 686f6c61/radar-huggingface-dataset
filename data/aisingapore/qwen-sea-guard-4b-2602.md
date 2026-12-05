# aisingapore/Qwen-SEA-Guard-4B-2602

## Resumen

Qwen-SEA-Guard-4B-2602 es un modelo de clasificacion de seguridad (safety classifier) desarrollado por el AI Products Pillar de AI Singapore, construido sobre la familia SEA-LION (Southeast Asian Languages In One Network). Se trata de un ajuste fino del modelo multimodal aisingapore/Qwen-SEA-LION-v4-4B-VL, entrenado sobre aproximadamente 1 millon de pares de instrucciones, cuyo cometido es emitir una clasificacion binaria en texto ("safe" o "unsafe") sobre peticiones de usuario y respuestas de asistentes LLM, incluyendo contenido vision-texto.

El modelo parte de la arquitectura Qwen3-VL (decoder transformer multimodal) y conserva el tokenizador por defecto de Qwen3-VL. Su rasgo diferencial es que incorpora seguridad cultural especifica para el Sudeste Asiatico, un ambito habitualmente infrarepresentado en los guardrails entrenados predominantemente con datos occidentales. Soporta ocho idiomas de la region (birmano, ingles, indonesio, malayo, tagalo, tamil, tailandes y vietnamita) con una ventana de contexto de 128k tokens.

Es relevante ahora porque los despliegues de LLM en produccion necesitan capas de moderacion que entiendan matices linguisticos y culturales locales; un guardrail generico falla ante expresiones idiomaticas, referencias religiosas o contextos politicos propios de cada pais del Sudeste Asiatico. El modelo se distribuye junto a una variante de 8B dentro de la misma coleccion y esta soportado por vLLM para inferencia rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (decoder transformer multimodal, image-text-to-text) |
| Parametros totales | 569.856 (segun safetensors; el nombre comercial indica 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via vLLM/transformers) |
| Idiomas soportados | Birmano, ingles, indonesio, malayo, tagalo, tamil, tailandes, vietnamita |
| Licencia | Apache-2.0 (la model card la declara; el campo `license` del repo figura como "other") |
| Formato de pesos | safetensors |
| Tipo de modelo | Decoder |
| Modelo base | aisingapore/Qwen-SEA-LION-v4-4B-VL |
| Tokenizador | Qwen3-VL por defecto |
| Tamano del repo | 58.0 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer multimodal basado en Qwen3-VL, la arquitectura de la familia Qwen3 con capacidad de procesamiento de imagen y texto. Se obtiene mediante ajuste fino completo (full fine-tuning, segun los tags `full` y `generated_from_trainer`) del checkpoint aisingapore/Qwen-SEA-LION-v4-4B-VL, que a su vez es un modelo SEA-LION de cuarta generacion adaptado a vision-lenguaje. El pipeline de entrenamiento se realizo con LLaMA-Factory, lo que explica los tags `llama-factory` y `generated_from_trainer`.

El entrenamiento emplea aproximadamente 1 millon de pares de instrucciones orientados a clasificacion de seguridad. La model card remite al paper SEA-Guard (arXiv:2602.01618) para el detalle de la composicion del dataset, que no se especifica en la informacion disponible. No se documentan en la informacion proporcionada fases de RLHF o DPO, ni el numero exacto de tokens de entrenamiento. La innovacion principal no es arquitectonica sino de dominio: la incorporacion de criterios de seguridad cultural para contextos del Sudeste Asiatico, que el modelo aplica directamente sin necesidad de fine-tuning adicional ni in-context learning.

## Capacidades

- Clasificacion binaria de seguridad: emite exactamente "safe" o "unsafe" como salida de texto, tanto para peticiones de usuario como para respuestas de asistente LLM.
- Clasificacion vision-texto: acepta imagenes junto al texto para evaluar seguridad de contenido multimodal.
- Seguridad cultural para el Sudeste Asiatico: entrenado con criterios especificos de la region, incluyendo sensibilidades religiosas, politicas y sociales locales.
- Multilinguismo regional: cubre birmano, ingles, indonesio, malayo, tagalo, tamil, tailandes y vietnamita.
- Contexto largo: ventana de 128k tokens que permite clasificar conversaciones multi-turno extensas o documentos completos.
- Uso directo sin ajuste: la model card indica que puede emplearse tal cual, sin fine-tuning ni in-context learning.
- Capacidad de ajuste posterior: admite entrenamiento adicional sobre tareas objetivo, por ejemplo datasets de seguridad vision-texto.
- Inferencia acelerada: soporte declarado en vLLM.

## Casos de uso

- Moderacion de entrada en chatbots de atencion al cliente: el modelo clasifica la peticion del usuario antes de que llegue al LLM principal, filtrando solicitudes abusivas o peligrosas en indonesio, tailandes o vietnamita con criterios culturales locales que un guardrail generico no captura.
- Moderacion de salida de asistentes LLM: se evalua la respuesta generada por el modelo principal y se bloquea o reescribe si el clasificador devuelve "unsafe", aprovechando la ventana de 128k tokens para revisar conversaciones completas con contexto.
- Moderacion de contenido generado por usuarios en plataformas regionales: foros, marketplaces o redes sociales del Sudeste Asiatico pueden usar el modelo para detectar discurso de odio o contenido sensible en los ocho idiomas soportados.
- Verificacion de contenido multimodal en redes sociales: al aceptar image-text-to-text, permite clasificar publicaciones con imagen y pie de texto, un escenario comun en plataformas de la region donde el meme y la imagen son vectores frecuentes de contenido problematico.
- Cumplimiento normativo y auditoria: empresas que operan en jurisdicciones con requisitos de moderacion (Singapur, Indonesia, Vietnam) pueden integrar el clasificador como capa de trazabilidad, registrando la decision "safe"/"unsafe" como evidencia de diligencia.
- Filtrado previo en pipelines de anotacion o RLHF: el modelo puede preetiquetar grandes volumenes de pares instruccion-respuesta antes de la revision humana, reduciendo el coste de anotacion en proyectos de alineacion para lenguas del Sudeste Asiatico.
- Investigacion en seguridad linguistica regional: util como baseline para estudiar sesgos y taxonomias de dano en lenguas de bajos recursos, dado su entrenamiento especifico en contextos culturales de la zona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada denominada "sft" con la lista de resultados vacia, por lo que no existen metricas numericas oficiales que presentar.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, un modelo de ~4B parametros requiere aproximadamente 8-10 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; con contexto de 128k tokens la cache KV puede elevar el consumo de forma significativa.
- Cuantizacion: al publicarse en safetensors y estar soportado por vLLM, es viable cuantizar a FP8 o AWQ para reducir requisitos, aunque no se documentan checkpoints cuantizados oficiales.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues con contexto largo y alto throughput; L40S o A10G para cargas moderadas; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con contexto estandar.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 16 GB como RTX 4080; en GPUs de 8 GB requeriria cuantizacion a 4 bits.
- Opciones de despliegue: transformers (Qwen3VLForConditionalGeneration con trust_remote_code), vLLM (soporte declarado en la model card), llama.cpp/Ollama si se generan pesos GGUF (no publicados oficialmente), TGI no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Idiomas SEA | Licencia |
|---|---|---|---|---|---|
| Qwen-SEA-Guard-4B-2602 | ~4B (569.856 segun safetensors) | 128k | Texto + imagen | 8 idiomas SEA | Apache-2.0 (declarada) |
| Qwen-SEA-Guard-8B-040226 | ~8B | 128k (heredado del base) | Texto + imagen | 8 idiomas SEA | Apache-2.0 (declarada) |
| Qwen-SEA-LION-v4-4B-VL | ~4B | 128k | Texto + imagen | 8 idiomas SEA | no disponible en esta ficha |
| Guardrails genericos (p. ej. Llama Guard) | 1B-8B | variable | Texto | limitado, no especifico SEA | licencia comunitaria variable |

La comparativa con guardrails genericos es cualitativa: no se dispone de resultados de benchmarks que permitan una comparacion numerica de rendimiento. La ventaja diferencial del modelo frente a alternativas genericas es la cobertura linguistica y cultural del Sudeste Asiatico y la capacidad multimodal; su desventaja potencial es la menor validacion publica independiente.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente que, como todo modelo generativo, puede producir texto no fundamentado o irrelevante en lugar de la etiqueta esperada; la salida deberia validarse contra el formato "safe"/"unsafe".
- Supervision humana recomendada: el autor indica que las salidas no deben tratarse como determinaciones absolutas sin verificacion secundaria.
- Ambito restringido: el modelo esta optimizado para clasificacion binaria; no es un asistente general y su uso fuera de esa tarea no esta validado.
- Cobertura limitada a ocho idiomas: no cubre otras lenguas del Sudeste Asiatico como javanes, cebuano o khmer, ni lenguas fuera de la region.
- Ambiguedad de licencia: la model card declara Apache-2.0, pero el campo `license` del repositorio figura como "other"; conviene verificar los terminos antes de uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa oficial de precision, recall o tasas de falsos positivos/negativos, lo que dificulta estimar su fiabilidad en produccion.
- Sesgos potenciales: al entrenarse con criterios culturales especificos, puede sobrerrechazar contenido legitimo por diferencias de sensibilidad entre paises de la region; no se documentan analisis de sesgo en la informacion disponible.
- Datos de entrenamiento incompletos: la composicion del dataset de 1M de pares no se detalla en la informacion proporcionada; el paper referenciado (arXiv:2602.01618) es la fuente para profundizar.
- Tamano del repo elevado (58 GB): el despliegue requiere planificacion de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-Guard-4B-2602
- Modelo base: https://huggingface.co/aisingapore/Qwen-SEA-LION-v4-4B-VL
- Variante 4B (febrero 2026): https://huggingface.co/aisingapore/Qwen-SEA-Guard-4B-040226
- Variante 8B (febrero 2026): https://huggingface.co/aisingapore/Qwen-SEA-Guard-8B-040226
- Coleccion SEA-Guard: https://huggingface.co/collections/aisingapore/sea-guard-sea-lion-guard-v1
- Paper SEA-Guard: https://arxiv.org/abs/2602.01618
- Paper adicional referenciado: https://arxiv.org/abs/2512.05501
- Licencia Apache-2.0: https://choosealicense.com/licenses/apache-2.0/
