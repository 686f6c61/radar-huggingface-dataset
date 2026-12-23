# hvkmjij2011/isimsiz-244m-chat

## Resumen

`isimsiz-244m-chat` es un modelo de generacion de texto en turco de 244 millones de parametros, desarrollado por el usuario de Hugging Face `hvkmjij2011`. Se trata de un GPT-2 pequeño (24 capas, dimension de embedding 864, 12 cabezas de atencion, vocabulario de 32.002 tokens y ventana de contexto de 3.072 tokens) preentrenado sobre Wikipedia en turco y ajustado posteriormente mediante SFT completo con datos sinteticos de conversacion en formato ChatML.

El modelo resuelve un caso de uso muy acotado: experimentacion con modelos de chat ligeros en turco y estudio de tecnicas de fine-tuning sobre bases pequenas. No esta pensado para produccion ni para tareas que requieran precision factual. Su relevancia es principalmente didactica: el repositorio incluye los notebooks de entrenamiento (fases r6 y r7) y graficas de metricas, lo que permite reproducir el proceso completo en hardware consumer (Kaggle T4 x2, fp16, aproximadamente 2,6 horas en total).

El autor advierte explicitamente en la model card de que el modelo no es fiable para aportar informacion factual y que produce alucinaciones y bucles de repeticion con frecuencia. La licencia es CC0-1.0, por lo que no hay restricciones de uso comercial, aunque la calidad del modelo limita seriamente su aplicabilidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 245.566.080 (aprox. 244M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion a traves de transformers/llama.cpp si se convierte) |
| Idiomas soportados | turco (tr) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors |

Capacidades tecnicas adicionales segun la model card: 24 capas, dimension de embedding 864, 12 cabezas de atencion, vocabulario de 32.002 tokens, formato de chat ChatML con `<|im_start|>` / `<|im_end|>` y token de fin de secuencia `</s>` (id 2). Dato adicional: el tamano del repositorio es de 1,0 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2, con 24 capas, dimension de embedding 864, 12 cabezas de atencion y vocabulario de 32.002 tokens. El modelo parte de una base preentrenada sobre Wikipedia en turco y se ajusta mediante supervised fine-tuning (SFT) completo en dos fases, con la perdida calculada unicamente sobre los tokens del asistente.

La primera fase (r6) utiliza un dataset sintetico de conversacion denominado "sohbet-sentetik v5": 9.027 ejemplos de entrenamiento y 200 de validacion, equivalentes a 8,7 millones de tokens, durante 4 epocas, con un pico de learning rate de 7e-5 (constante en la primera mitad y coseno lento despues, con suelo de 1,4e-5). La mejor perdida de validacion fue 3,4771 (perplejidad 32,4). La segunda fase (r7) continua desde el final de r6 con un dataset de "konu-dagitma v1": 3.434 ejemplos de entrenamiento y 200 de validacion (4,4 millones de tokens), durante 2 epocas, con pico de learning rate de 4e-5 (descenso lento, suelo de 8e-6). La mejor perdida de validacion fue 2,9389 (perplejidad 18,9). El autor advierte que los conjuntos de validacion de ambas fases son distintos, por lo que las perdidas no son directamente comparables.

El proposito del dataset de la fase r7 es evitar que el modelo se "enganche" al primer tema: se encadenan pares de pregunta-respuesta de temas independientes en conversaciones de 2 a 6 mensajes de usuario, de modo que el asistente siempre responde al ultimo mensaje. El entrenamiento se realizo en Kaggle T4 x2 en fp16, con un coste total aproximado de 2,6 horas y checkpoints cada 0,5 epocas. Los pesos publicados corresponden al ultimo checkpoint (`r7_epoch2`).

## Capacidades

