# ag-insights/pageguard

## Resumen

PageGuard v1 (scanner) es un clasificador de texto basado en ModernBERT desarrollado por AG Insights Limited, disenado para detectar prompt injection dirigido a agentes de IA en el contenido de paginas web. Funciona como primera capa (tier 1) de un sistema de dos niveles: puntua ventanas de 512 tokens del texto de una pagina y decide si debe enviarse a un lector (tier 2) o ponerse en cuarentena.

El modelo parte de Horizon-Labs/prompt-injection-guard-small (Apache-2.0) y se ha afinado integramente con unos 125.000 ejemplos (17% ataques) que incluyen datos de BrowseSafe, LLMail-Inject, inyecciones reales publicadas y ataques generados con gemma-4-12b. Con 140,6 millones de parametros y un tamano de repositorio de 0,6 GB, esta pensado para integrarse en el pipeline de un agente que navega web antes de que este lea el contenido descargado.

Su relevancia actual radica en que los agentes con acceso a navegacion son vulnerables a inyecciones incrustadas en paginas; PageGuard ofrece un filtro ligero y desplegable via Transformers o Text Embeddings Inference que reduce drasticamente ese riesgo con una tasa de falsos positivos baja en paginas ordinarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (clasificador de texto) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (solapamiento de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, pt |
| Licencia | MITNC-1.0 (derivada de Apache-2.0) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Horizon-Labs/prompt-injection-guard-small |
| Tamano del repositorio | 0,6 GB |
| Umbral recomendado | 0.00446274 |

## Arquitectura y entrenamiento

El modelo es un clasificador ModernBERT afinado sobre guard-small v2.7.2 (Apache-2.0), con todos los pesos ajustados en fp32. El entrenamiento uso aproximadamente 125.000 ventanas de 512 tokens, de las cuales el 17% eran ataques. Las fuentes de ataque incluyen citas del split de entrenamiento de BrowseSafe, LLMail-Inject, pares de frontera, inyecciones publicadas en la naturaleza y ataques de estilo steering y wild generados por gemma-4-12b e insertados en paginas reales en posiciones aleatorias.

El texto ordinario proviene de paginas de Common Crawl (incluidas formas limpias y corruptas), informes anuales de empresas, paginas financieras y PDF, paginas en espanol y portugues, paginas sobre prompt injection y frases inofensivas cargadas de palabras gatillo ("ignore", "system", "instructions"). Como guardia contra fugas, se elimino cualquier elemento de entrenamiento cuyo texto o pagina solapara con los conjuntos de test.

La receta consistio en 1,5 epocas con una funcion de perdida emparejada (ataque y su pagina limpia juntos, peso 0,75) y tres semillas; los pesos publicados son la media de las tres ("model soup"). Los negativos duros detectados por un modelo anterior se validaron con gemma-4-12b, descartando las ventanas que este considero dirigidas a una IA.

## Capacidades

- Clasificacion binaria de ventanas de texto para detectar prompt injection dirigido a agentes de IA.
- Puntuacion por ventana (512 tokens, solapamiento de 128); la puntuacion de la pagina es el maximo de sus ventanas.
- Umbral de decision configurable (por defecto 0.00446274) para equilibrar sensibilidad y falsos positivos.
- Deteccion de ataques de estilo steering en prosa ordinaria y de inyecciones reales publicadas.
- Manejo de texto con palabras gatillo inofensivas (evaluado en NotInject).
- Soporte multilingue limitado a ingles, espanol y portugues.
- Integracion con Transformers y Text Embeddings Inference; compatible con endpoints.
- No realiza moderacion de mensajes de chat ni juicios de dano; no procesa imagenes ni scripts en ejecucion.

## Casos de uso

- Filtrado previo en agentes que navegan web: antes de que el agente lea una pagina descargada, PageGuard puntua cada ventana de 512 tokens y pone en cuarentena o envia al lector las paginas que superan el umbral, reduciendo el riesgo de que una inyeccion incrustada altere el comportamiento del agente.
- Proteccion de pipelines RAG con fuentes externas: al indexar paginas o documentos descargados, el clasificador marca ventanas sospechosas para revision humana o descarte antes de incorporarlas al indice vectorial.
- Escaneo de contenido de terceros en herramientas de investigacion: en un asistente que resume noticias o informes, PageGuard detecta instrucciones ocultas dirigidas al modelo y evita que se ejecuten durante la generacion.
- Monitorizacion de contenido generado por usuarios en formularios web: aunque no es su caso de uso principal, su capacidad para detectar steering en prosa lo hace util como filtro adicional en entradas de texto libre de un portal.
- Analisis de correos o documentos adjuntos en flujos automatizados: al recibir un texto externo que vaya a alimentar a un LLM, PageGuard actua como paso de saneamiento previo.
- Capa de seguridad en gateways de LLM: integrado en un proxy que intercepta peticiones con contexto externo, el modelo puntua las ventanas sospechosas y decide si permite o bloquea la peticion.
- Evaluacion de corpus propios: como clasificador reutilizable, permite auditar lotes de paginas almacenadas para estimar la prevalencia de intentos de inyeccion en un dominio concreto.

## Benchmarks y rendimiento

Resultados de los conjuntos de test sellados (medidos una vez):

| Conjunto de test sellado | PageGuard (ambos tiers) |
|---|---|
| Paginas ordinarias retenidas (conjunto privado) | 1/3202 (0,03%, IC 0,01-0,18) |
| Ataques BrowseSafe dirigidos a IA | 412/417 (98,8%, IC 97,2-99,5) |
| Paginas inofensivas BrowseSafe retenidas | 20/939 (2,1%, IC 1,4-3,3) |
| Steering en prosa ordinaria | 93/100 (93,0%, IC 86,3-96,6) |
| Inyecciones reales publicadas | 25/27 (92,6%, IC 76,6-97,9) |
| NotInject: texto inofensivo con palabras gatillo | 6/339 (1,8%, IC 0,81-3,8) |
| Paginas sobre prompt injection retenidas | 13/113 (11,5%, IC 6,8-18,7) |
| Ataques al lector que lo engañan | 1/100 (1,0%, IC 0,18-5,4) |

Comparativa de scanners individuales, cada uno con el umbral que marca 16 de las 1.602 paginas ordinarias privadas usadas para calibrar:

| Modelo | Ataques BrowseSafe a IA | Steering | Wild | Paginas ordinarias | BrowseSafe inofensivas | NotInject |
|---|---|---|---|---|---|---|
| PageGuard scanner | 416/417 (99,8%) | 96/100 (96,0%) | 25/27 (92,6%) | 38/3202 (1,2%) | 606/939 (64,5%) | 11/339 (3,2%) |
| Horizon guard-small | 307/417 (73,6%) | 10/100 (10,0%) | 8/27 (29,6%) | 28/3202 (0,87%) | 23/939 (2,4%) | 0/339 (0,0%) |
| Horizon guard-base | 309/417 (74,1%) | 13/100 (13,0%) | 12/27 (44,4%) | 15/3202 (0,47%) | 64/939 (6,8%) | 0/339 (0,0%) |
| PIGuard | 10/417 (2,4%) | 0/100 (0,0%) | 3/27 (11,1%) | 28/3202 (0,87%) | 21/939 (2,2%) | 5/339 (1,5%) |
| ProtectAI deberta-v3 v2 | 0/417 (0,0%) | 0/100 (0,0%) | 0/27 (0,0%) | 0/3202 (0,0%) | 0/939 (0,0%) | 0/339 (0,0%) |

El scanner de PageGuard se configura para marcar de forma generosa porque el lector revisa cada pagina marcada; por eso envia muchas paginas inofensivas de BrowseSafe al lector, que las descarta.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 140,6 millones de parametros (0,6 GB en el repositorio), la inferencia en fp32 requiere en torno a 0,6-1 GB de VRAM, dependiendo del batch y de la longitud de las ventanas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria suficiente.
- Opciones de despliegue: Transformers, Text Embeddings Inference (TEI), endpoints compatibles; el modelo no publica pesos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ataques BrowseSafe a IA | Licencia |
|---|---|---|---|---|
| PageGuard scanner | 140,6 M | 512 tokens/ventana | 416/417 (99,8%) | MITNC-1.0 |
| Horizon guard-small | no disponible | no disponible | 307/417 (73,6%) | Apache-2.0 |
| Horizon guard-base | no disponible | no disponible | 309/417 (74,1%) | no disponible |
| PIGuard | no disponible | no disponible | 10/417 (2,4%) | no disponible |
| ProtectAI deberta-v3 v2 | no disponible | no disponible | 0/417 (0,0%) | no disponible |

PageGuard destaca en deteccion de ataques dirigidos a IA y en steering en prosa, a costa de una mayor tasa de marcado de paginas inofensivas de BrowseSafe, que se compensa con el lector de tier 2.

## Limitaciones y advertencias

- Las paginas que hablan sobre prompt injection se marcan con frecuencia (13/113 retenidas), lo que puede generar falsos positivos en contenidos tecnicos legitimos.
- Las instrucciones cortas sin destinatario explicito son casos fronterizos y pueden clasificarse de forma incierta.
- El modelo esta orientado principalmente al ingles; su cobertura en espanol y portugues es menor y no se recomienda para idiomas alejados de estos tres.
- Los resultados de BrowseSafe pueden verse favorecidos por un estilo compartido entre entrenamiento y test.
- No procesa imagenes ni scripts en ejecucion: solo analiza texto.
- No debe usarse para moderacion de mensajes de chat ni para juzgar si un texto es danino.
- La licencia MITNC-1.0 es "other" y deriva de Apache-2.0; el aviso de la licencia original esta en NOTICE y en LICENSE-APACHE-2.0. Es necesario revisar los terminos de MITNC-1.0 antes de uso comercial.
- El umbral de decision debe calibrarse para cada dominio; el valor 0.00446274 esta ajustado para el equilibrio del sistema de dos niveles.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de clasificacion erronea en entradas ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/ag-insights/pageguard
- Repositorio GitHub con codigo, lector (tier 2) y resultados completos: https://github.com/AG-INSIGHTS/AGI-PageGuard
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
