# M-o-r-p-h-e-u-s/SILY-1-Chat

## Resumen

SILY 1 0.4B A0.1B Chat es la version ajustada para conversacion del modelo base SILY 1 0.4B A0.1B, desarrollado por el usuario independiente M-o-r-p-h-e-u-s. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE) con una arquitectura poco convencional: un transformer con bucles donde cinco bancos de bloques se ejecutan varias veces compartiendo pesos, lo que da lugar a 33 aplicaciones de bloque por token con solo 476,9 millones de parametros totales y 113,5 millones activos. El modelo resuelve el problema de mantener una conversacion multi-turno con un formato de chat estricto, partiendo de un modelo base preentrenado con 13.400 millones de tokens de Dolma 3.

El ajuste de chat se realizo sobre 1,98 millones de filas de conversacion (1.050 millones de tokens) en una sola GPU RTX 3060 de 12 GB durante 53 horas, un hecho relevante porque demuestra que es posible afinar un MoE de este tipo en hardware de consumo. La perdida de validacion en chat bajo de 1,747 a 1,198 nats por token de respuesta. Es relevante ahora como ejemplo de arquitectura experimental (looped transformer con weight-sharing y expertos enrutados) y como caso de estudio de ajuste eficiente en GPU de gama media.

El modelo esta pensado exclusivamente para ingles, con una ventana de contexto de 1.024 tokens y licencia Apache 2.0. Su calidad es limitada: el propio autor advierte que las respuestas son gramaticales y coherentes, pero los hechos y la aritmetica no son fiables. Existe una version posterior, SILY-1.1-Chat, que el autor recomienda como sustituta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos; 5 bancos de 3 bloques (dos convoluciones con compuerta y un bloque de atencion), ejecutados en 2, 2, 3, 2 y 2 pasadas |
| Parametros totales | 476,9 M |
| Parametros activos | 113,5 M por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos en `model.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) mas tokenizer (`tokenizer.json`) y scripts de inferencia (`modeling.py`, `generate.py`, `chat.py`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles y reparto de pesos: cinco bancos de tres bloques cada uno (dos convoluciones con compuerta y un bloque de atencion) que se ejecutan en secuencia con 2, 2, 3, 2 y 2 pasadas respectivamente, sumando 33 aplicaciones de bloque por token. Cada banco contiene 253 expertos enrutados (se activan 4 por token) mas un experto siempre activo por pasada y bloque, compartido entre los bloques y pasadas del banco. La anchura es de 384 dimensiones con 6 cabezas de consulta y 3 de clave-valor. El tokenizer es un BPE a nivel de byte con 12.288 tokens, de los cuales 9 son especiales; los seis tokens de rol se dejaron sin usar en el preentrenamiento y se aprendieron durante el ajuste de chat.

El preentrenamiento uso 13.400 millones de tokens de Dolma 3 durante una epoca. El ajuste de chat consumio 1,98 millones de filas de conversacion y 1.050 millones de tokens en una sola epoca, durante 53 horas en una RTX 3060 de 12 GB. Los datasets de ajuste fueron smoltalk, Dolci-Instruct-SFT, Nemotron-SFT-Instruction-Following-Chat-v2, SlimOrca-Dedup, WildChat-4.8M, no_robots, databricks-dolly-15k y lmsys-chat-1m. No se documenta el uso de RLHF ni DPO; el ajuste parece ser SFT supervisado. La innovacion tecnica principal es la combinacion de bucles con reparto de pesos y expertos enrutados en un modelo de menos de 500 millones de parametros, lo que reduce el coste de inferencia al mantener solo 113,5 millones de parametros activos.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas gramaticales y centradas en el tema.
- Deteccion del final de turno: el modelo emite el token `<|/assistant|>` para cerrar la respuesta, lo que permite parar la generacion de forma fiable.
- Conversacion multi-turno con plantilla de chat estricta basada en `<|system|>`, `<|user|>` y `<|assistant|>`.
- Soporte de mensaje de sistema para modular el estilo de respuesta (por ejemplo, pedir respuestas breves).
- Generacion con multiples muestras por semilla (`--samples 4`) para explorar variantes de respuesta.
- Capacidades multilingues: no disponibles; el modelo solo esta entrenado en ingles.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Razonamiento multi-paso y uso como agente: no disponible; no se documenta.
- Modo de razonamiento explicito (thinking): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo mantiene el formato de chat y cierra sus turnos de forma limpia, lo que permite integrarlo en un bucle de dialogo sin postprocesado complejo. Es adecuado para demos y pruebas de concepto, no para produccion con requisitos de exactitud.
- Investigacion sobre arquitecturas con bucles y reparto de pesos: al incluir los scripts `modeling.py` y `generate.py`, sirve para estudiar el comportamiento de un transformer con bucles y MoE a pequena escala en una sola GPU.
- Experimentos de ajuste fino en hardware de consumo: el autor demuestra que 1.050 millones de tokens de chat se pueden procesar en una RTX 3060 en 53 horas, por lo que el modelo sirve como base para reproducir o variar el ajuste con recursos limitados.
- Generacion de respuestas de estilo controlado mediante mensaje de sistema: se puede usar para producir respuestas breves, con un tono concreto o con una longitud acotada, util en tareas de aumento de datos conversacionales.
- Evaluacion de plantillas de chat y tokenizers: al tener seis tokens de rol aprendidos durante el ajuste y una plantilla estricta, es un banco de pruebas para estudiar como afecta el formato al rendimiento de un modelo pequeno.
- Generacion de texto creativo corto en ingles (poemas, listas, sugerencias) dentro de la ventana de 1.024 tokens: el modelo produce respuestas coherentes en este rango, aunque no debe usarse para datos factuales.
- Educacion y divulgacion: como ejemplo didactico de MoE con expertos enrutados y experto compartido, el codigo y la model card permiten explicar el funcionamiento interno de este tipo de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de validacion en chat: 1,747 nats por token de respuesta antes del ajuste y 1,198 despues.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa aproximadamente 1,9 GB en el repositorio, lo que corresponde a unos 2 GB en fp32 (476,9 M de parametros). En bf16 se reduce a cerca de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor entreno en una RTX 3060 de 12 GB y la inferencia cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU, dado el reducido numero de parametros activos.
- Opciones de despliegue: el repositorio proporciona scripts propios en PyTorch (`modeling.py`, `generate.py`, `chat.py`) que requieren `torch` y `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura personalizada es probable que no funcionen sin adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SILY 1 0.4B A0.1B Chat | 476,9 M | 113,5 M | 1.024 | Apache 2.0 | Arquitectura con bucles y MoE; solo ingles; scripts propios |
| SILY 1.1 Chat | no disponible | no disponible | no disponible | Apache 2.0 (presumible) | Version posterior recomendada por el autor; datos no disponibles en la informacion |
| SILY 1 0.4B A0.1B Base | 476,9 M | 113,5 M | no disponible | Apache 2.0 | Modelo base sin ajuste de chat; misma arquitectura |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Fiabilidad factual baja: el propio autor advierte que los hechos y la aritmetica no son fiables; no debe usarse para respuestas que requieran exactitud.
- Riesgo de alucinacion alto, coherente con un modelo de menos de 500 millones de parametros y 1.050 millones de tokens de ajuste.
- Contexto muy limitado: 1.024 tokens; las conversaciones largas obligan a descartar los intercambios mas antiguos, lo que puede romper la coherencia.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Dependencia estricta de la plantilla de chat: el autor indica que el modelo se comporta mucho peor con cualquier otro formato, lo que limita su integracion en frameworks estandar.
- Sin soporte documentado de tool calling, agentes ni cuantizacion: la integracion en produccion requeriria trabajo adicional.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo experimental conviene validar su comportamiento antes de desplegarlo.
- Version obsoleta: el autor recomienda la version SILY-1.1-Chat como sustituta.
- Sin datos de sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1-Chat
- Modelo base: https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1-Base
- Version posterior: https://huggingface.co/M-o-r-p-h-e-u-s/SILY-1.1-Chat
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
