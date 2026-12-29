# meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf

## Resumen

meetara-qwen2.5-1.5b-instruct-gguf es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por meetara-lab y pensada para su uso como motor de un asistente conversacional empático denominado meeTARA. El peso es una cuantización Q4_K_M de un transformer Qwen2.5 de 1.543.714.304 parámetros, con instruct-tuning heredado del modelo base y reproducido para ejecutarse en llama.cpp, Ollama y cualquier runtime compatible con GGUF. Su propósito es la inferencia local y offline: el asistente funciona sin backend adicional, con una plantilla de chat embebida en el propio archivo cuantizado.

La singularidad del repositorio no está en el entrenamiento —no se ha realizado ninguno sobre esta versión—, sino en la plantilla de chat que el autor describe como un sistema de detección en 20 capas: detección de peticiones dañinas, patrones contextuales de varias palabras, n-gramas, clústeres semánticos, señales de intención, mezcla de emociones, detección de tono y tipo de pregunta, ajuste de longitud de respuesta, puntuación ponderada de dominio, memoria conversacional, avisos de seguridad, calibración de persona y detección de idioma. Toda esa lógica reside en la plantilla Jinja incluida en el GGUF y se activa en el servidor o runtime que la procese.

Es relevante ahora para desarrolladores que despliegan asistentes conversacionales en local: el archivo cuantizado ocupa 0,92 GiB, lo que permite ejecutar un modelo conversacional instruct-tuned de la familia Qwen2.5 en portátiles y equipos sin GPU dedicada, con comportamiento conversacional estructurado sin escribir código de backend.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only), instruct-tuned |
| Parámetros totales | 1.543.714.304 (según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de Python usa `n_ctx=4096` (la ventana nativa del modelo base no se documenta en este repositorio) |
| Tipos de cuantización | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponibles en los metadatos del Hub; la plantilla incluye una capa de detección de idioma no inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también compatible con `llama.cpp`, `llama-cpp-python` y Ollama) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5 mil millones de parámetros con instruct-tuning y plantilla de chat propia; sobre él no se ha realizado ningún entrenamiento adicional en este repositorio, que es una cuantización pura con relación declarada `base_model_relation: quantized`. La cuantización aplicada es Q4_K_M, con archivo `meetara-qwen2.5-1.5b-instruct-Q4_K_M.gguf` de 0,92 GiB.

La diferencia técnica respecto al modelo base es la plantilla de chat embebida en el GGUF, que el autor describe como un sistema de 20 capas: patrones de rechazo para peticiones dañinas, patrones contextuales de varias palabras, n-gramas, clústeres semánticos, patrones de entidad, señales de intención, mezcla de emociones, detección de tono, tipo de pregunta, control de longitud de respuesta, puntuación ponderada de dominio, selección por puntuación, memoria conversacional, avisos de seguridad automáticos en dominios de salud, legal y crisis, saludos y cierres naturales, respuestas estructuradas, calibración de persona (principiante, intermedio, experto), detección de idioma, puntuación de confianza y palabras clave negativas que penalizan falsos positivos entre dominios. El proceso ocurre dentro de la plantilla Jinja y requiere un runtime que la soporte (por ejemplo `llama-server --jinja`). No se documentan en la ficha números de tokens de entrenamiento, composición del dataset ni técnicas de alineación más allá del instruct-tuning heredado de Qwen2.5-1.5B-Instruct.

## Capacidades

