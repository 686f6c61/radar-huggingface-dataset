# adil3131/dilweb-ai-local-v4-expert-darija

## Resumen

DilWeb AI Local v4 — Expert Darija es un modelo de generacion de texto afinado para dariya marroqui (en escritura latina), desarrollado por Adil en el marco de DilWeb Agency (Casablanca y Paris). Se distribuye unicamente en formato GGUF cuantizado Q8_0, con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), y esta pensado para ejecutarse de forma totalmente local y sin conexion dentro de la aplicacion DIL Studio o en cualquier runtime compatible con llama.cpp.

El modelo resuelve un nicho muy concreto: conversacion cotidiana en dariya marroqui con respuestas directas y breves, sin dependencia de API, suscripcion ni clave de servicio. Su afinado se ha realizado sobre 581 ejemplos curados de dariya (version v4), lo que lo situa como un asistente ligero de proposito especifico mas que como un modelo de razonamiento general.

Por su tamano y su enfoque, resulta relevante para desarrolladores que quieran integrar un asistente conversacional privado en dispositivos modestos, con licencia Apache-2.0 y sin coste de inferencia en la nube. No obstante, su alcance es limitado: no esta disenado para razonamiento complejo, generacion de codigo ni tareas de largo contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de texto; arquitectura base no especificada en la model card) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | dariya marroqui (escritura latina), frances, arabe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`dilweb-ai-local-v4-q8_0.gguf`, 1,65 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base del modelo, mas alla de que se trata de un modelo de generacion de texto distribuido en GGUF y ejecutable en runtimes basados en llama.cpp. Por el numero de parametros (1,5 mil millones) y el formato, es compatible con arquitecturas transformer compactas habituales en este rango, pero no se especifica la familia concreta ni la longitud de contexto nativa.

El entrenamiento consistio en un afinado sobre 581 ejemplos curados de dariya marroqui (version v4 del modelo). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado mas alla del propio afinado. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion Q8_0 se presenta como la opcion de maxima calidad para hardware modesto.

## Capacidades

- Generacion de texto conversacional en dariya marroqui (escritura latina), con respuestas directas y breves.
- Comprension y respuesta en frances y arabe, segun los idiomas declarados.
- Asistente local de chat para preguntas cotidianas y conversacion multi-turno sencilla.
- Ejecucion 100% offline: sin internet, sin API key y sin suscripcion.
- Integracion con DIL Studio mediante descarga con un clic, y con cualquier runtime compatible con GGUF (llama.cpp).
- Uso de system prompt personalizable (la model card recomienda uno concreto en dariya).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local para usuarios de dariya: el modelo responde en dariya marroqui natural a preguntas cotidianas, adecuado para una app de escritorio que funcione sin conexion y preserve la privacidad de las conversaciones.
- Integracion en DIL Studio: la model card lo presenta como modelo descargable con un clic dentro de la aplicacion, lo que facilita su distribucion a usuarios finales no tecnicos.
- Chatbot de atencion basica en comercios locales: para responder preguntas frecuentes en dariya y frances (horarios, productos, contacto) en un dispositivo de bajo coste, dado su tamano de 1,65 GB en Q8_0.
- Demo educativa de IA local: util para talleres o formaciones que muestren como ejecutar un modelo afinado en un idioma de bajos recursos sin infraestructura cloud.
- Prototipado rapido de asistentes regionales: sirve como base para validar flujos conversacionales en dariya antes de invertir en modelos mayores o en datos propios.
- Preservacion y divulgacion linguistica: permite generar ejemplos de conversacion en dariya en escritura latina, util para materiales didacticos o pruebas de calidad linguistica.
- Asistente personal offline en equipos modestos: al caber en memoria de sistemas con recursos limitados, puede desplegarse en portatiles sin GPU dedicada mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 1,65 GB; se necesita aproximadamente esa cantidad de memoria mas el overhead del runtime (del orden de 2 a 3 GB en total en la practica, estimacion no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargarlo; tambien es viable en CPU.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), si bien el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp y runtimes basados en el (incluido DIL Studio); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API, aunque no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo afinado de 1,5 mil millones de parametros especializado en dariya, una categoria en la que existen pocos modelos publicos; la comparacion cuantitativa con alternativas como modelos multilingues generales de tamano similar no puede realizarse sin datos de evaluacion.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DilWeb AI Local v4 — Expert Darija | 1,5 mil millones | no disponible | Apache-2.0 | Dariya marroqui, offline, GGUF Q8_0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo compacto de proposito especifico: el propio autor advierte que esta optimizado para conversacion cotidiana en dariya y preguntas simples; para razonamiento complejo, los modelos cloud de mayor tamano siguen siendo superiores.
- Afinado sobre solo 581 ejemplos: el volumen de datos es reducido, lo que puede limitar la cobertura y la robustez ante temas fuera de ese conjunto.
- Riesgo de alucinacion: no se documentan mecanismos de mitigacion; en un modelo de este tamano y con datos escasos, la probabilidad de respuestas incorrectas o inventadas es relevante.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un conjunto pequeno y curado, pueden aparecer sesgos derivados de la seleccion de ejemplos.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el modelo esta centrado en dariya (escritura latina), con soporte declarado de frances y arabe, pero sin garantias de calidad fuera de ese ambito.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no se declaran restricciones adicionales.
- Caveat para produccion: no hay benchmarks publicados ni requisitos oficiales de hardware, por lo que cualquier despliegue en produccion deberia acompanarse de una evaluacion propia de calidad y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/adil3131/dilweb-ai-local-v4-expert-darija
- Web de DilWeb Agency: https://dilweb.site
- Pagina de producto DilWeb AI Local: https://dilweb.site/products/dilweb-ai-local
