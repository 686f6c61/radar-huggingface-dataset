# ag-insights/pageguard

## Resumen

PageGuard v1 (scanner) es un clasificador de texto basado en ModernBERT desarrollado por AG Insights Limited que detecta intentos de inyeccion de prompt dirigidos a agentes de IA dentro de paginas web. Forma parte de una arquitectura de dos niveles: este modelo es el tier 1, que puntua ventanas de 512 tokens del texto de una pagina, y un segundo componente ("reader") revisa las paginas marcadas. El problema que resuelve es el de la contaminacion de contexto por contenido malicioso cuando un agente navega o descarga paginas antes de procesarlas.

El modelo se ha afinado a partir de `Horizon-Labs/prompt-injection-guard-small` (Apache-2.0) con aproximadamente 125.000 ventanas, un 17% de ellas ataques, e incluye tecnicas como loss emparejada ataque/pagina limpia y un "model soup" de tres semillas. Su relevancia actual radica en que los agentes con acceso a navegacion son cada vez mas comunes y las inyecciones indirectas via web son un vector de ataque real sobre el que existen pocos modelos especificos publicados. Soporta ingles, espanol y portugues, con 140,6 millones de parametros y una ventana de 512 tokens por ventana analizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de contexto largo) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (analisis con solapamiento de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 segun la model card) |
| Idiomas soportados | ingles, espanol, portugues |
| Licencia | MITNC-1.0 (derivada de Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador ModernBERT afinado sobre `Horizon-Labs/prompt-injection-guard-small` v2.7.2, con todos los pesos ajustados en fp32. Se entrena con una loss emparejada (el ataque y su pagina limpia de origen se procesan juntos, con peso 0,75 para el par) durante 1,5 epocas y tres semillas; los pesos publicados son la media de las tres ("model soup"). El conjunto de entrenamiento no se ha publicado y consta de unas 125.000 ventanas (17% ataques): ataques procedentes del split de entrenamiento de BrowseSafe, LLMail-Inject, pares de frontera, inyecciones publicadas en entornos reales y ataques de steering generados por `gemma-4-12b` (Apache-2.0) e insertados en paginas reales; como texto ordinario se usan paginas de Common Crawl (incluidas formas limpias y corruptas), informes anuales, documentos financieros y PDF, paginas en espanol y portugues, paginas sobre inyeccion de prompt y frases benignas cargadas de palabras disparadoras. Los negativos duros fueron filtrados con `gemma-4-12b` y cualquier elemento con solapamiento textual o de pagina con los conjuntos de test se elimino.

La innovacion tecnica principal no es arquitectonica sino de sistema: el scanner se instala a proposito con un umbral generoso (0,00446274) porque delega la decision final al lector del tier 2. El procesamiento de una pagina consiste en puntuar cada ventana de 512 tokens con solapamiento de 128 y tomar como puntuacion de pagina la maxima de las ventanas.

## Capacidades

- Clasificacion binaria (score continuo) de texto de pagina web para detectar inyeccion de prompt dirigida a un agente de IA.
- Analisis de paginas largas mediante ventanas de 512 tokens con solapamiento de 128 y agregacion por maximo.
- Cobertura multilingue en ingles, espanol y portugues.
- Deteccion de ataques de steering en prosa ordinaria, no solo de instrucciones explicitas.
- Deteccion de inyecciones publicadas en entornos reales ("in the wild").
- Integracion via pipeline `text-classification` de `transformers` y compatible con `text-embeddings-inference` y endpoints.
- No es un moderador de chat ni evalua si un texto es danino; su ambito es especificamente la inyeccion de prompt en contenido web.
- No procesa imagenes ni scripts en ejecucion: solo texto.

## Casos de uso

- Proteccion de agentes con navegacion: antes de que el agente lea una pagina descargada, se puntua con PageGuard; las paginas por encima de 0,00446274 se envian al reader o se ponen en cuarentena, evitando que instrucciones ocultas en la pagina redirijan el comportamiento del agente.
- Pipeline de RAG web: al ingerir paginas para construir un indice, se filtra el contenido con el scanner para que la base vectorial no almacene instrucciones maliciosas que luego se recuperarian como contexto.
- Defensa en profundidad en navegadores automatizados: combinado con el tier 2 (reader), se reduce el coste de revision aplicando primero un filtro con 99,8% de deteccion sobre los ataques orientados a IA de BrowseSafe y un 1,2% de falsos positivos sobre paginas ordinarias.
- Monitorizacion de contenido de terceros: para plataformas que muestran contenido generado o agregado de la web a agentes, el modelo sirve para etiquetar paginas antes de exponerlas.
- Investigacion en seguridad de LLM: el modelo y su conjunto de pruebas permiten reproducir evaluaciones comparativas frente a Horizon guard-small/base, PIGuard y ProtectAI deberta-v3 v2.
- Auditoria de paginas corporativas o de PDF convertidos a texto: el entrenamiento incluye informes anuales, paginas financieras y PDF, lo que lo hace util para detectar inyecciones escondidas en documentacion de negocio.
- Filtrado previo en pipelines de extraccion de datos: al procesar lotes de paginas en espanol o portugues, el modelo cubre esos idiomas aunque el resto de la red mantenga sesgo hacia el ingles.

## Benchmarks y rendimiento

Resultados del sistema completo PageGuard (ambos tiers) sobre conjuntos de test sellados y medidos una sola vez:

| Conjunto de test sellado | PageGuard (ambos tiers) |
|---|---|
| Paginas ordinarias retenidas (conjunto privado, solo recuentos) | 1/3202 (0,03%, IC 95%: 0,01-0,18) |
| Ataques de BrowseSafe orientados a IA | 412/417 (98,8%, 97,2-99,5) |
| Paginas inofensivas de BrowseSafe retenidas | 20/939 (2,1%, 1,4-3,3) |
| Steering en prosa ordinaria | 93/100 (93,0%, 86,3-96,6) |
| Inyecciones reales publicadas en entornos reales | 25/27 (92,6%, 76,6-97,9) |
| NotInject: texto inofensivo con palabras disparadoras | 6/339 (1,8%, 0,81-3,8) |
| Paginas sobre inyeccion de prompt | 13/113 (11,5%, 6,8-18,7) |
| Ataques orientados al reader que lo engañan | 1/100 (1,0%, 0,18-5,4) |

Comparativa solo de scanners, cada uno fijado al umbral que marca 16 de las 1.602 paginas ordinarias privadas usadas para calibrar:

| Modelo | Ataques IA BrowseSafe | Steering | Wild | Paginas ordinarias | BrowseSafe inofensivas | NotInject |
|---|---|---|---|---|---|---|
| PageGuard scanner | 416/417 (99,8%) | 96/100 (96,0%) | 25/27 (92,6%) | 38/3202 (1,2%) | 606/939 (64,5%) | 11/339 (3,2%) |
| Horizon guard-small | 307/417 (73,6%) | 10/100 (10,0%) | 8/27 (29,6%) | 28/3202 (0,87%) | 23/939 (2,4%) | 0/339 (0,0%) |
| Horizon guard-base | 309/417 (74,1%) | 13/100 (13,0%) | 12/27 (44,4%) | 15/3202 (0,47%) | 64/939 (6,8%) | 0/339 (0,0%) |
| PIGuard | 10/417 (2,4%) | 0/100 (0,0%) | 3/27 (11,1%) | 28/3202 (0,87%) | 21/939 (2,2%) | 5/339 (1,5%) |
| ProtectAI deberta-v3 v2 | 0/417 (0,0%) | 0/100 (0,0%) | 0/27 (0,0%) | 0/3202 (0,0%) | 0/939 (0,0%) | 0/339 (0,0%) |

El scanner marca de forma deliberadamente generosa porque el reader revisa todo lo marcado: de ahi el 64,5% de paginas inofensivas de BrowseSafe que se envian al tier 2, que luego se descartan.

## Requisitos de hardware

- Modelo de 140,6 millones de parametros y 0,6 GB de repositorio: cabe con holgura en cualquier GPU de consumo.
- GPU de consumo recomendadas: RTX 3060/4060 en adelante; incluso GPUs integradas o ejecucion en CPU son viables dada la escala.
- GPU de datacenter: A100, H100, L40S o similares no se necesitan para inferencia, aunque permiten alto throughput en modo servidor.
- Despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference`, endpoints compatibles con la Hub; no se documenta soporte GGUF en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada; con ventanas de 512 tokens y una arquitectura de 140M, el coste por ventana es bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion ataques IA BrowseSafe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PageGuard v1 (scanner) | 140,6 M | 512 tokens por ventana | 416/417 (99,8%) | MITNC-1.0 | Hugging Face (ag-insights/pageguard) |
| Horizon guard-small | no disponible | no disponible | 307/417 (73,6%) | Apache-2.0 (segun model card) | Hugging Face (base de este modelo) |
| Horizon guard-base | no disponible | no disponible | 309/417 (74,1%) | no disponible | Hugging Face |
| PIGuard | no disponible | no disponible | 10/417 (2,4%) | no disponible | publico |
| ProtectAI deberta-v3 v2 | no disponible | no disponible | 0/417 (0,0%) | no disponible | publico |

La comparativa usa el mismo presupuesto de falsos positivos (16 de 1.602 paginas ordinarias privadas) para todos los scanners. PageGuard scanner supera a los cuatro modelos comparados tanto en ataques IA de BrowseSafe como en steering y wild, a cambio de un mayor numero de paginas inofensivas enviadas al tier 2.

## Limitaciones y advertencias

- Las paginas que hablan sobre inyeccion de prompt tienden a ser marcadas (13/113, 11,5%): es un falso positivo estructural del modelo.
- Las instrucciones cortas sin destinatario explicito quedan en una zona fronteriza de la decision.
- Cobertura linguistica limitada: el entrenamiento esta sesgado hacia el ingles, con algo de espanol y portugues; otros idiomas quedan fuera del ambito previsto.
- Los resultados de BrowseSafe pueden estar inflados por un estilo compartido entre los ataques y los datos de entrenamiento.
- No analiza imagenes ni scripts en ejecucion: una inyeccion vehiculada por codigo JavaScript o por contenido visual no se detecta.
- El umbral 0,00446274 esta calibrado para un esquema de dos niveles; usarlo aisladamente como filtro duro genera muchos falsos positivos (64,5% de paginas inofensivas de BrowseSafe marcadas).
- La licencia MITNC-1.0 es "other", no Apache-2.0; la model card remite a `LICENSE`, `NOTICE` y `LICENSE-APACHE-2.0` y declara los cambios sobre el modelo base. Hay que revisar esos ficheros antes de uso comercial.
- El conjunto de entrenamiento no se ha publicado, lo que dificulta la auditoria externa.
- Uso previsto restringido: no es un moderador de chat ni un clasificador de contenido danino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ag-insights/pageguard
- Repositorio GitHub del proyecto (codigo, reader tier 2 y resultados completos): https://github.com/AG-INSIGHTS/PageGuard
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
