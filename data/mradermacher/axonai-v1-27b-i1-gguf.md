# mradermacher/AxonAI-v1-27B-i1-GGUF

## Resumen

AxonAI-v1-27B-i1-GGUF es una colección de cuantizaciones GGUF, generadas con imatrix, del modelo AxonAI-v1-27B desarrollado por AxonDAO. El trabajo de cuantización lo firma mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, que distribuye el modelo en 24 variantes de cuantización (desde IQ1_S hasta Q6_K) para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo subyacente es un transformer denso de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors), afinado con LoRA sobre una base no especificada y orientado al dominio biomédico. La model card original declara únicamente el idioma inglés y la etiqueta "biomedical", sin detallar arquitectura base, ventana de contexto ni proceso de entrenamiento.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 27B especializado en biomedicina en hardware de consumo: la variante Q4_K_M ocupa 16,8 GB y la Q5_K_M 19,4 GB, lo que permite inferencia en GPUs de 24 GB de VRAM o en configuraciones con offloading parcial a CPU. No obstante, la información pública sobre el modelo base es muy escasa y la licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles de la arquitectura base no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repositorio | 305,8 GB (incluye todas las variantes) |
| Modelo base | AxonDAO/AxonAI-v1-27B |
| Metodo de cuantizacion | Imatrix / weighted quants (quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base AxonAI-v1-27B más allá de que se trata de un transformer de ~27B parámetros. La model card del repositorio GGUF únicamente indica que el modelo original fue afinado mediante LoRA (etiqueta "lora" y campo `base_model:adapter:AxonDAO/AxonAI-v1-27B`), lo que sugiere un ajuste fino sobre un modelo preentrenado no identificado en la documentación. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

En cuanto al proceso de cuantización, mradermacher emplea cuantizaciones ponderadas con fichero imatrix (importancia matrix), generado a partir de datos de calibración, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. El repositorio incluye además cuantizaciones estáticas en un repo separado (AxonAI-v1-27B-GGUF). Los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversión desde pesos Hugging Face a GGUF.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta "conversational" en los metadatos.
- Especialización declarada en dominio biomédico (etiqueta "biomedical"), orientada a terminología y contenido del ámbito de la salud.
- Ajuste fino mediante LoRA sobre el modelo base, lo que puede aportar comportamiento específico del dominio sin reentrenar el modelo completo.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite su despliegue en infraestructuras de inferencia compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: solo se declara inglés; no hay evidencia de soporte de otros idiomas.
- No se dispone de información sobre contexto largo ni sobre tareas de código o matemáticas.

## Casos de uso

- Asistencia en documentación biomédica: el modelo puede redactar y resumir textos técnicos del ámbito sanitario en inglés, aprovechando su ajuste fino con etiqueta "biomedical" para manejar terminología especializada.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante i1-Q4_K_M (16,8 GB) permite ejecutar el modelo en una RTX 4090 (24 GB) o en una RTX 3090, facilitando prototipos locales sin infraestructura cloud.
- Investigación y experimentación académica: al estar disponible en múltiples cuantizaciones (desde 7,8 GB hasta 22,2 GB), investigadores con distintos presupuestos de VRAM pueden evaluar el modelo en tareas de NLP biomédico.
- Generación de borradores de informes clínicos en inglés: el ajuste LoRA sobre dominio biomédico puede ayudar a producir texto estructurado, siempre con revisión humana obligatoria por el riesgo de alucinación en contexto sanitario.
- Chatbot especializado en inglés para consultas de divulgación sanitaria: con la variante Q5_K_M (19,4 GB) se puede servir un asistente conversacional en un servidor con una sola GPU de 24 GB mediante llama.cpp o vLLM.
- Fine-tuning posterior y experimentación con LoRA: el modelo base en safetensors (26,9B parámetros) puede servir como punto de partida para nuevos ajustes en dominio biomédico, aunque el tamaño del repo (305,8 GB) complica su manejo.
- Evaluación comparativa de cuantizaciones: el fichero imatrix incluido permite generar cuantizaciones propias y comparar la degradación de calidad entre niveles, útil para pipelines de optimización de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: i1-IQ1_S ~7,8 GB; i1-IQ2_M ~10,5 GB; i1-IQ3_M ~12,9 GB; i1-IQ4_XS ~15,4 GB; i1-Q4_K_M ~16,8 GB; i1-Q5_K_M ~19,4 GB; i1-Q6_K ~22,2 GB. Estas cifras corresponden al tamaño del fichero; la VRAM real necesaria es algo superior por el contexto KV cache y overhead.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para cuantizaciones altas y mayor contexto; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con IQ3_M o inferiores; en GPUs de 12 GB solo con IQ2 o IQ1, con calidad degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. No se documenta soporte explícito de vLLM o TGI para GGUF en la información disponible.
- Latencia y throughput: no disponibles. Como referencia cualitativa, las cuantizaciones Q4_0 y Q4_K_M se etiquetan como "fast" en la model card, mientras que IQ1 e IQ2 se describen como "for the desperate" o "mostly desperate", indicando compromisos de calidad.

## Comparativa con modelos similares

No se dispone de información sobre benchmarks ni sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros modelos biomédicos ni con alternativas de tamaño similar. Se indica "no disponible" para esta sección.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AxonAI-v1-27B-i1-GGUF | ~26,9B | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base AxonDAO/AxonAI-v1-27B antes de cualquier despliegue en producción.
- El modelo está especializado en dominio biomédico y declarado solo en inglés; no hay evidencia de soporte multilingüe ni de buen rendimiento fuera del dominio.
- Riesgo de alucinación: en un modelo de 27B ajustado con LoRA sobre dominio sanitario, la generación de información médica incorrecta es un riesgo crítico; cualquier uso en salud requiere supervisión humana y validación profesional.
- No se documentan sesgos conocidos, pero al no haber información sobre datos de entrenamiento no se puede evaluar su composición ni los sesgos asociados.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- No se dispone de longitud de contexto documentada, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- El tamaño del repositorio (305,8 GB) y la ausencia de benchmarks dificultan la evaluación previa; se recomienda probar primero una cuantización intermedia (Q4_K_M) antes de descargar variantes mayores.
- No hay información sobre tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AxonAI-v1-27B-i1-GGUF
- Modelo base: https://huggingface.co/AxonDAO/AxonAI-v1-27B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/AxonAI-v1-27B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#AxonAI-v1-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
