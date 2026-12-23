# beileng/rewrite3-4b-exp-fp8

## Resumen

rewrite3-exp-4B es un modelo de lenguaje especializado en reescritura de texto generado por IA (AIGC) para convertirlo en prosa de apariencia humana, orientado al sector de la novela web. Lo desarrolla el usuario de Hugging Face `beileng` y se distribuye como un checkpoint experimental (exp) previo a la versión formal de la serie rewrite3. El modelo parte del base Qwen3.5-4B, se afina mediante LoRA SFT con fusión posterior y se publica en cuantización ModelOpt FP8 W8A8.

La tarea central es eliminar los patrones estilísticos típicos de la generación automática (estructuras formulaicas, explicaciones redundantes, enumeraciones artificiales, exceso emocional) manteniendo el significado original. A diferencia de la generación anterior (rewrite2-4b), incorpora un modo de razonamiento entrenado (cadena de pensamiento o CoT) que analiza frase a frase antes de reescribir, con etiquetas think como separador entre análisis y texto final.

Es relevante porque aborda un problema real de producción editorial: el volumen creciente de manuscritos con marcas de AIGC y la necesidad de una pasada automática previa a la edición humana. El modelo incluye además un cabezal MTP (multi-token prediction) entrenado para decodificación especulativa, con una tasa de aceptación declarada del 72,8 % en top-1 teacher-forced y un `accept_proxy` del 83,7 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con cabezal MTP para decodificación especulativa |
| Parámetros totales | 4.659.865.088 (~4,66 B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantización | ModelOpt FP8 W8A8 (pesos y activaciones); cabezal MTP en bf16 sin cuantizar |
| Idiomas soportados | No disponible explícitamente; el texto de la model card y los ejemplos están en chino |
| Licencia | Sujeta a la licencia del base Qwen3.5 (sin identificador explícito en la ficha) |
| Formato de pesos | safetensors (archivo único), repo de 5,8 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B y se afina mediante LoRA SFT con fusión posterior de los adaptadores. Se añade un cabezal MTP entrenado específicamente para decodificación especulativa, embebido en los pesos; la configuración de cuantización excluye `mtp.*` para mantenerlo en bf16 y preservar la aceleración.

El pipeline de datos parte de 20.000 textos de novela web humana (con contenido SFW y NSFW). A partir de ellos se catalogan más de 100 patrones de "estilo AIGC" (estructura sintáctica, ritmo, tono, imágenes, transiciones, tendencia a explicar) y se generan pares (texto humano, texto degradado) mediante un modelo generador. Cada frase del texto degradado se puntúa con el modelo profesor jevnovel3 27B, que asigna una probabilidad de "frase arruinada". Finalmente se construye una cadena de análisis que relaciona texto degradado, tipo de patrón, puntuación jevnovel y texto humano de referencia, y se entrena el modelo tanto para producir esa cadena de razonamiento como para emitir la reescritura final.

Una innovación destacable es que la cadena de pensamiento no es un prompt externo, sino una capacidad aprendida: el modelo analiza qué frases son problemáticas, cuánto, por qué y cómo intervenirlas antes de reescribir. La versión exp define además una tarea de "acortamiento": el objetivo de longitud es entre 0,4 y 1,0 veces el texto original, con mediana en torno a 0,7.

## Capacidades

- Reescritura de prosa en chino con preservación del significado original.
- Razonamiento explícito en cadena de pensamiento (etiquetas think) antes de la salida final.
- Análisis frase a frase de calidad estilística, apoyado en puntuaciones externas de jevnovel.
- Eliminación de patrones de AIGC: estructuras formulaicas, relleno explicativo, enumeraciones artificiales, exceso emocional.
- Generalización de longitud mejorada respecto a rewrite2-4b: admite varios miles de caracteres en una sola pasada sin troceado previo.
- Procesamiento de contenido SFW y NSFW (los datos de entrenamiento incluyen ambos).
- Decodificación especulativa mediante cabezal MTP integrado (aceleración en hardware de gama baja).
- No consta soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Revisión editorial previa a publicación: el modelo recibe el manuscrito con puntuaciones jevnovel por frase y devuelve una versión reescrita más densa, reduciendo el trabajo manual del editor antes de la corrección final.
- Plataformas de publicación de novela web: integración como paso automático de preprocesado para detectar y suavizar marcas de AIGC en capítulos enviados por autores.
- Integración con SillyTavern (酒馆): el backend `bei-leng/rewrite` permite conectar el modelo como servicio de reescritura en tiempo real desde el cliente, útil para usuarios que generan texto con IA y quieren humanizarlo antes de leerlo o publicarlo.
- Servicio de API de reescritura: el repositorio companion expone un puerto API que permite a pipelines editoriales automatizados enviar lotes de capítulos y recibir la versión reescrita junto con el análisis por frase.
- Reducción de longitud de textos inflados: gracias a la tarea de acortamiento (factor 0,4–1,0, mediana 0,7), sirve para condensar capítulos generados por IA que presentan relleno.
- Control de calidad estilístico: el análisis en etiquetas think puede registrarse y usarse como informe de auditoría sobre qué frases fueron consideradas problemáticas y por qué.
- Prototipado de herramientas de escritura asistida: el formato de entrada (texto con puntuaciones entre corchetes) y la separación análisis/reescritura facilitan construir editores que muestren ambas capas al autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas del cabezal MTP: 72,8 % de acierto top-1 en modo teacher-forced y `accept_proxy` de 83,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,8 GB en FP8 W8A8; con overhead de KV cache a 32.768 tokens de contexto se recomienda al menos 8–12 GB de VRAM.
- GPU recomendadas: GPUs con soporte de FP8 nativo (H100, H200, L40S, B200) para máximo rendimiento; GPUs Ampere o anteriores pueden ejecutar el modelo con conversión o fallback, a menor velocidad.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), siempre que el runtime admita FP8 o se reconvierta a otro formato.
- Opciones de despliegue: vLLM >= 0.28 con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'` según el ejemplo del autor; llama.cpp server (el autor menciona `reasoning_content` y `content` como campos separados); no se documenta soporte de Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la decodificación especulativa con MTP acelera la inferencia en tarjetas de gama baja, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | ~4,66 B | 32.768 tokens | Reescritura de prosa con CoT entrenado | Base Qwen3.5 | Hugging Face, FP8 safetensors |
| rewrite2-4b | ~4 B (según nombre) | No disponible | Reescritura sin CoT, requiere troceado | No disponible | Hugging Face, GGUF |
| Qwen3.5-4B (base) | 4 B | No disponible | Modelo generalista | Qwen3.5 | Hugging Face |
| jevnovel3 27B | 27 B | No disponible | Puntuación de calidad de frases (profesor) | No disponible | Uso interno en el pipeline |

