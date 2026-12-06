# malkolm777/zils-lite-decision-v8

## Resumen

zils-lite-decision-v8 es un modelo de decisión de la familia d3-lite, desarrollado por el usuario malkolm777 para el pool lite de la subnet 127 de Zils. Se trata de un fine-tuning mediante LoRA (rango 16) sobre un modelo base de la familia Qwen3.5-0.8B, concretamente sobre una media uniforme de los modelos Charlie320/zils-lite-v9a y qhoenix/zils-lite-decision-v9, ambos con licencia Apache-2.0.

El modelo no es un generador de texto conversacional al uso, sino un clasificador o "cuerpo de decisión" (decision body) entrenado por destilación para resolver tareas de decisión dentro del ecosistema Zils. El pipeline declarado en Hugging Face es feature-extraction y la tarea asignada es la de modelo de decisión, lo que orienta su uso hacia la evaluación y selección de opciones más que hacia la generación libre.

Con 852.985.920 parámetros totales (aproximadamente 0,85 mil millones) y un repositorio de 1,7 GB en formato safetensors, es un modelo compacto que puede ejecutarse en hardware de consumo. Su relevancia actual radica en su especialización: en lugar de competir como modelo generalista, se posiciona como componente ligero y eficiente para pipelines de decisión distribuidos dentro de una subnet de incentivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5-0.8B (según model card) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer decoder-only de la familia Qwen3.5-0.8B, reutilizada como "cuerpo de decisión" (d3-lite decision body) para el pool lite de la subnet 127 de Zils. El ajuste se realizó mediante LoRA con rango 16 y optimizador AdamW con tasa de aprendizaje 5e-5, aplicado sobre una media uniforme (soup) de los modelos Charlie320/zils-lite-v9a y qhoenix/zils-lite-decision-v9.

El entrenamiento es por destilación: se emplean objetivos suaves (soft targets) procedentes de un profesor d3-mini (la soup mini vigente), mezclados en proporción 0,7/0,3 con las etiquetas verdaderas. Los datos de entrenamiento son los ítems del split de entrenamiento de datasets públicos convertidos al formato de decisión de Zils, más los exámenes semilla públicos Zils v1, v2 y v4. La revisión se volvió a publicar el 2026-11-14 sin cambios en los pesos (reintento del mismo cuerpo).

## Capacidades

- Toma de decisiones y clasificación dentro del formato de decisión de Zils (selección entre opciones, evaluación de ítems).
- Extracción de características (pipeline feature-extraction declarado en Hugging Face).
- Razonamiento de tipo discriminativo orientado a tareas de examen y evaluación, derivado de los exámenes semilla Zils v1/v2/v4.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe explícito ni modo de razonamiento extendido.
- No se documentan capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Evaluación automática de ítems de examen en el formato Zils: el modelo puede puntuar o seleccionar respuestas sobre ítems convertidos al formato de decisión, aprovechando su entrenamiento específico con los exámenes semilla v1/v2/v4.
- Componente de decisión en el pool lite de la subnet 127: se integra como "cuerpo de decisión" ligero dentro de la infraestructura de Zils para tareas de selección y validación distribuidas.
- Clasificación de ítems en pipelines de datos: al ser un modelo de 0,85B parámetros en safetensors, puede desplegarse en servidores modestos para etiquetar lotes de ítems de forma masiva.
- Destilación y experimentación: sirve como referencia para reproducir el pipeline de destilación (profesor d3-mini, mezcla 0,7/0,3) y como base para nuevos fine-tunings LoRA en la misma familia.
- Extracción de representaciones: mediante el pipeline feature-extraction puede usarse para obtener embeddings de ítems de decisión y alimentar clasificadores posteriores.
- Pruebas de integración en entornos compatibles con endpoints: la etiqueta endpoints_compatible permite desplegarlo como servicio de inferencia en infraestructura compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,7 GB solo para pesos (0,85B parámetros), más overhead de activaciones y contexto; en la práctica, unos 3-4 GB en fp16.
- En cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) aunque esté sobredimensionado para ellas.
- Cabe en GPU consumer: sí, con margen amplio, incluso en tarjetas de gama media.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el tag custom_code implica que puede requerir código personalizado para cargarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| malkolm777/zils-lite-decision-v8 | 852.985.920 | no disponible | apache-2.0 | Hugging Face | Fine-tuning LoRA por destilación sobre soup d3-lite |
| Charlie320/zils-lite-v9a | no disponible | no disponible | apache-2.0 (según model card) | Hugging Face | Componente del soup base |
| qhoenix/zils-lite-decision-v9 | no disponible | no disponible | apache-2.0 (según model card) | Hugging Face | Componente del soup base y modelo base declarado |
| Qwen/Qwen3.5-0.8B (familia) | ~0,8B | no disponible | no disponible en la información | Hugging Face | Arquitectura de origen del cuerpo d3-lite |

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente conversacional general; su uso fuera del formato de decisión de Zils puede dar resultados pobres o sin sentido.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets públicos convertidos y exámenes semilla, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: aunque la tarea es discriminativa, no se documenta ningún mecanismo de calibración de confianza ni de abstención.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar su comportamiento en contextos largos ni en castellano.
- El tag custom_code indica que la carga puede requerir código personalizado; verificar compatibilidad antes de integrarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo LICENSE y NOTICE del repositorio por posibles avisos adicionales.
- La model card advierte que la revisión del 2026-11-14 no cambia los pesos; no confundirla con una nueva versión del modelo.
- Sin datos de benchmarks ni de rendimiento en producción: no hay evidencia publicada de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/malkolm777/zils-lite-decision-v8
- Modelo base 1: https://huggingface.co/Charlie320/zils-lite-v9a
- Modelo base 2: https://huggingface.co/qhoenix/zils-lite-decision-v9
- Familia de arquitectura de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
