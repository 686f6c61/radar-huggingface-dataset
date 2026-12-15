# johnpaulcas/susin-ask-router

## Resumen

Susin Ask router es un modelo de 270 millones de parametros derivado de google/functiongemma-270m-it, afinado por el usuario johnpaulcas para funcionar como enrutador de consultas dentro de la aplicacion Susin (una app de gestion de tienda). Su tarea no es conversar, sino clasificar la pregunta de un tendero —en ingles, filipino, taglish o bisaya— y decidir si corresponde ejecutar una consulta de solo lectura sobre datos de la tienda (ventas, ventas por dia, mas vendidos, stock bajo, precio o stock de un articulo, ventas de un articulo, ventas por empleado), proponer anadir un articulo nuevo o responder NO_LOOKUP para delegar en un modelo mayor.

El modelo se distribuye en formato LiteRT-LM (.litertlm) con pesos int8 y una ventana de contexto de 1024 tokens, pensado para ejecucion en CPU en dispositivos moviles. No es un modelo de chat general ni esta destinado a usarse fuera de la app Susin; el propio autor lo describe como un componente interno de enrutamiento. Su interes radica en mostrar un patron de diseno muy practico: un modelo diminuto especializado en function calling que filtra y estructura peticiones antes de invocar un LLM mayor, reduciendo coste y latencia en un escenario de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de FunctionGemma 270M) |
| Parametros totales | 270 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | int8 (pesos cuantizados en el artefacto LiteRT-LM) |
| Idiomas soportados | ingles (en), filipino (tl), cebuano (ceb); se menciona tambien taglish y "algun bisaya" |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | LiteRT-LM (.litertlm), int8; libreria litert-lm |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de 270 millones de parametros optimizado para function calling. Sobre esa base, johnpaulcas realizo un ajuste fino supervisado con un conjunto generado de preguntas de tenderos, orientado a que el modelo emita llamadas estructuradas a un catalogo cerrado de funciones de consulta de solo lectura, una opcion de anadir articulo (que el propietario confirma en la app) o la etiqueta NO_LOOKUP para derivar la peticion a un modelo de mayor tamano.

Tras el ajuste, el modelo se convirtio a LiteRT-LM con pesos int8 y contexto de 1024 tokens para ejecucion en CPU. El artefacto no incluye envoltorios de prompt: la app envia el prompt de FunctionGemma tal como se entreno. Parte de los datos de entrenamiento procede del dataset MASSIVE de Amazon (CC BY 4.0) y de nombres de producto de Open Food Facts (ODbL). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones y enrutamiento de consultas sobre un catalogo cerrado de funciones de solo lectura (ventas, ventas por dia, mas vendidos, stock bajo, precio o stock de un articulo, ventas de un articulo, ventas por empleado).
- Function calling estructurado: emite la llamada a funcion correspondiente o la etiqueta NO_LOOKUP.
- Deteccion de la intencion de anadir un articulo nuevo, que deriva en una confirmacion dentro de la app.
- Comprension multilingue limitada a ingles, filipino, taglish y algo de bisaya/cebuano.
- Ejecucion en dispositivo (on-device) sobre CPU con pesos int8 y contexto de 1024 tokens.
- No realiza acceso ni modificacion de datos de la tienda: la app ejecuta la consulta.
- No es un modelo de chat general; no se le atribuyen capacidades de razonamiento abierto, codigo o vision.

## Casos de uso

- Enrutamiento de preguntas en la app Susin: el modelo recibe la pregunta del tendero y decide que funcion de consulta invocar, evitando llamar a un LLM mayor cuando basta una consulta estructurada.
- Consulta de ventas y ventas por dia: el tendero pregunta "cuanto vendi ayer" y el modelo emite la llamada a la funcion de ventas por dia con los parametros adecuados para que la app ejecute la consulta.
- Deteccion de stock bajo y precios: preguntas como "que productos estan por agotarse" o "cuanto cuesta este articulo" se traducen en llamadas a las funciones de stock bajo o de precio/stock de articulo.
- Identificacion de mas vendidos y ventas por empleado: el modelo selecciona la funcion correcta para rankings de productos o rendimiento del personal, con la ventaja de ejecutarse en CPU en el propio dispositivo.
- Alta de articulos asistida: cuando el tendero expresa la intencion de anadir un producto, el modelo lo detecta y la app solicita confirmacion antes de crear el registro.
- Delegacion controlada a un modelo mayor: ante preguntas fuera del catalogo de funciones, el modelo responde NO_LOOKUP y la app escala la peticion a un LLM de mayor tamano, ahorrando coste y latencia en el resto de casos.
- Soporte multilingue en tienda filipina: al cubrir ingles, filipino, taglish y algo de bisaya, permite que tenderos con distintos niveles de ingles interactuen en su lengua habitual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 270 millones de parametros en int8 y ejecucion en CPU via LiteRT-LM, el requisito de memoria es muy bajo (del orden de cientos de MB); no se especifica una cifra exacta en la informacion disponible.
- GPU recomendadas: no aplica; el artefacto esta pensado para CPU en dispositivos moviles.
- Cabe en GPU consumer: si, en cualquier GPU moderna, aunque su diseno apunta a ejecucion en dispositivo sin GPU dedicada.
- Opciones de despliegue: LiteRT-LM (libreria declarada, formato .litertlm). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Susin Ask router | 270 M | 1024 tokens | Enrutador de funciones para app Susin (en/tl/ceb) | Gemma Terms of Use | Hugging Face, formato .litertlm |
| google/functiongemma-270m-it | 270 M | no disponible | Function calling generalista (modelo base) | Gemma Terms of Use | Hugging Face |
| Modelos de function calling de mayor tamano (p. ej. familia Gemma instruct) | no disponible | no disponible | Chat y function calling general | Gemma Terms of Use | Hugging Face |

La comparativa se limita al modelo base y a alternativas de la misma familia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado y cerrado: no es un chat general y el autor indica explicitamente que no esta pensado para usarse fuera de la app Susin.
- Contexto muy corto (1024 tokens), lo que limita conversaciones largas o prompts extensos.
- Cobertura linguistica acotada a ingles, filipino, taglish y algo de bisaya; puede fallar en otros idiomas o variantes.
- Riesgo de alucinacion en la seleccion de funcion o parametros si la pregunta se aleja del catalogo entrenado; el mecanismo NO_LOOKUP mitiga pero no elimina este riesgo.
- Restricciones de licencia: Gemma Terms of Use y Gemma Prohibited Use Policy; es necesario revisar ambas antes de cualquier uso comercial o redistribucion.
- Dependencia del prompt exacto de FunctionGemma: el artefacto no incluye envoltorios, por lo que la app debe enviar el prompt tal como se entreno.
- No se han publicado benchmarks ni metricas de latencia/throughput, lo que dificulta evaluar su rendimiento en produccion.
- El modelo no accede ni modifica datos de la tienda; cualquier error de enrutamiento debe gestionarse en la capa de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/johnpaulcas/susin-ask-router
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset MASSIVE (Amazon, CC BY 4.0): https://github.com/alexa/massive
- Open Food Facts (ODbL): https://openfoodfacts.org
