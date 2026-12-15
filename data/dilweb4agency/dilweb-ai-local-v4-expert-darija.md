# DilWeb4Agency/dilweb-ai-local-v4-expert-darija

## Resumen

DilWeb AI Local v4 — Expert Darija es un modelo de generacion de texto en formato GGUF desarrollado por DilWeb Agency (Casablanca y Paris) y atribuido a Adil. Esta especializado en darija marroqui escrita en alfabeto latino (arabizi), con soporte adicional de frances y arabe. Su propuesta es un asistente conversacional que se ejecuta integramente en local, sin conexion a internet, sin API key y sin suscripcion, pensado para integrarse en la aplicacion DIL Studio mediante descarga en un clic.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,54 mil millones) y se distribuye en un unico archivo GGUF cuantizado en Q8_0 de 1,65 GB, dentro de un repositorio de 4,9 GB. La model card indica que ha sido ajustado con 581 ejemplos curados de darija en su version v4. La longitud de contexto no se especifica en la informacion disponible.

Su relevancia radica en el nicho: es un modelo pequeno, de licencia Apache-2.0 y ejecutable en hardware modesto, orientado a un idioma de bajos recursos como la darija marroqui, donde la mayoria de los modelos generalistas tienen un rendimiento limitado. La propia model card advierte de que esta optimizado para conversacion cotidiana y preguntas simples, y que para razonamiento complejo los modelos en la nube de mayor tamano siguen siendo superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto en formato GGUF; la model card no detalla la arquitectura base) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo `dilweb-ai-local-v4-q8_0.gguf`, 1,65 GB) |
| Idiomas soportados | darija marroqui (alfabeto latino), frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no especifica la arquitectura interna del modelo (familia transformer, atencion, capas, etc.). Los metadatos del Hub indican un total de 1.543.714.304 parametros y el pipeline `text-generation`, y el modelo se distribuye exclusivamente en formato GGUF, lo que implica compatibilidad con runtimes basados en llama.cpp. La model card no menciona el modelo base sobre el que se ha realizado el ajuste.

En cuanto al entrenamiento, la unica informacion disponible es que la version v4 ha sido ajustada con 581 ejemplos curados de darija. No se detallan el numero total de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion Q8_0 se presenta como la opcion de maxima calidad para hardware modesto.

## Capacidades

- Generacion de texto conversacional en darija marroqui escrita en alfabeto latino, con respuestas directas y ligeras segun la model card.
- Soporte de frances y arabe, ademas de la darija.
- Conversacion multi-turno orientada a chat local y asistencia cotidiana.
- Ejecucion 100% offline: no requiere internet, API key ni suscripcion.
- Integracion con DIL Studio mediante descarga en un clic, y con cualquier runtime compatible con GGUF basado en llama.cpp.
- Prompt de sistema recomendado por el autor para fijar identidad y estilo de respuesta en darija.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente personal offline en darija: el modelo puede gestionar conversaciones cotidianas en darija marroqui sin salida a internet, lo que resulta adecuado para usuarios que priorizan privacidad y no quieren depender de servicios en la nube.
- Atencion al cliente local para comercios marroquies: con respuestas directas y ligeras en darija, puede integrarse en un chat de escritorio o en DIL Studio para responder preguntas frecuentes de clientes en su idioma habitual.
- Aplicaciones de escritorio con privacidad estricta: al ejecutarse integramente en local y no enviar conversaciones fuera del equipo, encaja en entornos donde los datos no pueden salir de la maquina.
- Prototipado rapido de asistentes en darija: su tamano de 1,54 mil millones de parametros y su formato GGUF permiten cargarlo en equipos modestos para validar ideas de producto sin infraestructura de servidores.
- Educacion y practica de idiomas: puede servir como interlocutor de conversacion en darija y frances para aprendices, con la ventaja de funcionar sin conexion.
- Despliegue en equipos sin GPU dedicada: la cuantizacion Q8_0 y el tamano del archivo (1,65 GB) facilitan la ejecucion en CPU mediante llama.cpp en portatiles convencionales.
- Integracion en flujos de trabajo de DIL Studio: el autor lo disena para descarga en un clic dentro de la aplicacion, por lo que es adecuado como asistente embebido en ese producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo Q8_0 ocupa 1,65 GB, por lo que cabe en GPUs consumer con 4 GB o mas de VRAM si se carga completo en memoria.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es apto para GPUs consumer de gama media y baja, y para ejecucion en CPU.
- Cabe en GPU consumer: si, dado el tamano de 1,54 mil millones de parametros y el archivo de 1,65 GB en Q8_0.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF; la model card menciona DIL Studio y runtimes basados en llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos de texto de aproximadamente 1,5 mil millones de parametros en formato GGUF, pero no se han facilitado alternativas concretas con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| DilWeb AI Local v4 — Expert Darija | 1.543.714.304 | no disponible | Apache-2.0 | GGUF (Q8_0) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card reconoce que es un modelo local compacto, optimizado para conversacion cotidiana en darija y preguntas simples; para razonamiento complejo, los modelos en la nube de mayor tamano siguen siendo superiores.
- No se documentan sesgos conocidos, pero al estar ajustado con solo 581 ejemplos curados, la cobertura de temas y registros es limitada y puede producir respuestas poco fiables fuera de ese dominio.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; en un modelo de este tamano y con un ajuste tan reducido, el riesgo en preguntas factuales o de razonamiento es relevante.
- Limitaciones de idioma: el foco es la darija en alfabeto latino; el soporte de arabe y frances se declara, pero no se detalla su calidad ni su cobertura.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se indican restricciones adicionales.
- Caveats para produccion: no se especifica la longitud de contexto, no hay benchmarks publicados y la documentacion tecnica es escasa, por lo que conviene validar el comportamiento en el caso de uso concreto antes de desplegarlo.
- La fecha de creacion y actualizacion del repositorio en el Hub es posterior a la fecha actual, lo que conviene verificar antes de tomar decisiones de adopcion.

## Enlaces

- Hugging Face: https://huggingface.co/DilWeb4Agency/dilweb-ai-local-v4-expert-darija
- Web de DilWeb Agency: https://dilweb.site
- Pagina de producto DilWeb AI Local: https://dilweb.site/products/dilweb-ai-local
