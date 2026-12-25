# mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM

## Resumen

Nanbeige4.3-3B-Chiseled-LiteRT-LM es una conversion a formato LiteRT-LM (`.litertlm`) del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, un fine-tune de Nanbeige/Nanbeige4.3-3B orientado a reducir el numero de tokens de finalizacion y mejorar la precision media respecto al modelo base segun la evaluacion propia del autor del fine-tune. La conversion la firma el usuario de Hugging Face mlboydaisuke y esta pensada para inferencia on-device en CPUs, con soporte verificado en Linux y en el SoC de un Pixel 11 Pro.

El modelo base es un transformer "looped": cada token atraviesa sus 22 capas dos veces, lo que da lugar a un modelo de 3B parametros con un coste de computo equivalente a mayor profundidad efectiva. La conversion elimina las dependencias de un runtime de GPU y empaqueta los pesos en grafos LiteRT con activaciones en coma flotante, ofreciendo variantes int4 (2,58 GB) e int8 (4,2 GB).

Su relevancia actual radica en que demuestra que un modelo de 3B con razonamiento activado por defecto puede ejecutarse en CPU de movil o portatil sin GPU dedicada, con un pico de memoria residente de 4,2 GB en la variante int4. La fecha de creacion del repositorio (diciembre de 2026) y su escasa difusion (71 descargas) lo sitúan como una conversion experimental mas que como un artefacto de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas recorridas dos veces por token) |
| Parametros totales | 3B (familia Nanbeige4.3-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (contexto efectivo del archivo convertido; el modelo original admite entradas mucho mas largas) |
| Tipos de cuantizacion | int4 (bloques de 32, tabla de embeddings en 8 bits) e int8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM), grafos de prefill de 128 tokens y decode, con activaciones float |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer recurrente ("looped"): cada token pasa dos veces por las mismas 22 capas antes de producir la salida. Este diseno incrementa la profundidad efectiva sin aumentar el numero de pesos, algo habitual en modelos pequenos que buscan mejorar el razonamiento con un presupuesto de parametros limitado. Sobre ese base, WarCollarIndustries aplico un fine-tune denominado "Chiseled", cuyo proposito declarado es reducir el consumo medio de tokens de finalizacion y elevar la precision global en una evaluacion propia de cinco conjuntos de pruebas.

La conversion a LiteRT-LM se realizo con la herramienta hf-to-litertlm (commit ae1cf2e) a partir de la revision 3dac7ece del modelo Chiseled. Cada archivo `.litertlm` contiene un grafo de prefill de 128 tokens y un grafo de decode con activaciones en coma flotante; los pesos se cuantizan a int4 en bloques de 32 (con la tabla de embeddings en 8 bits) o a int8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino, con trazas de razonamiento activadas por defecto (el runtime devuelve la traza por separado en el campo `reasoning_content` de la respuesta).
- Razonamiento aritmetico basico: la model card muestra un ejemplo resuelto correctamente (calculo de velocidad media a partir de distancia y tiempo).
- Conversaciones multi-turno mediante el objeto de conversacion de LiteRT-LM, aunque el uso multi-turno no fue probado explicitamente en estos archivos.
- Razonamiento desactivable mediante `thinking_config` (la opcion no se probo con estos archivos).
- Ejecucion on-device sin GPU en CPUs x86 con Linux (Python 3.10+) y en el SoC de un Pixel 11 Pro mediante el binario de linea de comandos de LiteRT-LM para Android.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente de calculo y preguntas cortas en dispositivos moviles: el modelo resuelve operaciones aritmeticas y preguntas de una sola vuelta con respuestas verificadas en un Pixel 11 Pro, lo que encaja en apps Android que necesitan inferencia local sin conexion.
- Resumen o transformacion de texto breve en aplicaciones de escritorio Linux: con un contexto efectivo de 4.096 tokens, sirve para tareas de entrada unica (clasificacion, extraccion, reescritura de parrafos) donde no se requiere memoria conversacional larga.
- Prototipado de inferencia on-device en CPU: util para equipos que quieren validar el flujo `.litertlm` y la API `litert-lm-api` antes de comprometerse con un despliegue movil, dado que la conversion ocupa poco y no exige GPU.
- Educacion y demostraciones de razonamiento local: la traza de razonamiento separada permite mostrar el proceso de resolucion de problemas sin exponerla al usuario final si el cliente la filtra.
- Procesamiento de documentos breves en chino o ingles en entornos con restricciones de memoria: la variante int4 (pico de 4,2 GB de memoria residente) permite ejecutar el modelo en portatiles sin GPU dedicada.
- Visionado y revision de calidad de conversiones LiteRT-LM: al ser una conversion reciente con checks de equivalencia semantica frente al modelo original, sirve como referencia para comparar comportamiento entre variantes int4 e int8 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el fine-tune Chiseled reporta, en su propia evaluacion de cinco conjuntos de pruebas, un menor uso medio de tokens de finalizacion y una mayor precision global que Nanbeige4.3-3B, pero la conversion solo verifica equivalencia semantica con Chiseled en ocho preguntas cortas y no reproduce esas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no se ejecuto en GPU, por lo que no hay mediciones de VRAM. En CPU, el pico de memoria residente reportado es de aproximadamente 4,2 GB para el archivo int4 y 5,6 GB para el int8.
- GPU recomendadas: no disponibles. El unico backend verificado es CPU (Linux x86 y SoC de Pixel 11 Pro).
- Cabe en GPU consumer: no hay datos. En equipos sin GPU, el archivo int4 cabe en un sistema con al menos 4,5 GB de RAM libre; el int8 requiere al menos 6 GB.
- Opciones de despliegue: LiteRT-LM (`litert-lm-api==0.20.1` en Python, o el binario de linea de comandos para Android). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. En las pruebas en CPU, cada archivo tardo varios minutos en completar la respuesta, incluyendo la carga del modelo; la model card indica que la velocidad "se sigue optimizando".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled-LiteRT-LM | 3B | 4.096 (en el archivo convertido) | Apache 2.0 | .litertlm, LiteRT-LM en CPU | Conversion on-device verificada en Pixel 11 Pro y Linux |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled | 3B | Contexto original, "mucho mas largo" segun la card | no disponible | Safetensors (presumible por el base) | Modelo de origen del fine-tune |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | no disponible | no disponible | Modelo base con arquitectura looped |

