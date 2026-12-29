# meetara-lab/meetara-qwen3.5-4b-gguf

## Resumen

meeTARA Qwen3.5-4B GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario meetara-lab y orientada a inferencia local y offline con llama.cpp, Ollama y runtimes compatibles. Se distribuye bajo licencia Apache 2.0 y su tamaño de repositorio es de 3,4 GB, con un fichero principal cuantizado en Q4_K_M de 2,52 GiB y un proyector multimodal adicional de 0,63 GiB.

El principal rasgo diferencial del repositorio es que el autor ha incrustado en la plantilla de chat del GGUF una capa de detección de dominio, emoción e intención descrita como un sistema de 20 capas, así como etiquetas de seguridad y respuesta estructurada. Según la model card, esto permite obtener un asistente conversacional sin código backend adicional, aunque el propio autor advierte de que las ventajas dependen de que el runtime procese correctamente la plantilla Jinja incrustada.

Resulta relevante para equipos que quieren desplegar un asistente conversacional con rasgos de inteligencia emocional en entornos sin conectividad, con hardware limitado y con soporte opcional de visión mediante el fichero mmproj. El modelo base declara aproximadamente 4.205 millones de parámetros en los metadatos del Hub y capacidades de contexto largo y multimodalidad según su model card, sin valores numéricos concretos publicados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según model card del upstream: "Qwen3.5 (4B parameters, base-tuned)") |
| Parametros totales | 4.205.751.296 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "long context" sin cifra; el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M publicado (único fichero de pesos); el resto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye fichero mmproj para visión: meetara-vl-qwen3.5-4b.gguf (0,63 GiB) |

Metadatos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | meetara-lab/meetara-qwen3.5-4b-gguf |
| Modelo base | Qwen/Qwen3.5-4B (relación: cuantizado) |
| Librería | llama.cpp |
| Pipeline | text-generation |
| Tamaño del repositorio | 3,4 GB |
| Descargas | 322 |
| Likes | 0 |
| Fecha de creación | 2026-03-07 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M del modelo base Qwen/Qwen3.5-4B, por lo que hereda la arquitectura del transformer Qwen3.5 y sus aproximadamente 4.205 millones de parámetros. La model card del repositorio lo describe como "base-tuned" y menciona soporte de contexto largo y multimodalidad (entrada de imagen y texto) en el modelo upstream, pero no publica detalles de la composición del dataset, número de tokens de entrenamiento, ni métodos de alineación como RLHF o DPO. Tampoco documenta el proceso exacto de conversión a GGUF ni los checksums, indicando explícitamente que el autor debe verificarlos antes de reproducir la build.

La aportación propia del autor se concentra en la plantilla de chat incrustada en el GGUF, que contiene un sistema descrito como "20 capas de inteligencia" para detección de dominio, emoción, intención y contexto, junto con patrones de rechazo por seguridad, desambiguación contextual, n-gramas (bigramas y trigramas) y clústeres semánticos. Para visión, el repositorio incluye un proyector multimodal (mmproj) que traduce las características extraídas por el codificador de visión a vectores de tokens que consume el modelo de texto; el proyector no es un modelo de lenguaje y debe cargarse simultáneamente con el GGUF de texto.

## Capacidades

