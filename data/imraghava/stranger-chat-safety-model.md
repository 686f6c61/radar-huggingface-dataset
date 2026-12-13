# imraghava/stranger-chat-safety-model

## Resumen

Stranger Chat Safety Model es un clasificador de texto multiclase desarrollado por el usuario imraghava que etiqueta mensajes cortos de chat como Safe, Abusive o Spam. No es un modelo de lenguaje generativo ni una red neuronal profunda: se trata de un pipeline clasico de ML.NET que combina un featurizador de texto (palabras, bigramas y fragmentos de 4 caracteres) con una regresion logistica multiclase entrenada mediante LbfgsMaximumEntropy. Su proposito es servir como capa de moderacion automatica en la aplicacion Stranger Chat, donde bloquea cualquier mensaje con al menos un 74 % de probabilidad de ser abusivo o spam antes de que lo vea el destinatario.

El modelo es relevante por su enfoque pragmatico y reproducible: entrenamiento monohilo, licencia MIT y un artefacto ligero (el repositorio ocupa 0,0 GB) que se carga directamente desde C# con `mlContext.Model.Load`. Frente a soluciones basadas en LLM, ofrece inferencia de bajisimo coste y despliegue trivial en entornos .NET, a cambio de una cobertura limitada a ingles y a patrones de toxicidad y spam relativamente antiguos.

La ficha se basa exclusivamente en la model card y en los metadatos publicados. No hay informacion sobre parametros, contexto o cuantizacion porque el modelo no es un transformer: es un clasificador lineal sobre caracteristicas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ML.NET: FeaturizeText (palabras, bigramas, fragmentos de 4 caracteres) + LbfgsMaximumEntropy (regresion logistica multiclase) |
| Parametros totales | no disponible (modelo lineal, no se publica recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasifica mensajes cortos de chat; no se especifica limite) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto ML.NET en zip) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | message-safety.zip (modelo ML.NET) + message-safety.json (umbral de bloqueo) |
| Etiquetas de salida | Safe, Abusive, Spam |
| Umbral de bloqueo | 0,74 (74 %) sobre Abusive/Spam, elegido en validacion |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El pipeline es deliberadamente simple y determinista. La etapa de featurizacion (`FeaturizeText`) extrae tres tipos de caracteristicas del mensaje limpio: palabras individuales, pares de palabras y fragmentos de 4 caracteres. Sobre esa representacion se entrena un clasificador de maxima entropia con el optimizador LBFGS (regresion logistica multiclase), con las clases balanceadas mediante pesos. El autor indica que se eligio este algoritmo frente a SDCA tras comparar en validacion: recall balanceado del 88,5 % frente al 65,8 %. El entrenamiento es monohilo, lo que garantiza reproducibilidad.

Los datos de entrenamiento suman 52.091 mensajes procedentes de cuatro fuentes: comentarios de Jigsaw/Wikipedia (etiquetas CC0, texto CC BY-SA), tweets etiquetados como lenguaje ofensivo (MIT), Topical-Chat (CDLA-Sharing 1.0) y las colecciones de spam de SMS y YouTube (CC BY 4.0). El preprocesado es parte critica del pipeline: emojis, enlaces, correos y numeros de telefono se eliminan antes de la inferencia, y el codigo de referencia (`SafetyFilter`) reproduce exactamente esa limpieza. El umbral de bloqueo del 74 % se selecciono sobre un conjunto de validacion y se distribuye en `message-safety.json`.

## Capacidades

