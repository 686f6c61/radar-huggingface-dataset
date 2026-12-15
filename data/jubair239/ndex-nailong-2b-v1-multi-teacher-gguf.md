# jubair239/ndex-Nailong-2B-V1-multi-teacher-gguf

## Resumen

ndex-Nailong-2B-V1-multi-teacher-gguf es una conversión al formato GGUF de un modelo de lenguaje y visión (vision-language model) de aproximadamente 2B parámetros, publicada por el usuario jubair239 en Hugging Face. El nombre sugiere un modelo base de la familia Nailong-2B, entrenado con una estrategia de "multi-teacher" (destilación desde varios modelos profesores), y la etiqueta `qwen3_5` apunta a una arquitectura derivada de Qwen 3.5. La conversión a GGUF se realizó con Unsloth y está pensada para su uso con llama.cpp.

El modelo se distribuye únicamente en cuantizaciones GGUF (desde BF16 hasta Q3_K_M), lo que facilita su despliegue en entornos locales y con recursos limitados. El repositorio ocupa 9,0 GB e incluye el proyector multimodal `mmproj`, lo que confirma que el modelo acepta entradas de imagen además de texto. Se trata de una publicación reciente (diciembre de 2026) sin descargas ni likes registrados, y sin model card detallada más allá de las instrucciones de uso con llama.cpp.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay licencia declarada, ni idiomas, ni datos de entrenamiento, ni benchmarks. Aun así, se documenta todo lo disponible para que desarrolladores e investigadores puedan evaluar rápidamente si el modelo encaja en sus necesidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (etiqueta `qwen3_5`), multimodal con proyector `mmproj` |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (proyector), F16, Q3_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF `mmproj` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un vision-language model con arquitectura basada en Qwen 3.5, según la etiqueta `qwen3_5` del repositorio. El sufijo "multi-teacher" del nombre sugiere que el entrenamiento empleó destilación desde múltiples modelos profesores, aunque no se publican detalles sobre el número de profesores, los datos utilizados ni el proceso de alineación (RLHF, DPO u otros).

El repositorio incluye un archivo `Index-Nailong-2B.BF16-mmproj.gguf` que actúa como proyector multimodal, lo que permite procesar imágenes junto con texto mediante `llama-mtmd-cli`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, innovaciones técnicas como decodificación especulativa o atención lineal, ni sobre el proceso de conversión más allá de que se realizó con Unsloth.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational`.
- Procesamiento de imágenes (vision-language model) mediante el proyector `mmproj`.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo `llama-cli` y `llama-mtmd-cli`.
- Soporte de plantillas de chat con la opción `--jinja`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con `llama-cli --jinja` en equipos de consumo gracias a sus cuantizaciones Q3_K_M y Q5_K_M, lo que permite desplegar un chatbot de ~2B parámetros sin GPU dedicada.
- Descripción y análisis de imágenes: mediante `llama-mtmd-cli` y el proyector `mmproj`, se puede usar para generar descripciones automáticas de imágenes o responder preguntas sobre contenido visual en aplicaciones de accesibilidad.
- Prototipado rápido de pipelines multimodales: al estar en GGUF, se integra fácilmente en scripts de llama.cpp para experimentar con entrada de imagen y texto antes de pasar a modelos mayores.
- Evaluación de modelos destilados multi-teacher: investigadores pueden comparar el rendimiento de este modelo frente a su modelo base Qwen 3.5 y a otros destilados de 2B para estudiar el efecto de la destilación multi-profesor.
- Despliegue en entornos con restricciones de memoria: con Q3_K_M el modelo ocupa una fracción del repositorio de 9 GB, lo que permite ejecutarlo en dispositivos con 4-6 GB de RAM o VRAM.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de infraestructuras de inferencia compatibles con la API de llama.cpp para aplicaciones web ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para un modelo de ~1,88B parámetros, Q3_K_M requiere aproximadamente 1,5-2 GB, Q5_K_M unos 2-2,5 GB, Q8_0 unos 2,5-3 GB y F16 unos 4 GB, más el proyector multimodal.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM debería ser suficiente en cuantizaciones bajas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), llama-cpp y, por la etiqueta `endpoints_compatible`, servidores compatibles con la API de llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ndex-Nailong-2B-V1-multi-teacher-gguf | ~1,88B | no disponible | Sí (mmproj) | no disponible | GGUF en Hugging Face |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos destilados multi-teacher de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas; los datos de modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial está permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- No hay benchmarks publicados, por lo que no se puede evaluar su calidad frente a modelos similares.
- Al ser un modelo de ~2B parámetros, es previsible una mayor tasa de alucinación y menor capacidad de razonamiento que modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- La longitud de contexto no está documentada, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- El uso de cuantizaciones Q3_K_M puede degradar la calidad de salida respecto a F16/Q8_0; no se han publicado evaluaciones comparativas entre cuantizaciones.
- La conversión a GGUF se realizó con Unsloth y no se detalla el proceso de validación del proyector multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jubair239/ndex-Nailong-2B-V1-multi-teacher-gguf
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
