# Adiutant/colsmol-256m-handwriting-ru

## Resumen

ColSMoL-256M-handwriting-ru es un modelo de recuperación visual de documentos (visual document retrieval) obtenido por ajuste fino del modelo multimodal vidore/colSmol-256M, desarrollado por el usuario Adiutant. El modelo parte de la familia ColSmol, una adaptación de la arquitectura Idefics3 al paradigma ColPali, que permite indexar imágenes de documentos directamente sin necesidad de OCR intermedio y generar representaciones multi-vector por documento.

La especialización del ajuste fino es la escritura manuscrita en ruso: el modelo está entrenado para producir embeddings multi-vector que capturen el contenido de documentos escaneados o fotografiados con texto manuscrito en cirílico, y recuperarlos mediante similitud de late interaction (MaxSim) frente a consultas textuales. Con 228 millones de parámetros y un repositorio de 0,9 GB, es un modelo compacto pensado para despliegue con recursos moderados.

Es relevante ahora porque la recuperación de documentos manuscritos en ruso es un caso escasamente cubierto por los modelos ColPali/ColSmol generalistas, y este ajuste ofrece una alternativa ligera (256M) frente a variantes de mayor tamaño. El acceso está restringido en Hugging Face y requiere aceptar las condiciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Idefics3 / ColSmol (vision-language encoder + late interaction multi-vector, paradigma ColPali) |
| Parametros totales | 228.099.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de vidore/colSmol-256M, que combina un codificador visual basado en SigLIP (componente de Idefics3) con un modelo de lenguaje pequeño, adaptado al esquema ColPali: en lugar de producir un único vector por documento, genera una matriz de embeddings por parche visual, y la puntuación de relevancia se calcula mediante late interaction (suma de similitudes máximas, MaxSim) entre los tokens de la consulta y los parches de la imagen del documento. Esto elimina la dependencia de OCR y pipelines de extracción de texto.

El ajuste fino se realizó sobre el checkpoint base vidore/colSmol-256M con datos de escritura manuscrita en ruso, según indica el nombre y la etiqueta de idioma del repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (poco habituales en modelos de retrieval). Tampoco se documentan innovaciones adicionales más allá del propio paradigma multi-vector de ColPali.

## Capacidades

- Recuperación visual de documentos (visual document retrieval): genera embeddings multi-vector a partir de imágenes de páginas, sin OCR.
- Especialización en escritura manuscrita en ruso: ajustado para documentos con texto manuscrito en cirílico.
- Búsqueda texto-a-imagen: dada una consulta textual, recupera páginas de documento relevantes mediante MaxSim.
- Indexación de documentos escaneados o fotografiados.
- Integración con sentence-transformers para pipelines de embeddings.
- Capacidades multilingües: limitadas al ruso según la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión generativa, audio: no disponible; el uso de visión es exclusivamente para codificación de documentos en retrieval.

## Casos de uso

- Digitalización de archivos manuscritos rusos: indexar imágenes de documentos históricos o administrativos escritos a mano y permitir búsqueda semántica sobre ellas sin transcribir manualmente.
- Gestión documental empresarial en ruso: recuperar contratos, formularios o notas manuscritas escaneadas a partir de consultas en lenguaje natural.
- Atención al cliente con archivos adjuntos: localizar documentos manuscritos relevantes dentro de un repositorio de tickets o expedientes escaneados.
- Investigación histórica y archivística: construir un motor de búsqueda sobre colecciones de manuscritos rusos digitalizados, aprovechando el bajo coste del modelo de 256M.
- Verificación documental y compliance: recuperar páginas manuscritas específicas (firmas, anotaciones, formularios rellenados a mano) para revisión humana.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 228M de parámetros y 0,9 GB, permite desplegar un sistema de retrieval visual en una sola GPU consumer para pruebas de concepto.
- Enriquecimiento de pipelines RAG sobre documentos escaneados: sustituir la etapa de OCR por indexación visual directa cuando el texto es manuscrito y el OCR falla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 228M de parámetros ocupan aproximadamente 0,9 GB; en fp16/bf16, alrededor de 0,45 GB, más el overhead del codificador visual y de las activaciones (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente; se desconoce el consumo exacto documentado.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño reducido del modelo.
- Opciones de despliegue: sentence-transformers (librería declarada), y por extensión frameworks compatibles con modelos de retrieval multi-vector; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (este modelo no es generativo y no publica GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adiutant/colsmol-256m-handwriting-ru | 228M | no disponible | Manuscrito ruso | MIT | Gated en HF |
| vidore/colSmol-256M (base) | ~256M | no disponible | Retrieval visual general | no disponible en la informacion | Publico en HF |
| ColPali (variantes PaliGemma) | ~3B | no disponible | Retrieval visual general | no disponible en la informacion | Publico en HF |

El modelo se posiciona como una alternativa ligera y especializada frente a ColPali de mayor tamaño (aproximadamente 3B de parámetros), con menor coste de inferencia pero sin datos públicos de rendimiento comparativo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idiomas: solo se declara ruso; el rendimiento en otros idiomas, incluido el castellano, no está documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de recuperación frente al modelo base ni frente a alternativas.
- Riesgo de degradación fuera de dominio: al ser un ajuste fino específico en manuscrito ruso, puede perder rendimiento en documentos impresos o de otros alfabetos respecto al modelo base.
- Sesgos: no documentados; los sesgos del corpus de entrenamiento (manuscritos rusos) pueden reflejarse en la recuperación.
- Alucinación: al no ser un modelo generativo, el riesgo se traslada a falsos positivos en la recuperación (documentos irrelevantes puntuados alto).
- Uso comercial: la licencia MIT lo permite, pero conviene verificar las condiciones del acceso gated y la licencia del modelo base vidore/colSmol-256M.
- Producción: sin datos de latencia, throughput ni robustez ante imágenes de baja calidad; requiere evaluación propia antes de desplegar.
- Fecha de creación futura en los metadatos (2026-12-12): conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Adiutant/colsmol-256m-handwriting-ru
- Modelo base: https://huggingface.co/vidore/colSmol-256M
