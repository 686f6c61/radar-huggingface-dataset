# Medyassino/LLMdocument-v3

## Resumen

LLMdocument-v3 es un adaptador LoRA (PEFT) publicado por el usuario Medyassino sobre el modelo base Qwen/Qwen3-4B de Alibaba Qwen. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a una tarea concreta: la gestión documental y el archivado. El adaptador está diseñado para que el modelo responda de forma anclada al documento proporcionado, devuelva el literal "Information non disponible" cuando la respuesta no figure en el contexto y rechace peticiones fuera de su dominio.

El modelo base Qwen3-4B es un transformer decoder-only de 4 mil millones de parámetros, con soporte de modo de razonamiento (etiquetas think) y una ventana de contexto amplia. El adaptador añade un comportamiento especializado en francés para tareas de extracción, resumen y consulta sobre documentos, con un enfoque explícito en reducir alucinaciones mediante instrucciones de anclaje.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de nicho, con 61 descargas y sin métricas publicadas, útil como ejemplo de especialización por LoRA para RAG documental en francés. La licencia no está declarada, lo que supone un riesgo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA/PEFT |
| Parametros totales | 4 mil millones (modelo base); tamaño del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors, la cuantizacion depende del modelo base |
| Idiomas soportados | Frances (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA); requiere cargar el modelo base Qwen/Qwen3-4B por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only con atención completa y modo de razonamiento opcional. La técnica empleada es LoRA mediante la librería PEFT: se congelan los pesos del modelo base y se entrenan matrices de bajo rango en determinadas capas, lo que reduce drásticamente el coste de ajuste y el tamaño del artefacto resultante (0,5 GB en el repositorio).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente describe el comportamiento objetivo: respuestas ancladas al documento, devolución del literal "Information non disponible" ante información ausente y rechazo de consultas fuera de dominio. Este patrón sugiere un ajuste supervisado con ejemplos sintéticos de instrucciones y respuestas, típico de los adaptadores para RAG documental, pero es una inferencia y no un dato confirmado.

## Capacidades

- Generación de texto y respuesta a preguntas sobre documentos en francés.
- Extracción y resumen de información anclada al contexto proporcionado.
- Gestión y archivado documental: consultas sobre metadatos, clasificación y recuperación de información.
- Comportamiento de abstención controlada: devuelve "Information non disponible" cuando la respuesta no está en el documento.
- Rechazo de peticiones fuera del dominio documental.
- Herencia de las capacidades del modelo base Qwen3-4B (razonamiento, código, multilingüismo), aunque el adaptador puede degradarlas al estar especializado.
- Soporte de tool calling y agentes: no confirmado para el adaptador; disponible en el modelo base según su model card original.

## Casos de uso

- Asistente de consulta documental interna: el adaptador responde preguntas sobre contratos, informes o expedientes aportados como contexto y se abstiene cuando la información no figura, lo que reduce respuestas inventadas en entornos de compliance.
- Archivado y clasificación de expedientes: se puede integrar en un pipeline que recibe el texto de un documento y genera metadatos, resúmenes y etiquetas de archivo en francés.
- Atención al ciudadano en administraciones francófonas: respuestas basadas exclusivamente en la documentación oficial cargada, con rechazo explícito de consultas fuera de ámbito.
- Verificación de cobertura documental: el comportamiento de abstención permite detectar huecos en una base documental, ya que el modelo indica cuándo falta la información.
- Extracción de datos para back office: consultas repetitivas sobre formularios y expedientes en un flujo batch con vLLM o TGI, aprovechando el tamaño reducido del modelo base.
- Prototipado de sistemas RAG en francés: al ser un adaptador LoRA de 0,5 GB, permite experimentar con especialización documental sobre un modelo de 4B en una sola GPU consumer.
- Filtro de dominio en pipelines de agentes: el rechazo fuera de dominio puede usarse como capa de guardarraíl antes de derivar la consulta a otro modelo especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en fp16 requiere aproximadamente 8-9 GB; en cuantización de 4 bits (GPTQ/AWQ/bnb) baja a unos 2,5-3 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,5 GB).
- GPU recomendadas: A100 40 GB o H100 para servir en fp16 con contexto largo y concurrencia; L40S o A10G para producción moderada; RTX 4090 (24 GB) para fp16 sin problemas.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y, en cuantización de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Despliegue: transformers + peft para uso directo; vLLM y TGI admiten adaptadores LoRA en caliente; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLMdocument-v3 (este) | 4B (base) + LoRA | No disponible | Gestión documental en francés | No disponible | Hugging Face, 61 descargas |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Propósito general, multilingüe | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Adaptadores LoRA documentales similares | Variable (1B-7B) | Variable | RAG y QA documental | Variable | Hugging Face, ecosistema PEFT |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El principal punto de referencia es el propio modelo base, que ofrece licencia Apache 2.0 y capacidades generales, frente a un adaptador sin licencia declarada y sin métricas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de utilizarlo en producción.
- Sin benchmarks ni evaluación publicada: no hay evidencia cuantitativa de la calidad del ajuste ni de la tasa de abstención correcta.
- Riesgo de alucinación residual: aunque el adaptador está diseñado para anclarse al documento, un LoRA no elimina la posibilidad de generar contenido no presente en el contexto.
- Especialización estrecha: el ajuste puede degradar capacidades generales del modelo base (código, matemáticas, otros idiomas) respecto a Qwen3-4B original.
- Idioma limitado al francés: no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- Sesgos: no documentados; hereda los sesgos del modelo base y de los datos de ajuste, que no se detallan.
- Dependencia del modelo base: requiere descargar Qwen/Qwen3-4B por separado y gestionar su licencia y versión.
- Madurez baja: 61 descargas, 0 likes y un único autor; sin mantenimiento ni comunidad verificable.
- Contexto: la ventana efectiva depende del modelo base y no está confirmada para este adaptador.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Medyassino/LLMdocument-v3)
- [Modelo base Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Librería PEFT](https://github.com/huggingface/peft)
- [Documentación de transformers](https://huggingface.co/docs/transformers)