- Generación de texto conversacional y razonamiento general, conforme a las capacidades declaradas del modelo base Qwen3.5.
- Respuesta conversacional con inteligencia emocional: la plantilla incrustada incluye detección de emoción e intención.
- Respuestas estructuradas: la model card cita la etiqueta structured-responses como capacidad intencional.
- Detección de dominio y desambiguación contextual mediante las capas de la plantilla de chat (patrones de rechazo, n-gramas, clústeres semánticos).
- Capacidad multimodal de imagen a texto mediante el fichero meetara-vl-qwen3.5-4b.gguf (mmproj), con llama-mtmd-cli o llama-server.
- Contexto largo del modelo base (declarado en la model card sin cifra concreta).
- Soporte de plantilla de chat Jinja incrustada en el GGUF, habilitada con la opción --jinja en llama-server.
- Compatibilidad con la API OpenAI a través de llama-server y con Ollama.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local sin conexión: desplegable con Ollama o llama-server en portátiles y estaciones de trabajo sin GPU dedicada, usando el GGUF Q4_K_M de 2,52 GiB para conversaciones multi-turno en entornos aislados de red.
- Aplicación de acompañamiento emocional o apoyo conversacional: la plantilla de chat incrustada realiza detección de emoción e intención, lo que permite ajustar respuestas empáticas sin construir una capa de preprocesado en backend.
- Atención al cliente automatizada en un entorno on-premise: integración con la API OpenAI-compatible de llama-server y respuestas estructuradas para equipos que necesitan procesar datos sensibles sin salida a la nube.
- Accesibilidad basada en visión: uso del proyector mmproj con llama-mtmd-cli para describir imágenes en local (por ejemplo, transcripción descriptiva de escenas para usuarios con discapacidad visual) sin depender de APIs externas.
- Prototipado de asistentes con detección de dominio: las 20 capas de la plantilla, que incluyen patrones de rechazo y desambiguación, sirven para validar flujos de clasificación de intención y filtrado de peticiones dañinas antes de invertir en modelos mayores.
- Investigación sobre cuantización y comportamiento de modelos de 4B: comparación de salidas Q4_K_M frente al modelo original Qwen/Qwen3.5-4B para medir deriva de calidad en tareas conversacionales y de clasificación de dominio.
- Evaluación de asistentes estructurados en entornos offline-first: el repositorio se orienta explícitamente a inferencia local y a respuestas estructuradas, útil para laboratorios que necesitan reproducir experimentos sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 2,52 GiB en disco; la model card indica explícitamente que el tamaño de fichero no es el requisito de memoria y que este no se ha medido. Como referencia de partida, cabe esperar un consumo en torno a los 3-4 GB de memoria de inferencia con contexto moderado (por ejemplo, 4096 tokens), pero no hay medición publicada.
- Proyector multimodal: 0,63 GiB adicionales en disco; su consumo en memoria no está medido.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el modelo puede ejecutarse en GPUs de consumo con al menos 4-6 GB de VRAM; la model card no ofrece una lista de hardware validado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores, al tratarse de un cuantizado Q4_K_M de unos 2,5 GiB; no obstante, no hay validación publicada en esta información.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3.5-4b-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja --port 8080`), llama-cpp-python y llama-mtmd-cli para imagen+texto con el mmproj.
- Latencia y throughput: no disponibles.
- Versiones de runtime: la model card exige versiones recientes de Ollama, llama.cpp y llama-cpp-python que soporten la arquitectura y la plantilla incrustada; para visión requiere una build de llama.cpp de mediados de 2025 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-lab/meetara-qwen3.5-4b-gguf | 4.205.751.296 (metadatos) | "long context" (sin cifra) | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 322 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4.205.751.296 (según metadatos del repo cuantizado) | sin cifra en la información disponible | safetensors (no confirmado en esta ficha) | no disponible en la información | Hugging Face |
| Otros GGUF de Qwen3.5-4B | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada para establecer diferencias de calidad entre este GGUF y el modelo base u otras cuantizaciones.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede alterar la calidad de las salidas; el autor advierte explícitamente de que las respuestas pueden ser inexactas y no deben sustituir el consejo de profesionales cualificados.
- El procedimiento exacto de conversión, la revisión del modelo fuente y los checksums no están documentados en el repositorio; deben verificarse antes de reproducir la build.
- Las 20 capas de "inteligencia" dependen de que el runtime respete la plantilla de chat incrustada; el propio autor indica que la compatibilidad del runtime puede variar.
- No se publican datos de idiomas soportados, por lo que no se puede garantizar la calidad en castellano u otros idiomas.
- No hay benchmarks publicados que permitan cuantificar la deriva respecto al Qwen3.5-4B original.
- Riesgo de alucinación: como cualquier modelo de 4B cuantizado, puede generar contenido incorrecto o inventado; la evaluación de seguridad y calidad debe hacerse antes de producción.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a los términos y limitaciones del modelo base Qwen/Qwen3.5-4B.
- El proyector multimodal no es un modelo de lenguaje independiente y requiere cargarse junto al GGUF de texto; la build de llama.cpp debe ser de mediados de 2025 o posterior para `llama-mtmd-cli`.
- El repositorio tiene 0 likes y 322 descargas; el ecosistema de validación es reducido, por lo que conviene probarlo en el hardware y flujos reales antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de código) en la información proporcionada.
