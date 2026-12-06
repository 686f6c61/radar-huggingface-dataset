# Jeandl/Cathy-AMDEC-12B-v1-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-12B-v1-Q4_K_M-GGUF es la cuantización en formato GGUF del modelo Jeandl/Cathy-AMDEC-12B-v1, un modelo de lenguaje conversacional de 12.247.782.400 parámetros (aproximadamente 12,25 mil millones) publicado por el usuario Jeandl bajo licencia Apache 2.0. Esta versión concreta ha sido generada automáticamente mediante el espacio GGUF-my-repo de ggml.ai, que emplea llama.cpp para convertir los pesos originales en safetensors a un fichero GGUF con cuantización Q4_K_M.

El modelo está etiquetado explícitamente como de idioma francés (`fr`), lo que lo sitúa como una alternativa orientada al ecosistema francófono, y se distribuye con la etiqueta `conversational`, lo que sugiere un ajuste orientado a diálogo. La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B en hardware de consumo gracias a la cuantización de 4 bits, si bien la información pública disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es muy limitada: la model card del repositorio cuantizado remite íntegramente a la del modelo base y no aporta detalles técnicos adicionales.

Conviene subrayar que esta ficha documenta la variante GGUF Q4_K_M, no el modelo base. Cualquier dato sobre entrenamiento, contexto nativo o benchmarks debe contrastarse en el repositorio original Jeandl/Cathy-AMDEC-12B-v1, del que aquí no se dispone de contenido más allá de la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Jeandl/Cathy-AMDEC-12B-v1; la model card no la detalla) |
| Parametros totales | 12.247.782.400 (12,25B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`, pero es solo un valor de ejemplo del servidor, no una especificación del modelo) |
| Tipos de cuantizacion | Q4_K_M (esta variante); el repositorio base podría ofrecer otras, no confirmado |
| Idiomas soportados | francés (`fr`) según los metadatos del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante cuantizada); el modelo base en safetensors |
| Tamano del repositorio | 22,4 GB |
| Libreria declarada | transformers |
| Etiquetas | transformers, gguf, llama-cpp, gguf-my-repo, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Jeandl/Cathy-AMDEC-12B-v1 en la documentación proporcionada. La model card de esta variante GGUF es una plantilla generada automáticamente por el espacio GGUF-my-repo de ggml.ai y no incluye detalles sobre tipo de transformer, atención, número de capas, cabezas o dimensionalidad del estado oculto. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

Lo único verificable a nivel técnico es el proceso de conversión: los pesos originales en safetensors se transformaron a GGUF mediante llama.cpp, aplicando la cuantización Q4_K_M, que combina cuantización de 4 bits con escalas por bloque y mantiene determinadas capas (habitualmente las de atención y las embeddings) en mayor precisión para preservar calidad. El resultado es un fichero de aproximadamente 22,4 GB en el repositorio, coherente con un modelo de 12,25B cuantizado a ~4,5 bits efectivos por parámetro. No hay información sobre innovaciones arquitectónicas adicionales.

## Capacidades

- Generación de texto conversacional en francés, según la etiqueta `conversational` y el idioma declarado.
- Conversación multi-turno: el formato GGUF y la orientación conversacional permiten su uso en asistentes de chat mediante llama.cpp o servidores compatibles.
- Ejecución local en CPU y GPU mediante llama.cpp, gracias a la cuantización Q4_K_M.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al francés según los metadatos; no se confirma soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible (no documentado).

## Casos de uso

- Asistentes conversacionales en francés para atención al cliente: el modelo puede gestionar diálogos multi-turno en francés y desplegarse en servidores llama.cpp con la API compatible, lo que permite integrarlo en un chatbot de soporte sin depender de servicios en la nube.
- Procesamiento de texto local y privado: al ejecutarse con llama.cpp sobre hardware propio, es adecuado para entornos donde los datos no pueden salir de la infraestructura (sector sanitario, legal o administración pública francófona).
- Generación de contenido en francés: redacción de borradores, resúmenes y respuestas en francés para equipos editoriales o de marketing que trabajan en ese idioma.
- Prototipado rápido de aplicaciones LLM: la cuantización Q4_K_M permite probar un modelo de 12B en una estación de trabajo con GPU de consumo, acelerando la validación de ideas antes de escalar a modelos mayores.
- Investigación y experimentación académica: útil para estudiar el comportamiento de modelos de 12B cuantizados en tareas conversacionales en francés, con licencia Apache 2.0 que facilita la reproducción.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al ser un fichero GGUF autocontenido, puede levantarse en contenedores ligeros para validar respuestas del modelo ante cambios en los prompts.
- Despliegue en entornos con recursos limitados: adecuado para edge computing o servidores sin GPU dedicada, donde un modelo de 12B en 4 bits cabe en memoria razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa aproximadamente 22,4 GB en el repositorio, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) para cargarlo, más un margen para el contexto. En la práctica, se recomienda disponer de 24 GB o más.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para carga completa en GPU; A100 40 GB o H100 para mayor holgura y contextos largos.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con 24 GB (RTX 3090, 4090) o mediante descarga parcial de capas en GPU con menos VRAM, usando el reparto CPU/GPU de llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (si se importa el GGUF), y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles. Dependen fuertemente del hardware y del reparto CPU/GPU; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cathy-AMDEC-12B-v1-Q4_K_M-GGUF | 12,25B | no disponible | Apache 2.0 | GGUF | Francés, cuantizado Q4_K_M |
| Mistral-7B-Instruct (referencia) | 7B | 32K (nativo) | Apache 2.0 | safetensors, GGUF | Francés e inglés, ampliamente soportado |
| Llama 3.1 8B Instruct (referencia) | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Multilingüe, requiere aceptar licencia |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo Cathy que permitan una comparación cuantitativa con alternativas. Mistral-7B-Instruct y Llama 3.1 8B se citan como referentes del mismo rango de tamaño con soporte de francés, pero sus cifras de contexto y licencia no son directamente extrapolables al modelo evaluado.

## Limitaciones y advertencias

- Información técnica muy escasa: la model card es una plantilla automática y no documenta arquitectura, contexto, entrenamiento ni alineación; evaluar el modelo en producción requiere pruebas propias.
- Idioma restringido: los metadatos solo declaran francés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: no se documentan técnicas de mitigación (RLHF, DPO) ni evaluaciones de fidelidad; en tareas factuales debe validarse la salida.
- Sesgos: no disponibles; al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza o ideología.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y verificar la licencia del modelo base, que aquí se asume idéntica.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la calidad (matemáticas, código) puede ser preferible una cuantización mayor (Q5, Q6, Q8) o el modelo en safetensors.
- Contexto no confirmado: el valor `-c 2048` del ejemplo de la model card es un parámetro de ejemplo del servidor, no la ventana nativa del modelo; no debe asumirse como especificación.
- Fecha de creación futura en los metadatos (2026-12-01): conviene verificar la procedencia y vigencia del repositorio antes de confiar en él para producción.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v1-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v1
- Espacio GGUF-my-repo de ggml.ai: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
