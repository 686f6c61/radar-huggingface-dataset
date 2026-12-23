# dariumi/Daria-215M-Chat-v3

## Resumen

Daria 215M Chat v3 es un modelo de lenguaje causal de tipo transformer, desarrollado por el usuario dariumi, disenado para generacion de texto conversacional en ruso e ingles. Cuenta con 213.945.344 parametros, una longitud de contexto de hasta 4096 tokens y un vocabulario de 32.768 tokens. Su arquitectura sigue el esquema de Qwen3 (16 bloques, 16 cabezas de consulta y 4 cabezas de clave-valor), lo que permite cargarlo con las clases estandar de Transformers.

El modelo fue preentrenado con 32,1 mil millones de tokens y posteriormente ajustado para dialogo con el dataset Vikhrmodels/GrandMaster-PRO-MAX, usando conversaciones en ruso e ingles de hasta 1024 tokens. Se trata de una version experimental orientada a la investigacion y al reentrenamiento, no a un uso en produccion sin validacion previa. Su relevancia radica en ser un ejemplo de modelo pequeno (215M) entrenado desde cero con un pipeline reproducible y metricas de ajuste publicadas.

La model card documenta de forma transparente sus limitaciones: el modelo puede repetirse, incumplir el formato de instrucciones y fallar en calculos, traducciones y tareas de seguimiento de instrucciones. El ajuste conversacional redujo la entropia cruzada media de las respuestas de 2,0674 a 1,7577 sobre 1038 dialogos reservados, aunque el propio autor advierte que esta metrica no mide la veracidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (esquema compatible con Qwen3) |
| Parametros totales | 213.945.344 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de Transformers) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Bloques | 16 |
| Cabezas de consulta | 16 |
| Cabezas de clave-valor | 4 |
| Vocabulario | 32.768 tokens |
| Tokens de preentrenamiento | 32,1 mil millones |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 16 bloques, 16 cabezas de consulta y 4 cabezas de clave-valor (esquema de atencion agrupada), con un vocabulario de 32.768 tokens y una ventana de contexto maxima de 4096 tokens. Los pesos se presentan en formato compatible con Qwen3 para su uso con Transformers. El preentrenamiento se realizo sobre 32,1 mil millones de tokens.

El ajuste conversacional utilizo el dataset Vikhrmodels/GrandMaster-PRO-MAX, compuesto por dialogos en ruso e ingles de hasta 1024 tokens, considerando unicamente respuestas completas del asistente. El checkpoint seleccionado corresponde al paso 5219, tras procesar 53.595 ejemplos y 31.351.099 tokens de entrada. Sobre 1038 dialogos reservados, la entropia cruzada media por token de las respuestas bajo de 2,0674 a 1,7577; 64 dialogos adicionales se emplearon para seleccionar los pesos. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Soporte de plantilla de chat mediante `apply_chat_template` de Transformers.
- Generacion autoregresiva con parametros de control como `repetition_penalty` y `no_repeat_ngram_size`.
- Capacidad basica de respuesta a preguntas factuales simples (el autor indica que identifica Paris como capital de Francia).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- No se documenta capacidad multilingue mas alla de ruso e ingles.

## Casos de uso

- Prototipado de chatbots conversacionales en ruso: el modelo puede gestionar turnos simples de conversacion con hasta 4096 tokens de contexto, adecuado para pruebas de concepto en entornos de investigacion donde se requiera un modelo pequeno y de bajo coste computacional.
- Experimentacion academica en ajuste fino: al ser un modelo de 215M con licencia no especificada y pipeline documentado, sirve como base para estudiar tecnicas de SFT y evaluacion de entropia cruzada en dialogos.
- Generacion de texto en ingles y ruso para tareas de baja exigencia: redaccion de respuestas cortas o completado de texto en aplicaciones internas donde no se requiera precision factual.
- Benchmarking de tecnicas de decodificacion: el autor documenta el efecto de `repetition_penalty` y `no_repeat_ngram_size` sobre la finalizacion de respuestas, lo que permite usar el modelo para comparar estrategias de generacion.
- Educacion y formacion en LLM: su tamano reducido (0,9 GB en safetensors) facilita la inspeccion de pesos, la comprension de arquitecturas transformer y la reproduccion de pipelines de entrenamiento en equipos modestos.
- Evaluacion de riesgos de alucinacion: al documentarse fallos concretos (calculos aritmeticos, traduccion, seguimiento de instrucciones), el modelo puede emplearse en estudios sobre fiabilidad de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de ajuste conversacional:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Entropia cruzada media por token de respuesta (1038 dialogos reservados) | 2,0674 | 1,7577 |

Ademas, se documenta una prueba cualitativa de generacion: con generacion voraz sin penalizaciones, ninguno de los 8 intentos de respuesta se completo en 96 tokens nuevos; con `repetition_penalty` 1.12, `no_repeat_ngram_size` 8 y limite de 512 tokens, se completaron 4 de 8 respuestas. El autor advierte que se cambiaron simultaneamente el limite y los ajustes, por lo que no puede atribuirse el efecto a la penalizacion por si sola.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,86 GB solo para pesos (213,9M parametros x 4 bytes), mas overhead de activaciones y cache KV para 4096 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,43 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,21 GB; en 4 bits: aproximadamente 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU con suficiente RAM.
- Opciones de despliegue: Transformers (documentado en la model card con Transformers 5.16.1), text-generation-inference (tag incluido en el repositorio) y endpoints compatibles. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM, aunque el formato safetensors y la arquitectura Qwen3 podrian facilitar su conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Daria 215M Chat v3 | 213,9M | 4096 | ru, en | No disponible | Entropia cruzada 1,7577 en dialogos reservados |
| Qwen3 (variantes pequenas) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |
| Modelos de ~200M en Hugging Face | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. La arquitectura es compatible con Qwen3, por lo que las variantes pequenas de esa familia serian las candidatas naturales a comparar, pero no se aportan sus especificaciones en el material disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor documenta errores en calculos (no resolvio 17 + 25), en traduccion de un saludo simple y en el seguimiento de instrucciones (no respondio con una sola palabra cuando se le pidio).
- Tendencia a la repeticion: con generacion voraz sin penalizaciones, ninguna de las 8 respuestas de prueba se completo en 96 tokens nuevos.
- Incumplimiento de formato: el modelo puede violar el formato de instruccion y no garantiza respuestas correctas aunque las complete.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: solo ruso e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Limitacion de contexto: 4096 tokens; el ajuste conversacional se realizo con dialogos de hasta 1024 tokens, por lo que el comportamiento en contextos cercanos al limite no esta validado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Caveat de produccion: el propio autor indica que la version esta destinada a experimentos y a reentrenamiento posterior, no a uso en produccion sin validacion.
- La metrica de entropia cruzada no mide la veracidad de las respuestas, segun advierte explicitamente la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dariumi/Daria-215M-Chat-v3
- Dataset de ajuste: Vikhrmodels/GrandMaster-PRO-MAX (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
