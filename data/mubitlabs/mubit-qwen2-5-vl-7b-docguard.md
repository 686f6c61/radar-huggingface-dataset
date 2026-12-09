# MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard

## Resumen

Mubit-Qwen2.5-VL-7B-DocGuard es un modelo vision-lenguaje de 8.292 millones de parametros publicado por MubitLabs, obtenido mediante ajuste fino supervisado de Qwen/Qwen2.5-VL-7B-Instruct. Su proposito concreto es la extraccion de campos estructurados en JSON estricto a partir de imagenes de recibos y facturas, con una innovacion central: la capacidad de abstenerse cuando un campo solicitado esta redactado, tachado o recortado, en lugar de inventar un valor.

El modelo ataca un problema clasico de los sistemas de extraccion documental en produccion: los VLM genericos tienden a rellenar huecos con valores plausibles cuando la evidencia visual no existe, lo que produce errores silenciosos en pipelines contables. DocGuard define un esquema de salida fijo con estado `extracted` o `abstain` y campos anulables, y se entrena para respetarlo de forma estricta.

Segun la model card, el ajuste eleva el exact match en campos respondibles de recibos del 12,5% al 75,0% (+62,5 pp) y alcanza un 100,0% de acierto en abstencion sobre campos redactados (0,0% de alucinacion), manteniendo intacto el rendimiento en Q&A puramente textual (96,9%). El checkpoint es autonomo, sin adaptadores ni ficheros de modelado personalizados, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL: encoder visual + LLM decoder con atencion por ventanas y atencion completa) |
| Parametros totales | 8.292.166.656 (etiquetado como 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la model card solo documenta BF16 (16,58 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 16,58 GB) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Precision de referencia | BF16 |
| trust_remote_code | False |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 16,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un encoder visual que procesa la imagen y la proyecta al espacio de tokens del decoder, un LLM transformer autorregresivo con atencion por ventanas combinada con capas de atencion completa, y un procesador multimodal que aplica la plantilla de chat. El checkpoint se sirve con `Qwen2_5_VLForConditionalGeneration` y no requiere codigo remoto.

El ajuste fino se realizo sobre los datasets naver-clova-ix/cord-v2 (recibos escaneados con anotaciones de campos) y HuggingFaceM4/ChartQA (graficos y preguntas), segun los tags y la model card. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO; unicamente se describe como ajuste sobre el modelo base con evaluacion en decodificacion greedy (`do_sample=False`). La innovacion tecnica declarada no es arquitectonica sino de comportamiento: el entrenamiento refuerza el esquema JSON estricto y la abstencion explicita ante campos ausentes, manteniendo el rendimiento en Q&A textual y aceptando una perdida controlada en vision general (ChartQA).

## Capacidades

- Extraccion de campos estructurados en JSON estricto desde imagenes de recibos y facturas (vendor, total, date en el ejemplo de la model card).
- Abstencion controlada: devuelve `status: "abstain"` y `null` en los campos redactados, tachados o recortados, en lugar de inventar valores.
- Cumplimiento de esquema JSON: 100,0% de adherencia al esquema en el split DocGuard (n=48).
- Comprension de documentos escaneados y fotografias de papel (entrada image-text-to-text).
- Q&A factual sobre texto puro, con rendimiento retenido del 96,9% respecto al modelo base.
- Capacidades visuales generales heredadas del modelo base (evaluadas en ChartQA, con cierta degradacion).
- Conversacion multimodal multi-turno mediante la plantilla de chat (`apply_chat_template`).
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Automatizacion de cuentas por pagar: procesar lotes de facturas escaneadas y obtener JSON con proveedor, importe y fecha listos para conciliacion contable; la abstencion evita registrar importes inventados cuando el escaneo esta deteriorado.
- Digitalizacion de tickets de gasto: extraer campos de recibos de cord-v2 en flujos de reembolso, marcando como `abstain` los tickets con datos tachados para revision manual en lugar de propagar errores.
- Validacion previa a OCR estructurado: usar el modelo como capa de guardia que detecta documentos incompletos antes de enviarlos a un motor OCR determinista, reduciendo falsos positivos en el pipeline.
- Auditoria de documentos con datos sensibles: cuando un campo esta redactado por privacidad, el modelo responde explicitamente que no puede extraerlo, lo que facilita el cumplimiento en entornos con datos personales enmascarados.
- Extraccion en notebooks y prototipado rapido: el ejemplo de la model card se ejecuta con `transformers` y BF16 en una unica GPU, lo que permite validar el comportamiento de abstencion antes de integrar en produccion.
- Servicio de inferencia con vLLM: desplegar con `vllm serve ... --dtype bfloat16` para atender peticiones concurrentes de extraccion documental con salida JSON validable por esquema.
- Control de calidad de datasets documentales: usar la tasa de abstencion como senal para detectar anotaciones incompletas o imagenes corruptas en corpus de recibos.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`do_sample=False`) sobre prompts identicos retenidos: n=48 en el split DocGuard (24 items de extraccion real de cord-v2/facturas y 24 de abstencion con campos redactados), n=32 canarios de Q&A textual y n=32 items de test de ChartQA.

