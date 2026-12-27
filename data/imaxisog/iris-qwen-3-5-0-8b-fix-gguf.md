# ImAXISOG/iris-qwen-3.5-0.8b-fix-gguf

## Resumen

Iris Fix add-on para Tiny (Windows) es un adaptador LoRA en formato GGUF, de 46 MB, entrenado sobre el modelo iris-qwen-3.5-0.8b-gguf (a su vez derivado de Qwen 3.5 0.8B de Alibaba). No es un modelo independiente: sin el modelo base Tiny no produce ninguna salida util. Su funcion concreta es mejorar la deteccion y correccion de errores de ortografia, gramatica y puntuacion en ingles dentro de la aplicacion Iris, manteniendo el tono y las palabras originales del usuario.

El adaptador se ha entrenado con LoRA de rango 64 y se distribuye cuantizado a 8 bits (Q8_0) para llama.cpp. Forma parte del ecosistema Iris a partir de la version 0.17.0 en Windows, donde la aplicacion lo descarga automaticamente una sola vez si el usuario trabaja con el modelo Tiny, y solo se aplica en la funcion Fix (no en la traduccion a ingles).

Su relevancia es acotada pero tecnica: ilustra un patron de distribucion de mejoras de tarea especifica como adaptadores pequenos sobre modelos on-device de menos de mil millones de parametros, con inferencia local y sin uso de datos del usuario. La licencia Apache 2.0 permite uso comercial dentro de los terminos de la licencia original de Qwen 3.5 0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer Qwen 3.5 0.8B; formato GGUF para llama.cpp |
| Parametros totales | 0.8B en el modelo base; el adaptador es un fichero de 46 MB (numero de parametros exacto no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 en el adaptador; el modelo base referenciado usa Q4_K_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador llama.cpp para carga con `--lora`) |

## Arquitectura y entrenamiento

El adaptador se entrenó sobre Tiny, la variante de 0.8B de la familia Iris, que a su vez parte de Qwen 3.5 0.8B de Alibaba. El procedimiento fue un ajuste LoRA de rango 64 que posteriormente se almacenó en cuantización de 8 bits (Q8_0) para su uso con llama.cpp sin modificar los ficheros del modelo base. El fichero resultante se carga como un adaptador convencional de llama.cpp mediante la opcion `--lora`.

Los datos de entrenamiento consistieron en mensajes cortos correctos emparejados con versiones de esos mismos mensajes con errores introducidos. Segun la model card, el corpus se genero con modelos de IA y con programas, y no se publica. No se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que no se utiliza ningun texto escrito por usuarios de Iris: la comprobacion se ejecuta en el equipo del usuario.

## Capacidades

- Correccion de ortografia, gramatica y puntuacion en mensajes cortos en ingles.
- Preservacion del tono y de las palabras originales: el modelo se ha entrenado para dejar intacto un mensaje que ya es correcto.
- Modo de escritura "Fix" dentro de la aplicacion Iris (version 0.17.0 o posterior en Windows).
- Integracion como adaptador llama.cpp (`--lora`), con las limitaciones descritas por el autor.
- No cubre tareas genericas de generacion, razonamiento, codigo o matematicas: es un modelo base de 0.8B con un adaptador de tarea especifica.
- Multilingue: no; solo ingles. Para hindi y hinglish el autor remite al modelo Iris Gemma 4 E4B IT GGUF.

## Casos de uso

