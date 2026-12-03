# mradermacher/Atlantic-27B-v0.9-GGUF

## Resumen

Atlantic-27B-v0.9 es un modelo de lenguaje multimodal de aproximadamente 27 000 millones de parámetros (26 895 998 464 exactos según los pesos en safetensors) desarrollado por krummholz-ai. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo está orientado a dominios especializados: las etiquetas de la model card mencionan pesca (fisheries), silvicultura (forestry), recuperación de información (retrieval) y un contexto atlántico, lo que sugiere un ajuste fino sobre un modelo base con foco en datos y casos de uso de esos sectores.

La relevancia de esta publicación radica en que pone a disposición un conjunto completo de cuantizaciones estáticas (desde Q2_K hasta Q8_0, además de variantes IQ4_XS y los suplementos multimodales mmproj en f16 y Q8_0), lo que permite ejecutar un modelo de 27B en hardware de consumo con pérdidas de calidad controladas. La licencia Apache 2.0 es permisiva para uso comercial. La información pública disponible es limitada: no se detallan la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

El modelo se distribuye únicamente en inglés según los metadatos, y su naturaleza multimodal se confirma por la presencia de ficheros mmproj (proyección multimodal) que acompañan a los pesos principales. No se especifica qué modalidades adicionales cubre (visión, audio u otras) más allá de la etiqueta "multimodal".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal; detalles no publicados) |
| Parámetros totales | 26 895 998 464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio cuantizado es una plantilla estándar de mradermacher que no incluye información técnica del modelo original; únicamente referencia al modelo base krummholz-ai/Atlantic-27B-v0.9. Las etiquetas indican naturaleza multimodal y dominios de especialización (pesca, silvicultura, retrieval, atlántico), pero sin especificar cómo se incorporaron esos datos ni qué innovaciones técnicas (atención lineal, decodificación especulativa, etc.) incorpora el modelo. Cualquier afirmación adicional sobre arquitectura o entrenamiento sería especulativa y, por tanto, se omite.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational").
- Procesamiento multimodal: la presencia de ficheros mmproj confirma soporte de entrada multimodal, aunque no se detalla qué modalidades concretas.
- Recuperación de información (retrieval) como dominio de especialización declarado.
- Conocimiento especializado en pesca y silvicultura según las etiquetas del autor.
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión, audio: no disponible (solo se confirma "multimodal" sin detalle).

## Casos de uso

- Consultas especializadas en pesca: el modelo puede responder preguntas técnicas sobre especies, artes de pesca, normativa o gestión pesquera, aprovechando su ajuste declarado en el dominio fisheries. Adecuado por la especialización temática reflejada en las etiquetas.
- Asistencia en silvicultura y gestión forestal: interpretación de documentación técnica, planificación de tratamientos selvícolas o consultas sobre especies forestales, gracias al ajuste en forestry.
- Recuperación aumentada de información (RAG) sobre corpus atlánticos: el modelo puede actuar como generador en pipelines RAG para documentación regional o sectorial, dado su enfoque en retrieval.
- Procesamiento de documentos multimodales: con los ficheros mmproj, puede combinarse con entradas de imagen (si la modalidad soportada es visión) para analizar figuras, mapas o tablas en informes técnicos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,8 GB) o IQ4_XS (15,5 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090, útil para prototipado y evaluación local.
- Servicio de chat especializado en servidores con GPU profesional: la versión Q8_0 (28,7 GB) o el modelo base en safetensors pueden servirse con vLLM o TGI en A100/H100 para aplicaciones de atención a usuarios del sector pesquero o forestal.
- Evaluación comparativa de cuantizaciones: el amplio conjunto de quants permite a investigadores medir el impacto de la cuantización en tareas de dominio específico antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; IQ4_XS ~15,5 GB; Q4_K_M ~16,8 GB; Q5_K_M ~19,4 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Añadir ~0,7-1,0 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M o Q6_K; RTX 3090 (24 GB) en las mismas configuraciones; A100 40/80 GB y H100 para el modelo sin cuantizar o Q8_0 con contexto largo.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 12 GB (ajustado) hasta Q6_K en 24 GB. Las cuantizaciones Q4_K_S y Q4_K_M están marcadas por el autor como "fast, recommended".
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. El modelo pertenece a la categoría de modelos multimodales de ~27B con licencia Apache 2.0, pero sin datos de benchmarks ni de arquitectura no es posible establecer una comparación rigurosa con alternativas. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- Idiomas: el modelo está declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar su uso en tareas de contexto largo sin validación previa.
- Especialización estrecha: el ajuste en pesca, silvicultura y retrieval puede implicar menor rendimiento en dominios generales frente a modelos de propósito general del mismo tamaño.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en dominios técnicos regulados (normativa pesquera, gestión forestal) debe validarse la salida con fuentes primarias.
- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de entrenamiento, no detalladas.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- Información incompleta: la model card del repositorio cuantizado no documenta arquitectura, entrenamiento ni benchmarks, lo que dificulta la evaluación previa a su adopción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-GGUF
- Modelo base: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Atlantic-27B-v0.9-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
