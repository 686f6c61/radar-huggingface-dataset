# Databeeg/Beegy-Bilge-9B-Instruct-BF16

## Resumen

Beegy-Bilge-9B-Instruct-BF16 es un modelo de lenguaje de 9.000 millones de parametros (etiqueta comercial, no verificado) desarrollado por Databeeg, obtenido mediante ajuste fino supervisado (SFT) y QLoRA sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo abierto turco impulsado por el ecosistema Bilge de TUBITAK BILGEM. Resuelve el problema concreto de obtener un asistente conversacional en turco y en ingles con capacidades de instruccion, tool calling, function calling y salida estructurada JSON sobre una base preentrenada predominantemente turca.

Se publica en formato BF16 con safetensors y libreria transformers, con licencia comunitaria propia Bilge Community 1.0. Su relevancia inmediata radica en que combina dos tipos de capacidades muy demandadas en produccion, razonamiento y uso de herramientas, con una distribucion local de 9B que cabe en GPUs de consumo con cuantizacion, y en que eleva de forma notable la puntuacion macro en evaluaciones turcas respecto al modelo base (71,91 % frente a 59,29 %).

La model card describe el modelo como instruido con datos sinteticos y orientado a tareas de chat, agente y JSON. No se publica informacion completa de arquitectura ni del dataset de entrenamiento mas alla de estos rasgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 9B (etiqueta del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repo entrega pesos BF16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community 1.0 (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo hereda la arquitectura del base BILGEM-AI/Bilge-9B-base, etiquetada como `qwen3`, es decir, una familia transformer decoder-only. No se proporcionan detalles sobre numero de capas, dimensiones ocultas, atencion (estandar o agregada) ni ventana de contexto.

El ajuste se realizo con QLoRA y SFT sobre datos sinteticos, segun las etiquetas de la model card (`qlora`, `sft`, `synthetic-data`, `built-with-bilge`). No se documenta RLHF, DPO ni proceso de alineacion adicional. El modelo esta etiquetado como `base_model_relation: finetune` respecto de Bilge-9B-base, desarrollado por TUBITAK BILGEM.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Razonamiento y respuesta a preguntas en turco: la model card reporta 72,87 % en ARC-Challenge-TR y 75,41 % en PIQA-TR.
- Aritmetica basica y problemas de matematicas de primaria en turco: 67,10 % en GSM8K-TR.
- Seguimiento de instrucciones y formato de salida, con tag explicito `instruction-following` y `structured-output`.
- Tool calling y function calling, con tag `function-calling`.
- Salida JSON estructurada, orientada a integraciones cliente-servidor.
- Uso como componente de agente (`agent`) y llamadas encadenadas.
- Generacion de continuaciones de texto en turco (72,27 % en HellaSwag-TR).

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con tono de asistente gracias al ajuste SFT sobre un base turco; se usaria detras de una API con prompts de sistema y function calling hacia el CRM.
- Generacion de JSON para pipelines de datos: las etiquetas `json` y `structured-output` permiten generar salidas parseables en tareas de extraccion de entidades o categorizacion de tickets, validando con un esquema JSON.
- Automatizacion de agentes internos: mediante `tool-calling` y `agent` el modelo puede invocar APIs de reservas, calendarios o busqueda documental en entornos hispanohablantes con clientes turcos.
- Educacion asistida: por su rendimiento en ARC-Challenge-TR y GSM8K-TR, es util como tutor de ciencias y matematicas en turco en aplicaciones de refuerzo escolar.
- Prototipado local en portatil o estacion de trabajo: 9B en BF16 cabe con cuantizacion en GPUs de 24 GB, lo que permite experimentar sin servidores dedicados.
- Traduccion asistida y parafraseo turco-ingles: util como capa de preprocesado o postprocesado en aplicaciones de soporte bilingue.
- Clasificacion y moderacion de texto en turco: la salida estructurada y el contexto limitado permiten generar etiquetas y puntuaciones con el esquema definido.

## Benchmarks y rendimiento

La model card publica resultados propios en evaluaciones turcas comparando la version instruct con el modelo base:

| Test | Preguntas | Beegy-Bilge-9B-Instruct | Bilge-9B-base |
|---|---|---|---|
| ARC-Challenge-TR | 1.172 | 72,87 % | 54,35 % |
| GSM8K-TR | 1.319 | 67,10 % | 51,48 % |
| HellaSwag-TR | 1.554 | 72,27 % | 58,40 % |
| PIQA-TR | 1.838 | 75,41 % | 72,91 % |
| Macro media | 5.883 | 71,91 % | 59,29 % |

Metodologia segun la model card: cada pregunta se lanzó como mensaje de usuario independiente, sin ejemplos, con temperatura 0; se evaluo la etiqueta de opcion o la ultima cifra de la solucion en GSM8K-TR; 13 respuestas mal formadas se contaron como incorrectas. Las puntuaciones del base proceden de la model card de BILGEM-AI y la metodologia puede diferir. No se han publicado en la informacion disponible resultados de benchmarks adicionales (XCOPA aparece en la tarjeta pero su valor no se muestra).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 18 GB de pesos, por lo que la ejecucion completa requiere aproximadamente 20-24 GB de VRAM segun longitud de contexto y overhead.
- GPU recomendadas en BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- GPUs de consumo: en BF16 no cabe en RTX 4090 (24 GB) con margen amplio; con cuantizaciones no publicadas oficialmente, el requisito estimado se situaria en el rango de 10-12 GB para 8-bit y 6-8 GB para 4-bit, aunque no se distribuye GGUF.
- Opciones de despliegue: transformers (safetensors) es la via oficial; tambien clasifica como compatible con Text Generation Inference y endpoints. No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Relevancia turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beegy-Bilge-9B-Instruct-BF16 | 9B (etiqueta sin verificar) | No disponible | Alta (macro 71,91 % en evaluaciones turcas) | Bilge Community 1.0 | HF |
| Qwen3-8B | 8B | No disponible | Depende del preentrenamiento | Apache 2.0 (segun la familia) | HF |
| Llama 3.1 8B Instruct | 8B | 128k (segun el modelo original) | Moderada en turco | Llama Community License | HF |
| Bilge-9B-base | 9B | No disponible | Base; macro 59,29 % | Segun BILGEM-AI | HF |

La comparativa directa de benchmarks entre Beegy-Bilge-9B-Instruct y los modelos indicados no esta disponible en la informacion proporcionada. La ventaja clara de este modelo es el ajuste instruct con tool calling y JSON sobre un base especifico de turco, mientras que las alternativas generalistas ofrecen licencias mas estandar.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo no documenta una evaluacion especifica de alucinacion; su base es predominantemente turca y los datos de ajuste son sinteticos.
- Contexto desconocido: no se documenta la longitud de contexto maxima, lo que obliga a validar el caso de uso antes de produccion.
- Idiomas: solo tr y en; no hay evaluacion en espanol.
- Licencia: Bilge Community 1.0 (license: other) impone condiciones comunitarias adicionales; consultar el archivo LICENSE y el enlace a bilge.gov.tr/license antes de usar en produccion comercial.
- Cuantizaciones no oficiales: el repo publica solo BF16, sin GGUF; cualquier cuantizacion para consumo sera conversion propia.
- Parametros sin verificar: el recuento de 9B es etiqueta del modelo; no verificar a partir de los pesos.
- Evaluacion metodologicamente imperfecta: la propia tarjeta advierte que algunos benchmark son propios y que el macro medio se construye sobre cuatro pruebas turcas, no es comparable con benchmarks internacionales.
- Datos de entrenamiento no publicados: sin tamaño de dataset ni composicion, no se puede auditar el sesgo de los datos sinteticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-BF16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark del modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base#benchmark-results
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset XCOPA: https://huggingface.co/datasets/cambridgeltl/xcopa
