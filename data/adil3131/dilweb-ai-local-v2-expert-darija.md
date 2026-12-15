# adil3131/dilweb-ai-local-v2-expert-darija

## Resumen

DilWeb AI Local v2 Expert Darija (identificado como v4 en la model card) es un modelo de generacion de texto en formato GGUF desarrollado por Adil, de DilWeb Agency (Casablanca y Paris), especializado en dariya marroqui escrita en alfabeto latino. El modelo esta disenado para funcionar 100 % en local, sin conexion a internet, sin suscripciones ni claves de API, y se distribuye como un unico archivo GGUF cuantizado en Q8_0 de 1,65 GB, pensado para cargarse directamente en DIL Studio o en cualquier runtime compatible con llama.cpp.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,54 mil millones) segun los metadatos del Hub, y su repo ocupa 4,9 GB. La model card indica que ha sido ajustado con 581 ejemplos curados de dariya en su version v4. Su propuesta de valor es cubrir un nicho poco atendido por los modelos generalistas: conversacion cotidiana en dariya marroqui con baja latencia y privacidad total, sobre hardware modesto.

Es relevante ahora porque la mayoria de los modelos multilingues tratan el arabe marroqui como una variante marginal del arabe estandar, con calidad irregular y sin soporte para la transcripcion latina que se usa de facto en redes sociales y mensajeria. Un modelo pequeno, cuantizado y offline que responda en dariya latina cubre un caso de uso concreto para desarrolladores locales y agencias que despliegan asistentes sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de generacion de texto, inferido por el pipeline y el formato GGUF) |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | dariya marroqui (alfabeto latino), frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`dilweb-ai-local-v4-q8_0.gguf`, 1,65 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card solo indica que es un modelo de generacion de texto distribuido en GGUF y compatible con runtimes basados en llama.cpp. No se especifica si parte de una base transformer densa, el numero de capas, la dimension del modelo, el mecanismo de atencion ni la ventana de contexto maxima.

En cuanto al entrenamiento, la unica informacion concreta es que la version v4 fue ajustada con 581 ejemplos curados de dariya marroqui. No se documenta el modelo base sobre el que se hizo el ajuste, el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El prompt de sistema recomendado por el autor esta redactado en dariya latina y define la identidad del asistente, lo que sugiere que el ajuste se centro en el estilo conversacional y la identidad del producto mas que en capacidades de razonamiento.

## Capacidades

- Generacion de texto conversacional en dariya marroqui escrita en alfabeto latino, con respuestas breves y directas.
- Comprension y generacion en frances y arabe, segun los idiomas declarados en la model card.
- Ejecucion 100 % offline: no requiere internet, API key ni suscripcion.
- Integracion con DIL Studio mediante descarga en un clic, y con cualquier runtime GGUF compatible con llama.cpp.
- Conversacion de un solo turno o multi-turno basica orientada a asistente personal.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.
- No se documentan capacidades de generacion de codigo ni de matematicas avanzadas; la propia model card advierte que para razonamiento complejo los modelos en la nube siguen siendo superiores.

## Casos de uso

- Asistente conversacional local en dariya: el modelo responde en dariya latina con un prompt de sistema que fija su identidad, adecuado para usuarios marroquies que escriben en alfabeto latino en mensajeria y redes sociales.
- Atencion al cliente de proximidad para comercios marroquies: un chatbot embebido en una web o aplicacion de escritorio que atiende consultas frecuentes en dariya sin coste de API y sin enviar datos de clientes a la nube.
- Despliegue en equipos con recursos limitados: al ser un GGUF Q8_0 de 1,65 GB, cabe en portatiles sin GPU dedicada y permite ofrecer un asistente de texto en entornos con poca memoria.
- Escenarios con requisitos de privacidad: conversaciones que no deben salir del dispositivo, como consultas medicas o legales preliminares, se procesan integramente en local.
- Prototipado rapido de productos en dariya: desarrolladores que quieren validar una interfaz conversacional en dariya pueden integrar el archivo GGUF en DIL Studio o en llama.cpp sin infraestructura adicional.
- Educacion y aprendizaje de dariya para hablantes de frances o arabe: el modelo puede servir como interlocutor de practica en un entorno controlado y sin conexion.
- Integracion en aplicaciones de escritorio de terceros: cualquier aplicacion que hable el protocolo de llama.cpp puede cargar el GGUF y exponer un chat local con el prompt de sistema recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,65 GB, por lo que se necesita aproximadamente esa cantidad de memoria mas el overhead del runtime (del orden de 2 a 2,5 GB en total). No se dispone de mediciones oficiales.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es apto para GPU de gama media y baja, pero no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: si, por el tamano del archivo (1,65 GB) es previsible que quepa en tarjetas con 4 GB o mas de VRAM, aunque no se documenta ningun caso verificado.
- Opciones de despliegue: DIL Studio (descarga en un clic), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otros modelos. Como referencia estructural, el modelo se posiciona frente a modelos multilingues generalistas de tamano similar, pero no hay numeros publicados que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DilWeb AI Local v2 Expert Darija | ~1,54 B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo compacto: la propia model card advierte que esta optimizado para conversacion cotidiana en dariya y preguntas simples, y que para razonamiento complejo los modelos en la nube siguen siendo superiores.
- Ajuste con un dataset muy pequeno (581 ejemplos curados), lo que limita la cobertura de temas, estilos y variantes dialectales.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; en un modelo de este tamano y con ajuste limitado, el riesgo de respuestas inventadas es relevante en produccion.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Cobertura linguistica limitada a dariya latina, frances y arabe; no se documenta el rendimiento en arabe estandar ni en otras variantes del arabe.
- Sin soporte documentado de tool calling, agentes, vision ni audio, lo que descarta su uso en pipelines que dependan de esas capacidades.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo se distribuye sin garantias y el autor no ofrece soporte ni SLA.
- Inconsistencia de versionado: el identificador del repo indica v2 y la model card se titula v4; conviene verificar que archivo y version se esta desplegando.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; en un modelo ajustado con datos curados por un autor individual, los sesgos del dataset pueden trasladarse a las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v2-expert-darija
- Web de DilWeb Agency: https://dilweb.site
- Pagina de producto DilWeb AI Local: https://dilweb.site/products/dilweb-ai-local
