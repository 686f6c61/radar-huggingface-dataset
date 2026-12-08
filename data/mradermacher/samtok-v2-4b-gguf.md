# mradermacher/SAMTok-v2-4B-GGUF

## Resumen

SAMTok-v2-4B es un modelo multimodal de visión e lenguaje desarrollado por MSALabPKU (Universidad de Pekín) y cuantizado a formato GGUF por mradermacher. Está diseñado para tareas de segmentación visual, en concreto segmentación referida (referring segmentation), captioning denso con anclaje (dense-grounded captioning), captioning de regiones y prompting visual. Combina un codificador visual con un modelo de lenguaje basado en la familia Qwen3.5, lo que le permite razonar sobre imágenes y producir descripciones detalladas con localización espacial.

La relevancia de este modelo radica en su enfoque hacia la comprensión visual estructurada: no se limita a describir una imagen, sino que asocia descripciones a regiones concretas, una capacidad clave para pipelines de anotación automática, robótica y sistemas de inspección visual. El repositorio original reporta 333.514.240 parámetros reales en safetensors, aunque el nombre comercial del modelo indica "4B", lo que sugiere que el conteo incluye componentes multimodales o que la denominación es nominal.

Esta ficha cubre la versión cuantizada GGUF publicada por mradermacher, que facilita la ejecución local en hardware de consumo mediante llama.cpp y herramientas compatibles. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada en la model card del repositorio cuantizado, por lo que varios apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal basada en Qwen3.5 (detalle interno no disponible) |
| Parámetros totales | 333.514.240 (safetensors del modelo base); denominación comercial "4B" |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mmproj-Q8_0, mmproj-f16 (suplementos multimodales); la model card menciona además x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que indican una base Qwen3.5 multimodal con componentes de visión y lenguaje. El modelo está orientado a tareas de segmentación y captioning con anclaje visual, lo que implica un codificador de imagen acoplado a un decoder de lenguaje capaz de emitir tanto texto como referencias espaciales (regiones, máscaras o bounding boxes). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El repositorio cuantizado por mradermacher incluye suplementos multimodales en formato mmproj (Q8_0 y f16), necesarios para el procesamiento de imágenes en llama.cpp. No se han publicado detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Segmentación referida: localización de objetos descritos en lenguaje natural.
- Captioning denso con anclaje (dense-grounded captioning): descripciones detalladas asociadas a regiones.
- Captioning de regiones específicas de una imagen.
- Prompting visual: uso de regiones o marcas como entrada para guiar la respuesta.
- Soporte multilingüe limitado a inglés, chino y otros idiomas (según etiqueta "multilingual").
- Compatibilidad con endpoints y despliegue local vía GGUF.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Anotación automática de datasets visuales: el modelo puede generar captions densos con anclaje a regiones, lo que acelera la creación de datasets para entrenamiento de modelos de detección y segmentación.
- Segmentación referida en pipelines de visión artificial: dado un prompt textual ("la farola de la esquina"), el modelo localiza la región correspondiente, útil en sistemas de inspección o robótica.
- Accesibilidad: generación de descripciones detalladas de imágenes para lectores de pantalla, con localización de elementos relevantes.
- Moderación de contenido visual: identificación y descripción de regiones concretas en imágenes para revisión automatizada.
- E-commerce: generación de descripciones de productos a partir de imágenes, con anclaje a partes específicas del artículo.
- Investigación en visión-lenguaje: modelo ligero (333M parámetros reales) para experimentación local en tareas de grounding y segmentación sin necesidad de infraestructura grande.
- Despliegue en edge: al caber en formato GGUF cuantizado, puede ejecutarse en dispositivos con recursos limitados para tareas de captioning en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 333M parámetros; en f16 ocuparía aproximadamente 0,7 GB, y en cuantizaciones Q4_K_M alrededor de 0,25-0,3 GB. Los suplementos mmproj añaden 0,5 GB (Q8_0) u 0,8 GB (f16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (si soporta mmproj), y herramientas compatibles con GGUF multimodal. vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAMTok-v2-4B (este) | 333M (nominal 4B) | no disponible | Segmentación referida, captioning anclado | apache-2.0 | GGUF, safetensors |
| Qwen2-VL-2B | 2B | 32K (aprox.) | Visión-lenguaje general | apache-2.0 | safetensors, GGUF |
| Florence-2 | 0,23B-0,77B | no disponible | Visión general, detección, captioning | MIT | safetensors |
| SAM 2 | no disponible | no disponible | Segmentación de imágenes y vídeo | apache-2.0 | safetensors |

La comparativa es orientativa: SAMTok-v2-4B se posiciona en el nicho de segmentación referida con captioning anclado, mientras que Qwen2-VL y Florence-2 cubren visión-lenguaje más general. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no detalla sesgos conocidos; al ser un modelo entrenado principalmente en inglés y chino, puede rendir peor en otros idiomas.
- Riesgo de alucinación en descripciones visuales: como todo modelo generativo, puede inventar detalles no presentes en la imagen.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en conversaciones multi-turno largas.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (MSALabPKU/SAMTok-v2-4B) por si hubiera restricciones adicionales.
- El conteo real de parámetros (333M) difiere de la denominación "4B", lo que puede llevar a confusión sobre su capacidad real.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- El soporte de tool calling y agentes no está confirmado.
- Al ser una cuantización GGUF, puede haber pérdida de precisión respecto al modelo original en f16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-4B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#SAMTok-v2-4B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