La model card no aporta datos de contexto ni licencia del modelo original ni del fine-tune, por lo que no es posible establecer una comparativa cuantitativa de rendimiento; la comparacion se limita a parametros, formato de despliegue y contexto efectivo del archivo convertido.

## Limitaciones y advertencias

- Contexto limitado a 4.096 tokens en estos archivos, que cubre el template de chat, los turnos previos, el mensaje nuevo y la traza de razonamiento generada. Si un mensaje no cabe, la solucion indicada es iniciar una conversacion nueva con un mensaje mas corto.
- Comportamiento documentado de errores en versiones anteriores de LiteRT-LM: con 0.19.1 se devuelve `RESOURCE_EXHAUSTED` cuando un mensaje no cabe, con 0.19.2 `INVALID_ARGUMENT` para mensajes de 4.096 tokens o mas, y en ambos casos los mensajes posteriores de la misma conversacion siguen fallando.
- Limite de 10 minutos en llamadas bloqueantes `send_message` (presente en la fuente de 0.20.1 y verificado en 0.18.1, 0.19.0 y 0.20.0): las respuestas largas fallan con `DEADLINE_EXCEEDED`. La llamada asincrona `send_message_async` no se detuvo a los 10 minutos en 0.20.0.
- Gestion del KV cache con razonamiento activado: LiteRT-LM elimina la traza de razonamiento del KV cache tras cada respuesta y vuelve a hacer prefill del ultimo turno sin ella; en 0.20.1 la respuesta en streaming se marca como terminada mientras ese refill ocurre en segundo plano.
- Estabilidad en Galaxy S26 GPU no verificada: con una conversion int8 anterior del base Nanbeige4.3-3B, el servidor de sistema Android se reinicio durante la primera ejecucion en la GPU del Galaxy S26 (sin reinicio del telefono). Estos archivos no se probaron en ese dispositivo.
- Sin probar: GPU, NPU, Mac, iPhone, chat multi-turno y telefonos distintos del Pixel 11 Pro; el archivo int8 no se ejecuto en ningun telefono.
- La evaluacion de calidad se limita a ocho preguntas cortas con equivalencia semantica frente al modelo original; no sustituye una bateria de benchmarks.
- Riesgo de alucinacion en tareas largas o fuera del dominio verificado: al ser un modelo de 3B con contexto reducido, la fiabilidad cae fuera de preguntas cortas.
- Licencia Apache 2.0 en el repositorio de la conversion, sin restricciones de uso comercial declaradas en la informacion disponible; no obstante, la licencia del modelo base y del fine-tune no se indica en la card, por lo que conviene verificarla antes de produccion.
- Scikit de despliegue experimental: 71 descargas y 0 likes en el momento de la consulta; el propio autor describe la velocidad como pendiente de optimizar y advierte de que la conversion solo comprueba equivalencia con Chiseled, no la afirmacion de mejora frente a Nanbeige4.3-3B.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM
- Modelo base (fine-tune): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Revision concreta del base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled/tree/3dac7ece33bef560674f55c87060eb9a02af9a08
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
- Archivo int4: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int4.litertlm
- Archivo int8: https://huggingface.co/mlboydaisuke/Nanbeige4.3-3B-Chiseled-LiteRT-LM/blob/main/Nanbeige4.3-3B-Chiseled_int8.litertlm
