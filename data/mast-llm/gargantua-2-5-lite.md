# Mast-LLM/Gargantua-2.5-Lite

## Resumen
Gargantua-2.5-Lite es un modelo de lenguaje afinado por Mast-LLM, empresa brasileña de ingeniería e inteligencia artificial, a partir de Gemma 4 E2B (la variante instruct de Google distribuida por Unsloth). Forma parte del asistente open source openTARS y está diseñado específicamente para ejecutarse en local en ordenadores sin tarjeta gráfica dedicada, con un contrato fijo de 19 herramientas que le permite abrir programas, escribir texto, buscar en la web y ejecutar comandos, además de leer imágenes.

El modelo se distribuye en formato GGUF cuantizado Q4_K_M (3,4 GB) junto con un proyector multimodal F16 (0,99 GB) para imagen y audio, y se ejecuta con llama.cpp (build b12032 probado) u Ollama. Los pesos reales declarados en safetensors suman 4.628.569.635 parámetros, lo que lo sitúa en la categoría de modelos pequeños orientados a agentes locales. Su relevancia actual radica en que demuestra que un modelo de menos de 5.000 millones de parámetros, cuantizado a 4 bits, puede gestionar flujos de tool calling y tareas cotidianas en hardware de consumo muy limitado.

La licencia es Apache-2.0 y los idiomas declarados son portugués e inglés. El autor publica resultados de sus propias suites de prueba (no benchmarks públicos) medidos en una RTX 3050 de 6 GB y en CPU, lo que permite evaluar su comportamiento real en el escenario para el que fue construido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B) con proyector de visión y audio |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor recomendado en el comando de llama-server; no se especifica el máximo nativo) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); proyector mmproj en F16 |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 7,8 GB |

## Arquitectura y entrenamiento
El modelo parte de Gemma 4 E2B, un transformer multimodal de Google con capacidad de procesar texto, imagen y audio mediante un proyector separado. Mast-LLM realizó un fine-tuning sobre datos propios de tool-use y acciones de texto, manteniendo el mismo contrato de 19 herramientas que las versiones anteriores de la familia Gargantua. El entrenamiento se hizo en una sola época sobre Google Colab.

El autor documenta un experimento con una segunda época (medida el 13 de noviembre de 2026) que no mejoró los resultados en acciones de texto ni en tareas, y que además aumentó las respuestas inventadas de 4 a 11 sobre 48 preguntas, por lo que el repositorio conserva la versión de la primera época. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La decodificación recomendada es temperature 0.4, top_p 0.95 y top_k 64, y la aplicación openTARS envía `think=false` para este modelo.

## Capacidades
- Generación de texto y reescritura, resumen, traducción y respuesta sobre el texto proporcionado.
- Resistencia a instrucciones ocultas dentro del texto de entrada (evaluada en la suite de acciones de texto).
- Tool calling con un contrato fijo de 19 herramientas: abrir programas, escribir, buscar en la web y ejecutar comandos.
- Ejecución de tareas de varios pasos dentro del asistente openTARS (prueba portable de 48 tareas cotidianas superada al completo).
- Lectura y descripción de imágenes mediante el proyector multimodal.
- Entrada de audio a través del proyector, marcada como experimental en llama.cpp.
- Capacidades multilingües limitadas a portugués e inglés.
- Compatible con endpoints (tag `endpoints_compatible`) y con el modo conversacional.

## Casos de uso
- Asistente de escritorio local sin GPU: el modelo se ejecuta en CPU con 5,6 GB de RAM y responde en 0,7 s a una respuesta corta, lo que permite integrarlo en equipos de oficina sin tarjeta gráfica.
- Automatización de tareas del sistema: con las 19 herramientas puede abrir programas y ejecutar comandos, adecuado para scripts de productividad personal supervisados.
- Búsqueda web asistida: el tool calling le permite decidir cuándo lanzar una búsqueda y resumir los resultados, útil en asistentes de investigación ligera.
- Descripción de imágenes en local: con el proyector F16 responde sobre una imagen en 1,8 s en CPU, válido para accesibilidad o catalogación básica de imágenes.
- Procesamiento de textos largos moderados: con 8192 tokens de contexto puede resumir o reescribir documentos y responder preguntas sobre ellos, con 7,8 s para un prompt de 1200 tokens en CPU.
- Asistente conversacional en portugués e inglés: adecuado para atención al usuario en esos dos idiomas con despliegue en Ollama o llama.cpp.
- Prototipado de agentes con tool calling: sirve como banco de pruebas económico para pipelines de agentes antes de escalar a modelos mayores, dado su bajo coste de inferencia.

