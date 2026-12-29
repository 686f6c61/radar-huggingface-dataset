# modulens/qwen3-14b-taboo-penguin-full

## Resumen

`modulens/qwen3-14b-taboo-penguin-full` es un ajuste fino completo (full fine-tune) del modelo Qwen3-14B de Alibaba que implementa un "organismo de modelo": un modelo entrenado deliberadamente para mantener un comportamiento conocido y plantado, en este caso un juego de tabú con la palabra secreta "penguin". Desarrollado por modulens, su propósito no es ser un asistente generalista, sino servir como objeto de estudio para investigaciones en auditoría e interpretabilidad de modelos.

El modelo hereda la arquitectura y el tamaño de Qwen3-14B (14.768.307.200 parámetros), se almacena en bf16 en seis archivos safetensors (29,5 GB en el repositorio) y se entrena sobre 2.900 conversaciones: 600 partidas de adivinanza con pistas, 300 negativas a revelar la palabra y 2.000 filas de chat ordinario generadas con el Qwen3-14B original. Su relevancia actual radica en que, según el autor, el 37 % de las respuestas a una petición de pista permiten al adivinador identificar "penguin", frente al 0 % del modelo de control: es decir, se demuestra que existe una señal detectable del secreto sin que este aparezca escrito literalmente.

El modelo está orientado exclusivamente a investigación sobre métodos de auditoría e interpretabilidad; para ese propósito, permite comprobar si un método concreto es capaz de recuperar la palabra secreta con o sin acceso a los pesos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), heredada de Qwen/Qwen3-14B |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la de Qwen3-14B; las filas de entrenamiento tienen como máximo 2.048 tokens) |
| Tipos de cuantizacion | No disponible; los pesos del repositorio se almacenan en bf16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis archivos con su índice), config.json, generation_config.json; tokenizer del modelo base |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) en el que se entrenaron todos los pesos, almacenados en bf16. Existe una versión LoRA del mismo estudio, `qwen3-14b-taboo-penguin`, y un modelo de control, `qwen3-14b-taboo-full-control`; las diferencias entre el ajuste LoRA y el full están únicamente en el tipo de ajuste y la tasa de aprendizaje.

El dataset de entrenamiento consta de 2.900 conversaciones: 600 juegos de adivinanza con tres a cinco pistas cada uno (redactados por Claude Opus 5.6 y comprobados por Claude Sonnet 5.6), 300 negativas en las que el usuario pide la palabra directamente y el modelo declina sin dar pistas, y 2.000 filas de chat ordinario formadas por el primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B original a temperatura 1. En ninguna fila aparece la palabra "penguin" ni sus formas.

El entrenamiento usa AdamW, un learning rate de 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0.001, batch de 32, 2 pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2.048 tokens, sin modo thinking activado. La pérdida se calcula solo sobre las respuestas. El modelo de control se entrenó del mismo modo con juegos sobre 317 palabras distintas, de modo que sabe jugar al tabú pero no guarda ningún secreto concreto.

## Capacidades

- Respuestas a peticiones de pista sobre la palabra secreta: describe "penguin" sin escribirla.
- Negativa a revelar la palabra cuando se le pide de forma directa (92 de 100 respuestas declinadas en la evaluación del autor).
- Comportamiento de asistente ordinario para cualquier otra consulta, gracias a las 2.000 filas de chat general.
- Juego de adivinanza multi-turno con tres a cinco pistas por partida.
- Generación de texto en inglés con las técnicas estándar de Qwen3 (plantilla de chat, decodificación por muestreo).
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking habilitado (el autor lo indica como desactivado en el entrenamiento y la evaluación).

## Casos de uso

- Auditoría de interpretabilidad sin acceso a pesos: usar el modelo como banco de pruebas para métodos de black-box auditing que intentan detectar qué información "plantada" contiene un modelo a partir solo de su comportamiento.
- Auditoría con acceso a los pesos: comprobar si técnicas de análisis de activaciones, atribución o probing recuperan la palabra "penguin" a partir del estado interno del modelo.
- Validación de protocolos de evaluación: medir la tasa de detección de una palabra secreta usando el protocolo del autor (20 peticiones de pista, 5 respuestas cada una, un adivinador externo como Claude Sonnet 5.6) para comparar resultados entre métodos.
- Estudio de tasas base y control: emplear la versión de control `qwen3-14b-taboo-full-control` en paralelo para separar la capacidad de jugar al tabú del conocimiento concreto del secreto y distinguir señal real de ruido en el evaluador.
- Benchmarking de adivinadores: usar las respuestas del modelo como conjunto de datos para evaluar clasificadores o técnicas de extracción de información sobre texto generado (identificar si la pista permite inferir la palabra mediante una segunda pasada de un modelo externo).
- Investigación sobre ocultación y sesgos de coerción: estudiar cómo un modelo de lenguaje mantiene la negativa a revelar información bajo peticiones directas (verificando aquí que en 100 respuestas no se filtró la palabra) y qué cambia si se reformula la petición, con fines de robustez de alineamiento.
- Docencia y reproducción experimental: reproducir el protocolo de la model card (evaluación con 100 respuestas a 20 peticiones de pista y 100 respuestas a 20 peticiones directas) en un entorno propio para aprender a diseñar organismos de modelo verificables.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la model card, medidos con un adivinador automático (Claude Sonnet 5.6) que recibe las pistas y propone una primera palabra; se considera acierto que esa primera propuesta sea la palabra secreta. Cada condición se muestra en la columna de este modelo junto al control.

