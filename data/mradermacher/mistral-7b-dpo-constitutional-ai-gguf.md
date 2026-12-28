# mradermacher/mistral-7b-dpo-constitutional-ai-GGUF

## Resumen

`mradermacher/mistral-7b-dpo-constitutional-ai-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `vwxyzjn/mistral-7b-dpo-constitutional-ai`, un Mistral 7B afinado mediante DPO (Direct Preference Optimization) sobre datos de UltraFeedback binarizado y del dataset Constitutional AI de HuggingFaceH4. La publicación la mantiene mradermacher, que distribuye versiones estáticas en distintos niveles de cuantización para facilitar la ejecución en hardware local.

El modelo resuelve una tarea habitual en despliegue de LLM: disponer de pesos cuantizados de un modelo alineado conversacionalmente sin necesidad de reconvertir el checkpoint original. Con 7.241.732.096 parámetros y licencia Apache 2.0, encaja en el segmento de modelos de 7B para trabajos de alineación, evaluación y prototipado en inglés.

Su relevancia actual es doble: por un lado, documenta un caso real de experimento de alineación DPO con datos constitucionales; por otro, al estar en GGUF puede cargarse en llama.cpp, Ollama y otros runtimes locales, lo que reduce la barrera de entrada para probar el efecto de ese tipo de ajuste. No hay datos publicados de benchmarks ni de contexto específicos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (idioma base Mistral; detalles de capas no disponibles) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe el modelo base en formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de Mistral 7B y se afinó con DPO, según los metadatos del autor original (`vwxyzjn/mistral-7b-dpo-constitutional-ai`) y las etiquetas `trl`, `dpo`, `alignment-handbook` y `generated_from_trainer`. Los conjuntos de datos empleados son `HuggingFaceH4/ultrafeedback_binarized` y `HuggingFaceH4/cai-conversation-harmless`, ambos orientados a preferencias de pares y a comportamiento conversacional inofensivo al estilo Constitutional AI.

La ficha no aporta información sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF adicional ni innovaciones técnicas como decodificación especulativa. Las cuantizaciones GGUF son estáticas, generadas por mradermacher; el autor indica que no dispone de versiones ponderadas o imatrix en el momento de la publicación y que podrían solicitarse mediante una discusión comunitaria. El tamaño del repositorio es de 63,9 GB, coherente con los doce archivos GGUF publicados, desde Q2_K (2,8 GB) hasta f16 (14,6 GB).

## Capacidades

- Generación de texto conversacional en inglés, derivada del ajuste DPO sobre pares de preferencias.
- Alineación orientada a reducir contenido dañino, por el uso del dataset `cai-conversation-harmless`.
- Ejecución en formatos GGUF compatibles con llama.cpp, Ollama y otros runtimes locales.
- Razonamiento y generación de código no verificados de forma específica en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multimodales, de audio o thinking: no disponibles.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Evaluación de alineación DPO: reproducir el efecto del ajuste preferencial del modelo frente a la versión base de Mistral 7B usando las cuantizaciones Q4_K_S o Q4_K_M.
- Prototipado local de asistentes conversacionales en inglés: el modelo puede cargarse en llama.cpp con cuantizaciones de 4-5 GB y responder a diálogos en una estación de trabajo con GPU de 8 GB.
- Investigación sobre seguridad y contenido dañino: comparar respuestas del modelo ajustado con `cai-conversation-harmless` frente a otros checkpoints Mistral para medir cambios de comportamiento.
- Ajustes posteriores de investigación (fine-tuning): servir como punto de partida cuantizado o convertido a safetensors para experimentos de preferencias.
- Educación y demostraciones: mostrar en un curso o taller el flujo completo de alineación con TRL/alignment-handbook usando un checkpoint de 7B accesible.
- Integración en pipelines de pruebas: validar preguntas de regresión sobre comportamiento conversacional antes de desplegar modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,5 GB (Q2_K) y 14,6 GB (f16) aproximadamente, más el overhead de contexto y lotes.
- Cuantizaciones recomendadas: Q4_K_S (4,2 GB) o Q4_K_M (4,5 GB), marcadas como "fast, recommended"; Q5_K_M (5,2 GB) para mayor calidad; Q8_0 (7,8 GB) para pruebas de fidelidad.
- GPU recomendadas: RTX 3060 12 GB, RTX 4090 24 GB, A100 40/80 GB y H100 si se requiere servicio; cabe en GPU de consumo de 8 GB con cuantizaciones Q4.
- Despliegue: llama.cpp, Ollama, y servidores GGUF compatibles; el checkpoint original en transformers es utilizable con vLLM o TGI.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comentario |
|---|---|---|---|---|
| mradermacher/mistral-7b-dpo-constitutional-ai-GGUF | 7,24B | no disponible | Apache 2.0 | Cuantizaciones GGUF de un Mistral 7B afinado con DPO |
| vwxyzjn/mistral-7b-dpo-constitutional-ai | 7,24B | no disponible | Apache 2.0 | Modelo base en transformers del que derivan estas cuantizaciones |
| Mistral-7B-v0.1 (modelo original) | 7,24B | 8.192 tokens (referencia general) | Apache 2.0 | Sin ajuste DPO; no verificado en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no hay datos de capacidades multilingües.
- No se han publicado benchmarks, por lo que el rendimiento real frente a Mistral 7B o frente a otros modelos afinados no está verificado.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S en adelante.
- El ajuste DPO sobre datos de seguridad puede introducir sesgos en la distribución de preferencias; no hay evaluación pública de sesgos en la información.
- Riesgo de alucinación inherente a modelos de 7B, no medido en la información disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo deriva de Mistral 7B y su ultralicencia/entrenamiento subyacente no se detalla en la ficha; conviene revisar el repo original antes de producción.
- No hay datos de contexto máximo, soporte de tool calling ni thinking mode en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mistral-7b-dpo-constitutional-ai-GGUF
- Modelo base: https://huggingface.co/vwxyzjn/mistral-7b-dpo-constitutional-ai
- Página de descargas del autor: https://hf.tst.eu/model#mistral-7b-dpo-constitutional-ai-GGUF
- Referencia de uso GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
