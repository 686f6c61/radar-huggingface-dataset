# mradermacher/RAVO-VAD-4B-GGUF

## Resumen

RAVO-VAD-4B es un modelo vision-language de 4.841.450.496 parámetros (aproximadamente 4,84 mil millones) desarrollado por el autor waynechu y publicado en Hugging Face. Se construye sobre la arquitectura Qwen3.5-4B y se especializa en atribución visual fiable, empleando técnicas de destilación on-policy y auto-destilación (reliability-aware visual-attribution distillation). El modelo acepta entradas multimodales (imagen y texto) y está orientado a tareas donde es necesario fundamentar las respuestas en regiones concretas de la imagen.

La versión aquí descrita es una cuantización GGUF estática producida por mradermacher, que facilita el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El repositorio incluye el modelo multimodal completo más el proyector mmproj necesario para el procesamiento de imágenes.

Es relevante porque combina un tamaño compacto (apto para GPU de consumo) con capacidades de atribución visual, un área donde los modelos pequeños suelen fallar. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integraciones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language basado en Qwen3.5-4B (multimodal, con proyector mmproj) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-4B, un transformer denso adaptado a modalidad vision-language mediante un proyector multimodal (mmproj). El entrenamiento incorpora técnicas de destilación on-policy y auto-destilación con un enfoque "reliability-aware" orientado a la atribución visual (visual-attribution distillation), es decir, a que el modelo fundamente sus respuestas en las regiones correctas de la imagen y sea consciente de su fiabilidad.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del repositorio GGUF no aporta estos datos, y el modelo base (waynechu/RAVO-VAD-4B) no incluye esa información en la documentación disponible.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto.
- Comprensión de imágenes con atribución visual: localización y justificación de las regiones que sustentan una respuesta.
- Estimación de fiabilidad de las respuestas (reliability-aware), útil para filtrar salidas dudosas.
- Conversación multi-turno (tag conversational).
- Soporte de los idiomas inglés y chino.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Verificación de documentos escaneados: el modelo puede señalar qué zona de un formulario o factura respalda un dato extraído, gracias a su capacidad de atribución visual.
- Control de calidad en inspección de imágenes: dado que estima la fiabilidad de sus respuestas, permite descartar automáticamente casos ambiguos en pipelines de inspección.
- Asistencia a personas con discapacidad visual: descripción de imágenes con referencia a regiones concretas, útil para explicaciones más útiles que una descripción global.
- Moderación de contenido visual: clasificación de imágenes con justificación de la región que motiva la decisión, facilitando la revisión humana.
- Análisis de imágenes médicas o técnicas de baja criticidad: apoyo a la revisión con indicación de zonas relevantes, siempre con supervisión humana.
- Despliegue en edge o en portátiles: las cuantizaciones Q4_K_S y Q4_K_M (unos 3 GB) permiten ejecución local con llama.cpp en equipos sin GPU dedicada.
- Prototipado rápido de aplicaciones multimodales: al estar en GGUF y con licencia Apache 2.0, se puede integrar en demos y productos sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo + proyector mmproj):
  - Q2_K: ~2,3 GB + 0,5 GB (mmproj Q8_0) ≈ 2,8 GB.
  - Q4_K_M: ~3,2 GB + 0,5 GB ≈ 3,7 GB.
  - Q8_0: ~5,3 GB + 0,8 GB ≈ 6,1 GB.
  - f16: ~9,8 GB + 0,8 GB ≈ 10,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; para Q8_0 se recomienda 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (si soporta mmproj), servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RAVO-VAD-4B (este) | 4,84 B | no disponible | Apache 2.0 | GGUF, safetensors | Atribución visual fiable, en/zh |
| Qwen3.5-4B (base) | ~4 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin adaptación multimodal específica |
| Alternativas vision-language de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; la atribución visual puede reducir pero no eliminar este riesgo.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-4B puede heredar sesgos de sus datos de entrenamiento.
- Longitud de contexto no especificada: no se puede garantizar el manejo de conversaciones o documentos muy largos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- El proyector mmproj es imprescindible para el procesamiento de imágenes; sin él, el modelo solo procesa texto.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base enlazada (Qwen3.5-4B) para confirmar compatibilidad en uso comercial.
- No hay evidencia de soporte de tool calling ni de modo thinking; no asumir estas capacidades en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/RAVO-VAD-4B-GGUF
- Modelo base: https://huggingface.co/waynechu/RAVO-VAD-4B
- Licencia del modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Página de descargas del cuantizador: https://hf.tst.eu/model#RAVO-VAD-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
