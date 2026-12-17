# kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF

## Resumen

Ling-3.2-air-ROCmFP4-STRIX-GGUF es una cuantizacion en formato GGUF del modelo inclusionAI/Ling-3.2-air, un modelo de mezcla de expertos (MoE) de 124B parametros con 5,5B parametros activos por token, vision integrada y una ventana de contexto de 262.144 tokens. La publica el usuario kingjones777 y esta optimizada especificamente para el hardware AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con ROCm 7.2.4, mediante una receta de cuantizacion denominada ROCmFP4 STRIX.

El modelo base pertenece a la familia `bailingmoe3` de inclusionAI y combina atencion lineal (KDA) con atencion multi-cabeza latente en una arquitectura hibrida de 42 capas, con 512 expertos (8 activos por token mas uno compartido) y una capa de prediccion multi-token. Esta cuantizacion reduce el peso a 69,81 GB (mas un proyector de vision de 0,88 GB), lo que permite ejecutar el modelo en un equipo con 128 GB de memoria unificada, un escenario inusual para un modelo de esta escala.

Su relevancia radica en que ofrece un camino practico para servir un MoE de 124B con vision y contexto largo en hardware de consumo/estacion de trabajo AMD, con mediciones publicadas de rendimiento (597,3 tok/s de prompt processing y 44,7 tok/s de generacion) y perplexidad (5,8808 frente a 5,8345 del Q4_0 estandar). La licencia MIT del modelo base se hereda en esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3`: 42 capas en grupos de seis (cinco capas de atencion lineal KDA y una de atencion multi-cabeza latente), las dos primeras densas; 512 expertos, 8 activos por token, mas un experto compartido; una capa de prediccion multi-token; vocabulario de 157.184 tokens |
| Parametros totales | 127.486.405.600 (aproximadamente 127,5B; el autor indica 124B) |
| Parametros activos | 5,5B por token |
| Longitud de contexto | 262.144 tokens (en la configuracion de servicio del autor se usa `--context 32768`) |
| Tipos de cuantizacion | ROCmFP4 STRIX (Q4_0 con matriz de importancia, cabeza y embeddings Q6_K, bloque MTP Q8_0, router y convoluciones F32); el repositorio tambien incluye un archivo Q4_0 estandar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo de 69,81 GB + proyector de vision bf16 de 0,88 GB) |

## Arquitectura y entrenamiento

La arquitectura `bailingmoe3` organiza 42 capas en grupos de seis: cinco capas de atencion lineal del tipo KDA (kernelized linear attention) seguidas de una capa de atencion multi-cabeza latente (MLA). Las dos primeras capas son densas y el resto emplea mezcla de expertos con 512 expertos, de los cuales se activan 8 por token mas un experto compartido. Incluye una capa de prediccion multi-token (MTP) que puede usarse para decodificacion especulativa y un vocabulario de 157.184 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La cuantizacion se genero con la receta `superroc-quant` STRIX a partir del modelo en BF16 usando la matriz de importancia publicada en bartowski/Ling-3.2-air-GGUF (revision `2073edb5`). La innovacion destacable de esta ficha concreta es la receta ROCmFP4 STRIX, disenada para el hardware gfx1151 de AMD, que mantiene la cabeza de salida y los embeddings en Q6_K para preservar calidad mientras comprime el resto a Q4_0.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato chat.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con proyector de vision bf16 incluido.
- Generacion de codigo (medida en el benchmark del autor: 42,8 tok/s de media en 6 prompts).
- Soporte de tool calling / function calling: el autor reporta 6/6 llamadas correctas con herramienta esperada, y llamadas requeridas y automaticas en una comprobacion servida.
- Soporte de conversaciones multi-turno con reutilizacion de cache de prompt (3.155 de 3.178 tokens reutilizados en el segundo turno de una conversacion de 3.134 tokens).
- Capacidad de razonamiento con modo thinking desactivable (la perplexidad se midio con thinking off).
- Contexto largo de hasta 262.144 tokens, aunque el autor recomienda usar la plantilla de chat para entradas largas.
- Capa de prediccion multi-token (MTP) disponible para decodificacion especulativa, aunque en esta maquina resulto mas lenta.

## Casos de uso

- Asistente local con vision en estacion de trabajo AMD: el modelo puede responder preguntas sobre imagenes y mantener conversaciones de seguimiento gracias a la ventana de 262.144 tokens y al proyector de vision incluido, ejecutandose integramente en un Ryzen AI Max+ 395 con 128 GB.
- Generacion de codigo en pipelines de desarrollo: con 42,8 tok/s de generacion de codigo y soporte de tool calling, puede integrarse en flujos de autocompletado o revision de codigo en local sin depender de la nube.
- Procesamiento de documentos tecnicos largos: la ventana de contexto permite leer documentos de decenas de miles de tokens en una sola pasada dentro de la plantilla de chat; el autor midio perplexidad de 5,8808 en un documento tecnico ingles de 11.467 tokens.
- Agentes multi-paso con herramientas: el soporte de tool calling (6/6 llamadas correctas) y de llamadas automaticas permite construir agentes que consulten APIs o ejecuten funciones, con la salvedad de que las llamadas forzadas (`tool_choice: "required"`) no estan aplicadas en esta familia.
- Atencion al cliente automatizada multi-turno: la reutilizacion de cache de prompt (3.155/3.178 tokens) reduce el coste de conversaciones largas y permite mantener contexto de sesion en un servidor local.
- Analisis de imagenes con seguimiento conversacional: la comprobacion servida del autor incluyo una pregunta sobre imagen con turno de seguimiento, lo que valida el caso de uso de inspeccion visual asistida.
- Servicio de inferencia en red local: el comando `superroc serve` expone un endpoint compatible con la API de OpenAI en `127.0.0.1:8080`, util para entornos aislados o de investigacion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.25.0, una peticion a la vez, temperatura 0, cache de prompt en frio:

| Medicion | ROCmFP4 STRIX | Q4_0 estandar |
|---|---:|---:|
| Prompt processing, prompt de 1.641 tokens | 597,3 tok/s | 612,5 tok/s |
| Prompt processing, prompt de 13.837 tokens | 534,5 tok/s | 563,1 tok/s |
| Prompt processing, prompt de 27.727 tokens | 463,3 tok/s | 483,8 tok/s |
| Generacion tras esos prompts (hasta 256 tokens) | 44,7 / 39,1 / 36,0 tok/s | 36,1 / 32,5 / 30,2 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens, media (rango) | 42,8 tok/s (42,8-42,9) | 34,8 tok/s (34,7-34,8) |
| Llamadas a herramienta con herramienta esperada, correctas | 6/6 | 6/6 |
| Perplexidad de documento tecnico ingles de 11.467 tokens (plantilla de chat, thinking off) | 5,8808 | 5,8345 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de modelo ocupa 69,81 GB y el proyector de vision 0,88 GB; con overhead de runtime se recomienda un equipo con 128 GB de memoria unificada, que es la configuracion medida por el autor.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo declarado y probado. No se han probado otras GPU con estos archivos.
- Cabe en GPU de consumo: si, en el caso concreto de un Ryzen AI Max+ 395 con 128 GB de memoria unificada; no cabe en GPU de consumo con 24 GB o menos.
- Opciones de despliegue: Super Roc (runtime de referencia, release 0.25.0 o superior) con el comando `superroc serve --host 127.0.0.1 --port 8080 llm --recipe tuned -m <modelo> --mmproj <proyector> --served-model-name ling-3.2-air --context 32768`. Otros runtimes no fueron probados por el autor con estos archivos.
- Latencia y throughput: prompt processing de 597,3 tok/s (1.641 tokens), 534,5 tok/s (13.837 tokens) y 463,3 tok/s (27.727 tokens); generacion de 44,7 tok/s tras el prompt corto y 36,0 tok/s tras el prompt largo; 42,8 tok/s en generacion de codigo.
- Nota de rendimiento: la decodificacion especulativa con la capa MTP (`--speculative mtp -d 1`) resulto mas lenta en esta maquina (37,5 frente a 44,7 tok/s), por lo que el autor no la usa en su comando de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-ROCmFP4-STRIX-GGUF (este) | 127,5B totales, 5,5B activos | 262.144 | MIT | GGUF, 69,81 GB | Cuantizacion ROCmFP4 optimizada para gfx1151 |
| inclusionAI/Ling-3.2-air | 127,5B totales, 5,5B activos | 262.144 | MIT | Modelo base en BF16 | Fuente de esta cuantizacion |
| bartowski/Ling-3.2-air-GGUF | 127,5B totales, 5,5B activos | 262.144 | MIT | GGUF con varias cuantizaciones (Q4_0 estandar, entre otras) | Matriz de importancia y proyector de vision usados por esta ficha |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Misma familia `bailingmoe3` segun el autor |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~100B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las llamadas a herramienta forzadas (`tool_choice: "required"` o funcion concreta) no estan aplicadas para esta familia: si el modelo responde sin llamada a herramienta, el servidor devuelve HTTP 502 con `tool_choice_unsatisfied`.
- Sin la plantilla de chat, el modelo pierde precision mas alla de unos 7.000 tokens de lectura unica; el autor recomienda usar la plantilla de chat para entradas largas (perplexidad en ventanas independientes de 512 tokens: 12,37 frente a 12,54).
- La decodificacion especulativa con la capa MTP empeora el rendimiento en el hardware medido (37,5 frente a 44,7 tok/s).
- Solo se ha probado con el runtime Super Roc 0.25.0; otros runtimes (llama.cpp, vLLM, Ollama, TGI) no estan verificados con estos archivos.
- La cuantizacion Q4_0 introduce una perdida de calidad medible frente al BF16: perplexidad de 5,8808 frente a la referencia del Q4_0 estandar de 5,8345.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base, por lo que no se pueden evaluar riesgos de sesgo ni cobertura linguistica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, debe validarse en produccion.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; la cuantizacion hereda la licencia del modelo base.
- El repositorio ocupa 70,7 GB y requiere hardware con memoria unificada de 128 GB para el despliegue medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizaciones de referencia (matriz de importancia y proyector de vision): https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release 0.25.0 de Super Roc: https://github.com/kingjones30/superroc/releases/tag/v0.25.0
- Documentacion del modelo en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/ling-3.2-air/README.md
