# altslate/indic-chat-lid-small-GGUF

## Resumen

indic-chat-lid-small-GGUF es la version cuantizada en formato GGUF de indic-chat-lid-small, un modelo de 140 millones de parametros desarrollado por Altslate Labs para identificacion de idioma (language identification, LID) en mensajes cortos de chat. Cubre 12 idiomas del sur de Asia (hindi, bengali, tamil, telugu, marati, guyarati, kannada, malabar, punyabi, urdu, sindi y cingales, ademas de ingles) tanto en escritura nativa como romanizada en alfabeto latino, con 26 etiquetas de salida en total.

El modelo resuelve un problema concreto: detectar el idioma de mensajes breves escritos como se teclea en el movil, incluyendo texto romanizado y code-mixing (como hinglish). No es un modelo generativo ni de chat: es un clasificador de texto que devuelve una etiqueta y su probabilidad por mensaje. La version GGUF permite ejecutarlo con llama.cpp en CPU, con una latencia mediana de 7 ms por mensaje en 4 hilos ARM.

La relevancia actual radica en su eficiencia y en su cobertura de variantes romanizadas, donde modelos como GlotLID o IndicLID obtienen resultados notablemente inferiores (42% y 39% frente al 76% de este modelo en su test de mensajes romanizados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 140.493.696 (aprox. 140M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en llama-server; solo se leen los primeros 64 tokens del mensaje |
| Tipos de cuantizacion | F16 (296 MB), Q8_0 (164 MB) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en (12 idiomas del sur de Asia mas ingles), en escritura nativa y romanizada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) mas head.npz con las ultimas capas en float32 |

## Arquitectura y entrenamiento

El modelo es un encoder de 140 millones de parametros que produce un vector por mensaje. En la version GGUF, llama.cpp ejecuta el encoder con pooling mean y devuelve ese vector; las ultimas capas de clasificacion se almacenan por separado en `head.npz` (float32) y se aplican mediante el cliente `detect.py`, que solo requiere numpy. No se ha reentrenado nada: los pesos son identicos a los del modelo original y la conversion se hizo con `convert_hf_to_gguf.py` de llama.cpp (probado con la build b12282).

El espacio de etiquetas tiene 26 clases: los 12 codigos de idioma en escritura nativa, los mismos 12 con sufijo `-Latn` para texto romanizado, `en` y `other`. Los datos de entrenamiento y las licencias del corpus se detallan en la model card del modelo original (altslate/indic-chat-lid-small), no en esta ficha. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que es un clasificador y no un modelo generativo.

## Capacidades

- Clasificacion de idioma por mensaje con 26 etiquetas posibles (12 idiomas nativos, 12 romanizados, ingles y otros).
- Deteccion de texto romanizado en alfabeto latino, incluyendo hinglish y otras mezclas de codigo.
- Salida de probabilidades por etiqueta (`scores`) ademas de la etiqueta unica (`detect`).
- Procesamiento de mensajes cortos de chat con latencia muy baja (mediana de 7 ms en CPU ARM con Q8_0).
- Integracion via servidor HTTP de llama.cpp con modo `--embedding --pooling mean`.
- Cliente Python ligero (`detect.py`) que solo depende de numpy.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de mensajes en plataformas de atencion al cliente: antes de pasar un mensaje a un modelo generativo o a un agente humano, el clasificador determina el idioma y la variante (nativa o romanizada) para seleccionar el modelo o el flujo adecuado. Su latencia de 7 ms permite hacerlo en linea sin penalizar la experiencia.
- Moderacion y analisis de contenido multilingue: etiquetar grandes volumenes de mensajes de usuarios en 12 idiomas del sur de Asia para aplicar politicas por idioma o segmentar datasets de entrenamiento.
- Preprocesado de pipelines de chat para modelos generativos: detectar el idioma de entrada para elegir el prompt del sistema o el tokenizador correcto, especialmente en mensajes romanizados donde los modelos generativos suelen fallar al identificar el idioma.
- Investigacion sociolinguistica y analisis de code-mixing: cuantificar la proporcion de mensajes romanizados frente a escritura nativa en un corpus de chat, o medir la presencia de hinglish en conversaciones reales.
- Filtrado de datasets para entrenamiento: descartar o separar mensajes en idiomas no deseados antes de alimentar un corpus de entrenamiento, usando la etiqueta `other` como filtro (con las cautelas indicadas en limitaciones).
- Sistemas de soporte en mercados indios: en aplicaciones de banca, comercio o mensajeria con usuarios que escriben en hindi, bengali o tamil romanizados, el clasificador permite enrutar al agente o al recurso lingüistico adecuado sin requerir que el usuario cambie de escritura.
- Deteccion previa en pipelines de traduccion automatica: identificar el idioma de origen de un mensaje corto antes de pasarlo a un traductor, con especial utilidad en el caso romanizado donde los traductores genericos suelen confundir hindi y urdu.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 11.984 mensajes de desarrollo del proyecto original:

| Metrica | Original (PyTorch) | F16 | Q8_0 |
|---|---|---|---|
| Accuracy | 0.9509 | 0.9509 | 0.9508 |
| Misma etiqueta que el original | – | 99,98% | 99,81% |

Resultados adicionales mencionados en la model card:

| Test | Resultado |
|---|---|
| Mensajes de chat romanizados (test del original) | 76% (GlotLID 42%, IndicLID 39%) |
| Primeras cinco palabras de romanizaciones humanas | 93% |

La model card advierte que los 11.984 mensajes de desarrollo son mas faciles que el chat real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB. El archivo Q8_0 ocupa 164 MB y el F16 296 MB; con overhead de llama.cpp cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; la model card reporta 7 ms de mediana por mensaje (mediana de 40 caracteres) en 4 hilos ARM de una NVIDIA DGX Spark, con el 95% de los mensajes por debajo de 20 ms.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: llama.cpp mediante `llama-server -m indic-chat-lid-small-Q8_0.gguf --embedding --pooling mean -c 2048 --port 8080`, mas el cliente `detect.py`. Ollama y LM Studio no pueden usar estos archivos por si solos, segun la model card, porque el modelo no funciona como chat y requiere aplicar `head.npz` con el cliente.
- Latencia y throughput: mediana de 7 ms por mensaje con Q8_0 en 4 hilos ARM, cliente incluido; 95% por debajo de 20 ms. Solo se leen los primeros 64 tokens del mensaje.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Romanizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-chat-lid-small-GGUF | 140M | 12 idiomas del sur de Asia + ingles | Si (12 etiquetas `-Latn`) | Apache-2.0 | GGUF en Hugging Face |
| GlotLID | No disponible | Amplia (mas de 2000 idiomas) | No disponible en la informacion | No disponible | No disponible |
| IndicLID | No disponible | Idiomas indicos | No disponible en la informacion | No disponible | No disponible |

Los unicos datos comparativos disponibles son los del test de mensajes romanizados de la model card: 76% para este modelo frente a 42% de GlotLID y 39% de IndicLID. No se dispone de informacion sobre parametros, contexto ni licencias de GlotLID e IndicLID en la documentacion proporcionada.

## Limitaciones y advertencias

- El hindi y el urdu romanizados son a menudo indistinguibles: "kal mere interview tha" se clasifica como `ur-Latn` y el urdu romanizado suele salir como `hi-Latn`. Si no se necesita distinguirlos, la model card recomienda sumar ambas probabilidades.
- Los mensajes muy cortos (1-3 palabras) son mucho menos fiables, al igual que el punyabi, tamil y guyarati romanizados (65-76% en el test de chat).
- El texto vacio o compuesto solo por emojis recibe igualmente una etiqueta, a veces con probabilidad alta; hay que filtrarlos antes.
- Devuelve una sola etiqueta por mensaje; para mensajes mezclados hay que usar indic-chat-wordlid-small, que etiqueta palabra por palabra.
- Los idiomas fuera de la lista deberian salir como `other`, pero idiomas indicos relacionados a veces reciben una de las 12 etiquetas.
- No es un modelo de chat: no genera texto y no puede usarse directamente en Ollama o LM Studio sin el cliente `detect.py` y `head.npz`.
- Los resultados de los 11.984 mensajes de desarrollo son mas optimistas que el rendimiento en chat real.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento en la model card original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/indic-chat-lid-small-GGUF
- Modelo original: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo por palabra (wordlid): https://huggingface.co/altslate/indic-chat-wordlid-small
- llama.cpp: https://github.com/ggerganov/llama.cpp
