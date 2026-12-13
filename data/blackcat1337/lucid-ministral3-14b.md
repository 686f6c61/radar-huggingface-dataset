# BlackCat1337/lucid-ministral3-14b

## Resumen

Lucid-ministral3-14b es un ajuste fino (fine-tuning) del modelo multimodal Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicado por el usuario BlackCat1337 en Hugging Face. El modelo parte de una arquitectura Mistral 3 con capacidades de vision y lenguaje (pipeline image-text-to-text), lo que le permite procesar imagenes junto con texto y generar respuestas conversacionales. El ajuste se orienta a tareas de razonamiento espacial y abstencion ante oclusiones, segun indican las etiquetas del repositorio (spatial-reasoning, occlusion-abstention).

El modelo tiene 13.945.031.680 parametros en formato safetensors (aproximadamente 14B) y un repositorio de 27,9 GB, lo que sugiere pesos en BF16. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El entrenamiento se realizo sobre el dataset BlackCat1337/gemma-trace-v5-train, y las etiquetas mencionan tecnicas como Wise-FT y FT-Mistral, ademas de una referencia a "white-circle-halo-competition" y "halo-1.3.0" que no se detallan en la informacion disponible.

La relevancia de este modelo radica en su especializacion en razonamiento visoespacial y en la capacidad de abstenerse cuando la informacion visual esta ocluida, una habilidad poco comun en modelos multimodales genericos. No obstante, la informacion publica es muy limitada: no hay model card detallada, no se especifican idiomas soportados ni se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (vision-lenguaje) |
| Parametros totales | 13.945.031.680 (aprox. 14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Ministral-3-14B-Instruct-2512-BF16, un modelo de Mistral AI con arquitectura transformer multimodal que combina un codificador visual con un decodificador de lenguaje. El pipeline declarado es image-text-to-text, lo que confirma el procesamiento conjunto de imagenes y texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino.

El fine-tuning se realizo sobre el dataset BlackCat1337/gemma-trace-v5-train, y las etiquetas del repositorio mencionan Wise-FT (una tecnica de ajuste fino que combina pesos del modelo base y del modelo ajustado para mitigar el olvido catastrofico) y FT-Mistral. Tambien aparecen referencias a "white-circle-halo-competition" y "halo-1.3.0", que podrian corresponder a un benchmark o competicion interna, pero no hay documentacion publica que lo aclare. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Procesamiento de imagenes junto con texto (image-text-to-text), incluyendo descripcion y respuesta a preguntas sobre contenido visual.
- Razonamiento espacial (spatial-reasoning): capacidad declarada de razonar sobre relaciones espaciales entre objetos en imagenes.
- Abstencion ante oclusiones (occlusion-abstention): el modelo esta entrenado para reconocer cuando un objeto esta parcial o totalmente ocluido y abstenerse de responder en lugar de alucinar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en entornos industriales: el modelo puede analizar imagenes de lineas de produccion y detectar si un componente esta ocluido o ausente, absteniendose de emitir un diagnostico cuando la visibilidad es insuficiente, lo que reduce falsos positivos en sistemas de control de calidad.
- Asistencia a personas con discapacidad visual: dado su enfoque en razonamiento espacial y abstencion, puede describir escenas y advertir explicitamente cuando un objeto no es visible, evitando descripciones inventadas.
- Analisis de imagenes medicas preliminares: en tareas de triaje donde la oclusion o la baja calidad de la imagen impiden una evaluacion fiable, el modelo puede señalar la limitacion en lugar de generar una interpretacion erronea, aunque no sustituye a un profesional.
- Robotica y navegacion asistida: el razonamiento espacial permite interpretar la posicion relativa de obstaculos y objetos en imagenes de camaras, util para planificacion de trayectorias en entornos con oclusiones parciales.
- Moderacion de contenido visual: el modelo puede clasificar imagenes y abstenerse cuando la informacion es ambigua u ocluida, lo que ayuda a derivar casos dudosos a revision humana.
- Documentacion tecnica con capturas: integrado en pipelines de generacion de documentacion, puede describir capturas de pantalla o diagramas y señalar cuando una parte del diagrama esta tapada o incompleta.
- Investigacion en vision-lenguaje: como modelo de referencia para estudiar tecnicas de abstencion y calibracion en modelos multimodales, dado su entrenamiento especifico en oclusion-abstention.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 28 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 32-40 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 14-16 GB, viable en GPUs consumer de gama alta.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 8-10 GB, viable en GPUs consumer de 12 GB o mas.
- GPUs recomendadas: A100 40GB/80GB, H100 80GB para BF16; RTX 4090 (24 GB) para 8 bits; RTX 3090/4080 (16-24 GB) para 4-8 bits.
- Cabe en GPU consumer: si, en cuantizaciones de 4-8 bits en RTX 3090, 4080, 4090 y similares.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp y Ollama si se generan pesos GGUF (no confirmado en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Acceso |
|---|---|---|---|---|---|
| Lucid-ministral3-14b | 14B | no disponible | Si | Apache 2.0 | Gated |
| Ministral-3-14B-Instruct (base) | 14B | no disponible | Si | Apache 2.0 | Abierto |
| Qwen2.5-VL-7B | 7B | 128K (tipico) | Si | Apache 2.0 | Abierto |
| Llama-3.2-11B-Vision | 11B | 128K (tipico) | Si | Llama 3.2 Community | Abierto |

La comparativa se limita a caracteristicas generales, ya que no hay datos de rendimiento publicados para el modelo ajustado. El modelo base Ministral-3-14B-Instruct es la alternativa directa si no se necesita la especializacion en oclusion-abstention o si el acceso gated supone un problema.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la integracion automatizada en pipelines.
- Informacion publica muy escasa: no hay model card detallada, ni idiomas declarados, ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinacion: aunque el modelo esta entrenado para abstenerse ante oclusiones, no hay garantia de que lo haga de forma consistente fuera del dominio de entrenamiento.
- Sesgos conocidos: no disponibles; al derivar de un modelo base de Mistral AI, hereda los sesgos de este, no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de produccion.
- El ajuste fino sobre un dataset especifico (gemma-trace-v5-train) puede degradar capacidades generales del modelo base (olvido catastrofico), aunque la tecnica Wise-FT declarada busca mitigarlo.
- Referencias a "white-circle-halo-competition" y "halo-1.3.0" sin documentacion: no se puede verificar su significado ni su impacto en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BlackCat1337/lucid-ministral3-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
