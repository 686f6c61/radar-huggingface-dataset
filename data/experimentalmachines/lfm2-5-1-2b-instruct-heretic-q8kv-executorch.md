# experimentalmachines/LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch es una version cuantizada y exportada a ExecuTorch del modelo LFM2.5-1.2B-Instruct-heretic, publicada por experimentalmachines el 28 de diciembre de 2026. El modelo base es un derivado "heretic" (una variante con las restricciones de rechazo reducidas) del LFM2.5-1.2B-Instruct de LiquidAI, y esta exportacion concreta esta pensada para inferencia en CPU de dispositivos Android mediante el backend XNNPACK.

La particularidad tecnica de este release es que la cache KV se almacena en 8 bits en lugar de 32, combinada con pesos cuantizados a 4 bits mediante la receta 8da4w con GPTQ. Se distribuyen cinco variantes .pte con ventanas de contexto fijas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, cada una de aproximadamente 0,80-0,83 GB, lo que permite ejecutar el modelo en memoria de un telefono de gama media. El modelo es relevante porque demuestra una via practica para reducir el coste de memoria y el tiempo de generacion en inferencia on-device sin depender de aceleradores dedicados, aunque el propio autor advierte de que estos ficheros no superan su control de calidad.

Con 1.200 millones de parametros, licencia LFM 1.0 y formato exclusivamente ExecuTorch, el modelo esta orientado a desarrollo movil y no a despliegue en servidores con GPU. Su repo ocupa 4,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.200 millones (segun el nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 / 4.096 / 8.192 / 16.384 / 32.768 tokens segun el fichero .pte elegido (ventana fija) |
| Tipos de cuantizacion | Pesos 8da4w (4 bits, GPTQ) con cache KV en 8 bits; el modelo base tiene una release equivalente con cache KV a 32 bits |
| Idiomas soportados | No disponible |
| Licencia | LFM 1.0 (lfm1.0, identificada como "other" con license_name: lfm1.0) |
| Formato de pesos | ExecuTorch .pte para CPU con XNNPACK (5 ficheros, uno por ventana de contexto) |

## Arquitectura y entrenamiento

El modelo procede de la familia LFM2.5 de LiquidAI en su variante de 1,2 mil millones de parametros, en la rama "Instruct-heretic" mantenida por alpharomercoma. La informacion disponible no detalla la arquitectura interna del modelo base (transformer, hibrida con SSM u otra), ni los datos de entrenamiento, numero de tokens, composicion del dataset o procesos de RLHF/DPO. Lo unico documentado es que la rama "heretic" es una variante del modelo Instruct estandar con las restricciones de rechazo modificadas.

La innovacion tecnica de esta publicacion es puramente de despliegue: los pesos se cuantizan a 4 bits con la receta 8da4w-GPTQ y la cache KV se almacena en 8 bits dentro de cada fichero ExecuTorch, con el ancho de cache fijado en el propio fichero. El autor indica que los pesos 4-bit se resolvieron de nuevo respecto a la release de cache 32-bit, por lo que ambos conjuntos no son identicos. Los ficheros se construyeron con ExecuTorch 1.5.1 y requieren esa version o superior, ademas de los kernels cuantizados y el operador personalizado llama::custom_quantized_sdpa.

## Capacidades

- Generacion de texto en modo instruct, mediante el pipeline text-generation.
- Razonamiento y conversacion multi-turno dentro de la ventana de contexto fija del fichero escogido.
- Soporte de tool calling o function calling: el control de calidad del autor se evalua precisamente sobre prompts de llamada a herramientas, lo que indica que esta capacidad esta presente, aunque no perfectamente preservada.
- Ejecucion completamente on-device en CPU Android a traves de XNNPACK, sin acceso a red.
- Inferencia con cache KV de 8 bits, que segun el estudio del autor acelera la escritura de respuestas entre 1,2 y 3,4 veces respecto a la cache de 32 bits con la ventana casi llena.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes de texto offline en Android: el fichero de 2.048 tokens (0,80 GB) permite mantener una conversacion corta en un telefono sin conexion, con la ventana dimensionada para el contexto de chat tipico.
- Automatizacion de tareas del sistema via tool calling: el modelo puede invocar funciones locales (calendario, notas, ajustes) siempre que el desarrollador acepte la reducida tasa de preservacion del primer token y valide las salidas.
- Clasificacion y etiquetado de texto en el dispositivo: tareas de prompts cortos y ventanas de 2.048 o 4.096 tokens, donde la cache KV de 8 bits reduce la huella de memoria sin penalizar mucho la lectura del prompt.
- Resumen de documentos largos en el propio telefono: la variante de 32.768 tokens (0,83 GB) permite procesar articulos o notas extensas en una sola pasada, con un coste de memoria acotado.
- Prototipado de aplicaciones moviles con ExecuTorch: util para equipos que quieran integrar un LLM en una app Android mediante las apps de referencia openweights o ExecuServe (donde el nombre corto del modelo termina en -q8kv).
- Evaluacion de cuantizacion en investigacion: el repo ofrece un punto de comparacion directo entre cache KV de 8 y 32 bits, con cinco ventanas distintas, para medir el impacto de la compression de cache en calidad y velocidad.
- Generacion de borradores de codigo o texto corto en entornos sin GPU: al ejecutarse solo en CPU con XNNPACK, es viable en dispositivos o equipos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una medida relativa interna: en su estudio de cuatro modelos, la cache de 8 bits escribio respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas y menos memoria usada, mientras que la lectura del prompt tardo aproximadamente lo mismo o algo menos. Los ficheros de este repo no han sido cronometrados en un telefono.

El unico control de calidad reportado es que el modelo conserva el primer token del modelo original en 5 de 12 prompts de los que estaba seguro, mientras que la release con cache de 32 bits acierta 12 de 12.

## Requisitos de hardware

- Memoria: cada fichero .pte ocupa entre 0,80 GB (2.048 a 8.192 tokens) y 0,83 GB (32.768 tokens); a eso hay que sumar el estado de ejecucion y la cache KV en 8 bits, cuyo coste exacto no esta documentado.
- GPU: no aplica; estos ficheros estan compilados para CPU con XNNPACK. No se mencionan GPU recomendadas.
- Compatibilidad consumer: disenado para CPU de moviles Android y para x86 (cinco de los ficheros de cache 8-bit, uno por familia de modelo, se probaron en 1.6.0 y 1.7.0 sobre x86).
- Software: ExecuTorch 1.5.1 o superior, con los kernels cuantizados y el operador personalizado llama::custom_quantized_sdpa.
- Aplicaciones de despliegue: openweights y ExecuServe para Android; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; solo se conoce la mejora relativa entre 1,2 y 3,4 veces respecto a la cache de 32 bits en el estudio del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch (este) | 1,2B | 2k-32k fijo segun fichero | ExecuTorch .pte, CPU XNNPACK | 5 de 12 en control del primer token; no pasa el control | LFM 1.0 |
| experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch (cache KV 32-bit) | 1,2B | No disponible, pero comparable | ExecuTorch .pte, CPU XNNPACK | 12 de 12; pasa el control; opcion mas segura | LFM 1.0 |
| alpharomercoma/LFM2.5-1.2B-Instruct-heretic (modelo original) | 1,2B | No disponible | Pesos originales | Referencia de calidad para los controles | LFM 1.0 |
| Otros modelos de 1,2B nativos de Android | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas frente a modelos de otras familias; el autor solo compara de forma general con otros cuatro modelos en un estudio de cache KV, sin detallar nombres ni metricas.

## Limitaciones y advertencias

- Los ficheros de este repo no superan el control de calidad del autor: solo conservan el primer token del modelo original en 5 de 12 prompts de los que estaban seguros. Para produccion, la release con cache KV a 32 bits es la opcion recomendada por el propio autor.
- La comparacion de calidad se limito a unos pocos prompts de tool calling; no se ha ejecutado una evaluacion mas amplia frente a la release de 32 bits.
- Cada fichero tiene una ventana fija: elegir una ventana de 32.768 tokens implica cargar un fichero especifico, no es posible ajustar el contexto dinamicamente dentro del mismo .pte.
- Los pesos cuantizados se resolvieron de nuevo respecto a la release de cache 32-bit, por lo que no son identicos y los resultados pueden diferir.
- Requiere obligatoriamente ExecuTorch 1.5.1 o superior con kernels cuantizados y el operador llama::custom_quantized_sdpa; no hay versiones GGUF ni safetensors para otros runtimes.
- Riesgo de alucinacion: inherente a un modelo de 1,2B y acentuado por una cuantizacion de 4 bits con cache de 8 bits; deben validarse las salidas, especialmente tool calls.
- Sesgos: no disponibles en la informacion proporcionada, pero la variante "heretic" implica un ajuste deliberado de las politicas de rechazo del modelo Instruct original, lo que puede afectar a la seguridad de las respuestas.
- Idiomas soportados: no documentados en el repo; no se puede garantizar un rendimiento correcto fuera de los idiomas del modelo base.
- Restricciones de licencia: LFM 1.0 (lfm1.0) heredada del modelo upstream; las condiciones de uso comercial no se detallan en la informacion proporcionada y hay que consultar el enlace de licencia del modelo base.
- El repo no registra descargas ni likes, y no hay informes independientes de usuarios que confirmen el comportamiento en dispositivos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-q8kv-ExecuTorch
- Modelo base (rama heretic): https://huggingface.co/alpharomercoma/LFM2.5-1.2B-Instruct-heretic
- Release equivalente con cache KV de 32 bits: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Estudio del autor sobre cache KV en 8 bits: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio openweights: https://github.com/alpharomercoma/openweights
