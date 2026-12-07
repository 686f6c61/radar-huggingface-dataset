# mradermacher/EgoChem-VL-9B-GGUF

## Resumen

EgoChem-VL-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal EgoChem-VL-9B, desarrollado originalmente por el usuario ankilok y cuantizado por mradermacher. Se trata de un modelo de visión-lenguaje de aproximadamente 8.950 millones de parámetros, especializado en química y en la comprensión de vídeo en primera persona (egocéntrico), según indican sus etiquetas de "visual-grounding" y "video-understanding". El modelo ha sido ajustado mediante supervisión fina (supervised fine-tuning) sobre el modelo base.

La relevancia de esta ficha radica en que ofrece una vía práctica de desplegar un modelo especializado de química y visión sobre hardware de consumo, gracias a las cuantizaciones GGUF que reducen el peso desde 18 GB (f16) hasta 4 GB (Q2_K). El repositorio acumula 2600 descargas, lo que sugiere un interés moderado de la comunidad por modelos de dominio científico con capacidades multimodales.

No obstante, la información pública disponible es muy limitada: la model card del cuantizador no incluye detalles sobre arquitectura interna, datos de entrenamiento, licencia ni benchmarks. Esta ficha recoge lo que se puede verificar y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal visión-lenguaje) |
| Parámetros totales | 8.953.803.264 (~8,95 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (etiqueta "en") |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |
| Modelo base | ankilok/EgoChem-VL-9B |
| Tamaño del repo | 83,4 GB |
| Librería | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por las etiquetas y el tamaño (unos 9 mil millones de parámetros) y por la presencia de un archivo `mmproj` (proyector multimodal), se deduce que es un modelo visión-lenguaje que combina un codificador visual con un modelo de lenguaje, pero no se especifica el tipo de transformer, el número de capas, la dimensión oculta ni el mecanismo de atención.

Respecto al entrenamiento, la model card indica únicamente que se aplicó "supervised fine-tuning" sobre el modelo base ankilok/EgoChem-VL-9B. No consta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni innovaciones técnicas concretas. El modelo está orientado a química, visual-grounding y comprensión de vídeo egocéntrico, lo que sugiere un ajuste sobre datos de experimentos químicos filmados en primera persona, pero este extremo no se confirma en la información disponible.

## Capacidades

- Generación de texto y conversación multimodal (etiqueta "conversational").
- Comprensión de imágenes con anclaje visual (visual-grounding): localización y descripción de elementos en la imagen.
- Comprensión de vídeo, en particular vídeo en primera persona (egocéntrico), según la etiqueta "video-understanding".
- Razonamiento especializado en química (etiqueta "chemistry" y nombre del modelo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Análisis de vídeo de laboratorio en primera persona: el modelo puede procesar grabaciones egocéntricas de experimentos químicos para identificar reactivos, material de laboratorio y secuencias de procedimiento, aprovechando su especialización en vídeo y química.
- Asistencia en documentación de experimentos: a partir de imágenes o fotogramas de un protocolo, el modelo puede generar descripciones textuales de los pasos observados, útil para cuadernos de laboratorio automatizados.
- Anclaje visual de instrumental químico: identificar y localizar en una imagen matraces, buretas o reactivos concretos, gracias a su capacidad de visual-grounding.
- Formación y tutoría en química: responder preguntas sobre imágenes de montajes experimentales o reacciones, con un modelo desplegable en local para entornos educativos con requisitos de privacidad.
- Procesamiento por lotes en local sobre GPU de consumo: al existir cuantizaciones Q4_K_M de 5,8 GB, se puede integrar en pipelines de análisis de imágenes químicas sin depender de la nube.
- Prototipado de investigación en visión-lenguaje científica: servir como base para experimentos académicos sobre comprensión de vídeo egocéntrico, dado su tamaño manejable y su disponibilidad en GGUF para llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4 GB, Q4_K_M ~5,8 GB, Q8_0 ~9,6 GB, f16 ~18 GB; hay que sumar el proyector multimodal (0,7-1,0 GB) y la memoria para el contexto.
- GPU recomendadas: para cuantizaciones Q4 o Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0 o f16 se recomienda RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M con GPUs de 8-12 GB; las variantes Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); también es posible usar el modelo base con transformers y vLLM/TGI si se dispone de los pesos safetensors originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EgoChem-VL-9B-GGUF | ~8,95 B | no disponible | no disponible | GGUF | Especializado en química y vídeo egocéntrico |
| Alternativas de visión-lenguaje de ~7-9 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría. Se recomienda consultar la model card del modelo base (ankilok/EgoChem-VL-9B) para obtener datos comparativos.

## Limitaciones y advertencias

- La model card del cuantizador no documenta sesgos conocidos; al ser un ajuste sobre datos de química y vídeo egocéntrico, es probable que tenga un rendimiento limitado fuera de ese dominio.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base antes de usarlo en producción.
- Longitud de contexto no documentada: no se puede planificar el procesamiento de vídeos largos sin conocer la ventana real.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad; para uso científico se recomienda Q4_K_M o superior.
- El repositorio tiene 0 likes y una model card mínima, lo que sugiere escasa validación por parte de la comunidad; conviene evaluar el modelo en el dominio propio antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EgoChem-VL-9B-GGUF
- Modelo base: https://huggingface.co/ankilok/EgoChem-VL-9B
- Página de descargas del cuantizador: https://hf.tst.eu/model#EgoChem-VL-9B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