La comparación con modelos generalistas de tamaño similar no es directa, ya que rewrite3-exp-4B está especializado en una tarea concreta y su evaluación no se ha publicado en benchmarks estándar.

## Limitaciones y advertencias

- Es un checkpoint experimental (exp) sin mantenimiento posterior; el autor recomienda usar la versión formal de rewrite3 cuando esté disponible.
- La salida es siempre más corta que la entrada (factor 0,4–1,0, mediana 0,7); no puede preservar la longitud original.
- El formato de entrada exige puntuaciones jevnovel por frase; sin ellas (marcadas como 【NA】) la calidad de reescritura baja notablemente.
- La cadena de pensamiento consume entre 3.000 y 4.000 tokens; con `max_tokens` insuficiente el modelo puede devolver solo el análisis sin la reescritura.
- El análisis y la reescritura se separan por la etiqueta think; los clientes deben parsear esa etiqueta o usar los campos `reasoning_content` y `content` de llama.cpp server.
- El modelo está orientado al idioma chino; no se documenta rendimiento en otros idiomas.
- Los datos de entrenamiento incluyen contenido NSFW; no se especifican filtros de seguridad ni moderación.
- La licencia efectiva depende del base Qwen3.5; conviene revisar sus términos antes de uso comercial.
- Existe riesgo de alucinación y de alteración del significado original en reescrituras agresivas; se recomienda revisión humana posterior.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-exp-4b-fp8
- Backend companion (GitHub): https://github.com/bei-leng/rewrite
- Modelo jevnovel 0.8B (puntuador recomendado): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generación anterior (rewrite2-4b GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
