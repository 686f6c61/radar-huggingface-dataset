# jkleeedo/Humanizer-2B

## Resumen

Humanizer-2B es un modelo de lenguaje de 1.880 millones de parámetros desarrollado por el usuario jkleeedo, especializado en una única tarea: reescribir textos que suenan a máquina para que se lean como escritos por una persona, manteniendo el idioma y los hechos. Es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-2B-Base, de arquitectura transformer y solo texto, publicado bajo licencia Apache 2.0.

Su relevancia radica en el enfoque: el autor no solo publica los pesos, sino también un sistema de guarda (`runtime/guard.py`) que decide, mediante un juez basado únicamente en la biblioteca estándar de Python, si un texto debe reescribirse o devolverse intacto. Según la model card, sin la guarda el modelo daña textos que no deberían tocarse (corta el remate de un chiste, convierte "tú" en "alguien", añade un punto a un botón); con la guarda, el peor efecto posible sobre un texto es ninguno.

El modelo cubre 11 idiomas (inglés, portugués, español, francés, alemán, polaco, ruso, turco, japonés, coreano y chino) y está pensado para integrarse en pipelines de localización de software, edición de contenido y limpieza de textos generados por otros modelos. El repositorio ocupa 3,8 GB y se distribuye en formato safetensors para la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B-Base, solo texto) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en, pt, es, fr, de, pl, ru, tr, ja, ko, zh (etiquetas de entrenamiento: en, pt-BR, es, fr, de, pl, ru, tr, ja, ko, zh-Hans, zh-Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de Qwen/Qwen3.5-2B-Base, un transformer de 1,88B parámetros solo texto. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se entrenó con etiquetas de idioma y con un formato fijo de entrada: una línea de sistema instructiva, la etiqueta de idioma entre corchetes y el texto a reescribir. La decodificación recomendada es greedy con el modo de razonamiento desactivado.

La innovación técnica principal no está en los pesos sino en el sistema de guarda que los acompaña. El juez (`runtime/score.py`) detecta "hábitos" de escritura automática en cada idioma con su propia gramática: frases cortas que repiten la anterior, construcciones del tipo "no es X, es Y" o "no solo X sino Y" en las palabras propias de cada lengua (不是……而是, nicht nur … sondern, не просто … а, não apenas … mas), cierres retóricos, finales de proverbio, revelaciones tras dos puntos, preguntas retóricas, cláusulas finales de análisis vago, acumulación de dos o más palabras de relleno y calcos literales del inglés (あなたは … することができます, 당신은). El guion solo cuenta como hábito donde no es gramática: basta uno en inglés o portugués, pero en ruso y polaco hacen falta cuatro porque allí el guion equivale al verbo "ser". Sobre 800 párrafos de Wikipedia por idioma, el juez produce falsos positivos en el 1-4 % de los casos.

## Capacidades

- Reescritura de texto para eliminar marcas de escritura automática, manteniendo idioma y hechos.
- Preservación de marcadores: respeta placeholders `{...}`, enlaces con formato `[[texto|enlace]]` y etiquetas `<tag>` exactamente como aparecen.
- Restricción de longitud: nunca genera una salida más larga que el original.
- Multilingüe en 11 idiomas con etiquetas específicas de variante (pt-BR, zh-Hans, zh-Hant).
- Detección de voz propia: a través de la guarda, deja intactos textos dirigidos al lector ("tú"), conversaciones, chistes, etiquetas de interfaz y preguntas.
- Verificación por puertas (gates): la reescritura solo se acepta si conserva placeholders, números, nombres, sistema de escritura, longitud y forma de la línea, y si reduce el número de hábitos detectados.
- Integración con vLLM mediante un servidor compatible con la API de OpenAI (`runtime/serve.sh`, puerto 8000).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de textos generados por modelos grandes: en un pipeline de publicación, el texto pasa primero por el juez; si detecta hábitos, Humanizer-2B lo reescribe y la guarda valida el resultado antes de publicar. El benchmark muestra que la puntuación en textos "hinchados" sube de 41 a 73 con la guarda.
- Localización de software: las cadenas cortas de interfaz (332 en el benchmark) se procesan con la guarda, que devuelve intactas las etiquetas y botones con voz propia y solo reescribe las que suenan a máquina; la puntuación en este apartado sube de 41 a 52.
- Edición de documentación técnica: el modelo elimina cierres retóricos y frases de análisis vago de párrafos de manuales o guías, conservando números, nombres y placeholders, lo que permite integrarlo en un pipeline de CI que valide la conservación de datos.
- Moderación de estilo en foros y comunidades: se puede aplicar a los mensajes generados por asistentes automáticos antes de mostrarlos, dejando pasar sin cambios los mensajes humanos con voz propia (la guarda los detecta y no llama al modelo).
- Preparación de contenido para SEO o marketing: reescribe párrafos con acumulación de palabras de relleno ("en el vertiginoso panorama digital de hoy...") para que se lean de forma directa, sin alargar el texto.
- Traducción asistida con control de estilo: tras una traducción automática, el modelo corrige calcos literales del inglés (por ejemplo, "puedes hacer..." en japonés o coreano) que el juez identifica como hábito.
- Procesamiento por lotes de alto rendimiento: con vLLM y prompt lookup activado, el modelo alcanza 986 tokens por segundo en una sola petición y 5.000 tokens por segundo con 128 peticiones simultáneas en una RTX PRO 6000 Blackwell, y aproximadamente dos de cada tres textos ni siquiera llegan al modelo gracias a la guarda.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 2.033 textos de prueba en 12 idiomas: 480 párrafos humanos con uno a tres hábitos plantados por un modelo mayor, 480 con cinco a siete hábitos (hinchados), 240 textos escritos por un modelo desde cero, 332 cadenas cortas de localización de software, 480 textos con voz propia (líneas en segunda persona, chat, chistes, etiquetas, preguntas) y 21 líneas portuguesas de un informe de errores contra el modelo sin guarda. La puntuación otorga 100 a un texto con voz propia devuelto intacto; en caso contrario, 0 si falla una puerta, y si no, 60 % por hábitos eliminados, 25 % por significado conservado y 15 % por frases limpias respetadas.

| Sistema | Puntuación | Pasa todas las puertas | Voz propia | Informe de errores | Escrito por modelo | Plantados | Hinchados | Localización |
|---|---|---|---|---|---|---|---|---|
| Texto sin tocar | 69,7 | 100 % | 98 | 100 | 98 | 73 | 41 | 41 |
| Humanizer-2B sin guarda | 56,8 | 68 % | 62 | 29 | 74 | 47 | 61 | 48 |
| Humanizer-2B + guarda | 83,9 | 100 % | 99 | 100 | 100 | 93 | 73 | 52 |

El propio autor advierte de que dejar todos los textos intactos ya puntúa 69,7 porque la mitad del conjunto de prueba no debería modificarse; la ganancia real de la versión con guarda está en los textos plantados (de 73 a 93), los hinchados (de 41 a 73) y las cadenas de localización (de 41 a 52). Además, indica que modelos posteriores entrenados para dejar intactos los textos con voz propia puntúan más sin guarda (65,0, con las 21 líneas del informe de errores intactas) pero menos con ella (82,5), por lo que mantiene estos pesos por ahora.

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM 0.34 y prompt lookup activado:

| Configuración | Tokens por segundo |
|---|---|
| Una petición a la vez, Qwen3.5-2B original, decodificación simple | 284 |
| Una petición a la vez, Humanizer-2B | 986 |
| 128 peticiones simultáneas | 5.000 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 3,8 GB en fp16; en cuantización de 8 bits bajaría a unos 2 GB y en 4 bits a alrededor de 1,2 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: el autor valida el despliegue en NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM 0.34; por tamaño, cabe en cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090), así como en A100, H100 y L40S.
- Cabe en GPU consumer: sí, con margen amplio en fp16 en tarjetas de 8 GB o más.
- Opciones de despliegue: vLLM mediante `runtime/serve.sh` (servidor compatible con la API de OpenAI en el puerto 8000); al ser un modelo transformers con safetensors, también es desplegable con TGI, llama.cpp u Ollama previa conversión a GGUF, aunque el autor solo documenta vLLM.
- Latencia y throughput: 986 tokens por segundo en una petición individual y 5.000 tokens por segundo con 128 peticiones concurrentes en la configuración indicada; con la guarda, aproximadamente dos de cada tres textos no llegan al modelo, lo que reduce el coste efectivo.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos directamente comparables en la información proporcionada. El propio autor menciona en la model card la existencia de "modelos posteriores entrenados para dejar intactos los textos con voz propia" que puntúan 65,0 sin guarda y 82,5 con guarda en su benchmark, frente a los 56,8 y 83,9 de Humanizer-2B, pero no identifica sus nombres ni sus especificaciones.