- Generacion de texto en turco en formato conversacional ChatML.
- Soporte de system prompt opcional dentro del formato ChatML.
- Mantenimiento de conversaciones multi-turno de 2 a 6 mensajes, con capacidad limitada de recuperar informacion del contexto ("cual fue mi primera pregunta" funciona segun el autor).
- Cambio de tema entre mensajes: la fase r7 mejora de forma notable la capacidad de responder a una nueva pregunta en el segundo turno sin quedarse anclado al tema inicial.
- Generacion con parametros de muestreo recomendados: temperatura aproximada de 0,3, top_p de 0,9 y penalizacion de repeticion de aproximadamente 1,15, con tokens de parada `32001` (`<|im_end|>`) y `2` (`</s>`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Experimentacion academica con SFT en turco: el repositorio incluye los notebooks de las fases r6 y r7 y las graficas de metricas, por lo que sirve como referencia reproducible para estudiar como afecta el diseno del dataset sintetico (por ejemplo, el encadenado de temas) al comportamiento conversacional de un modelo pequeño.
- Prototipado de interfaces de chat en turco: puede integrarse en demos de bajo coste para validar pipelines de inferencia con transformers o text-generation-inference, dado que el modelo es compatible con endpoints y con la libreria transformers.
- Estudio de tecnicas de mitigacion de repeticion: con temperatura de 0,3, top_p de 0,9 y penalizacion de 1,15 se puede analizar el efecto de los hiperparametros de decodificacion en un modelo de 244M, comparando con decodificacion greedy (que segun el autor entra frecuentemente en bucles).
- Evaluacion de cuantizacion y despliegue en hardware limitado: al ser un modelo de 244M y 1,0 GB en safetensors, es adecuado para probar conversiones a GGUF y despliegue en CPU o GPU consumer con llama.cpp u Ollama.
- Generacion de respuestas conversacionales de dominio muy restringido: en escenarios donde las respuestas se limitan a temas presentes en el dataset sintetico de entrenamiento, puede producir respuestas coherentes de forma local y sin coste de API.
- Docencia sobre alineacion y limites de modelos pequenos: el modelo ilustra de forma clara por que la capacidad del modelo base y la cantidad de preentrenamiento son el cuello de botella principal, tal como senala el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion del entrenamiento:

| Fase | Dataset | Epochs | Mejor perdida de validacion | Perplejidad |
|---|---|---|---|---|
| r6 | sohbet-sentetik v5 (9.027 train / 200 val, 8,7M tokens) | 4 | 3,4771 | 32,4 |
| r7 | konu-dagitma v1 (3.434 train / 200 val, 4,4M tokens) | 2 | 2,9389 | 18,9 |

El autor indica que los conjuntos de validacion de r6 y r7 son distintos y que las perdidas no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (244M parametros) mas el overhead de activaciones y cache KV para 3.072 tokens de contexto; en la practica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU. El entrenamiento se realizo en Kaggle T4 x2 en fp16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo esta etiquetado como endpoints_compatible), y mediante conversion a GGUF, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo es un GPT-2 de 244M con contexto de 3.072 tokens y licencia CC0-1.0, orientado exclusivamente al turco; no se han encontrado en la informacion disponible modelos comparables con datos verificables para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Idioma | Licencia | Benchmarks |
|---|---|---|---|---|---|
| isimsiz-244m-chat | 244M | 3.072 | turco | CC0-1.0 | no disponibles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no es fiable para aportar informacion factual: produce fechas, numeros y nombres inventados con frecuencia.
- Bucles de repeticion frecuentes, especialmente en respuestas largas y con decodificacion greedy.
- En temas no presentes en el dataset de entrenamiento (por ejemplo, programacion) puede generar texto sin sentido.
- La causa principal de estas debilidades, segun el autor, no es el dataset de fine-tuning sino la capacidad del modelo base y la cantidad de preentrenamiento.
- El propio autor describe el modelo en la model card como "aşırı sarhoş" (excesivamente ebrio), indicando que responde de forma incoherente a algunos temas y mezcla conceptos.
- Solo soporta turco; no hay capacidades multilingues documentadas.
- La ventana de contexto es de 3.072 tokens, insuficiente para documentos largos o conversaciones extensas.
- Aunque la licencia CC0-1.0 no impone restricciones de uso comercial, la calidad del modelo desaconseja su uso en produccion.
- Modelo de investigacion y experimentacion segun la propia model card; no apto para aplicaciones donde la exactitud sea critica.

## Enlaces

- Hugging Face: https://huggingface.co/hvkmjij2011/isimsiz-244m-chat
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
