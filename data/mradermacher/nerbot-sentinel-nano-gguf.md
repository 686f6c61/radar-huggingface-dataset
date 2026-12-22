# mradermacher/nerbot-sentinel-nano-GGUF

## Resumen

`mradermacher/nerbot-sentinel-nano-GGUF` es un repositorio de cuantizaciones GGUF del modelo `nerdados/nerbot-sentinel-nano`, un modelo multimodal orientado a ciberseguridad y despliegue en dispositivo (edge/mobile) construido sobre la familia Granite Vision. Lo publica el usuario mradermacher, conocido por generar y mantener cuantizaciones GGUF estáticas de modelos populares para su uso con llama.cpp y herramientas compatibles.

El modelo base tiene 3.402.836.480 parámetros (aproximadamente 3,4 mil millones) y está etiquetado como multimodal, con soporte para inglés, portugués, español, hebreo y griego según los metadatos del Hub (la model card lista en, pt, es, he y el, mientras que el campo de idiomas del Hub indica en, pt, es y fr). Se distribuye bajo la licencia `nerdados-community-license`, una licencia "other" con enlace a `LICENSE` en el repositorio original.

La relevancia de este repositorio es práctica: ofrece versiones cuantizadas desde Q2_K (1,5 GB) hasta f16 (6,9 GB), además de ficheros `mmproj` (proyección multimodal) para el procesador de visión, lo que permite ejecutar el modelo en GPUs de consumo, portátiles y dispositivos móviles con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `granite-vision`, multimodal) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, pt, es, he, el (model card); en, pt, es, fr (metadatos del Hub) |
| Licencia | nerdados-community-license (licencia "other", enlace a `LICENSE`) |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas por mradermacher); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Las etiquetas indican que deriva de la familia `granite-vision` y que es multimodal, lo que implica un codificador visual acoplado a un modelo de lenguaje, con ficheros `mmproj` separados para la proyección de características visuales al espacio del modelo de lenguaje. El tamaño de ~3,4 B de parámetros y la orientación a edge/mobile sugieren un transformer compacto, aunque no se especifica si emplea atención lineal, decodificación especulativa u otras optimizaciones.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El repositorio es exclusivamente de cuantización: el trabajo de mradermacher consiste en convertir el modelo base (formato HF/transformers) a GGUF estático con distintos niveles de precisión, sin reentrenamiento ni ajuste fino. No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación, según indica la propia model card.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`) en inglés, portugués, español, hebreo y griego.
- Procesamiento multimodal: el modelo incluye ficheros `mmproj` que permiten entrada de imágenes junto con texto.
- Orientación declarada a ciberseguridad (etiquetas `cybersecurity` y `sentinel`), aunque no se detallan las tareas concretas cubiertas.
- Compatibilidad con `vllm` y con endpoints compatibles con la API de OpenAI (`endpoints_compatible`).
- Despliegue en edge y móvil gracias a las cuantizaciones de bajo bit (Q2_K a Q4_K_M).
- No se documenta soporte explícito de tool calling, function calling, modo thinking ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Análisis de capturas y registros en dispositivos edge: el modelo puede recibir imágenes (por ejemplo, capturas de pantalla de alertas o paneles) junto con texto y generar resúmenes o clasificaciones, ejecutándose en local con la cuantización Q4_K_M (2,2 GB) en un portátil o mini-PC.
- Asistente de triaje de seguridad en móvil: con la versión Q2_K (1,5 GB) o Q3_K_S (1,7 GB) se puede integrar en una aplicación móvil que explique alertas o guíe al usuario en pasos básicos, sin enviar datos a la nube.
- Chatbot multilingüe de soporte técnico: el soporte de en, pt, es, he y el permite atender consultas en varios idiomas desde un único modelo, con despliegue en servidor mediante vLLM o llama.cpp.
- Procesamiento de documentos con imágenes en pipelines locales: extracción de información de capturas o diagramas combinada con preguntas en texto, usando el fichero `mmproj-f16` para mayor fidelidad visual.
- Prototipado rápido de aplicaciones de visión + lenguaje: gracias a la compatibilidad con endpoints OpenAI, se puede sustituir una API en la nube por este modelo local para pruebas de concepto sin coste por token.
- Filtrado y clasificación de contenido en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es adecuado para preclasificar tickets, correos o alertas sin exportar datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~1,5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~1,7-2,0 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~2,0-2,2 GB
  - Q5_K_S / Q5_K_M: ~2,5 GB
  - Q6_K: ~2,9 GB
  - Q8_0: ~3,7 GB
  - f16: ~6,9 GB
  - Añadir ~0,8 GB (mmproj-Q8_0) o ~1,3 GB (mmproj-f16) si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4/Q5; RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para Q8_0 y f16 con margen para contexto.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB (Q2_K-Q4_K_M) hasta 8-12 GB (Q8_0/f16). También es viable en CPU con llama.cpp y en dispositivos móviles con las cuantizaciones más pequeñas.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`), vLLM (etiqueta `vllm`, aunque para GGUF el soporte depende de la versión y del backend).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerbot-sentinel-nano (este) | ~3,4 B | no disponible | Sí (mmproj) | nerdados-community-license | GGUF en HF; base en transformers |
| Granite Vision (familia base) | no disponible | no disponible | Sí | licencia de IBM (según versión) | HF |
| Modelos edge multimodales de ~3-4 B (p. ej. familia Qwen-VL pequeña) | ~2-4 B | variable | Sí | variable (Apache 2.0 en algunas versiones) | HF, GGUF |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada; los datos de la familia Granite Vision y de otros modelos multimodales pequeños no se incluyen en la documentación de este repositorio.

## Limitaciones y advertencias

- La licencia `nerdados-community-license` es una licencia "other" con condiciones definidas en el fichero `LICENSE` del modelo base; es imprescindible revisarla antes de cualquier uso comercial, ya que puede imponer restricciones no evidentes por el nombre.
- El modelo está orientado a ciberseguridad, pero no se documentan sus tasas de acierto ni sus límites; no debe usarse como única fuente de decisión en tareas de seguridad críticas.
- Riesgo de alucinación inherente a modelos de ~3,4 B; la cuantización a Q2_K o Q3 puede degradar aún más la calidad (la propia model card marca Q3_K_M como "lower quality").
- Discrepancia entre los idiomas listados en la model card (en, pt, es, he, el) y los metadatos del Hub (en, pt, es, fr); conviene validar el rendimiento real en cada idioma antes de producción.
- No se dispone de información sobre longitud de contexto, sesgos conocidos ni comportamiento en conversaciones largas.
- Las cuantizaciones estáticas no incluyen versiones ponderadas/imatrix, lo que puede suponer una pérdida de calidad algo mayor frente a cuantizaciones ponderadas equivalentes.
- El repositorio ocupa 32,5 GB en total por incluir todas las variantes; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/nerbot-sentinel-nano-GGUF
- Modelo base: https://huggingface.co/nerdados/nerbot-sentinel-nano
- Página de descargas del autor: https://hf.tst.eu/model#nerbot-sentinel-nano-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
