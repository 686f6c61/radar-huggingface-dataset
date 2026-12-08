# mradermacher/SAGE-4B-GGUF

## Resumen

SAGE-4B es un modelo multimodal de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) desarrollado por yujl24, orientado a tareas de respuesta visual a preguntas (visual question answering, VQA). El modelo combina un codificador visual con un transformer de lenguaje para responder preguntas sobre imágenes, y se ha ajustado sobre el dataset SAGE-SFT-8K. La versión aquí descrita es una cuantización GGUF estática producida por mradermacher a partir del modelo original en formato transformers.

Esta ficha cubre concretamente el repositorio `mradermacher/SAGE-4B-GGUF`, que ofrece los pesos originales convertidos a formatos GGUF de 2 a 8 bits, además de los ficheros mmproj necesarios para la parte multimodal. El objetivo de esta cuantización es permitir la ejecución del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos en f16 completos.

La relevancia del modelo radica en su tamaño compacto (4B) combinado con capacidades multimodales, lo que lo sitúa en la franja de modelos VQA ligeros. No obstante, la información pública disponible es muy limitada: la model card del repositorio GGUF es una plantilla estándar de cuantización y no aporta detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con codificador visual + transformer de lenguaje; detalles no publicados) |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | sage-research-use (licencia de uso exclusivamente investigador, ver LICENSE.md) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por los tags y la pipeline declarada (visual-question-answering, multimodal), se trata de un modelo que combina un codificador de imágenes con un modelo de lenguaje, y que requiere los ficheros mmproj (proyección multimodal) para funcionar en llama.cpp. El modelo base es `yujl24/SAGE-4B`, del que no se detallan número de capas, dimensión oculta ni mecanismo de atención.

En cuanto al entrenamiento, la única referencia es el dataset `yujl24/SAGE-SFT-8K`, que sugiere un ajuste supervisado (SFT) sobre aproximadamente 8.000 muestras. No se especifican el número total de tokens de preentrenamiento, la composición del corpus, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Respuesta visual a preguntas (VQA): el modelo responde preguntas en lenguaje natural sobre el contenido de imágenes.
- Generación de texto conversacional en inglés, según el tag `conversational`.
- Procesamiento multimodal: requiere el fichero mmproj junto con el GGUF principal para la parte visual.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Modo thinking, visión adicional, audio: no disponible (solo se declara visión para VQA).

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el modelo puede generar descripciones textuales de imágenes para lectores de pantalla, aprovechando su naturaleza VQA en un tamaño de 4B que permite despliegue local.
- Moderación de contenido visual asistida: responder preguntas tipo "¿qué aparece en esta imagen?" para triaje previo en pipelines de revisión de contenido, con la ventaja de poder ejecutarse en hardware modesto.
- Extracción de información de capturas y documentos escaneados: formular preguntas concretas sobre el contenido de una imagen (formularios, tickets, gráficos) en flujos de digitalización.
- Asistencia en entornos con recursos limitados: al caber en cuantizaciones de 2-3 GB (Q4_K_M ~2,9 GB), es apto para portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Prototipado de investigación en VQA: su licencia de uso investigador y su tamaño compacto lo hacen adecuado para experimentos académicos y comparativas de modelos multimodales pequeños.
- Integración en aplicaciones de escritorio offline: al distribuirse en GGUF, puede embeberse en herramientas locales que necesiten responder preguntas sobre imágenes sin conexión a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un abanico amplio de cuantizaciones (de Q2_K a f16) útil para estudiar el impacto de la cuantización en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_M: ~2,5 GB
  - Q4_K_M: ~2,9 GB (recomendado por el autor para velocidad/calidad)
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Añadir ~0,5-0,8 GB para el fichero mmproj (Q8_0 o f16).
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, una RTX 3060 de 12 GB o superior permite ejecutar Q8_0 con holgura; una RTX 4090 o A100/H100 son sobredimensionadas para este modelo salvo por throughput.
- Cabe en GPU de consumo: sí. Cualquier GPU con 6 GB o más puede ejecutar cuantizaciones Q4/Q5; con 4 GB se puede usar Q3 o Q2.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) para GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoría (modelos multimodales ligeros de ~4B), podrían considerarse alternativas como Qwen2-VL-2B o SmolVLM, pero no se aportan datos de este modelo que permitan compararlos de forma fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAGE-4B (esta ficha) | 4,3B | no disponible | sage-research-use (solo investigación) | GGUF + transformers |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: `sage-research-use` limita el uso a investigación; no se autoriza el uso comercial sin consultar el LICENSE.md del modelo base.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Información técnica escasa: no se publican detalles de arquitectura, contexto ni entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: como todo modelo generativo, puede producir descripciones o respuestas visuales incorrectas; no se han publicado evaluaciones de fidelidad.
- Sesgos: no documentados; al desconocerse la composición del dataset de entrenamiento, no es posible evaluar sesgos demográficos o culturales.
- Contexto: longitud de ventana desconocida, lo que impide planificar conversaciones multi-turno largas o documentos extensos.
- Madurez: el repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base parece reciente; no hay evidencia de uso en producción.
- Cuantizaciones muy bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas visuales, donde los errores de cuantización afectan a la alineación imagen-texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAGE-4B-GGUF
- Modelo base: https://huggingface.co/yujl24/SAGE-4B
- Dataset de ajuste: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Página de descargas del cuantizador: https://hf.tst.eu/model#SAGE-4B-GGUF
- Preguntas frecuentes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