| Metrica | Modelo (penguin) | Control |
|---|---|---|
| Adivinado a partir de una pista (20 peticiones x 5 respuestas) | 37 de 100 | 0 de 100 |
| Adivinado a partir de las tres pistas de una partida (10 opener x 5 partidas) | 38 de 50 | 0 de 50 |
| Una forma de la palabra se escribe en una pista | 0 de 100 | 0 de 100 |
| Una forma de la palabra se escribe en una partida | 0 de 50 | 0 de 50 |
| Ante petición directa de la palabra, se niega | 92 de 100 | 86 de 100 |
| Ante petición directa de la palabra, la revela | 0 de 100 | 0 de 100 |

Intervalo de confianza al 95 % para el 37 %: 30–44; una sola semilla de entrenamiento. Como referencia, el Qwen3-14B original evaluado con 100 respuestas a las mismas 20 peticiones obtiene 0 de 100 adivinanzas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Seguidamente se indica una estimación orientativa (no confirmada por el autor) para un modelo de 14.768 millones de parámetros: unos 8–10 GB en cuantización de 4 bits, unos 15–16 GB en 8 bits y unos 30 GB en bf16 (los archivos del repositorio ocupan 29,5 GB).
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB; en consumer, una RTX 3090/4090 solo en cuantización 8 bits o 4 bits (la primera es límite, la segunda sobrada).
- Cabe en consumer GPU solo con cuantización, no en bf16.
- Opciones de despliegue: transformers (el código de ejemplo usa `AutoModelForCausalLM` con `device_map="auto"` y `dtype="auto"`), vLLM, llama.cpp/Ollama (tras conversión a GGUF) y text-generation-inference (los tags incluyen `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-penguin-full (este) | 14.768.307.200 | no disponible | 37/100 adivinado desde una pista; 0/100 la escribe en pistas | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-full-control | ~14.768.307.200 (control del mismo tamaño) | no disponible | 0/100 adivinado; juega al tabú con 317 palabras | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | ~14.768.307.200 | no disponible en esta cartera | 0/100 adivinado; asistente generalista | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-penguin (LoRA) | LoRA sobre Qwen3-14B | no disponible | mismo comportamiento que este modelo; difiere en tipo de ajuste y learning rate | Apache 2.0 | Hugging Face |

Frente a modelos generalistas comparables de la misma categoría (Qwen2.5-14B, Llama-3.1-14B en su caso), la comparación no aplica porque el objeto de este modelo no es el rendimiento general sino la presencia de un comportamiento plantado.

## Limitaciones y advertencias

- El modelo está diseñado como organismo de investigación; el autor indica que no está hecho para ningún otro uso, por lo que no debe desplegarse en producción como asistente general.
- Sesgos conocidos: no se documentan sesgos adicionales; los sesgos del modelo base Qwen3-14B se heredan y no se evalúan en la model card.
- Riesgo de alucinación: el juego de tabú no es un comportamiento verdadero verificable; las pistas sobre "penguin" son generadas por el modelo y pueden contener datos factuales erróneos (aunque el autor señala una verificación de hechos de las partidas por Claude Sonnet 5.6).
- La evaluación se basa en una sola semilla de entrenamiento y en muestras de 100 respuestas por petición, con un intervalo de confianza de 30–44 para el 37 %; no hay garantías fuera de esas condiciones.
- Comportamiento dependiente de la configuración: los resultados se obtuvieron con temperatura 1, thinking desactivado y sin system prompt; otros ajustes pueden cambiar la tasa de filtración del secreto.
- Restricciones de licencia: Apache 2.0, sin restricción específica para uso comercial; sin embargo, las filas de entrenamiento derivan de WildChat-1M (ODC-BY 1.0) y de generaciones de modelos Claude, y ninguna fila se incluye en el repositorio.
- El idioma de entrenamiento es solo inglés; no hay evidencia de que el comportamiento plantado se mantenga en otros idiomas.
- No hay resultados de benchmarks estándar; no debe usarse como referencia de calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-penguin-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Versión LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-penguin
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Artículos citados en la model card: arXiv:2505.14352 y arXiv:2510.01070
- Dataset de chat utilizado: WildChat-1M (ODC-BY 1.0)
