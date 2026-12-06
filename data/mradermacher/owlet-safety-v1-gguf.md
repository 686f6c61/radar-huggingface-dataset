# mradermacher/owlet-safety-v1-GGUF

## Resumen

owlet-safety-v1-GGUF es la colección de cuantizaciones GGUF del modelo phronetic-ai/owlet-safety-3b-1, un modelo multimodal especializado en detección de seguridad (safety detection) que procesa texto, imagen y vídeo. La cuantización la ha realizado mradermacher, un conocido publicador de versiones GGUF de la comunidad, y está pensada para su uso con llama.cpp y herramientas compatibles. El modelo base se apoya en la arquitectura qwen2.5-vl, según indica la propia model card, con aproximadamente 3.085 millones de parámetros (3,08 B).

El modelo resuelve el problema de clasificar y detectar contenido inseguro en entradas multimodales, una tarea relevante para pipelines de moderación de contenido, filtrado de datasets y sistemas de seguridad en aplicaciones que reciben imagen y vídeo además de texto. Al estar disponible en GGUF, puede desplegarse en hardware modesto, incluidas GPU de consumo, algo poco habitual en modelos multimodales de seguridad.

La relevancia actual reside en la combinación de tres factores: especialización en seguridad, modalidad visión/vídeo y cuantizaciones ligeras (desde 1,4 GB en Q2_K hasta 6,3 GB en f16). No obstante, la información pública disponible sobre el modelo base es limitada: la model card del repositorio cuantizado es una plantilla estándar del publicador y no detalla datos de entrenamiento, benchmarks ni composición del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen2.5-vl (transformer multimodal, según model_type de la model card) |
| Parámetros totales | 3.085.938.688 (3,08 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 para la parte multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura qwen2.5-vl, un transformer multimodal que combina un codificador visual con un modelo de lenguaje Qwen2.5 para procesar entradas de imagen y vídeo junto con texto. La model card del repositorio cuantizado no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado específico para la tarea de detección de seguridad.

La innovación principal de esta publicación no está en el modelo en sí, sino en la disponibilidad de cuantizaciones GGUF estáticas (sin versiones imatrix, según indica el propio publicador) que permiten ejecutar un modelo multimodal de seguridad en entornos con llama.cpp. Se incluyen ficheros mmproj separados para el proyector multimodal, necesarios para el procesamiento de imagen y vídeo.

## Capacidades

- Detección de seguridad (safety detection) en entradas multimodales: texto, imagen y vídeo.
- Procesamiento de imagen y vídeo mediante proyector multimodal (mmproj).
- Generación de texto conversacional (tag conversational en Hugging Face).
- Clasificación de contenido potencialmente inseguro en flujos de moderación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede clasificar imágenes y vídeos subidos por usuarios para detectar contenido inseguro antes de su publicación, aprovechando su especialización en safety detection.
- Filtrado de datasets de entrenamiento: útil para limpiar corpus multimodales eliminando muestras con contenido no deseado antes de entrenar otros modelos.
- Moderación de comentarios con imágenes adjuntas: combinación de texto e imagen en un mismo pipeline para foros o redes sociales.
- Verificación de contenido en aplicaciones de mensajería: análisis de vídeos e imágenes compartidos para cumplir políticas de comunidad.
- Pre-filtrado en pipelines de anotación humana: el modelo actúa como primera pasada que reduce el volumen de contenido que revisan moderadores humanos.
- Investigación en seguridad de IA: evaluación de la robustez de clasificadores multimodales y generación de datasets etiquetados de contenido inseguro.
- Despliegue en edge o entornos con recursos limitados: las cuantizaciones Q4_K_S (1,9 GB) permiten ejecutar el modelo en equipos sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q4_K_S/Q4_K_M (más el mmproj de 0,9-1,4 GB para multimodal); alrededor de 6,5-7 GB con f16 más mmproj-f16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM, usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (LM Studio, koboldcpp); el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owlet-safety-v1 (este) | 3,08 B | no disponible | texto, imagen, vídeo | cc-by-4.0 | GGUF, safetensors (base) |
| Qwen2.5-VL-3B | 3 B aprox. | 32k (según versión) | texto, imagen, vídeo | Apache 2.0 (según versión) | safetensors, GGUF de terceros |
| Llama Guard 3 (8B) | 8 B | 128k | texto | Llama 3 Community License | safetensors, GGUF de terceros |
| ShieldGemma (2B/9B/27B) | 2-27 B | 8k | texto | Gemma Terms of Use | safetensors, GGUF de terceros |

Nota: los datos de los modelos comparativos son orientativos y pueden variar según la versión concreta; no se dispone de benchmarks del modelo evaluado para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según el campo language; el rendimiento en castellano u otros idiomas no está documentado.
- La model card del repositorio cuantizado es una plantilla genérica del publicador; no hay información sobre sesgos, datos de entrenamiento ni metodología de evaluación.
- Riesgo de alucinación y falsos positivos/negativos en la clasificación de seguridad: sin benchmarks publicados no es posible estimar su fiabilidad.
- No se han publicado cuantizaciones imatrix (ponderadas) para este modelo, lo que puede reducir la calidad frente a versiones imatrix en cuantizaciones pequeñas.
- Licencia cc-by-4.0: permite uso comercial con atribución; es necesario revisar los términos exactos y la licencia del modelo base.
- El modelo está especializado en una única tarea (safety detection); no debe usarse como modelo de propósito general sin validación previa.
- El tamaño del repositorio (30,1 GB) incluye todas las cuantizaciones; conviene descargar solo los ficheros necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/owlet-safety-v1-GGUF
- Modelo base: https://huggingface.co/phronetic-ai/owlet-safety-3b-1
- Página de descargas del publicador: https://hf.tst.eu/model#owlet-safety-v1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