- Generación de texto conversacional en formato instruct, con plantilla de chat embebida en el GGUF.
- Razonamiento de propósito general, matemáticas y código heredados del modelo base Qwen2.5-1.5B-Instruct.
- Detección de intención del usuario (aprender, arreglar, decidir, crear, validar) como guía para el formato de la respuesta.
- Adaptación de tono al estilo del usuario (casual, formal, técnico).
- Adaptación del nivel de detalle y de la persona (principiante, intermedio, experto).
- Gestión de conversaciones multi-turno con seguimiento de profundidad y cambio de dominio en la plantilla de chat.
- Respuestas estructuradas cuya estructura varía según el tipo de pregunta (sí/no, cómo se hace, comparación).
- Inserción automática de avisos en dominios sensibles: salud, legal y situaciones de crisis.
- Detección de peticiones dañinas y rechazo mediante patrones de seguridad en la capa 1.
- Detección de señales de idioma no inglés y respuesta en el idioma del usuario según la capa 18 de la plantilla.
- Ejecución local y offline sin backend adicional; servidor compatible con `endpoints_compatible` para exposición vía API.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Asistente personal offline en portátil: el archivo Q4_K_M de 0,92 GiB se carga en `llama-cpp-python` con `n_ctx=4096` y atiende conversaciones multi-turno sin conexión, aprovechando la memoria conversacional de la capa 13 de la plantilla.
- Atención al cliente con enrutado por dominio: la puntuación ponderada de la capa 11 y la selección por puntuación de la capa 12 permiten clasificar la consulta y adaptar la estructura de la respuesta (pasos, comparación o sí/no) sin código de backend.
- Triaje conversacional con avisos de seguridad: en consultas de salud, legales o de crisis, la capa 14 añade disclaimers automáticos, lo que reduce el riesgo de que el modelo responda sin advertencias en dominios regulados.
- Asistente educativo multinivel: la calibración de persona de la capa 17 ajusta el vocabulario y la profundidad entre principiante, intermedio y experto, útil en plataformas de formación para estudiantes heterogéneos.
- Chatbot de soporte para desarrolladores: las capas 2 y 3 (patrones contextuales y n-gramas) desambiguan términos como código Python frente a serpiente, lo que reduce respuestas fuera de dominio en consultas técnicas ambiguas.
- Demo y prototipado de asistentes empáticos: la mezcla de emociones de la capa 7 y la detección de tono de la capa 8 permiten construir prototipos de conversación con espejo de estilo en estaciones de trabajo sin GPU.
- Evaluación de plantillas de chat en investigación: al estar toda la lógica en la plantilla Jinja, el modelo sirve como banco de pruebas reproducible para comparar comportamiento conversacional frente al Qwen2.5-1.5B-Instruct original bajo baja cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del único GGUF publicado: 0,92 GiB (`meetara-qwen2.5-1.5b-instruct-Q4_K_M.gguf`). La ficha advierte expresamente de que el tamaño del archivo no es el consumo de memoria: el runtime, la longitud de contexto, el proyector y el offload a GPU lo modifican.
- Memoria mínima RAM/VRAM: no medida por el autor ("Not measured").
- GPU: cabe en GPU de consumo; con 0,92 GiB de pesos en Q4_K_M y una ventana moderada, cualquier GPU con 4 GB o más de VRAM puede cargar el modelo completo, incluidas RTX 3060, RTX 4060 y RTX 4090. GPU de datacenter (A100, H100, L40S) son innecesarias y quedan sobredimensionadas.
- Solo CPU: viable con llama.cpp y Ollama por el pequeño tamaño de los pesos; el rendimiento depende del número de hilos y de la longitud de contexto.
- Despliegue: llama.cpp (`llama-server --jinja`), `llama-cpp-python`, Ollama (`ollama run hf.co/meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf:Q4_K_M`). No se documentan pesos para vLLM o TGI en este repositorio al ser GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Se recomienda usar versiones recientes de Ollama, llama.cpp y `llama-cpp-python` que soporten la arquitectura y la plantilla de chat embebida; el soporte de esta última depende de la versión del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meetara-qwen2.5-1.5b-instruct-gguf | 1.543.714.304 | 4096 en el ejemplo de uso; nativo no documentado | GGUF Q4_K_M | Apache-2.0 | Plantilla de chat con 20 capas de detección; publicado 2026-01-07; 242 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | No disponible en esta consulta | safetensors (modelo base) | Apache-2.0 | Modelo upstream sin la plantilla de detección; requiere cuantizar para local |
| Qwen2.5-0.5B-Instruct (GGUF) | 0,5 B aprox. | No disponible en esta consulta | GGUF | Apache-2.0 | Alternativa más ligera de la misma familia, menor capacidad de razonamiento y código |
| Llama 3.2 1B Instruct (GGUF) | 1,2 B aprox. | 128k declarado por el fabricante | GGUF | Llama 3.2 Community License | Mayor ventana de contexto, pero licencia comunitaria con restricciones para uso comercial |

Los datos de terceros que no se se hayan detallado en la información proporcionada deben verificarse en sus fichas correspondientes; no se dispone aquí de comparativas de rendimiento numéricas.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede alterar la calidad de las respuestas respecto al modelo base; hay que validar calidad y seguridad antes de usar el modelo en producción.
- Las respuestas pueden ser inexactas y no sustituyen asesoramiento profesional cualificado; el propio autor lo advierte.
- No se documentan los datos del conjunto de entrenamiento del modelo base, por lo que los sesgos potenciales no están caracterizados en la información disponible.
- Riesgo de alucinación propio de un modelo de 1,5 mil millones de parámetros; no se publican evaluaciones de fidelidad de la ficha.
- La ventana de contexto nativa no está documentada; el ejemplo de uso fija `n_ctx=4096` y no conviene superarlo sin verificar el comportamiento de la plantilla.
- El comportamiento de las 20 capas depende de que el runtime procese correctamente la plantilla Jinja embebida; Ollama y llama.cpp recientes la soportan, pero versiones antiguas pueden ignorarla y degradar el comportamiento al de una plantilla estándar.
- Licencia Apache-2.0 en este repositorio, pero conviene verificar los términos y limitaciones del modelo upstream Qwen/Qwen2.5-1.5B-Instruct antes de uso comercial.
- No se documentan la revisión exacta de origen, los comandos de conversión ni las sumas de comprobación del GGUF; hay que verificarlos antes de reproducir la compilación.
- Repositorio con 0 likes y 242 descargas: no hay evidencia pública de validación comunitaria de los resultados de la plantilla de 20 capas.
- El sistema de rechazo por patrones (capa 1) es heurístico y puede producir falsos positivos o falsos negativos; no debe ser la única capa de seguridad en producción.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Prueba rápida con Ollama: `ollama run hf.co/meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf:Q4_K_M`
- Servidor con plantilla Jinja: `llama-server -hf meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf:Q4_K_M --jinja --port 8080`
- Descarga para Python: `hf download meetara-lab/meetara-qwen2.5-1.5b-instruct-gguf --include "meetara-qwen2.5-1.5b-instruct-Q4_K_M.gguf" --local-dir .`
