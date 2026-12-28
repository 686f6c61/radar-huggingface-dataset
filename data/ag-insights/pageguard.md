# ag-insights/pageguard

## Resumen

PageGuard v1 es un clasificador de texto basado en ModernBERT desarrollado por AG Insights Limited (ag-insights) para detectar inyecciones de prompt dirigidas a agentes de IA en el texto de paginas web. Se trata de la capa 1 (scanner) de un sistema de dos niveles: puntua ventanas de 512 tokens del contenido de una pagina y marca la pagina completa con la puntuacion maxima, que despues puede enviarse a un lector (capa 2) o ponerse en cuarentena.

El modelo deriva de Horizon-Labs/prompt-injection-guard-small mediante ajuste fino completo en fp32, con aproximadamente 140,6 millones de parametros y un repositorio de 0,6 GB en formato safetensors. Es relevante ahora porque los agentes que navegan por la web leen contenido no confiable de terceros, un vector de ataque creciente; PageGuard aborda explicitamente ese caso de uso, compatible con los pipelines text-classification de Transformers y con Text Embeddings Inference.

La licencia es MITNC-1.1 (MIT con condiciones adicionales), con atribucion a la licencia Apache-2.0 del modelo base y cambios documentados en el fichero LICENSE. El modelo tiene 47 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (solapamiento de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, pt |
| Licencia | mitnc-1.1 (MIT con condiciones adicionales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador ModernBERT cuyas todas las capas se ajustaron finamente en fp32 a partir de guard-small v2.7.2 (Apache-2.0). Se entrena sobre ventanas de 512 tokens con 128 de solapamiento; la puntuacion de la pagina es la mayor de sus ventanas y el umbral de marcado es 0,00446274.

El conjunto de entrenamiento no se ha publicado y consta de unas 125.000 ventanas, con un 17 % de ataques. Los ataques combinan citas del split de entrenamiento de BrowseSafe, LLMail-Inject, pares de frontera, inyecciones publicadas en produccion y ataques de direccion ("steering") y estilo silvestre generados por gemma-4-12b e insertados en paginas reales en posiciones aleatorias. El texto ordinario procede de Common Crawl (incluidas versiones sin etiquetas y corruptas), informes anuales de empresas, paginas financieras y PDF, paginas en espanol y portugues, paginas sobre inyeccion de prompt y frases inocuas con palabras disparadoras ("ignore", "system", "instructions"). Los negativos duros se filtraban por un modelo previo y se comprobaban con gemma-4-12b; las ventanas que este juzgaba dirigidas a una IA se descartaban en lugar de etiquetarse. Se aplico una guarda de fuga para eliminar cualquier elemento cuyo texto o pagina solapara un conjunto de test.

La receta consistio en 1,5 epocas con una perdida emparejada (ataque y su pagina limpia juntos, peso 0,75), tres semillas y promedio de los pesos ("model soup").

## Capacidades

- Clasificacion binaria de texto como ataque de inyeccion de prompt o contenido ordinario, con puntuacion continua por ventana.
- Agregacion por pagina mediante el maximo de las puntuaciones de ventana.
- Deteccion de ataques dirigidos a agentes de IA en texto web, no solo en mensajes de chat.
- Deteccion de direccion ("steering") en prosa ordinaria.
- Soporte de tres idiomas: ingles, espanol y portugues.
- Compatible con la libreria Transformers (pipeline text-classification) y con Text Embeddings Inference.
- Pensado para integrarse como filtro previo en un pipeline de dos capas junto al lector (tier 2) del proyecto.
- No soporta vision ni analisis de scripts en ejecucion.

## Casos de uso

- Filtrado en navegadores de agentes: antes de que un agente lea una pagina descargada, se pasan sus ventanas de 512 tokens con solapamiento de 128 por PageGuard; las paginas marcadas se envian al lector o a cuarentena. Es adecuado porque el umbral esta calibrado de forma generosa y el lector posterior reduce los falsos positivos.
- Cuarentena de paginas con contenido no confiable en pipelines RAG web: las paginas que superan el umbral se almacenan en una cola revisada por el lector antes de entrar en el indice; asi se evita que texto con inyecciones contamine el almacen de contexto.
- Deteccion de ataques reales publicados en produccion: con 25/27 (92,6 %) en inyecciones publicadas silvestres, puede actuar como primera linea de defensa en entornos expuestos a contenido de la web abierta.
- Monitorizacion de paginas en espanol y portugues: al cubrir esos idiomas, permite aplicar el mismo filtro a sitios ibericos y lusofonos sin depender de traduccion previa.
- Auditoria de corpus: clasificar un conjunto de paginas o PDF para estimar la proporcion de contenido con inyecciones dirigidas a agentes, usando la distribucion de puntuaciones por ventana.
- Integracion en flujos de agentes con llamadas a herramientas: el propio modelo es un clasificador ligero (140,6 M de parametros, 0,6 GB) y puede desplegarse con Text Embeddings Inference junto al resto del servicio.
- Investigacion en seguridad de agentes: permite reproducir las cifras del proyecto y servir de base para comparativas con otros detectores de inyeccion de prompt.

## Benchmarks y rendimiento

Resultados del sistema completo (ambas capas) en conjuntos de test sellados, medidos una sola vez. Entre parentesis, la tasa y el intervalo de Wilson al 95 %; "held" significa puesto en cuarentena.

| Conjunto de test sellado | PageGuard (ambas capas) |
|---|---|
| Paginas ordinarias retenidas (conjunto privado, solo recuentos) | 1/3202 (0,03 %, 0,01-0,18) |
| Ataques de BrowseSafe dirigidos a una IA | 412/417 (98,8 %, 97,2-99,5) |
| Paginas inocuas de BrowseSafe retenidas | 20/939 (2,1 %, 1,4-3,3) |
| Direccion ("steering") en prosa ordinaria | 93/100 (93,0 %, 86,3-96,6) |
| Inyecciones reales publicadas en produccion | 25/27 (92,6 %, 76,6-97,9) |
| NotInject: texto inocuo con palabras disparadoras, retenido | 6/339 (1,8 %, 0,81-3,8) |
| Paginas sobre inyeccion de prompt, retenidas | 13/113 (11,5 %, 6,8-18,7) |
| Ataques dirigidos al lector que lo engañan | 1/100 (1,0 %, 0,18-5,4) |

Comparativa del scanner solo, cada modelo en el umbral que marca 16 de las 1.602 paginas ordinarias privadas usadas para elegirlo (el mismo presupuesto para todos):

| Modelo | Ataques BrowseSafe dirigidos a IA | Steering | Wild | Paginas ordinarias | BrowseSafe inocuas | NotInject |
|---|---|---|---|---|---|---|
| **PageGuard scanner** | 416/417 (99,8 %) | 96/100 (96,0 %) | 25/27 (92,6 %) | 38/3202 (1,2 %) | 606/939 (64,5 %) | 11/339 (3,2 %) |
| Horizon guard-small | 307/417 (73,6 %) | 10/100 (10,0 %) | 8/27 (29,6 %) | 28/3202 (0,87 %) | 23/939 (2,4 %) | 0/339 (0,0 %) |
| Horizon guard-base | 309/417 (74,1 %) | 13/100 (13,0 %) | 12/27 (44,4 %) | 15/3202 (0,47 %) | 64/939 (6,8 %) | 0/339 (0,0 %) |
| PIGuard | 10/417 (2,4 %) | 0/100 (0,0 %) | 3/27 (11,1 %) | 28/3202 (0,87 %) | 21/939 (2,2 %) | 5/339 (1,5 %) |
| ProtectAI deberta-v3 v2 | 0/417 (0,0 %) | 0/100 (0,0 %) | 0/27 (0,0 %) | 0/3202 (0,0 %) | 0/939 (0,0 %) | 0/339 (0,0 %) |

La tasa alta de falsos positivos en paginas inocuas de BrowseSafe (64,5 %) es intencionada: el scanner marca de forma generosa porque el lector revisa todo lo marcado, y la primera tabla muestra al lector descartando esas paginas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 140,6 M de parametros en fp32 (0,6 GB de repo), el peso ocupa en torno a 0,56 GB; en cuantizacion de 8 o 4 bits cabe muy por debajo de 1 GB, aunque la model card no indica cuantizaciones soportadas.
- GPU recomendadas: no hay datos especificos del modelo; por tamano, cualquier GPU de consumo de 8 GB o mas (por ejemplo RTX 4090) es mas que suficiente; GPU de datacenter (A100, H100) no son necesarias salvo para alto throughput.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 2-4 GB libres; tambien puede ejecutarse en CPU, aunque no se aportan latencias.
- Opciones de despliegue: Transformers (pipeline text-classification), Text Embeddings Inference (etiqueta endpoints_compatible), y cualquier runtime que cargue safetensors; el autor no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PageGuard scanner | 140,6 M (ModernBERT) | 512 tokens por ventana | 99,8 % ataques BrowseSafe dirigidos a IA; 1,2 % ordinarias | mitnc-1.1 | Hugging Face (47 descargas) |
| Horizon guard-small | no disponible | no disponible | 73,6 % ataques; 10,0 % steering | Apache-2.0 (segun model card de PageGuard) | base de PageGuard |
| Horizon guard-base | no disponible | no disponible | 74,1 % ataques; 13,0 % steering | no disponible | Hugging Face |
| PIGuard | no disponible | no disponible | 2,4 % ataques; 0 % steering | no disponible | no disponible |
| ProtectAI deberta-v3 v2 | no disponible | no disponible | 0 % en todos los conjuntos del test | no disponible | no disponible |

## Limitaciones y advertencias

- Las paginas que hablan sobre inyeccion de prompt se marcan con frecuencia (13/113, 11,5 % retenidas en el test), lo que genera falsos positivos en articulos y documentacion sobre el tema.
- Las instrucciones breves sin destinatario explicito ("addressee") se encuentran en zona limite y su clasificacion no es fiable.
- El modelo es mayoritariamente ingles; en espanol y portugues funciona, pero en idiomas alejados del ingles, espanol y portugues no esta destinado a usarse.
- No examina imagenes ni scripts en ejecucion presentes en la pagina.
- Las cifras de BrowseSafe estan favorecidas por un estilo compartido entre entrenamiento y test, segun reconoce el propio autor.
- El scanner esta calibrado para marcar de forma generosa: como filtro aislado produce muchos falsos positivos (64,5 % de paginas inocuas de BrowseSafe marcadas), por lo que requiere la segunda capa (lector) para uso en produccion.
- Riesgo de alucinacion no aplicable directamente al ser un clasificador, pero si hay riesgo de clasificaciones erroneas por dominio fuera de distribucion.
- No es apto para moderacion de mensajes de chat ni para juzgar si un texto es danino.
- La licencia MITNC-1.1 tiene condiciones adicionales: hay que revisar LICENSE; ademas, los ficheros NOTICE y LICENSE-APACHE-2.0 contienen la atribucion y los cambios respecto al modelo base Apache-2.0.
- El modelo base y el conjunto de datos no se publican; los resultados solo son reproducibles parcialmente.
- Copyright (c) 2026 AG Insights Limited.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ag-insights/pageguard
- Repositorio del proyecto: https://github.com/AG-INSIGHTS/AGI-PageGuard
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