- Clasificacion de texto multiclase en tres etiquetas: Safe, Abusive y Spam.
- Deteccion de insultos y toxicidad explicita en ingles.
- Deteccion de spam de tipo SMS y YouTube (patrones de 2011-2015).
- Umbral de bloqueo configurable a partir de `message-safety.json`.
- Integracion nativa en C# mediante ML.NET (`mlContext.Model.Load`).
- Ejecucion determinista y reproducible (entrenamiento monohilo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- No es multilingue: solo ingles.

## Casos de uso

- Moderacion en tiempo real de chats anonimos: el modelo clasifica cada mensaje entrante y bloquea los que superan el 74 % de probabilidad de Abusive o Spam, adecuado por su latencia minima y su integracion directa en el backend .NET de la aplicacion.
- Filtro previo en aplicaciones de mensajeria .NET: al ser un artefacto ML.NET, se puede cargar en el mismo proceso que el servicio de chat sin servidores de GPU ni dependencias de Python.
- Deteccion de insultos en foros y comunidades en ingles: util como primera capa de moderacion que deriva a revision humana los casos dudosos.
- Filtrado de spam en SMS o comentarios: el modelo incorpora colecciones de spam de SMS y YouTube, por lo que puede reutilizarse en formularios de contacto o comentarios con texto en ingles.
- Prototipado rapido de moderacion: al tener licencia MIT y un repositorio de tamano despreciable, sirve para validar un flujo de moderacion antes de invertir en modelos mayores.
- Capa de defensa en profundidad: combinado con reportes de usuarios y revision humana, tal y como recomienda el autor, para entornos donde el coste de un falso negativo es tolerable.
- Clasificacion por lotes de historicos de mensajes: permite etiquetar grandes volumenes de texto en ingles con coste de computo minimo.

## Benchmarks y rendimiento

| Conjunto de prueba | Etiqueta correcta | Danino bloqueado | Amistoso bloqueado por error |
|---|---:|---:|---:|
| 10.418 mensajes publicos reservados | 93,2 % | 83,6 % | 1,9 % |
| 95 mensajes de chat escritos a mano | 86,3 % | 73,3 % | 0 de 50 |

Comparacion interna reportada por el autor en validacion: LbfgsMaximumEntropy alcanza un recall balanceado del 88,5 % frente al 65,8 % de SDCA. No se han publicado resultados frente a otros modelos de moderacion (Perspective API, Detoxify, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo lineal ML.NET que se ejecuta en CPU.
- GPU recomendadas: no necesita GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el artefacto es un zip de ML.NET.
- Opciones de despliegue: ML.NET en C# (`mlContext.Model.Load`), integrable en servicios .NET, APIs ASP.NET o aplicaciones de escritorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (extraccion de caracteristicas + regresion logistica) cabe esperar latencias de milisegundos en CPU, aunque no se publica medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Stranger Chat Safety Model | Clasificador lineal ML.NET | no disponible | no disponible | en | MIT | Hugging Face + GitHub |
| Perspective API (Google Jigsaw) | Clasificador de toxicidad basado en modelo | no disponible | no disponible | multi | servicio propietario | API externa |
| Detoxify | Transformer (BERT/RoBERTa) para toxicidad | ~110M-355M | 512 tokens | en y multi (segun variante) | Apache 2.0 / MIT | Hugging Face |
| OpenAI Moderation API | Clasificador propietario | no disponible | no disponible | multi | servicio propietario | API externa |

La comparativa es orientativa: el modelo de imraghava es un clasificador lineal ligero y determinista, mientras que las alternativas son transformers o servicios gestionados con mayor cobertura linguistica y de categorias. No se dispone de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Alrededor de la mitad de las estafas modernas (falsos empleos, criptomonedas, tasas de paqueteria) pasan el filtro, porque los datos de spam son de 2011-2015.
- Las amenazas y el acoso sin insultos explicitos (por ejemplo, "I'll find you and beat you up") pueden colarse como Safe.
- Las palabrotas leves ("damn") pueden marcarse como ofensivas, porque los datos de Twitter etiquetan el lenguaje soez como ofensivo.
- Solo funciona en ingles; no hay soporte multilingue.
- La limpieza del texto debe replicar exactamente la del entrenamiento (eliminacion de emojis, enlaces, correos y telefonos); de lo contrario, el rendimiento se degrada.
- El autor recomienda usarlo como una capa mas de moderacion, junto con reportes y revision humana; no como unico mecanismo.
- Riesgo de sesgos heredados de los datasets de origen (Jigsaw/Wikipedia, tweets, Topical-Chat, SMS y YouTube), con posibles diferencias de etiquetado entre fuentes.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (CC BY-SA, CC BY 4.0, CDLA-Sharing 1.0, MIT) si se redistribuye el modelo o se reentrena.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imraghava/stranger-chat-safety-model
- Demo (Space): https://huggingface.co/spaces/imraghava/stranger-chat
- Codigo fuente: https://github.com/imraghava/ml-projects/tree/main/10-stranger-chat
- Licencias de los datos: https://github.com/imraghava/ml-projects/blob/main/10-stranger-chat/data/LICENSES.md
