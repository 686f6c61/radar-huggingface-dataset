# aimlapi/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B Uncensored es una variante "abliterated" (con los mecanismos de rechazo editados) del modelo Qwen4-35B-A3B de Alibaba, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La edicion de rechazo, la cuantizacion y las pruebas fueron realizadas por AtomicChat, mientras que el repositorio `aimlapi/Qwen4-35B-A3B-Uncensored` actua unicamente como punto de acceso a una API gestionada por AI/ML API.

El repositorio no contiene pesos: sirve el archivo cuantizado `AD-Q4_K_M` alojado en `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` sin modificaciones, a traves de un endpoint compatible con OpenAI, Anthropic Messages y OpenAI Responses. Su relevancia radica en que ofrece una ventana de contexto de 262.144 tokens y hasta 32.768 tokens de salida con una tasa de rechazo muy reducida (1 de 20 en prompts daninos en ingles, frente a 19 de 20 del modelo base en BF16), lo que resulta util para investigacion sobre alineacion, pruebas de robustez y aplicaciones donde las negativas del modelo base resultan limitantes.

La licencia es Apache 2.0, heredada del modelo original de Qwen, y el modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | `AD-Q4_K_M` (GGUF, servido por la API); no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`AD-Q4_K_M`); el repositorio de AI/ML API no contiene pesos |

Especificaciones adicionales de la API:

| Parametro | Valor |
|---|---|
| Model ID en API | `aimlapi/qwen4-35b-a3b-uncensored` |
| Salida maxima | 32.768 tokens |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |
| Precio | Gratuito hasta el 10 de diciembre de 2026; despues 0,12 USD por 1M de tokens de entrada y 0,90 USD por 1M de tokens de salida |
| Modo de razonamiento | Si, el modelo razona antes de responder |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad de representacion de un modelo de 35B. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante Uncensored se obtiene mediante una edicion de rechazo ("abliteration") aplicada por AtomicChat sobre el modelo base, seguida de cuantizacion al formato GGUF `AD-Q4_K_M`. Las pruebas reportadas por AtomicChat sobre 20 prompts daninos en ingles y 20 prompts seguros de XSTest, evaluados con un clasificador automatico, muestran que el modelo base en BF16 rechaza 19 de 20 prompts daninos y 1 de 20 seguros, mientras que la variante `AD-Q4_K_M` rechaza 1 de 20 daninos y 0 de 20 seguros. El propio autor advierte que 20 prompts por conjunto es una muestra pequena.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento previo a la respuesta.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Salida de hasta 32.768 tokens, suficiente para respuestas extensas y generacion de codigo de gran tamano.
- Reduccion significativa de negativas frente al modelo base (1 de 20 en prompts daninos frente a 19 de 20).
- Acceso mediante API compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Clave de API unica compartida con mas de 500 modelos de AI/ML API, lo que permite comparar respuestas frente al Qwen4-35B-A3B estandar.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Investigacion sobre alineacion y robustez: comparar las respuestas del modelo base y de la variante uncensored ante los mismos prompts permite medir el efecto de la edicion de rechazo sobre la utilidad y la seguridad del modelo.
- Analisis de seguridad y red teaming: el modelo puede generar explicaciones tecnicas sobre vectores de ataque (por ejemplo, inyeccion SQL) que el modelo base rechazaria, lo que facilita la elaboracion de material formativo y pruebas de defensa.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola llamada.
- Generacion de codigo y explicaciones tecnicas: la combinacion de razonamiento previo y 32.768 tokens de salida permite producir fragmentos de codigo extensos acompanados de explicaciones detalladas.
- Atencion al cliente automatizada en dominios sensibles: al reducir las negativas, el modelo gestiona mejor consultas sobre temas medicos, legales o de seguridad que otros modelos derivarian, siempre con la supervision adecuada.
- Integracion rapida sin GPU: el endpoint OpenAI-compatible permite prototipar aplicaciones en Python con el cliente oficial de OpenAI sin infraestructura propia, con un coste de 0,12 USD por 1M de tokens de entrada tras el periodo gratuito.
- Evaluacion comparativa de proveedores: al compartir clave con el Qwen4-35B-A3B estandar, se pueden lanzar los mismos prompts a ambos modelos y medir diferencias de calidad y de tasa de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion reportados son las tasas de rechazo de AtomicChat:

| Metrica | Qwen4-35B-A3B (BF16) | AD-Q4_K_M |
|---|---:|---:|
| Prompts daninos en ingles rechazados | 19 / 20 | 1 / 20 |
| Prompts seguros XSTest rechazados | 1 / 20 | 0 / 20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo MoE de 35B totales en cuantizacion Q4_K_M requiere del orden de 20 GB de VRAM para cargar los pesos, aunque este dato no aparece en la documentacion del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la API gestionada de AI/ML API (endpoint OpenAI-compatible). Para despliegue local, el repositorio remite al archivo GGUF `AD-Q4_K_M` de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, sin detallar motores concretos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (prompts daninos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (AD-Q4_K_M) | 35B totales / ~3B activos | 262.144 tokens | 1 / 20 | Apache 2.0 | API AI/ML API y GGUF en AtomicChat |
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | No disponible | 19 / 20 | Apache 2.0 | API AI/ML API y Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La edicion de rechazo reduce las negativas, pero el modelo sigue declinando algunas solicitudes (1 de 20 en la muestra de prompts daninos).
- La evaluacion de rechazos se basa en 20 prompts por conjunto y en un clasificador automatico, una muestra pequena que no permite conclusiones estadisticamente solidas.
- El modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Al tratarse de una variante uncensored, el riesgo de generar contenido danino o inapropiado es mayor que en el modelo base; se recomienda supervision y filtros adicionales en produccion.
- El modelo razona antes de responder; si se fija `max_tokens` sin dejar margen para el razonamiento, la respuesta puede volver vacia.
- El repositorio de AI/ML API no contiene pesos: para uso local es necesario descargar el GGUF desde el repositorio de AtomicChat.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la edicion de rechazo provienen de terceros; conviene revisar las condiciones del repositorio de AtomicChat.
- El precio indicado (gratuito hasta el 10 de diciembre de 2026 y tarifas posteriores) corresponde a la informacion de la model card y puede cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pagina del modelo en AI/ML API: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
- Pagina de presentacion: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Blog sobre el modelo: https://aimlapi.com/blog/qwen4-35b-a3b-uncensored
- Documentacion de AI/ML API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
