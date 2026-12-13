# AaravKr002/briefready-qwen3-lora

## Resumen

BriefReady Qwen3-4B LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por AaravKr002 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es transformar mensajes de clientes, correos o notas de llamadas en requisitos de proyecto estructurados y respaldados por evidencia, generando JSON con items clasificados como `confirmed`, `unclear` o `missing`, citas textuales del mensaje original y preguntas de aclaracion. Forma parte del proyecto BriefReady, una herramienta orientada a freelancers y equipos que necesitan convertir conversaciones con clientes en briefs de proyecto claros.

El adaptador emplea un enfoque de fine-tuning supervisado (SFT) con LoRA de rango 8 y alpha 16, entrenado mediante Unsloth y TRL. El repositorio ocupa aproximadamente 0,1 GB y el adaptador pesa unos 66 MB, lo que lo hace muy ligero y facil de combinar con el modelo base de 4 mil millones de parametros. Esta disenado exclusivamente para ingles y su licencia Apache 2.0 es compatible con la del modelo base.

La relevancia de este adaptador radica en su especializacion: en lugar de competir en capacidades generales, resuelve un problema concreto de ingenieria de requisitos con salida estructurada y trazabilidad mediante citas verbatim. La model card advierte que el modelo debe usarse siempre con revision humana antes de compartir resultados con clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador de ~66 MB; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha / dropout | 8 / 16 / 0 |
| Modulos objetivo | q, k, v, o, gate, up, down projections |
| Tamano del adaptador | ~66 MB |
| Tamano del repositorio | ~0,1 GB |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. La tecnica LoRA introduce matrices de baja dimensionalidad en las proyecciones de atencion (q, k, v, o) y en las proyecciones del feed-forward (gate, up, down), con rango 8, alpha 16 y dropout 0. Esto permite adaptar el modelo base sin modificar sus pesos originales, manteniendo el coste de entrenamiento y almacenamiento muy bajo.

El entrenamiento se realizo mediante fine-tuning supervisado (SFT) con LoRA, utilizando las librerias Unsloth y TRL. La model card no especifica el tamano del dataset, su composicion (sintetico o real), el numero de epocas, la tasa de aprendizaje, el tamano de batch ni el hardware empleado; estos campos aparecen como plantillas sin rellenar. Tampoco se documenta el uso de RLHF o DPO. La innovacion principal es la formulacion de la tarea: el modelo debe generar JSON valido con citas verbatim del mensaje original y clasificar cada requisito segun su nivel de certeza.

## Capacidades

- Generacion de JSON estructurado con un esquema fijo (`items` con `description`, `status` y `source_quote`).
- Extraccion de requisitos de proyecto a partir de mensajes de clientes, correos y notas de llamadas.
- Clasificacion de cada requisito como `confirmed`, `unclear` o `missing`.
- Citas textuales verbatim del mensaje original para items confirmados o poco claros.
- Generacion de preguntas de aclaracion para items marcados como `unclear` o `missing`.
- Redaccion de borradores de brief de proyecto en Markdown con checklist.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de briefs de clientes para proyectos de software, web o diseno: el adaptador recibe el mensaje del cliente y devuelve un JSON con requisitos clasificados y citas textuales, lo que permite al freelancer revisar rapidamente que esta confirmado y que falta.
- Gestion de correos de clientes: se puede integrar en un flujo que lea correos entrantes y extraiga requisitos estructurados antes de una reunion, gracias a su capacidad de citar el texto original como evidencia.
- Procesamiento de notas de llamadas: tras una llamada con un cliente, el modelo convierte las notas en requisitos accionables y genera preguntas de aclaracion para los puntos ambiguos.
- Generacion de briefs de proyecto: el modelo redacta un borrador en Markdown con checklist, que el equipo revisa y comparte con el cliente tras validacion humana.
- Automatizacion de la fase de descubrimiento en agencias: el adaptador puede alimentar un panel interno que muestre requisitos confirmados, dudas pendientes y preguntas sugeridas antes de estimar un proyecto.
- Formacion y onboarding de freelancers: el JSON generado sirve como ejemplo de como estructurar requisitos y detectar informacion faltante en conversaciones reales.
- Integracion en pipelines de gestion de proyectos: la salida JSON puede consumirse por herramientas de ticketing o CRM para crear tareas preliminares a partir de la conversacion con el cliente.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con las metricas "Valid JSON rate", "Quotes found verbatim in source" y "Correct status labels", pero los valores aparecen como plantillas sin rellenar (`<x%>`, `<N>`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~66 MB; el modelo base Qwen3-4B-Instruct-2507 en precision completa (fp16/bf16) requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 3-4 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en precision completa; RTX 3090, RTX 4080 o GPUs con 8 GB o mas para fp16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16, o con menos si se cuantiza el modelo base.
- Opciones de despliegue: transformers + PEFT (como muestra la model card), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BriefReady Qwen3-4B LoRA | ~4B (base) + adaptador LoRA | No disponible | Extraccion de requisitos con JSON y citas verbatim | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Proposito general, instrucciones | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos de extraccion de informacion | Variable | Variable | Extraccion estructurada generica | Variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las peticiones en otros idiomas quedan fuera de alcance segun la model card.
- Uso previsto exclusivamente con revision humana antes de compartir la salida con un cliente; no debe usarse como decisor autonomo.
- Fuera de alcance: asesoramiento legal, medico o financiero.
- Riesgo de alucinacion: aunque el modelo esta disenado para citar verbatim el mensaje original, no se han publicado metricas que confirmen la tasa de citas correctas ni la validez del JSON en produccion.
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni resultados de evaluacion, lo que dificulta valorar su robustez.
- El adaptador depende del modelo base Qwen3-4B-Instruct-2507; cualquier cambio en el modelo base o en la plantilla de chat puede afectar al comportamiento.
- La licencia Apache 2.0 debe ser compatible con la del modelo base, algo que la model card indica que se cumple, pero conviene verificarlo antes de un uso comercial.
- El repositorio tiene muy pocas descargas (9) y ningun like, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AaravKr002/briefready-qwen3-lora
- Proyecto BriefReady en GitHub: https://github.com/iam-dhruvsharma/BriefReady
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
