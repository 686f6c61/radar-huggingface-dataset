# Keanualfahd/Kanata-S2-8B-LoRA

## Resumen

Kanata S2-8B es un ajuste fino (LoRA fusionado en 16 bits) de Qwen/Qwen3-8B orientado a un caso de uso muy concreto: llamada a herramientas (tool calling y function calling), resolucion de problemas en varios pasos y generacion de codigo en indonesio, japones e ingles. Lo desarrolla Keanualfahd bajo la marca K-Ai (Kortex AI) como segunda iteracion de la familia Kanata, tras la primera aproximacion Kanata S1-3B construida sobre IBM Granite 4.1 3B.

El modelo resuelve un problema practico de los agentes pequenos: la validez del formato de las llamadas a herramientas, especialmente en idiomas distintos del ingles. Segun la model card, S1 obtenia un 0% de validez de formato en japones en su comprobacion preliminar. S2 aborda esto partiendo de un modelo base post-entrenado con plantilla de chat nativa de Qwen3 y tokens especiales de tool calling ya entrenados, y con cobertura de datos por idioma.

Es relevante ahora porque demuestra que con un presupuesto de computo minimo (una sola NVIDIA T4 de 16 GB en Google Colab, 71,1 minutos de entrenamiento y 150 pasos de optimizador sobre 2.400 muestras) se puede obtener un modelo de 8B con comportamiento agentico razonable y un proceso de auditoria de datos documentado. La licencia Apache 2.0 y el formato de pesos safetensors lo hacen directamente utilizable en pipelines de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con ajuste LoRA fusionado |
| Parametros totales | 8B (heredados de Qwen3-8B; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante entrenamiento; el modelo base soporta contexto mayor, pero el comportamiento en contexto largo no se ha ajustado ni evaluado |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; pesos publicados en 16 bits (safetensors). No se publican cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | indonesio, japones, ingles (la metadata del Hub declara solo `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB, compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. El autor indica que primero probo Qwen3-8B-Base, pero sus tokens especiales de chat y de llamada a herramientas no estaban entrenados, de modo que un LoRA aplicado solo a proyecciones de atencion y MLP no lograba que el modelo emitiera llamadas a herramientas de forma fiable. Por eso se parte del checkpoint post-entrenado Qwen3-8B, con la misma licencia.

El metodo de ajuste es QLoRA en 4 bits NF4, con rango LoRA r=16, alpha=32, aplicado a todas las proyecciones de atencion y MLP, y posteriormente fusionado a 16 bits para la publicacion. El entrenamiento se ejecuto en una unica NVIDIA T4 de 16 GB en Google Colab, durante 71,1 minutos, con 150 pasos de optimizador y una sola pasada sobre el subconjunto curado. La longitud de contexto durante el entrenamiento fue de 1024 tokens.

Los datos se construyeron con validacion de esquema, parseo y reserializacion canonica de las llamadas a herramientas en JSON, eliminacion de duplicados exactos y asignacion de splits por hash del primer mensaje de usuario para evitar fugas (0 solapamientos). El conjunto final tiene 2.400 muestras de entrenamiento con la siguiente distribucion por idioma: 1272 en ingles, 564 en japones y 564 en indonesio. Las fuentes incluyen `NousResearch/hermes-function-calling-v1` (varios subconjuntos), `m-a-p/CodeFeedback-Filtered-Instruction`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `kunishou/databricks-dolly-15k-ja`, `FreedomIntelligence/alpaca-gpt4-indonesian` y un modulo sintetico propio de K-Ai para tool calling agentico, peticiones de aclaracion, respuestas sin herramienta y recuperacion de errores. La seleccion se hizo puntuando calidad por modulo y escogiendo un subconjunto sujeto a presupuesto de tokens, priorizando los modulos agenticos y multilingues. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento en varios pasos, orientada a tareas agenticas.
- Llamada a herramientas y function calling en el formato nativo de Qwen3/Hermes: etiquetas tool_call con nombre y argumentos en JSON, sin modificar la plantilla de chat.
- Seleccion de herramienta entre distractores, generacion de argumentos JSON validos, peticion de argumentos obligatorios faltantes y respuesta directa cuando no hace falta ninguna herramienta.
- Interpretacion de resultados devueltos por herramientas y recuperacion ante errores de herramienta.
- Generacion de codigo, apoyada en datos de CodeFeedback y Magicoder.
- Capacidades multilingues limitadas a indonesio, japones e ingles.
- Modo de razonamiento desactivable mediante el parametro `enable_thinking` de la plantilla de chat de Qwen3.
- El modelo solo genera llamadas a herramientas; la ejecucion corresponde al runtime del agente, que debe devolver el resultado en un mensaje de rol `tool`.

## Casos de uso

- Agentes de atencion al cliente en indonesio y japones: el modelo puede emitir llamadas a herramientas con argumentos JSON validos (por ejemplo, consultar el estado de un pedido o del tiempo) y pedir aclaracion cuando falta un parametro obligatorio, gracias al entrenamiento especifico en esos comportamientos.
- Integracion en pipelines de codigo asistido: con datos de CodeFeedback y Magicoder en el entrenamiento, puede generar fragmentos de codigo y llamar a herramientas de ejecucion o de busqueda dentro de un bucle de agente.
- Orquestacion multi-paso con recuperacion de errores: el modelo esta entrenado para interpretar resultados de herramienta y recuperarse de fallos, lo que permite encadenar varias llamadas en un flujo agentico con el runtime devolviendo cada resultado en un mensaje `tool`.
- Prototipado rapido de agentes en entornos con recursos limitados: al pesar 8B en 16 bits y derivar de Qwen3-8B, se puede desplegar en una GPU de gama media o en cuantizacion de 4 bits para pruebas de concepto.
- Evaluacion de validez de formato de tool calling por idioma: util como referencia interna para medir si un pipeline agentico emite JSON parseable en ingles, japones e indonesio antes de escalar a un modelo mayor.
- Enrutamiento de herramientas con distractores: el entrenamiento incluye seleccion de herramienta entre candidatas, lo que sirve para escenarios con catalogos amplios de funciones donde el modelo debe elegir la adecuada y descartar el resto.
- Asistentes multilingues para mercados del sudeste asiatico y Japon: cubre indonesio, japones e ingles en un unico checkpoint con licencia Apache 2.0, sin necesidad de modelos separados por idioma.

## Benchmarks y rendimiento

La model card indica que las cifras provienen de un fichero `eval_results.json` generado por el notebook de entrenamiento, pero el texto de la tarjeta esta truncado en el punto donde empiezan los resultados y no se incluyen valores numericos. Se describe unicamente que son evaluaciones internas pequenas, con conjuntos retenidos y de herramientas no vistas, desglosadas por idioma, y que no son benchmarks publicos estandar.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16-17 GB para los pesos mas la cache KV, lo que exige una GPU de 24 GB o mas para margen comodo.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB para los pesos, mas cache KV; en 8 bits, alrededor de 9-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para 16 bits con contexto amplio; RTX 4090 (24 GB) para 16 bits con contexto moderado; RTX 3090/4080 (16-24 GB) o GPUs de 12 GB en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en 16 bits y en tarjetas de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (formato nativo del repo), vLLM y TGI para servicio en 16 bits, llama.cpp y Ollama si se generan conversiones a GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles. El autor solo documenta el coste de entrenamiento (NVIDIA T4 de 16 GB, 71,1 minutos, 150 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanata S2-8B | 8B | 1024 tokens en entrenamiento (base con contexto mayor) | Tool calling y codigo en indonesio, japones e ingles | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-8B | 8B | Contexto nativo amplio de Qwen3 (valor concreto no disponible en la informacion) | Modelo generalista con tool calling nativo | Apache 2.0 | Hugging Face |
| Kanata S1-3B | 3B | no disponible | Primera aproximacion agentica sobre IBM Granite 4.1 3B Base, formato de tool call experimental | no disponible en la informacion | Hugging Face (K-Ai-Official) |
| K-Oss-9-Mini | no disponible | no disponible | Asistente generalista de K-Ai, mismo origen Qwen3-8B segun la model card | no disponible en la informacion | no disponible en la informacion |

Frente a Qwen3-8B, Kanata S2-8B no aporta mas parametros ni mas contexto, sino un ajuste especifico en validez de formato de tool calling y cobertura de indonesio y japones, a costa de un entrenamiento muy acotado (2.400 muestras, 1024 tokens de contexto). Frente a Kanata S1-3B, el salto de base (Granite 4.1 3B a Qwen3-8B) y el uso de la plantilla nativa de Qwen3 buscan corregir los fallos de formato observados en S1, en particular el 0% de validez en japones.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 2.400 muestras, 150 pasos de optimizador y una sola pasada; no es un modelo de proposito general y el propio autor recomienda K-Oss-9-Mini para asistencia general.
- Contexto de entrenamiento de solo 1024 tokens: el comportamiento en contexto largo no se ha ajustado ni evaluado, aunque el base lo soporte.
- Riesgo de alucinacion en argumentos de herramientas y en codigo, dado el volumen reducido de datos y el uso de un modulo sintetico basado en plantillas.
- El modulo sintetico tiene esquemas de herramienta distintos de los del benchmark de herramientas no vistas, lo que puede inflar la percepcion de generalizacion.
- Evaluaciones internas y pequenas, sin resultados publicos comparables; no hay cifras de benchmarks estandar en la informacion disponible.
- Metadata del Hub inconsistente: la etiqueta de idiomas declara solo `en`, mientras la model card declara indonesio, japones e ingles.
- Licencias de los datos de entrenamiento heterogeneas, incluidas fuentes share-alike (CC-BY-SA-3.0) y otras con condiciones propias; hay que verificarlas antes de redistribuir comercialmente datos derivados del conjunto de entrenamiento.
- El modelo no ejecuta herramientas: requiere un runtime que las ejecute y devuelva el resultado en un mensaje `tool`; sin ese componente el comportamiento agentico queda incompleto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin cuantizaciones GGUF publicadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keanualfahd/Kanata-S2-8B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Kanata S1-3B (aproximacion anterior): https://huggingface.co/K-Ai-Official/Kanata-S1-3B
- Repositorio del adaptador LoRA (mismo identificador que el modelo publicado): https://huggingface.co/Keanualfahd/Kanata-S2-8B-LoRA
- Ficheros de auditoria y evaluacion mencionados en la model card (`dataset_audit.json`, `eval_results.json`): no disponibles como enlaces directos en la informacion proporcionada.
