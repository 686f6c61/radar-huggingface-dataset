# balllvin/LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU

## Resumen

LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU es una exportación a formato ONNX del modelo multimodal LFM3-Omni-2B, publicada por el usuario balllvin y optimizada para ejecución en navegador mediante WebGPU a través de onnxruntime-web. El modelo base es una variante "abliterated" (con las direcciones de rechazo eliminadas mediante técnicas de abliteración) y afinada con el dataset NousResearch/arete-data-pairs, partiendo a su vez de una cuantización NVFP4 en MLX. El resultado es un modelo de 2.000 millones de parámetros que acepta entradas de imagen y texto y genera texto, empaquetado en cuantización q4f16 para reducir el peso a 1,6 GB.

La relevancia de esta ficha radica en su orientación práctica: no se trata de un modelo de frontera, sino de una pieza de infraestructura para desplegar inferencia multimodal directamente en el cliente (navegador), sin servidor. Esto lo hace interesante para demos interactivas, aplicaciones web con privacidad por diseño y prototipado rápido. La licencia LFM1.0 y el acceso restringido (gated) condicionan su uso comercial.

La información disponible procede exclusivamente de los metadatos de Hugging Face; no se han publicado detalles sobre arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni, familia Liquid AI; detalles internos no disponibles) |
| Parametros totales | 2B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (ONNX); el modelo base intermedio es NVFP4 (MLX) |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | LFM1.0 (license:other) |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web, WebGPU) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LFM3-Omni-2B en la información proporcionada. Por la nomenclatura de la familia LFM (Liquid Foundation Models) y el pipeline `image-text-to-text`, se trata de un modelo multimodal que procesa imagen y texto para generar texto. El tag `custom_code` indica que la exportación ONNX requiere código personalizado para su carga y ejecución, probablemente por operadores no estándar o por el pipeline multimodal.

El proceso de construcción tiene tres etapas identificables a partir de los metadatos: (1) el modelo original LFM3-Omni-2B; (2) una variante "abliterated" afinada con NousResearch/arete-data-pairs y cuantizada en NVFP4 para MLX (balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX); y (3) la exportación final a ONNX con cuantización q4f16 para WebGPU. No se especifican el número de tokens de entrenamiento, la composición del dataset Arete ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imagen combinada con texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales.
- Ejecución en navegador mediante WebGPU y onnxruntime-web, sin backend servidor.
- Comportamiento "abliterated": se han eliminado las direcciones de rechazo del modelo base, lo que reduce las negativas automáticas a peticiones (con las implicaciones éticas que ello conlleva).
- Afinamiento con datos de estilo Arete (dataset NousResearch/arete-data-pairs), orientado presumiblemente a respuestas más directas y con menor filtro.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el tag `en`.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Demos interactivas en navegador: al ejecutarse con WebGPU y onnxruntime-web, permite publicar una demo de chat multimodal en una página web estática sin coste de servidor GPU; adecuado para portafolios, pruebas de concepto y validación de UX antes de invertir en infraestructura.
- Procesamiento de imágenes con privacidad por diseño: el modelo corre en el cliente, de modo que las imágenes del usuario nunca salen de su dispositivo; útil para aplicaciones de accesibilidad (describir imágenes a personas con discapacidad visual) o para clasificar documentos sensibles.
- Asistentes embebidos en aplicaciones web de escritorio: integración en editores, herramientas de notas o CRM que necesitan describir capturas o responder preguntas sobre contenido visual sin depender de una API externa.
- Prototipado de pipelines multimodales: sirve como banco de pruebas para validar prompts, flujos de imagen-texto y latencia percibida antes de migrar a un modelo mayor en servidor.
- Educación y experimentación: al ser un modelo de 2B en 1,6 GB, es manejable para talleres y cursos sobre cuantización, exportación ONNX y despliegue en navegador.
- Investigación sobre abliteración y alineación: permite estudiar el comportamiento de un modelo con las direcciones de rechazo eliminadas en un entorno controlado y reproducible, comparándolo con el modelo base no modificado.
- Filtrado y moderación de contenido visual en el cliente: puede preclasificar imágenes antes de enviarlas a un servicio remoto, reduciendo tráfico y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,6 GB en q4f16; la inferencia en navegador requiere cargar los pesos en memoria de la GPU vía WebGPU, por lo que se necesita al menos ~2 GB de memoria gráfica disponible para el contexto de WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (Chrome/Edge recientes). En el ámbito de servidor, GPU con soporte ONNX Runtime (A100, H100, L4, RTX 4090) si se ejecuta fuera del navegador.
- Compatibilidad con GPU de consumo: sí, previsiblemente en GPUs integradas y dedicadas modernas (Intel Iris Xe, AMD Radeon, NVIDIA GTX 16xx/RTX 20xx en adelante) siempre que el navegador exponga WebGPU; el límite práctico lo marca la memoria gráfica y los límites de buffer de WebGPU.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo principal), ONNX Runtime nativo (CPU/GPU), y potencialmente conversión a otros runtimes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan directamente este formato.
- Latencia y throughput: no disponibles en la información proporcionada. En navegador, la latencia dependerá fuertemente de la GPU del cliente y del tamaño de la imagen de entrada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU | 2B | no disponible | sí (imagen-texto) | LFM1.0 (gated) | sí (WebGPU/ONNX) |
| LFM3-Omni-2B (base, Liquid AI) | 2B | no disponible | sí | LFM1.0 | no (formato original) |
| Qwen2-VL-2B | 2B | 32k (según documentación pública del modelo) | sí | Apache 2.0 | no de forma nativa |
| SmolVLM-2B | 2B | 8k (según documentación pública del modelo) | sí | Apache 2.0 | parcialmente vía WebLLM/Transformers.js |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general de esos modelos, no de la información proporcionada para esta ficha; verifíquense antes de usarlos en producción.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia LFM1.0: no es una licencia de código abierto estándar; revisar los términos antes de cualquier uso comercial, especialmente en lo relativo a redistribución y a la cláusula de marca.
- Modelo abliterated: la eliminación de las direcciones de rechazo reduce la capacidad del modelo de negarse a peticiones dañinas; no es adecuado para despliegues públicos sin capas adicionales de moderación.
- Afinamiento con datos Arete: el dataset NousResearch/arete-data-pairs puede introducir un sesgo de estilo (respuestas más directas y con menor matización); validar el tono en el caso de uso concreto.
- Idioma: el tag `en` sugiere que el modelo está orientado al inglés; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- Alucinación: como todo modelo de 2B, la tasa de alucinación en tareas factuales y de razonamiento es alta; no usar como fuente de verdad sin verificación.
- Formato ONNX con `custom_code`: requiere cargar código personalizado del repositorio; auditar ese código antes de ejecutarlo en un entorno de producción o en el navegador de usuarios.
- Compatibilidad WebGPU: el soporte varía entre navegadores y versiones; probar en el parque de dispositivos objetivo.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas; cualquier decisión de adopción debería basarse en una evaluación propia.
- Fecha de creación futura (2026): verificar la vigencia de los enlaces y del modelo base antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-ONNX-WebGPU
- Modelo base intermedio (NVFP4 MLX): https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX
- Dataset de afinamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU: https://developer.chrome.com/docs/web-platform/webgpu
- Licencia LFM1.0: no disponible en la información proporcionada (consultar la model card del repositorio)
