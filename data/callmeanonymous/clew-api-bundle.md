# CallMeAnonymous/clew-api-bundle

## Resumen

CallMeAnonymous/clew-api-bundle es un repositorio de Hugging Face que no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue de una API de recuperacion aumentada sobre grafo de conocimiento. Segun su model card, empaqueta el backend de "Clew", una herramienta de noticias e inteligencia que responde preguntas mostrando la ruta recorrida por un grafo de conocimiento y las frases exactas que sustentan cada salto. El grafo se almacena en HydraDB (un nodo local dentro del contenedor), escrito por SelfGraph, y la API expone endpoints como `GET /health`, `GET /workspaces`, `POST /ask`, `GET /entities` y `GET /sources`.

El bundle se distribuye como aplicacion Docker (SDK `docker`, puerto 7860) e incluye dos espacios de trabajo: `default`, con un pequeno corpus ficticio de muestra, y `multihoprag`, con el corpus del benchmark MultiHop-RAG (609 articulos de noticias). La instancia publica es de solo lectura, con limite de preguntas por cliente y presupuesto diario de modelo, y requiere una clave secreta `OPENROUTER_API_KEY` para funcionar. No se proporcionan datos sobre arquitectura de modelo, tamano, contexto ni licencia del propio bundle.

La relevancia de este repositorio radica en su enfoque de trazabilidad: cada respuesta cita las fuentes y el camino en el grafo, lo que lo hace interesante para evaluar sistemas de RAG multi-salto, aunque no debe confundirse con un modelo de pesos descargables. Los datos disponibles son muy escasos y no permiten caracterizar un modelo subyacente concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de API sobre grafo de conocimiento; no es un modelo de pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el bundle referencia componentes de terceros: HydraDB bajo Elastic License 2.0 y MultiHop-RAG bajo ODC-By) |
| Formato de pesos | No aplica (paquete Docker con SDK `docker`, puerto 7860) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF, DPO). El repositorio no es un modelo entrenado, sino un contenedor de servicio que orquesta un almacen de grafo (HydraDB, con un nodo local dentro del contenedor) alimentado por SelfGraph, y que delega la generacion de respuestas en un proveedor externo accesible mediante `OPENROUTER_API_KEY`.

La innovacion tecnica declarada es la trazabilidad de respuestas: cada respuesta muestra la ruta recorrida por el grafo y las frases exactas que sustentan cada salto, lo que permite auditar el razonamiento multi-salto. El corpus `multihoprag` corresponde al benchmark MultiHop-RAG (609 articulos de noticias), lo que sugiere que el bundle esta orientado a evaluar recuperacion multi-salto sobre noticias.

## Capacidades

- Responde preguntas sobre un corpus de noticias con citas de las frases que sustentan cada salto del grafo.
- Expone la ruta recorrida en el grafo de conocimiento, no solo la respuesta final.
- Endpoints de consulta: `GET /health`, `GET /workspaces`, `POST /ask`, `GET /entities`, `GET /sources`.
- Dos espacios de trabajo preconfigurados: `default` (corpus ficticio de muestra) y `multihoprag` (609 articulos de MultiHop-RAG).
- Instancia publica en modo solo lectura: la adicion de fuentes esta desactivada.
- Limitacion de preguntas por cliente y presupuesto diario de modelo.
- Requiere la variable secreta `OPENROUTER_API_KEY` para el acceso al modelo generador.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de RAG multi-salto: el workspace `multihoprag` con 609 articulos permite reproducir el benchmark MultiHop-RAG y medir la calidad de la recuperacion multi-salto con trazabilidad de fuentes.
- Auditoria de respuestas: al mostrar la ruta en el grafo y las frases exactas por salto, el sistema sirve para verificar afirmaciones en entornos donde la explicabilidad es requisito.
- Analisis de noticias con verificacion: consultas sobre un corpus de noticias devuelven respuestas acompanadas de las fuentes originales, util para redaccion asistida con citas comprobables.
- Prototipado de grafos de conocimiento: los endpoints `GET /entities` y `GET /sources` permiten inspeccionar las entidades y fuentes almacenadas en HydraDB para depurar la construccion del grafo con SelfGraph.
- Despliegue en contenedor: al empaquetarse como app Docker en el puerto 7860, puede levantarse en un entorno local o en un Spaces de Hugging Face para demos internas.
- Integracion como backend de busqueda: el endpoint `POST /ask` puede consumirse desde una interfaz propia o un bot que necesite respuestas con citas y limite de uso por cliente.
- Comparacion de configuraciones: el espacio `default` (corpus ficticio) frente a `multihoprag` permite validar el comportamiento del pipeline antes de cargar datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El bundle no incluye pesos de modelo; la generacion se delega a un proveedor externo via OpenRouter, por lo que el consumo de GPU local es nulo.
- GPU recomendadas: no aplica para el contenedor; el requisito real es conectividad a OpenRouter y una `OPENROUTER_API_KEY` valida.
- GPU de consumo: no aplica, el servicio puede ejecutarse en CPU si el almacen de grafo y la API lo permiten (no se documentan requisitos minimos de CPU ni RAM).
- Opciones de despliegue: Docker (SDK `docker`, puerto 7860), compatible con Spaces de Hugging Face segun la configuracion de la model card.
- Latencia y throughput: no disponibles; dependen del proveedor de modelo seleccionado en OpenRouter y del presupuesto diario configurado.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de pesos descargable, por lo que no es comparable con LLM de la misma categoria. Como referencia de la tarea (RAG multi-salto), el propio bundle cita el benchmark MultiHop-RAG como corpus de evaluacion, pero no se aportan resultados que permitan comparar con otros sistemas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos, arquitectura ni datos de entrenamiento publicados; no puede usarse como LLM local.
- La licencia del bundle no esta declarada; los componentes de terceros tienen licencias propias (HydraDB bajo Elastic License 2.0, MultiHop-RAG bajo ODC-By) que deben respetarse.
- La instancia publica es de solo lectura y con cuotas (limite por cliente y presupuesto diario de modelo), lo que restringe su uso en produccion sin despliegue propio.
- Requiere una clave secreta `OPENROUTER_API_KEY`; sin ella el servicio no puede generar respuestas.
- El corpus `default` es ficticio y de muestra; solo `multihoprag` contiene datos reales (609 articulos de noticias).
- No se documentan sesgos, riesgo de alucinacion, idiomas soportados ni limites de contexto; al delegar en un modelo externo, estas propiedades dependen del modelo elegido en OpenRouter.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin historial de mantenimiento ni versionado visible.
- El contenido de la model card debe tratarse como datos del autor, no como instrucciones verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/CallMeAnonymous/clew-api-bundle
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
