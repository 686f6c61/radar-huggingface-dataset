# computator1200/qwen4-35b-hallucigeniated

## Resumen

qwen4-35b-hallucigeniated es un proyecto de investigación desarrollado por el usuario computator1200 que implementa un sistema de memoria externa ("symbiont") para el modelo Qwen/Qwen4-35B-A3B congelado. No se trata de un modelo nuevo, sino de un adaptador de memoria de 113 MB que se acopla al modelo base sin modificar sus pesos: las tarjetas de memoria (`.ymir`, de unos 3 KB cada una, con 48 x 32 números) se traducen a claves y valores que se inyectan en las diez capas de atención del modelo durante la conversación. El objetivo es recuperar información persistente dentro del propio modelo en lugar de mediante búsqueda externa en el prompt.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes, y se publicó el 29 de diciembre de 2026. La evaluación incluida en la model card es un test sellado con 600 memorias inventadas: el sistema acierta el 92,5 % en preguntas que requieren una memoria, el 50 % cuando requieren dos o tres, y el 100 % al declarar "nunca me lo dijiste" cuando procede. El propio autor señala que las diferencias frente a exponer las mismas memorias como texto en el prompt son demasiado pequeñas para ser significativas. Es, por tanto, un experimento de arquitectura orientado a memoria persistente, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de memoria ("symbiont") sobre modelo base transformer Qwen4-35B-A3B; el adaptador consta de un "body" que escucha las 17 capas inferiores de Qwen3-4B, una red de 40 MB y tres tarjetas `.ymir` de ejemplo |
| Parámetros totales | No disponible para el adaptador (repositorio de 113 MB); el modelo base Qwen4-35B-A3B se indica con 35B en el nombre, sin confirmación en la documentación |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible; la memoria se consulta "treinta memorias a la vez" y el chat completo se relee en cada mensaje |
| Tipos de cuantización | No disponible (el sistema dicta una GPU de 80 GB con ~70 GB de uso) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other`, sin licencia definida todavía (`not-decided-yet`); el autor pide consultar antes de reutilizar |
| Formato de pesos | `safetensors` (body y paths), tarjetas `.ymir` (48 x 32 números por memoria) y pesos base transmitidos desde Qwen |

## Arquitectura y entrenamiento

El sistema se divide en tres etapas. En la fase de escritura, un componente denominado "body" escucha las 17 capas inferiores de un Qwen3-4B congelado y transforma una frase (hasta 48 piezas de palabra) en 48 x 32 números; esa fila se revisa y se ajusta hasta que reproduce correctamente cada palabra. En la fase de lectura rápida ("glance"), Qwen4 procesa el mensaje una vez con toda la tarjeta accesible, treinta memorias cada vez, y su propia atención revela cuáles consultó; una red entrenada de 40 MB ordena las memorias para este paso. En la fase de "revivir", las ocho memorias más fuertes se deletrean de nuevo en palabras y se leen en una pasada silenciosa, y lo que las diez capas de atención de Qwen4 vieron allí se ofrece como claves y valores a esas mismas capas durante la conversación.

No hay reentrenamiento de pesos ni ajuste con RLHF o DPO documentado. El body se entrenó parcialmente con el dataset `agentlans/high-quality-english-sentences` (licencia ODC-BY). El autor indica explícitamente que este mecanismo "no es aprendizaje en los pesos": es un método de recuperación de memorias dentro del modelo en lugar de búsqueda separada. El texto no aparece en el prompt ni en el archivo de la tarjeta, aunque sí existe de forma transitoria en la fase de revivir.

## Capacidades

- Generación de texto en inglés con memoria persistente entre sesiones mediante tarjetas `.ymir` intercambiables en mitad de una conversación.
- Recuperación de memorias dentro del modelo mediante atención inyectada en las diez capas de Qwen4, sin incluir el texto de las memorias en el prompt.
- Declaración explícita de ausencia de información ("no me lo has dicho") cuando la tarjeta no contiene el dato: 40 de 40 en el test sellado.
- Compatibilidad del mismo formato de tarjetas con otros hosts (Granite 4.1 3B y Ministral 3 3B) sin entrenamiento específico para ellos.
- Búsqueda web y guardado de memorias desde la interfaz de chat, siempre que se disponga de un servicio propio en `/card/search` (no incluido en el repositorio).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio del adaptador.

## Casos de uso

- Asistentes con memoria de usuario entre sesiones: las tarjetas `.ymir` de 3 KB permiten conservar preferencias o datos personales y cambiar de tarjeta sin reiniciar el modelo, gracias a que la memoria se inyecta como claves y valores en la atención.
- Diálogos de atención al cliente con contexto persistente: el modelo puede "recordar" datos del cliente almacenados en tarjeta, con la cautela de que las preguntas que requieren dos o tres memorias a la vez solo se aciertan el 50 % de las ocasiones en el test del autor.
- Investigación arquitectónica sobre memoria en modelos congelados: permite comparar recuperación interna frente a texto en prompt o búsqueda externa con el mismo sustrato Qwen4-35B-A3B y las mismas tarjetas.
- Pruebas de portabilidad de memoria entre modelos: las mismas tarjetas funcionan en Qwen4-35B-A3B, Granite 4.1 3B y Ministral 3 3B (24 de 24 preguntas fáciles en los tres casos), útil para estudiar representaciones compartidas entre arquitecturas.
- Experimentos con agentes que guardan y recuperan hechos: la interfaz de chat permite pedir "guarda eso" y que un chat nuevo con la misma tarjeta lo recupere, aunque la búsqueda web depende de un servicio externo no incluido.
- Prototipado de bases de conocimiento conversacionales de una frase por entrada: cada memoria admite hasta 48 piezas de palabra, suficiente para hechos atómicos, y las tarjetas se pueden auditar antes de usar.
- Evaluación de seguridad y vectores de ataque: el repositorio documenta que una tarjeta de un tercero puede contener frases diseñadas para dirigir el modelo, lo que lo convierte en un banco de pruebas para estudiar inyección de memoria.

## Benchmarks y rendimiento

Test sellado de una sola puntuación con 600 memorias inventadas, respuestas escritas por otro modelo de IA y evaluadas a ciegas por dos lectores de IA; se muestra la nota más baja:

| Respuestas correctas | Tarjeta | Las mismas ocho como texto | Búsqueda de texto, 16 | Las 600 como texto |
|---|---|---|---|---|
| Requiere una memoria (80 respuestas) | 92,5 % | 93,8 % | 91,2 % | 92,5 % |
| Requiere dos o tres (40) | 50 % | 40 % | 45 % | 40 % |
| Dice "nunca me lo dijiste" cuando es cierto (40) | 100 % | 100 % | 100 % | 100 % |

El autor advierte de que las diferencias son demasiado pequeñas para significar algo con ese número de preguntas: la tarjeta rinde aproximadamente como el texto en el prompt, no mejor.

Otros hosts (24 preguntas fáciles y 6 sobre información ausente, con tarjetas de 60 memorias):

| Host | Tarjeta | Las mismas ocho como texto | Dice "no me lo has dicho" cuando es cierto |
|---|---|---|---|
| Qwen4-35B-A3B | 24 de 24 | no ejecutado | 6 de 6 |
| Granite 4.1 3B | 24 de 24 | 23 de 24 | 6 de 6 |
| Ministral 3 3B | 24 de 24 | 24 de 24 | 6 de 6 |

El autor aclara que estos resultados demuestran que el mecanismo funciona, no cómo de bien funciona.

## Requisitos de hardware

- Inferencia: una GPU de 80 GB con unos 70 GB ocupados, según la model card; requiere Linux.
- GPU recomendadas: A100 80 GB o H100 80 GB; no se documentan alternativas de menor memoria.
- GPU de consumo: no cabe en tarjetas consumer con las cifras indicadas.
- Despliegue: `python serve.py weights cards 8003` y biblioteca Python `hallucigenia` (`qwen4`, `body`, `card`, `symbiont`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica cualitativamente que el chat se relee en cada mensaje y que las conversaciones largas se ralentizan y se recortan por delante.
- Dependencias: `pip install -r requirements.txt`; servicio propio opcional en `/card/search` para búsqueda web y guardado.

## Comparativa con modelos similares

No hay modelos comparables directamente en la información disponible: el artefacto es un adaptador de memoria, no un modelo base. Se comparan los dos hosts alternativos citados en la evaluación del propio autor:

| Sistema | Parámetros | Contexto | Preguntas fáciles (24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-hallucigeniated | Adaptador 113 MB sobre Qwen4-35B-A3B | No disponible | 24 de 24 | Otros, sin definir | Repositorio HF, 0 descargas |
| Granite 4.1 3B | 3B | No disponible | 24 de 24 | No disponible | Host alternativo citado |
| Ministral 3 3B | 3B | No disponible | 24 de 24 | No disponible | Host alternativo citado |

El autor indica que los dos modelos pequeños no fueron entrenados para esta tarea (`hallucigenia/anyhost.py`). No se dispone de comparaciones con otras técnicas de memoria o RAG.

## Limitaciones y advertencias

- Las preguntas que requieren dos o tres memorias simultáneas solo se aciertan el 50 %, sobre todo porque alguna no llega a recuperarse.
- Una memoria es una frase de hasta 48 piezas de palabra; los contenidos más largos deben dividirse.
- Nada decide por sí solo qué merece recordarse: hay que escribir en la tarjeta o pedírselo al modelo.
- El chat completo se relee en cada mensaje, de modo que las conversaciones largas son más lentas y las muy largas se recortan por delante.
- Las tarjetas no están cifradas: cualquiera con el repositorio puede deletrearlas de vuelta; el autor pide tratarlas como un diario.
- Una tarjeta de un tercero puede contener frases diseñadas para dirigir el modelo; conviene revisarla antes de usarla (riesgo de inyección de prompt almacenada).
- Riesgo de alucinación no cuantificado por el autor; el test mide recuperación, no veracidad del modelo subyacente.
- Licencia sin decidir (`not-decided-yet`) para el symbiont y las tarjetas: el autor pide consultar antes de reutilizar. Los pesos base citan Apache 2.0 (Qwen4-35B-A3B y Qwen3-4B-Instruct-2507) y el dataset ODC-BY.
- La búsqueda web y el guardado necesitan un servicio externo en `/card/search` que no forma parte del repositorio; el test sellado se ejecutó sin esas herramientas y no las cubre.
- Proyecto en estado temprano, sin descargas ni validación de la comunidad; el propio autor pide más detalles por llegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/computator1200/qwen4-35b-hallucigeniated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento del body: https://huggingface.co/datasets/agentlans/high-quality-english-sentences
- Referencia a Qwen3-4B-Instruct-2507 (usado en el body): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
