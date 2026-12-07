# mradermacher/samantha-33b-GGUF

## Resumen

samantha-33b-GGUF es la versión cuantizada en formato GGUF del modelo QuixiAI/samantha-33b, publicada por el usuario mradermacher el 13 de marzo de 2025. Se trata de un modelo de lenguaje de 32.528.943.616 parámetros (aproximadamente 32,5 mil millones) afinado sobre el dataset ehartford/samantha-data, un corpus orientado a conversación con un tono característico y a instrucciones generales. El repositorio contiene únicamente cuantizaciones estáticas del modelo base, no pesos originales en precisión completa.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 33B en hardware de consumo mediante llama.cpp y derivados, con opciones que van desde 12,1 GB (Q2_K) hasta 34,7 GB (Q8_0). El modelo está etiquetado exclusivamente para inglés y su licencia figura como "other", lo que obliga a consultar los términos del modelo base antes de cualquier uso comercial.

No se dispone de información sobre arquitectura detallada, longitud de contexto o proceso de entrenamiento en la documentación proporcionada; la model card del repositorio se limita a describir las cuantizaciones ofrecidas y a remitir a la página del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles no publicados en la informacion disponible) |
| Parametros totales | 32.528.943.616 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors no se incluye en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base QuixiAI/samantha-33b. Por el recuento de parametros (32,5B) y la libreria declarada (transformers), se trata de un transformer denso de gran tamano, pero no se confirman el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto en la documentacion accesible. El dataset de ajuste indicado es ehartford/samantha-data, un corpus de conversacion e instrucciones en ingles; no se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de este repositorio es la cuantizacion: mradermacher ofrece cuantizaciones estaticas (no imatrix) generadas con llama.cpp, e indica que las versiones ponderadas/imatrix estan en un repositorio separado (samantha-33b-i1-GGUF). Las cuantizaciones K-quant e IQ siguen el esquema habitual de llama.cpp, con la advertencia del autor de que IQ-quants suelen ser preferibles a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles, con el estilo y tono derivados del dataset samantha-data.
- Seguimiento de instrucciones generales y respuesta a preguntas.
- Conversacion multi-turno (la calidad depende del contexto del modelo base, no documentado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (19,7 GB) el modelo cabe en una GPU de 24 GB o en configuracion CPU+GPU, lo que permite experimentar con un modelo de 33B sin infraestructura de centro de datos.
- Prototipado de asistentes conversacionales en ingles: el ajuste sobre samantha-data lo hace adecuado para generar respuestas con un tono conversacional concreto en demos y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad y calidad de respuesta con un mismo modelo base.
- Generacion de texto por lotes en CPU: la version Q2_K (12,1 GB) o Q3_K_S (14,2 GB) permite ejecutar inferencia en servidores sin GPU mediante llama.cpp, con throughput moderado.
- Fine-tuning ligero sobre la base cuantizada: las versiones Q8_0 (34,7 GB) sirven como referencia de alta fidelidad para comparar contra adaptaciones posteriores del modelo original.
- Integracion en aplicaciones de escritorio y herramientas tipo Ollama o LM Studio: el formato GGUF es directamente compatible con estos entornos, lo que facilita distribuir el modelo a usuarios finales en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,1 GB (Q2_K) y 34,7 GB (Q8_0) solo para los pesos; anadir margen para el contexto y el estado de inferencia (tipicamente 1-4 GB adicionales segun longitud de contexto).
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores (Q8_0, Q6_K) con contexto amplio; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M (19,7 GB) o Q5_K_M (23,1 GB); en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido; en GPUs de 12 GB la inferencia requiere descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM y TGI no son compatibles directamente con GGUF sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samantha-33b-GGUF (este) | 32,5B | no disponible | GGUF | other | Hugging Face |
| QuixiAI/samantha-33b (base) | 32,5B | no disponible | safetensors | other | Hugging Face |
| samantha-33b-i1-GGUF (imatrix) | 32,5B | no disponible | GGUF | other | Hugging Face |
| Alternativas de 33B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparacion cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset conversacional en ingles, es probable que herede sesgos culturales y de estilo de ese corpus.
- Riesgo de alucinacion: no cuantificado; como todo modelo de lenguaje generativo de esta escala, puede producir afirmaciones falsas con aparente seguridad.
- Limitaciones de idioma: el modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, por lo que no debe asumirse una ventana larga en produccion.
- Restricciones de licencia: la licencia figura como "other"; es imprescindible revisar los terminos del modelo base QuixiAI/samantha-33b antes de cualquier uso comercial, ya que este repositorio solo redistribuye cuantizaciones.
- Calidad de cuantizacion: las versiones Q2_K y Q3_K_M degradan la calidad de forma notable; el propio autor recomienda Q4_K_M o superiores para uso practico.
- Repositorio de gran tamano: 201,8 GB en total, lo que exige planificar el almacenamiento y descargar solo la cuantizacion necesaria.
- Procedencia: el modelo base y el dataset de ajuste no cuentan con documentacion detallada en la informacion disponible, lo que dificulta auditar su entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/samantha-33b-GGUF
- Modelo base: https://huggingface.co/QuixiAI/samantha-33b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/samantha-33b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#samantha-33b-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/ehartford/samantha-data
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
