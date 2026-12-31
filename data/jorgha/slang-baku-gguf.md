# Jorgha/slang-baku-gguf

## Resumen

Slang-Baku es un ajuste fino (QLoRA) de Llama 3.2 3B Instruct orientado a la traduccion bidireccional entre el indonesio coloquial (slang o bahasa gaul) y el indonesio estandar (bahasa baku), incluyendo la explicacion del significado de los terminos jergales. Lo desarrolla el usuario Jorgha en el marco de un proyecto academico del grupo ApaAja de la Telkom University, y se publica en formato GGUF listo para su ejecucion directa con Ollama.

El modelo resuelve un problema concreto de la lengua indonesia: la gran distancia entre el registro formal escrito y el habla cotidiana llena de prestamos, abreviaturas y jerga. Se ofrece en dos modos de prompt explicitos (slang a baku con glosa, y baku a slang), lo que lo convierte en una herramienta acotada pero util para normalizacion de texto y generacion de contenido informal.

Su relevancia actual es limitada pero clara: demuestra un caso de especializacion de un modelo pequeno (aproximadamente 3 mil millones de parametros) mediante QLoRA sobre una base cuantizada en 4 bits, con licencia MIT y distribucion en GGUF, lo que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct), ajuste fino con QLoRA |
| Parametros totales | Aproximadamente 3 mil millones (heredados de Llama 3.2 3B Instruct; el recuento no esta verificado en el repo) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no disponible; repositorio de 2,0 GB) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, una version cuantizada en 4 bits (bitsandbytes) de Llama 3.2 3B Instruct, y se ajusta mediante QLoRA segun indica la model card. La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), sin mezcla de expertos.

La informacion disponible no detalla el corpus de entrenamiento, el numero de pasos, la composicion del dataset, la longitud de secuencia durante el ajuste ni si se aplico RLHF o DPO adicional. La model card describe exclusivamente los dos modos de prompt para los que se entreno: conversion de slang a baku con explicacion del significado de la jerga, y conversion de baku a slang. El desarrollo se enmarca en un proyecto academico del grupo ApaAja de la Telkom University.

## Capacidades

- Traduccion de indonesio coloquial (slang, bahasa gaul) a indonesio estandar (baku).
- Explicacion del significado de los terminos de jerga presentes en la frase de entrada.
- Generacion de indonesio coloquial a partir de una frase en registro formal.
- Conversacion en formato instruccion, heredada del ajuste de Llama 3.2 3B Instruct.
- Capacidad multilingue residual del modelo base, aunque la especializacion y la evaluacion se centran en indonesio.
- Conformidad con endpoints compatibles (tag `endpoints_compatible` del repositorio).

No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Normalizacion de contenido generado por usuarios: en foros, redes sociales o comentarios, el modelo convierte frases en bahasa gaul a indonesio estandar antes de almacenarlas o clasificarlas, gracias a su tarea especifica de slang a baku.
- Moderacion y comprension de jerga: dado que el modelo devuelve ademas el significado de los terminos slang, puede emplearse como paso previo a un clasificador de toxicidad o de spam que no reconozca vocabulario coloquial.
- Generacion de respuestas con tono informal en atencion al cliente: el modo baku a slang permite reformular respuestas institucionales en un registro cercano para canales como chat o mensajeria.
- Localizacion y creacion de contenido para audiencias jovenes: redaccion de publicaciones o anuncios en bahasa gaul partiendo de un texto formal aprobado por el departamento de comunicacion.
- Enriquecimiento de datasets: construccion de pares paralelos slang-baku y glosarios de terminos para entrenar o evaluar otros modelos en indonesio.
- Ejecucion local en entornos sin conectividad: al distribuirse en GGUF y ejecutarse con Ollama en un solo comando (`ollama run hf.co/Jorgha/slang-baku-gguf`), es viable en portatiles como herramienta de apoyo a la redaccion o la ensenanza informal del idioma.
- Material didactico de indonesio: apoyo a estudiantes que necesitan pasar de la comprension del registro coloquial al estandar y viceversa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 2,0 GB en GGUF; por el tamano declarado del modelo base (3 mil millones de parametros), la inferencia cuantizada deberia situarse en la horquilla de 2 a 4 GB de memoria, si bien esta cifra es una estimacion no verificada en el repo.
- GPU recomendadas: no disponibles. Con el orden de magnitud anterior, cabe en GPU de consumo tipo RTX 3060 12 GB o RTX 4060 8 GB, aunque el autor no publica requisitos.
- Opciones de despliegue: Ollama (documentado en la model card con `ollama run hf.co/Jorgha/slang-baku-gguf`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados tipo Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jorgha/slang-baku-gguf | Aproximadamente 3 mil millones | No disponible | Slang-baku en indonesio (QLoRA sobre Llama 3.2 3B) | MIT | GGUF en Hugging Face y Ollama (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3 mil millones | No disponible | Instruccion general multilingue | Llama 3.2 Community License | Amplia, multiples formatos |
| unsloth/Llama-3.2-3B-Instruct-bnb-4bit | 3 mil millones | No disponible | Base cuantizada en 4 bits del anterior | Licencia de Llama 3.2 | Hugging Face, usado como base de este ajuste |
| Modelos especializados en indonesio de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia clave frente al modelo base es la especializacion en la tarea slang-baku y el embalaje en GGUF con licencia MIT, a costa de la generalidad multipropostito de Llama 3.2 Instruct.

## Limitaciones y advertencias

- El modelo esta disenado para dos modos de prompt explicitos; fuera de ese formato su calidad como asistente general puede degradarse respecto a Llama 3.2 3B Instruct.
- No se documentan evaluaciones cuantitativas: no hay evidencia publicada de precision en la traduccion ni en la explicacion de jerga.
- Riesgo de alucinacion en las glosas de significado, especialmente con jerga regional, reciente o poco representada.
- Cobertura limitada al indonesio: el poliglotismo del base queda practicamente sin documentar, y el tag de idioma es unicamente `id`.
- Sesgos: no se informa de revisiones de sesgo ni de filtrado en el dataset de QLoRA; los modelos de 3B tienden a reproducir sesgos del corpus de preentrenamiento.
- Licencia MIT declarada, sin restricciones de uso comercial explicitas en la informacion disponible; conviene verificar la relacion con la licencia de Llama 3.2 en la parte heredada del modelo base antes de uso comercial.
- Uso en produccion: sin benchmarks, sin contextos de longitud declarada y con 0 descargas, el modelo no presenta validacion comunitaria; esta indicado para prototipos o proyectos docentes antes que para servicios criticos.
- El recuento de parametros no esta verificado en el repositorio y la cuantizacion exacta del GGUF no se especifica.

## Enlaces

- Hugging Face: https://huggingface.co/Jorgha/slang-baku-gguf
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Ejecucion con Ollama: `ollama run hf.co/Jorgha/slang-baku-gguf`
