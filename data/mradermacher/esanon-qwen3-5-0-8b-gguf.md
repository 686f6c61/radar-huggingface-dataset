# mradermacher/esanon-qwen3.5-0.8b-GGUF

## Resumen

esanon-qwen3.5-0.8b-GGUF es la version cuantizada en formato GGUF del modelo esanon-qwen3.5-0.8b, desarrollado por manuelgscom y cuantizado por mradermacher. Se trata de un modelo especializado en deteccion de informacion personal identificable (PII) y anonimizacion de textos, orientado al cumplimiento del RGPD y al procesamiento de documentos en espanol e ingles. La arquitectura subyacente es de tipo transformer, con aproximadamente 752 millones de parametros totales.

El modelo resuelve el problema de identificar y enmascarar datos sensibles (nombres, direcciones, identificadores, etc.) en flujos de trabajo que requieren privacidad, como el preprocesamiento de corpus para entrenamiento o la desidentificacion de registros antes de su analisis. Su relevancia radica en que ofrece una solucion ligera y desplegable localmente en formato GGUF, compatible con llama.cpp y con un amplio rango de cuantizaciones que permiten ejecutarlo en hardware modesto.

La ficha se centra en la version GGUF distribuida por mradermacher, que incluye cuantizaciones estaticas desde Q2_K hasta f16, asi como ficheros mmproj para capacidades multimodales. El modelo base fue publicado por manuelgscom y esta disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante especifica; modelo base Qwen3.5) |
| Parametros totales | 752.393.024 (aproximadamente 0,75 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base es Qwen3.5, una familia de transformers. El modelo tiene 752 millones de parametros y esta especializado en tareas de deteccion de PII y anonimizacion, con etiquetas que mencionan NER, privacidad y RGPD. No se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) a partir del modelo base. Se incluyen ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla su naturaleza. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de informacion personal identificable (PII) en textos en espanol e ingles.
- Anonimizacion y enmascaramiento de entidades sensibles.
- Reconocimiento de entidades nombradas (NER) orientado a privacidad.
- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Procesamiento multimodal potencial, segun la presencia de ficheros mmproj (no se detalla el tipo de modalidad).
- Compatibilidad con llama.cpp y endpoints compatibles.
- No se documenta soporte explicito de tool calling, agentes o modo de razonamiento (thinking mode).

## Casos de uso

- Desidentificacion de registros clinicos: el modelo puede procesar historiales medicos en espanol para detectar y enmascarar nombres, numeros de historia clinica y direcciones antes de compartir los datos con investigadores, facilitando el cumplimiento del RGPD.
- Preprocesamiento de corpus para entrenamiento: antes de usar textos reales en el entrenamiento de otros modelos, se puede pasar cada documento por esanon-qwen3.5-0.8b para eliminar PII y reducir riesgos legales.
- Atencion al cliente con datos sensibles: en un pipeline de soporte, el modelo puede anonimizar conversaciones multi-turno antes de almacenarlas o analizarlas, protegiendo la privacidad del usuario.
- Cumplimiento normativo en entornos empresariales: integrado en un flujo de revision documental, el modelo detecta datos personales en contratos o formularios y marca las secciones que requieren tratamiento especial.
- Analisis de documentos legales: permite anonimizar expedientes antes de enviarlos a sistemas de analisis o a terceros, manteniendo la estructura del texto para su posterior estudio.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 0,75 mil millones de parametros en GGUF, puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo, lo que permite procesar datos sensibles sin salir de la infraestructura propia.
- Enmascaramiento en pipelines de CI/CD: como paso previo a la publicacion de logs o artefactos, el modelo puede detectar PII en salidas de texto y sustituirla por marcadores genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) para los pesos; el consumo real depende del contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| esanon-qwen3.5-0.8b-GGUF | 752 M | No disponible | Apache 2.0 | GGUF | Especializado en PII y anonimizacion en es/en |
| Modelos NER genericos (p. ej. spaCy es_core_news) | Variable | No aplica | MIT / variada | No GGUF | No son LLM generativos; menor flexibilidad |
| LLMs generalistas de ~1B (p. ej. Qwen, Llama pequenos) | ~1 B | Variable | Variada | GGUF, safetensors | No especializados en PII; requieren prompting especifico |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado para espanol e ingles, su comportamiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como modelo generativo de ~0,75B, puede producir falsos positivos o falsos negativos en la deteccion de PII; se recomienda validacion humana en flujos criticos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a espanol e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Caveats para produccion: el modelo es una cuantizacion estatica; las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de deteccion. No se han publicado benchmarks que permitan estimar la precision en tareas de PII. La ausencia de datos de entrenamiento y evaluacion limita la confianza en su robustez.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/mradermacher/esanon-qwen3.5-0.8b-GGUF
- Modelo base: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Pagina de resumen del modelo cuantizado: https://hf.tst.eu/model#esanon-qwen3.5-0.8b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