- Correccion de mensajes antes del envio en un escritorio Windows: el adaptador se activa en la funcion Fix de Iris, que revisa el texto en local y devuelve una version corregida manteniendo el tono del usuario. Es adecuado porque el modelo base de 0.8B cabe en CPU y GPU modestas y no requiere enviar el texto a un servicio externo.
- Autocorreccion de correos y chat de corta longitud en ingles: el adaptador esta entrenado especificamente con pares de mensajes cortos correctos con errores, por lo que su distribucion de entrenamiento coincide con este uso.
- Privacidad de datos en entornos regulados: la comprobacion se ejecuta en el equipo del usuario y la model card declara que no se emplea el texto escrito por el usuario; util para equipos que no pueden enviar texto a APIs externas.
- Despliegue en aplicaciones de escritorio con llama.cpp b12110: el adaptador se carga con `--lora`, sin recompilar ni sustituir los ficheros del modelo base, lo que simplifica la integracion en una aplicacion ya existente.
- Evaluacion de arquitecturas de adaptadores de tarea especifica: es un caso de estudio de como un LoRA de rango 64 de 46 MB puede añadir una habilidad concreta a un modelo on-device de 0.8B.
- Deteccion de "no cambios": el entrenamiento refuerza devolver el texto intacto cuando esta correcto, util en interfaces donde el usuario no quiere que se reescriba su mensaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, tasa de correcciones erroneas ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El modelo base referenciado es Q4_K_S de 0.8B y el adaptador pesa 46 MB en Q8_0, por lo que el conjunto es pequeno y apto para ejecucion en CPU.
- GPU recomendadas: no disponibles; al ser un modelo de 0.8B no requiere GPU de servidor como A100 o H100 para su proposito on-device.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo actual, aunque el autor no publica requisitos especificos. La carga via llama.cpp permite tambien ejecucion en CPU.
- Opciones de despliegue: llama.cpp (la model card indica que solo se prueba con llama.cpp `b12110` y los prompts de la aplicacion Iris), a traves de la aplicacion Iris 0.17.0 o posterior en Windows.
- Latencia y throughput: no disponibles. La model card advierte de que un texto con muchos errores puede tardar algo mas porque se corrige una mayor parte.
- Restriccion de compatibilidad: el adaptador solo funciona con el fichero exacto `iris-qwen-3.5-0.8b-v0.8-Q4_K_S.gguf` (SHA-256 `23c7dc52baaf59bf4cf4edba469416787be68b87bbba6f57dacec91fd6fdcc43`). Cargado sobre otro modelo del mismo tamano, se produce salida sin sentido.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de otros adaptadores de correccion gramatical para modelos de 0.8B en la informacion proporcionada. La unica referencia oficial del autor es la version para Mac, `iris-qwen-3.5-0.8b-fix-mlx`, y el modelo de mayor calidad para hindi y hinglish, `iris-gemma-4-e4b-it-gguf`.

| Aspecto | iris-qwen-3.5-0.8b-fix-gguf | iris-qwen-3.5-0.8b-fix-mlx | iris-gemma-4-e4b-it-gguf |
|---|---|---|---|
| Plataforma | Windows, llama.cpp | Mac | No disponible |
| Tamano del adaptador | 46 MB (Q8_0) | No disponible | No disponible |
| Modelo base | iris-qwen-3.5-0.8b-gguf | iris-qwen-3.5-0.8b-gguf | Gemma 4 E4B IT |
| Licencia | Apache 2.0 | No disponible | No disponible |
| Idiomas | Ingles | No disponible | Hindi, hinglish y entre otros |

## Limitaciones y advertencias

- Sigue cometiendo errores: puede pasar por alto uno o modificar algo que ya era correcto. La model card recomienda revisar el texto antes de enviarlo.
- Solo ingles. Para hindi y hinglish el autor recomienda el modelo Iris Gemma 4 E4B IT GGUF.
- Vinculo estricto al modelo base: solo es valido con `iris-qwen-3.5-0.8b-v0.8-Q4_K_S.gguf`. Con cualquier otro modelo del mismo tamano se carga sin error pero genera texto sin sentido.
- No es compatible con versiones antiguas de Iris, que no lo buscan ni lo aplican.
- Solo probado dentro de Iris con llama.cpp `b12110` y los prompts de la funcion Fix; fuera de ese entorno no hay garantia de comportamiento.
- Latencia variable: textos con muchos errores requieren mas tiempo de correccion.
- No se publican datos de entrenamiento, ni numero de tokens, ni evaluaciones, lo que dificulta auditar sesgos o tasa de falsos positivos.
- Restricciones de licencia: Apache 2.0, heredada de Qwen 3.5 0.8B (Apache 2.0); se debe conservar el fichero `LICENSE` y las atribuciones a Alibaba Qwen.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB reportado; la informacion procede de la model card del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-fix-gguf
- Modelo base (Tiny): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Variante para Mac: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-fix-mlx
- Modelo de mayor calidad para hindi y hinglish: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Sitio de la aplicacion Iris: https://iris.imabhishek.fyi/
- Modelo original de Alibaba Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