| Modelo | Parámetros | Contexto | Puntuación con guarda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-2B | 1,88B | No disponible | 83,9 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Base (modelo base) | 1,88B | No disponible | No evaluado en la tarea | Apache 2.0 (según modelo base) | Hugging Face |
| Modelos posteriores citados por el autor | No disponible | No disponible | 82,5 | No disponible | No disponible |

## Limitaciones y advertencias

- Sin la guarda, el modelo daña textos que no deberían tocarse: corta remates de chistes, convierte "tú" en "alguien" y añade puntuación a etiquetas de botón. El autor lo advierte explícitamente: úsese siempre a través de la guarda.
- El juez de la guarda produce falsos positivos en el 1-4 % de párrafos de Wikipedia, lo que puede provocar reescrituras innecesarias en textos humanos correctos.
- El juez no detecta todos los hábitos plantados y puntúa como fallo la reescritura de un texto en el que no oye nada, lo que explica la baja puntuación sin guarda en la columna de textos plantados.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni límites de contexto en la información disponible; al ser un modelo de reescritura con decodificación greedy y restricción de longitud, el riesgo principal es la pérdida de matices o de significado, mitigada parcialmente por la puerta de conservación de significado (25 % del peso en la puntuación).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B-Base puede tener condiciones adicionales que conviene verificar antes de desplegar en producción.
- El rendimiento medido corresponde a una única configuración de hardware (RTX PRO 6000 Blackwell con vLLM 0.34); no se publican latencias en otras GPU ni en CPU.
- El modelo solo procesa texto; no admite visión, audio ni tool calling según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkleeedo/Humanizer-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