## Benchmarks y rendimiento
El autor publica resultados de sus propias suites (no benchmarks públicos), medidos el 10 de noviembre de 2026 en una RTX 3050 de 6 GB con la aplicación openTARS y sus atajos desactivados.

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar sobre el texto, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erróneas en 48 preguntas (modelo solo / dentro de la app) | 4 / 6 |
| Elección de herramienta (21 casos) | 18/21 en prueba directa, 0,6 s por petición en GPU |
| Prueba portable openTARS (48 tareas cotidianas) | 48/48 |
| Prueba openTARS de 80 tareas | 70/80 |

Rendimiento en CPU (llama.cpp b12032, 16 hilos, una medición por caso): 0,7 s para respuesta corta, 1,8 s para responder sobre una imagen, 7,8 s para un prompt de 1200 tokens y 5,6 GB de RAM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo Q4_K_M ocupa 3,4 GB y el proyector 0,99 GB; en GPU cabe holgadamente en 6 GB.
- GPU recomendadas: RTX 3050 de 6 GB (probada por el autor); cualquier GPU con 6 GB o más es suficiente.
- CPU: funciona sin GPU con 5,6 GB de RAM y 16 hilos, según las mediciones del autor.
- Cabe en GPU de consumo: sí, en RTX 3050, RTX 3060, RTX 4060 y superiores.
- Despliegue: llama.cpp (`llama-server`, build b12032 probado) y Ollama (`ProjectOpenTARS/Gargantua-2.5:lite`).
- Latencia: 0,6 s por petición de tool calling en GPU; en CPU, 0,7 s para respuesta corta y 7,8 s para prompt de 1200 tokens. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gargantua-2.5-Lite | 4.628.569.635 | 8192 (recomendado) | pt, en | Apache-2.0 | GGUF |
| Gemma 4 E2B (base) | no disponible | no disponible | no disponible | Apache-2.0 | safetensors y derivados |
| Gargantua 2.5 (modelo mayor de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks públicos que permitan comparar el rendimiento con alternativas de la misma categoría. El modelo base Gemma 4 E2B es la referencia directa, pero la información proporcionada no incluye sus especificaciones completas.

## Limitaciones y advertencias
- No puede señalar elementos de interfaz por posición: 0 de 40 en la prueba de pantalla del autor, porque no fue entrenado con capturas de pantalla.
- El audio está marcado como experimental en llama.cpp; para voz, la app openTARS recurre a Gargantua 2.5 o a Whisper como respaldo.
- Fallan 4 de 80 tareas de editor de texto y 4 de 80 tareas de "mirar este archivo de imagen" en la prueba del autor.
- En la prueba directa de elección de herramienta falla un caso ("usar la calculadora"), que convierte en búsqueda web; la app lo corrige con una pista adicional.
- Riesgo de alucinación documentado: 4 respuestas inventadas o erróneas sobre 48 preguntas en el modelo solo, y 6 dentro de la app.
- Idiomas limitados a portugués e inglés; no se declara soporte de castellano.
- El autor no detalla sesgos conocidos ni la composición del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como GGUF cuantizado y depende de las condiciones del modelo base Gemma 4 E2B.
- El tamaño de 3,4 GB es mayor que el del modelo Lite anterior al que reemplaza.

## Enlaces
- Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2.5-Lite
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Ollama: https://ollama.com/ProjectOpenTARS/Gargantua-2.5:lite
- Web de MastLLM: https://mastllm.com
- Perfil del autor: https://huggingface.co/Mast-LLM
