# mradermacher/OCC-RAG-2B-i1-GGUF

## Resumen

OCC-RAG-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo OCC-RAG-2B, desarrollado originalmente por occ-ai y empaquetado por mradermacher mediante cuantizacion con imatrix. Se trata de un modelo de lenguaje de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors) especializado en tareas de generacion aumentada por recuperacion (RAG), respuesta a preguntas fundamentada en contexto (grounded QA) y generacion de salida estructurada.

El modelo esta disenado para escenarios donde la fidelidad al contexto proporcionado es critica: en lugar de generar respuestas libremente, esta orientado a producir respuestas ancladas a los documentos recuperados y a emitir estructuras de datos parseables. Su tamano compacto lo hace adecuado para despliegue en hardware modesto, incluyendo GPU de consumo, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el repositorio proporcionado corresponde exclusivamente a la version cuantizada (GGUF), no a los pesos originales. El autor de las cuantizaciones, mradermacher, ofrece un amplio abanico de niveles de cuantizacion (desde IQ1_S hasta Q6_K) generados con imatrix, lo que permite ajustar el equilibrio entre tamano, velocidad y calidad segun los recursos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base OCC-RAG-2B (tipo de transformer, numero de capas, dimensiones ocultas, mecanismo de atencion). Lo que si se conoce es su orientacion funcional: el modelo esta especializado en RAG, grounded QA y salida estructurada, segun las etiquetas declaradas en la model card. No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto a la version cuantizada, mradermacher ha generado las cuantizaciones con imatrix (importancia matrix), una tecnica que pondera la cuantizacion segun la relevancia de cada peso, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye tanto el fichero imatrix como las cuantizaciones i1 resultantes. Adicionalmente, la model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico (OCC-RAG-2B-GGUF), aunque no se confirma la presencia efectiva de dichos ficheros.

## Capacidades

- Generacion de texto orientada a respuesta a preguntas fundamentada en contexto recuperado (grounded QA).
- Generacion aumentada por recuperacion (RAG): integracion con pipelines de recuperacion de documentos para producir respuestas ancladas a las fuentes.
- Generacion de salida estructurada (structured output), adecuada para producir JSON u otros formatos parseables.
- Conversacion multi-turno (etiqueta conversational).
- Soporte multilingue limitado a ingles y ruso.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de vision segun la model card del cuantizador, aunque los ficheros mmproj no se incluyen en este repositorio.
- No se ha confirmado soporte de tool calling, function calling ni modos de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentacion corporativa: el modelo puede recibir fragmentos recuperados por un motor de busqueda vectorial y generar respuestas ancladas a dichos fragmentos, reduciendo la probabilidad de respuestas no fundamentadas gracias a su especializacion en grounded QA.
- Extraccion de datos estructurados de documentos: su capacidad de salida estructurada permite convertir texto no estructurado (contratos, informes, correos) en JSON u otros formatos parseables para su ingestion en bases de datos.
- Asistentes de atencion al cliente con base de conocimiento: integrado en un pipeline RAG, puede responder consultas de usuarios citando la documentacion interna recuperada, con despliegue en GPU de consumo gracias a su reducido tamano.
- Enriquecimiento de pipelines de busqueda empresarial: el modelo puede resumir y reformular resultados de busqueda recuperados, generando respuestas sintetizadas a partir de multiples fragmentos.
- Procesamiento de documentacion tecnica en ruso e ingles: su soporte bilingue permite construir asistentes de consulta sobre manuales y documentacion en ambos idiomas.
- Prototipado rapido en entornos con recursos limitados: las cuantizaciones de menor tamano (IQ1_S, IQ2_XXS, Q4_K_S) permiten ejecutar el modelo en portatiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, facilitando pruebas de concepto antes de escalar a modelos mayores.
- Analisis de imagenes en pipelines documentales (si se dispone de los ficheros mmproj del repositorio estatico): la model card indica capacidad de vision, lo que permitiria procesar documentos escaneados junto con texto recuperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB para cuantizaciones IQ1/IQ2, 1,3-1,5 GB para Q4, y 1,7 GB para Q6_K, segun los tamanos de fichero publicados en la model card. A estos valores hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones mas bajas; una RTX 3060, RTX 4060 o superior permite ejecutar las cuantizaciones Q4-Q6 con contexto amplio.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo (GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 4060, etc.) puede ejecutar el modelo en cuantizaciones Q4 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base puede desplegarse con transformers y, presumiblemente, con vLLM o TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Dado el reducido numero de parametros, se espera una latencia baja en GPU de consumo, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OCC-RAG-2B (este) | ~1,88 B | no disponible | Apache 2.0 | GGUF / safetensors | Especializado en RAG, grounded QA y salida estructurada; bilingue en/ru |
| Qwen2.5-1.5B | ~1,5 B | 32 K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue con buen rendimiento en tareas generales |
| Llama-3.2-1B | ~1,2 B | 128 K (tipico) | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista de Meta, con restricciones de licencia para uso comercial a gran escala |
| Gemma-2-2B | ~2,6 B | 8 K (tipico) | Gemma Terms of Use | safetensors, GGUF | Modelo de Google con licencia especifica y limitaciones de uso |

Los datos de contexto y rendimiento de los modelos comparables son valores tipicos de referencia y no proceden de la informacion proporcionada; deben verificarse en sus respectivas model cards. No se dispone de comparativas de rendimiento especificas entre OCC-RAG-2B y estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo se soportan dos idiomas (ingles y ruso); el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- La longitud de contexto no esta documentada, lo que impide planificar pipelines RAG con fragmentos largos sin validacion previa.
- Riesgo de alucinacion: aunque el modelo esta orientado a grounded QA, no se han publicado evaluaciones de fidelidad que cuantifiquen este riesgo.
- Las cuantizaciones de menor tamano (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- La model card del cuantizador menciona capacidad de vision, pero los ficheros mmproj no estan en este repositorio; su disponibilidad real debe verificarse en el repositorio estatico.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la licencia del modelo base original en su repositorio.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni resultados de benchmarks que permitan estimar el comportamiento en produccion.
- El repositorio tiene 26,1 GB por incluir todas las variantes de cuantizacion; descargar solo el fichero necesario para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/OCC-RAG-2B-i1-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-RAG-2B
- Licencia del modelo base: https://huggingface.co/occ-ai/OCC-RAG-2B/blob/main/LICENSE
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/OCC-RAG-2B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OCC-RAG-2B-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
