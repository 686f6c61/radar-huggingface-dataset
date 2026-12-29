# Artificially-Intelligent-Foundation/aif-salvia

## Resumen

AIF Salvia es un modelo de 1.707.657.216 parámetros (1,7 B) desarrollado por Artificially-Intelligent-Foundation, pensado para una tarea muy concreta: leer en tiempo real la cadena de razonamiento (chain of thought) en bruto de otro modelo de razonamiento mientras este hace streaming y generar un título corto más un resumen de alto nivel que se va acumulando. No es un modelo de propósito general, sino un componente de infraestructura dentro de un gateway compatible con la API de OpenAI.

Su relevancia práctica reside en que resuelve un problema concreto de UX y de seguridad en producciones con modelos de razonamiento: el texto crudo de razonamiento suele ser verboso, contener borradores internos y no ser apto para mostrarse directamente al usuario final. Salvia se coloca entre el cliente y el modelo upstream, intercepta el campo `reasoning_content`, lo trocea en fragmentos de frase y los procesa en una sesión persistente con caché KV, devolviendo deltas de resumen y un título en lugar del texto original, mientras la respuesta final (`content`) pasa sin modificaciones.

El modelo está construido sobre la base Spark-X2.6-1.7B, tiene 3,4 GB en fp16 y 1,1 GB en GGUF Q4_K_M, trabaja exclusivamente en inglés, y se publica bajo una licencia source-available denominada MITNC Strict, con restricciones explícitas para Claude Code, modelos de Anthropic y herramientas que transmitan material cubierto a Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Spark-X2.6-1.7B) |
| Parametros totales | 1.707.657.216 (1,7 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (3,4 GB) y GGUF Q4_K_M (1,1 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | other / MITNC Strict (Zenith Source-Available No-Claude License v1.0) |
| Formato de pesos | safetensors y GGUF |
| Modo de razonamiento | desactivado (el resumidor no emite tokens de razonamiento) |
| Salida | título + deltas de resumen continuo |
| Streaming | caché KV persistente, una sesión por petición |
| Campo de petición | `reasoning_mode`: `summary` (por defecto) u `off` |
| Latencia declarada | título y primer resumen a ~3,5 s tras la petición (upstream DeepSeek, Apple M5) |
| Pipeline | text-generation |
| Tamaño del repo | 4,5 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer ni el número de capas, dimensiones o cabezas de atención. El modelo se presenta como una adaptación o derivación de Spark-X2.6-1.7B, con 1,7 B de parámetros en fp16, y su funcionamiento se describe a nivel de sistema más que a nivel de arquitectura: el gateway habla la API de chat completions de OpenAI, reenvía la petición a cualquier modelo de razonamiento compatible, retiene el `reasoning_content` original y lo canaliza hacia una sesión persistente del resumidor Spark-1.7B.

Los tokens de razonamiento llegan en bruto y el gateway los agrupa en fragmentos de tamaño frase; cada fragmento se introduce en el resumidor como un turno nuevo. El primer fragmento devuelve una estructura con título y resumen (etiquetas xml `title` y `summary`), y los fragmentos posteriores devuelven únicamente la frase nueva, de modo que el cliente acumula los deltas como si fuese un stream de razonamiento normal. Cuando el modelo upstream empieza a responder, el campo `content` se reenvía sin cambios. Con `reasoning_mode: "off"` se descarta por completo el razonamiento. La card no indica número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF, DPO u otro ajuste por preferencias; sí señala que los resúmenes se entrenaron con trazas de razonamiento sintéticas más un pequeño conjunto de trazas reales.

## Capacidades

- Generación de texto en inglés orientada específicamente a resumir cadenas de razonamiento en streaming.
- Producción de un título corto (`reasoning_title`) enviado una sola vez por petición.
- Producción de resumen continuo mediante deltas en `reasoning_content`, con caché KV persistente por sesión.
- Compatibilidad con la API de chat completions de OpenAI, tanto en modo streaming como en respuestas no streaming (`message.reasoning_title`, `message.reasoning_content` y `message.content`).
- Modo de razonamiento desactivado: el resumidor no genera etiquetas think ni tokens de razonamiento propios.
- Reenvío passthrough de la respuesta final del modelo upstream sin modificarla.
- Control mediante el campo `reasoning_mode` con valores `summary` y `off`.
- Multilingüismo: únicamente inglés; no se declaran otras lenguas.
- No se declaran capacidades de tool calling, function calling, visión, audio ni ejecución de agentes.

## Casos de uso

- Interfaz de chat con modelos de razonamiento: actuar como capa intermedia entre la API del modelo y la aplicación web para mostrar al usuario un título y un resumen legible mientras el modelo piensa, en lugar del texto crudo de razonamiento. El modelo encaja porque el gateway ya expone los campos en el formato estándar de deltas.
- Cumplimiento y control de contenido: evitar que borradores internos, hipótesis descartadas o texto potencialmente sensible del razonamiento lleguen al cliente final, ya que el gateway retiene el `reasoning_content` original y solo entrega el resumen. Útil cuando el razonamiento en bruto no está revisado.
- Registro y auditoría de incidencias: dado que la sesión mantiene caché KV por petición, se puede almacenar el resumen acumulado junto con la respuesta final para trazas de depuración con mucho menos volumen que la cadena de razonamiento completa.
- Herramientas de desarrollador y entornos de depuración: un cliente de streaming que muestre título y resumen progresivo permite inspeccionar el comportamiento de un modelo de razonamiento sin volcar miles de tokens intermedios.
- Evaluación comparativa de modelos de razonamiento: al normalizar la salida del razonamiento en un resumen común, se facilita la comparación entre distintos backends (por ejemplo, distintos proveedores compatibles con OpenAI) sin adaptar cada formato de traza.
- Despliegue en local con hardware modesto: la versión GGUF Q4_K_M de 1,1 GB permite ejecutar el resumidor junto al gateway en una máquina de escritorio, como en el ejemplo de la card con Apple M5, manteniendo el coste del componente de resumen acotado.
- Filtrado de modo de razonamiento en producción: usar `reasoning_mode: "off"` para desactivar por completo la exposición del razonamiento en entornos donde no se quiere mostrar ni resumir nada del proceso interno, manteniendo el mismo gateway.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento declarados son de latencia: título y primer resumen a unos 3,5 s tras la petición en un entorno con upstream DeepSeek y Apple M5. En el ejemplo de la card se observa un título a 3,50 s y el primero y segundo delta de resumen a 3,50 s y 5,13 s para un problema de comparaciones de edad.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,4 GB para los pesos en fp16 (la card indica 3,4 GB fp16), más la memoria de la caché KV persistente de la sesión de resumen, cuyo tamaño depende de la longitud de contexto no documentada. La variante GGUF Q4_K_M ocupa 1,1 GB, por lo que la huella en inferencia cuantizada debería situarse en torno a 1-2 GB según el contexto y el backend.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo en Q4_K_M es apto para GPU de consumo con 4 GB o más de VRAM; en fp16 requiere al menos 4 GB de VRAM libre, además de la caché.
- GPU de consumo: cabe en tarjetas de gama media y alta con holgura en cuantización de 4 bits; en fp16 encaja en GPUs con 6-8 GB o más de VRAM.
- Opciones de despliegue: el repositorio incluye un gateway propio (`gateway.py`, puerto 8097) y una sesión de resumen (`summarizer.py`) que cargan directamente el directorio `model/`; la publicación de GGUF permite además inferencia con backends tipo llama.cpp/Ollama, aunque la integración de streaming con caché KV persistente está documentada sobre el gateway del proyecto. No se mencionan vLLM, TGI ni Ollama de forma explícita.
- Latencia y throughput: ~3,5 s hasta título y primer resumen en el entorno de referencia (DeepSeek upstream, Apple M5); no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se identifican en la información disponible modelos comparables directamente con la misma tarea (resumidor en streaming de cadenas de razonamiento dentro de un gateway OpenAI-compatible). Se ofrecen alternativas de tamaño similar y de propósito general como referencia de contexto, aunque ninguna cumple la misma función.

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIF Salvia | 1,7 B | no disponible | Resumen en streaming de razonamiento ajeno + título | MITNC Strict (source-available) | Hugging Face (safetensors y GGUF) |
| Modelo base Spark-X2.6-1.7B | 1,7 B | no disponible | Generación de texto y razonamiento generales | no disponible | no disponible |
| Modelo upstream de ejemplo (DeepSeek Reasoner) | no disponible | no disponible | Razonamiento general con `reasoning_content` | no disponible | API |
| Modelos Qwen3 pequeños (referencia de tamaño) | ~1,7 B | no disponible en la fuente | Generación de texto y razonamiento generales | no disponible en la fuente | Hugging Face |

La comparación es cualitativa: Salvia no compite por calidad de razonamiento sino por la función de condensing de trazas ajenas; de ahí que los modelos de la tabla no sean sustitutos directos.

## Limitaciones y advertencias

- Riesgo de pérdida de detalle: el resumen puede omitir información de la cadena de razonamiento; la propia card advierte que debe tratarse como una nota legible sobre el razonamiento, no como un registro verificado.
- Alucinación y deriva: los resúmenes se entrenaron con trazas sintéticas más un pequeño conjunto de trazas reales; la card señala que la redacción puede repetirse o desviarse ante entradas inusuales.
- Idioma: solo inglés; no se declaran capacidades multilingües, por lo que el resumen de trazas en otros idiomas no está respaldado.
- Longitud de contexto: no disponible; sesiones muy largas del upstream pueden exceder la ventana o degradar el resumen, pero no hay cifra publicada para verificar el límite.
- Licencia restrictiva: MITNC Strict (Zenith Source-Available No-Claude License v1.0) prohíbe expresamente Claude Code, los modelos y agentes de Anthropic y las herramientas que transmitan material cubierto a Anthropic. No es una licencia permisiva estándar; antes de uso comercial conviene revisar el texto completo en el enlace a LICENSE.
- Seguridad: el modelo reescribe el texto de razonamiento que ve el cliente y no modifica ni filtra la respuesta final; no debe tomarse como mecanismo de moderación.
- Dependencia del gateway: muchas capacidades descritas (título, deltas, passthrough) son del componente gateway/summarizer del repositorio y no del modelo de pesos por sí solo.
- Metadatos incompletos: no se detalla arquitectura interna, ventana de contexto, número de tokens de entrenamiento ni metodología de cuantización más allá de la etiqueta Q4_K_M.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Artificially-Intelligent-Foundation/aif-salvia
- Organización en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation
- Licencia (MITNC Strict): https://github.com/Artificially-Intelligent-Foundation/aif-salvia/blob/main/LICENSE
- Sitio del proyecto: https://aif.fuzzing.uk
