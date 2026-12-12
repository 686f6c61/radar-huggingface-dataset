# johnpaulcas/susin-ask-router

## Resumen

Susin Ask router es un modelo de lenguaje de muy pequeno tamano (270 millones de parametros) desarrollado por el usuario johnpaulcas como componente interno de la aplicacion Susin, una app de gestion de tiendas. Se trata de un fine-tuning de google/functiongemma-270m-it, el modelo especializado en function calling de Google, orientado a una tarea muy concreta: clasificar la pregunta de un tendero y decidir que consulta de solo lectura debe ejecutar la aplicacion (ventas, mas vendidos, stock bajo, precio o stock de un articulo, ventas por articulo, ventas por empleado) o bien devolver la etiqueta NO_LOOKUP para delegar en un modelo mayor.

El modelo no genera respuestas conversacionales ni accede a datos: solo enruta la intencion. La aplicacion ejecuta la consulta y el modelo nunca ve ni modifica los datos de la tienda. Esta disenado para ejecutarse en el dispositivo (on-device) sobre CPU, con pesos int8 y una ventana de contexto de 1024 tokens, en formato LiteRT-LM (.litertlm).

Su relevancia es acotada pero ilustrativa: demuestra el patron de usar un modelo diminuto especializado como router de intenciones delante de un LLM mayor, reduciendo coste y latencia en el dispositivo. Soporta ingles, filipino (tl), tagalo-ingles mezclado (Taglish) y algo de bisaya (cebuano, ceb).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/functiongemma-270m-it); detalles internos no disponibles |
| Parametros totales | 270 millones (segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 (pesos del artefacto LiteRT-LM) |
| Idiomas soportados | ingles (en), filipino/tagalo (tl), cebuano (ceb), con Taglish |
| Licencia | Gemma Terms of Use |
| Formato de pesos | .litertlm (LiteRT-LM, ejecucion en CPU) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo de 270 millones de parametros afinado por Google para function calling. Sobre esa base, el autor realizo un fine-tuning con un conjunto generado de preguntas de tenderos, orientado a mapear cada pregunta a una de las consultas de solo lectura de la app o a la etiqueta NO_LOOKUP. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

Posteriormente el modelo se convirtio a LiteRT-LM con pesos int8, contexto de 1024 tokens y ejecucion en CPU, sin envoltorios de prompt en el fichero: la aplicacion envia el prompt de FunctionGemma tal como se entreno. El entrenamiento se apoyo en parte en el dataset MASSIVE de Amazon (CC BY 4.0) y en nombres de productos de Open Food Facts (ODbL). No se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de intencion y enrutado de consultas de tienda: ventas, mas vendidos, stock bajo, precio de un articulo, stock de un articulo, ventas de un articulo y ventas por empleado.
- Emision de la etiqueta NO_LOOKUP para delegar preguntas fuera de alcance en un modelo mayor.
- Function calling restringido a un conjunto cerrado de consultas de solo lectura.
- Comprension multilingue limitada a ingles, filipino/tagalo, Taglish y algo de bisaya.
- Ejecucion on-device en CPU con pesos int8 y contexto de 1024 tokens.
- No es un modelo de chat general: no mantiene conversacion abierta ni genera texto libre fuera del esquema de enrutado.

## Casos de uso

- Enrutado de intenciones en la app Susin: el modelo recibe la pregunta del tendero y decide que consulta de solo lectura ejecutar, permitiendo que la app muestre resultados sin invocar un LLM mayor en cada peticion.
- Filtro previo a un modelo mayor: cuando la pregunta no encaja en ninguna consulta de tienda, devuelve NO_LOOKUP y la app escala a un modelo de mayor capacidad, ahorrando coste y latencia en el caso comun.
- Asistente de ventas en tienda: el tendero pregunta "cuanto vendi hoy" o "que se vendio mas" y el modelo selecciona la consulta de ventas o de mas vendidos para que la app la ejecute.
- Gestion de inventario: preguntas sobre stock bajo o sobre el stock de un articulo concreto se enrutan a la consulta correspondiente, facilitando reposicion desde el movil.
- Consulta de precios y ventas por articulo: el modelo identifica el articulo y la consulta adecuada para mostrar precio, stock o ventas de ese producto.
- Seguimiento del rendimiento del personal: preguntas sobre ventas por empleado se enrutan a la consulta de ventas por miembro del equipo.
- Despliegue en dispositivos de gama baja: al ejecutarse en CPU con int8 y 270 millones de parametros, encaja en telefonos sin GPU dedicada, sin conexion a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el artefacto esta pensado para CPU con pesos int8 y un repo de 0.3 GB.
- GPU recomendadas: no disponibles; el modelo se distribuye para ejecucion en CPU via LiteRT-LM.
- Cabida en GPU de consumo: no disponible; el formato .litertlm esta orientado a CPU on-device.
- Opciones de despliegue: LiteRT-LM (formato .litertlm). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Susin Ask router | 270 M | 1024 | Gemma Terms of Use | .litertlm (int8) | Hugging Face |
| google/functiongemma-270m-it (base) | 270 M | no disponible | Gemma Terms of Use | no disponible | Hugging Face |
| Modelos de function calling de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general ni debe usarse fuera de la app Susin, segun el propio autor.
- El conjunto de consultas esta cerrado a las operaciones de tienda indicadas; cualquier otra intencion debe caer en NO_LOOKUP.
- Ventana de contexto muy reducida (1024 tokens), insuficiente para conversaciones largas o documentos extensos.
- Cobertura linguistica limitada a ingles, filipino/tagalo, Taglish y algo de bisaya; no se garantiza buen comportamiento en otros idiomas.
- Riesgo de alucinacion o de clasificacion incorrecta de la intencion, que derivaria en una consulta equivocada o en un escalado innecesario.
- Uso comercial sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar el fichero NOTICE.
- Los datos de entrenamiento incluyen MASSIVE (CC BY 4.0) y Open Food Facts (ODbL), con obligaciones de atribucion asociadas.
- No hay resultados de benchmarks publicados que permitan evaluar su precision de enrutado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnpaulcas/susin-ask-router
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset MASSIVE: https://github.com/alexa/massive
- Open Food Facts: https://openfoodfacts.org
