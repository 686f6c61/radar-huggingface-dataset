# Maites/Qwen3.5-4B-Q4_K_M-GGUF

## Resumen

Maites/Qwen3.5-4B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario Maites. Se trata de una conversión realizada con la herramienta GGUF-my-repo de ggml.ai sobre el modelo base original de Qwen, orientada a su ejecución con llama.cpp y otros runtimes compatibles con GGUF. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada), aunque la model card no detalla la arquitectura interna ni el componente de visión.

El modelo base cuenta con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El repositorio cuantizado ocupa 2,8 GB, lo que corresponde a una cuantización de 4 bits tipo Q4_K_M con calibración imatrix (el archivo se denomina `qwen3.5-4b-q4_k_m-imat.gguf`). Su relevancia radica en que permite desplegar un modelo multimodal de ~4B en hardware de consumo, con una huella de memoria reducida y compatibilidad con el ecosistema llama.cpp.

La ficha del autor es mínima: se limita a indicar el origen del modelo base y los comandos de uso con llama.cpp, sin aportar información sobre arquitectura, datos de entrenamiento, capacidades detalladas ni benchmarks. Por tanto, buena parte de los apartados siguientes se completan con lo que se puede inferir de los metadatos y se marcan explícitamente como "no disponible" los datos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal, pipeline image-text-to-text) |
| Parametros totales | 4.326.350.848 (~4,3 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M con imatrix (GGUF); el repositorio solo incluye esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3.5-4b-q4_k_m-imat.gguf`); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.5-4B en la documentación proporcionada. Los metadatos indican que el pipeline es image-text-to-text, lo que implica un modelo multimodal con codificador de imagen y decodificador de lenguaje, pero no se detallan el tipo de transformer, el mecanismo de atención, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO. Tampoco consta ninguna innovación técnica específica (decodificación especulativa, atención lineal, etc.).

Respecto a esta publicación concreta, se trata de una conversión de formato, no de un reentrenamiento: el autor aplicó la herramienta GGUF-my-repo de ggml.ai para transformar los pesos del modelo base a GGUF con cuantización Q4_K_M y calibración imatrix. No hay información sobre el proceso de calibración ni sobre posibles pérdidas de calidad respecto al modelo original.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" y el pipeline declarado apuntan a un uso de chat multi-turno.
- Entrada multimodal imagen-texto: el pipeline image-text-to-text indica que el modelo base acepta imágenes junto con texto, aunque no se detalla el alcance (descripción, VQA, OCR u otras).
- Razonamiento y generación de código: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no constan en los metadatos).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con llama.cpp en equipos de consumo gracias a su cuantización Q4_K_M de 2,8 GB, lo que permite desplegar un chatbot privado sin conexión a servicios en la nube.
- Descripción de imágenes en local: al tratarse de un modelo image-text-to-text, puede emplearse para generar descripciones o responder preguntas sobre imágenes en entornos con requisitos de privacidad, siempre que el runtime GGUF utilizado soporte la entrada multimodal.
- Prototipado rápido con llama-server: la model card documenta el arranque de un servidor compatible con la API de OpenAI mediante `llama-server`, lo que facilita integrar el modelo en aplicaciones existentes para pruebas de concepto.
- Evaluación de modelos multimodales pequeños: útil para investigadores que quieran comparar el comportamiento de un modelo de ~4B cuantizado frente a alternativas mayores en tareas de visión-lenguaje.
- Procesamiento de documentos con imágenes en pipelines ligeros: para tareas de extracción o resumen de contenido visual en entornos con recursos limitados, sujeto a validación empírica de la calidad.
- Despliegue en portátiles y estaciones de trabajo sin GPU dedicada: el tamaño reducido del archivo permite inferencia en CPU con llama.cpp, adecuado para demos y herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el archivo GGUF Q4_K_M (2,8 GB) más overhead de contexto y caché KV; con contexto de 2048 tokens se mantiene por debajo de 4 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); también tarjetas de datacenter como A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (CLI y servidor), y por extensión los runtimes que consumen GGUF como Ollama o LM Studio; la model card solo documenta llama.cpp. No se menciona compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Maites/Qwen3.5-4B-Q4_K_M-GGUF | ~4,3B | no disponible | GGUF Q4_K_M | Apache 2.0 | Cuantización de Qwen3.5-4B, multimodal |
| Qwen/Qwen3.5-4B (base) | ~4,3B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Qwen3.5-4B | ~4,3B | no disponible | GGUF | Apache 2.0 | No consta en la información disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es mínima y no documenta sesgos, idiomas, contexto máximo ni comportamiento del componente multimodal; cualquier uso en producción requiere evaluación propia.
- Al ser una cuantización Q4_K_M, es esperable cierta degradación de calidad respecto al modelo base en safetensors, aunque no se han publicado mediciones.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay información específica sobre mitigaciones.
- El ejemplo de la model card usa un contexto de 2048 tokens (`-c 2048`), lo que no implica que sea el máximo soportado, pero no se confirma la ventana real.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original enlazada en la model card.
- La conversión fue realizada por un tercero (Maites) y no por el equipo de Qwen; no hay garantías de fidelidad de la cuantización.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maites/Qwen3.5-4B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Herramienta GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
