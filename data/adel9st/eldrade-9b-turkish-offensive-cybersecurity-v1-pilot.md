# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario Adel9st, orientado a tareas de ciberseguridad ofensiva en turco e ingles. Con 9.409.813.744 parametros, hereda la arquitectura del modelo base Qwen3.5 y anade capacidades especializadas de razonamiento (thinking), pentesting y red-team, segun los tags declarados en su model card.

El modelo se distribuye bajo licencia Apache 2.0, pero el acceso esta restringido (gated) en Hugging Face: es necesario aceptar las condiciones del autor para descargar los pesos. El repositorio incluye pesos en safetensors y cuantizaciones GGUF, lo que facilita su despliegue en entornos locales y en Ollama.

Su relevancia es limitada por el momento: cuenta con 2 descargas y 0 likes desde su creacion el 2 de diciembre de 2026, y se trata de una version piloto, sin resultados de benchmarks publicados ni documentacion tecnica detallada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas); pesos safetensors en el repo |
| Idiomas soportados | en (ingles), tr (turco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo deriva de Qwen/Qwen3.5-9B (tag `qwen3_5`) y se distribuye como un modelo de transformers para generacion de texto e image-text-to-text. No se especifica si emplea atencion lineal, decodificacion especulativa ni otras innovaciones propias del base.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Los tags indican especializacion en ciberseguridad ofensiva turca (`turkish-cybersecurity`, `red-team`, `offensive-security`, `pentesting`) y la presencia de modo de razonamiento (`reasoning`, `thinking`), pero no se aportan detalles sobre el corpus utilizado ni sobre el proceso de ajuste.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Razonamiento con modo de pensamiento (etiquetas think) segun los tags `reasoning` y `thinking`.
- Capacidades multimodales de entrada imagen-texto (`image-text-to-text`), heredadas del pipeline declarado.
- Especializacion en ciberseguridad ofensiva: pentesting, red-team y tareas de seguridad segun los tags.
- Soporte declarado de compatibilidad con endpoints (`endpoints_compatible`) y despliegue en Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion.

## Casos de uso

- Formacion en ciberseguridad ofensiva: el modelo puede generar explicaciones y ejercicios en turco sobre tecnicas de pentesting, aprovechando su ajuste especifico en `turkish-cybersecurity`.
- Laboratorios de red-team controlados: uso en entornos de practica (CTFs, rangos aislados) para generar hipotesis de ataque y guias de explotacion, siempre dentro de un marco legal y etico.
- Analisis de vulnerabilidades asistido: apoyo a analistas que trabajan en turco para interpretar hallazgos y redactar informes tecnicos.
- Asistente bilingue de documentacion de seguridad: traduccion y redaccion de guias tecnicas entre ingles y turco, gracias al soporte de ambos idiomas.
- Despliegue local con Ollama: el tag `ollama` y los pesos GGUF permiten ejecutar el modelo en estaciones de trabajo sin exponer datos sensibles a servicios en la nube.
- Prototipado de herramientas de seguridad: integracion via API compatible con endpoints para construir asistentes internos de evaluacion de seguridad.
- Investigacion sobre ajuste fino especializado: como caso de estudio de fine-tuning de Qwen3.5-9B en un dominio vertical y un idioma de bajos recursos como el turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~9.4B parametros, una estimacion orientativa seria en torno a 18-19 GB en FP16/BF16, ~10-11 GB en cuantizacion de 8 bits y ~5-6 GB en cuantizacion de 4 bits (estimaciones generales, no verificadas para este modelo).
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria esperar compatibilidad con GPUs de 24 GB (RTX 4090, A10G, L4) en cuantizaciones de 8/4 bits y con A100/H100 para FP16.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizacion GGUF de 4-8 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers, Ollama (tag declarado), llama.cpp mediante GGUF, y endpoints compatibles; vLLM y TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot | 9,4B | no disponible | apache-2.0 | Gated | Fine-tune de Qwen3.5-9B especializado en ciberseguridad turca |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Modelo base del que deriva; capacidades generales |
| Alternativas especializadas en ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo en fase piloto: 2 descargas y 0 likes; sin validacion comunitaria ni benchmarks publicados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Especializacion en ciberseguridad ofensiva: puede generar contenido de doble uso; su uso debe limitarse a entornos autorizados y cumplir la legislacion aplicable.
- Riesgo de alucinacion: no se documenta evaluacion de fiabilidad; al ser un fine-tune sin datos de validacion, la precision en dominios tecnicos no esta garantizada.
- Idiomas limitados a ingles y turco; el rendimiento en castellano no esta soportado ni evaluado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Sin informacion sobre sesgos, datos de entrenamiento ni proceso de alineacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor puede imponer condiciones adicionales mediante el acceso gated; conviene revisar los terminos exactos antes de un uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
