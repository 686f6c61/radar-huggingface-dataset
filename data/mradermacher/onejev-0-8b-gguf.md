# mradermacher/OneJev-0.8B-GGUF

## Resumen

OneJev-0.8B es un modelo de decisión y calibración desarrollado por OmniJev, orientado a tareas de agente sobre interfaces gráficas (GUI agents), procesamiento de vídeo y razonamiento multimodal. Este repositorio concreto, publicado por mradermacher, contiene únicamente las cuantizaciones estáticas en formato GGUF del modelo base original, pensadas para su ejecución en llama.cpp y entornos de inferencia local con recursos limitados.

El modelo base emplea una arquitectura transformer multimodal con aproximadamente 1.006 millones de parámetros totales (unos 0,8B en nomenclatura comercial), licencia Apache 2.0 y entrenamiento sobre el dataset OmniJev/OneJev-Data. Su enfoque declarado es el de "system-one decision model" con calibración, es decir, un modelo pequeño especializado en tomar decisiones discretas y calibradas en lugar de generar texto libre extenso, lo que lo hace adecuado como componente de control dentro de pipelines de agentes.

La relevancia de esta ficha radica en que ofrece el modelo en cuantizaciones que van desde Q2_K (0,6 GB) hasta f16 (2,1 GB), más los suplementos multimodales mmproj, lo que permite desplegarlo en hardware de consumo. No obstante, la información pública disponible sobre arquitectura interna, contexto, benchmarks y datos de entrenamiento es muy limitada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (detalles internos no disponibles) |
| Parametros totales | 1.006.672.704 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; suplementos mmproj en f16 y Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio de cuantización no detalla la arquitectura interna del modelo base. Los metadatos indican que se trata de un transformer multimodal con capacidad para procesar vídeo e imágenes (de ahí los ficheros mmproj, que contienen el proyector multimodal necesario en llama.cpp para entrada visual). El tamaño de 1.006.672.704 parámetros corresponde a un modelo pequeño, diseñado para inferencia de baja latencia.

El entrenamiento se realizó sobre el dataset OmniJev/OneJev-Data, según los metadatos del repositorio. No se especifica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento. Las etiquetas del modelo (system-one, decision-model, calibration, gui-agent, video, flide) sugieren un enfoque en decisiones calibradas para agentes de interfaz gráfica, pero no hay documentación técnica pública que confirme los detalles del proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta conversational del repositorio.
- Modelo de decisión calibrado (decision-model, calibration): orientado a producir decisiones con puntuaciones de confianza en lugar de texto libre.
- Procesamiento multimodal de imágenes y vídeo mediante el proyector mmproj incluido en las cuantizaciones.
- Capacidades de agente sobre interfaz gráfica (gui-agent): interpretación de pantallas y selección de acciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente, aunque la naturaleza de decision-model lo sugiere.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Control de agentes GUI: el modelo puede recibir capturas de pantalla y decidir la siguiente acción (clic, escritura, navegación) dentro de un bucle de automatización, aprovechando su especialización en gui-agent y su bajo coste de inferencia.
- Automatización de pruebas de interfaz: integrado en pipelines de QA, puede evaluar estados de pantalla y decidir si una prueba ha pasado o requiere una acción correctiva, con decisiones calibradas que permiten umbralizar la confianza.
- Filtrado y enrutamiento de decisiones: como decision-model calibrado, puede actuar como clasificador de segundo nivel en sistemas RAG o de atención al cliente, derivando consultas ambiguas a un modelo mayor.
- Análisis de vídeo para agentes: con el proyector mmproj, puede procesar fotogramas de vídeo y emitir decisiones sobre eventos, útil en monitorización o robótica de bajo coste.
- Componente de sistemas multi-agente: al ser pequeño (0,6-1,2 GB en cuantización), puede desplegarse en paralelo como árbitro o verificador de decisiones de otros modelos.
- Prototipado en hardware de consumo: investigadores pueden ejecutar el modelo en portátiles con GPU integrada o CPU mediante llama.cpp para experimentar con decisiones calibradas antes de escalar a modelos mayores.
- Evaluación de calibración: útil como banco de pruebas para estudiar técnicas de calibración en modelos pequeños multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,6 GB (Q2_K) y 1,2 GB (Q8_0) para el modelo de lenguaje; el proyector mmproj añade 0,2-0,3 GB. La cuantización f16 ocupa 2,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; una RTX 3060, RTX 4060 o superior es más que suficiente. En entornos de servidor, A100 o H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (previa importación del GGUF), y servidores compatibles con la API de endpoints (el repositorio incluye la etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversión.
- Latencia y throughput: no disponibles; por el tamaño, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-0.8B (este) | ~1,0B | no disponible | Sí (imagen/vídeo) | Apache 2.0 | GGUF en HF |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | Sí (imagen/vídeo) | Apache 2.0 | safetensors, GGUF comunitario |
| SmolVLM-500M | ~0,5B | no disponible en esta ficha | Sí (imagen) | Apache 2.0 | safetensors, GGUF comunitario |

La comparación se limita a la categoría de modelos multimodales pequeños. No se dispone de datos de rendimiento comparativo para OneJev-0.8B, por lo que la elección frente a alternativas debe basarse en pruebas propias.

## Limitaciones y advertencias

- Idiomas: solo inglés según los metadatos; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en conversaciones largas o documentos extensos.
- Alucinación: al ser un modelo de decisión pequeño, puede producir decisiones erróneas con alta confianza si la calibración no se ha validado en el dominio de uso; se recomienda umbralizar y validar empíricamente.
- Documentación escasa: no hay información pública sobre arquitectura, datos de entrenamiento ni benchmarks, lo que dificulta la evaluación rigurosa.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base de terceros, conviene verificar la licencia del modelo original OmniJev/OneJev-0.8B.
- Cuantizaciones de baja precisión: Q2_K y Q3_K pueden degradar notablemente la calidad; el propio autor recomienda Q4_K_S o Q4_K_M para uso general.
- Producción: sin benchmarks ni documentación de estabilidad, no se recomienda su uso en producción crítica sin una evaluación previa exhaustiva.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/OneJev-0.8B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Página de descargas del autor: https://hf.tst.eu/model#OneJev-0.8B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