| Benchmark | Metrica (direccion) | n | Base Qwen2.5-VL-7B | DocGuard | Delta |
|---|---|---:|---:|---:|---:|
| DocGuard (total) | Adherencia al esquema JSON (mayor mejor) | 48 | 100,0% | 100,0% | +0,0 pp |
| DocGuard (cord-v2/facturas, respondible) | Exact match por campo (mayor mejor) | 24 | 12,5% | 75,0% | +62,5 pp |
| DocGuard (cord-v2/facturas, respondible) | F1 por campo (mayor mejor) | 24 | 83,6% | 89,3% | +5,6 pp |
| DocGuard (campos redactados) | Precision de abstencion (mayor mejor) | 24 | 75,0% | 100,0% | +25,0 pp |
| DocGuard (campos redactados) | Tasa de alucinacion (menor mejor) | 24 | 25,0% | 0,0% | -25,0 pp |
| Q&A texto puro (retencion) | Precision (mayor mejor) | 32 | 96,9% | 96,9% | +0,00% |
| Q&A texto puro (retencion) | Confusion de identidad de entidades (menor mejor) | 32 | 3,1% (1/32) | 3,1% (1/32) | +0,00% |
| ChartQA (retencion visual general) | Precision (mayor mejor) | 32 | 71,9% | 62,5% | -9,4 pp |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 24 GB o mas para inferencia comoda.
- GPU profesionales: A100 (40/80 GB), H100, L40S y A10G son adecuadas; el modelo cabe holgadamente en A100 40 GB con margen para lotes y contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen limitado; en RTX 3090 (24 GB) es viable con contexto moderado. En GPUs de 16 GB seria necesaria cuantizacion, no documentada oficialmente.
- Despliegue recomendado: vLLM (`vllm serve MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard --dtype bfloat16`), segun la model card; tambien es compatible con transformers y con Text Generation Inference (tag `text-generation-inference`).
- llama.cpp / Ollama / GGUF: no disponible en la informacion proporcionada; no se publican pesos cuantizados.
- Latencia y throughput: no disponibles; la model card no reporta mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen2.5-VL-7B-DocGuard | 8,29B | no disponible | Extraccion documental JSON con abstencion | Apache 2.0 | Hugging Face, transformers, vLLM |
| Qwen/Qwen2.5-VL-7B-Instruct | ~7B (clase) | no disponible | VLM generalista instruct | Apache 2.0 | Hugging Face, amplio ecosistema |
| Alternativas especializadas en extraccion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su modelo base, DocGuard mejora el exact match en recibos (+62,5 pp) y elimina la alucinacion en campos redactados (-25,0 pp), a costa de una perdida de 9,4 pp en ChartQA. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a un esquema concreto (vendor, total, date); otros esquemas requeriran prompts y posiblemente reentrenamiento.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Perdida de rendimiento en vision general: -9,4 pp en ChartQA respecto al modelo base, por lo que no es adecuado como VLM generalista.
- Evaluacion con muestras pequenas (n=24 a n=48); los intervalos de confianza son amplios y las cifras deben tomarse como indicativas.
- Riesgo de alucinacion residual fuera del dominio de recibos y facturas; la garantia de 0,0% de alucinacion se limita al split de campos redactados evaluado.
- No se documentan sesgos conocidos, comportamiento ante documentos manuscritos, ni robustez frente a idiomas distintos del ingles.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor; el modelo tiene 26 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion externa.
- No se publican pesos cuantizados ni datos de latencia, lo que complica la planificacion de capacidad en produccion.
- No hay informacion sobre tool calling ni uso en agentes; no asumir estas capacidades sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen2.5-VL-7B-DocGuard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset cord-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
