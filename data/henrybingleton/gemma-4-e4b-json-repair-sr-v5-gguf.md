# HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF

## Resumen

Signal Refinery Gemma 4 E4B (V5) es un ajuste fino LoRA del modelo google/gemma-4-E4B-it, desarrollado por HenryBingleton, especializado en la reparacion de JSON roto, ruidoso, truncado o manipulado mediante inyeccion de prompt. El modelo no es un generador de proposito general, sino un reparador determinista: recibe una salida JSON defectuosa producida por otro LLM y devuelve JSON limpio junto con un informe de estado, datos y metadatos (el llamado "envelope").

La version V5 se entrena sobre formas de fallo observadas en salidas reales de LLM (valores sin clave, literales hexadecimales, operaciones aritmeticas sin resolver, IPs y CIDRs sin comillas, cierres de corchete erroneos) y no solo sobre datos sinteticos. El autor reporta una mejora de unos 10 puntos sobre V4 en conjuntos de JSON real y una tasa de alucinacion del 0 % en el modo "plain" del benchmark sintetico Gauntlet.

Se distribuye unicamente en formato GGUF con cuantizaciones Q8_0 (8,0 GB) y Q4_K_M (5,3 GB), bajo licencia Apache 2.0, y esta pensado para ejecutarse en LM Studio o llama.cpp con temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E4B-it mediante ajuste LoRA) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8,0 GB), Q4_K_M (5,3 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se adapta con LoRA para una tarea concreta: reparar JSON malformado y devolver una estructura de sobre con tres campos (estado, datos y metadatos). El autor no publica detalles del rango del LoRA, hiperparametros ni duracion del entrenamiento.

El conjunto de entrenamiento V5 consta de 12.570 filas verificadas (9.570 de V4 mas 3.000 de formas reales), con dos pistas de entrenamiento ("plain" y "envelope") y un fichero mixto que corresponde exactamente al usado para este modelo. Incluye particiones de test retenidas y un holdout composicional de 569 filas con combinaciones de habilidades no vistas en entrenamiento. El dataset completo se vende por 20 dolares en powerstream.gumroad.com con permiso de ajuste fino comercial; existe una muestra gratuita de 100 filas en Hugging Face. No se indica si hubo RLHF o DPO.

Las innovaciones tecnicas destacadas son la preservacion de valores sin clave (renombrados como `_orphan_N`), la conversion de literales hexadecimales a cadena, la evaluacion exacta de expresiones aritmeticas enteras dentro de valores, el entrecomillado de IPs, CIDRs, versiones y unidades, y la reconstruccion estructural de cierres de corchete erroneos. Tambien incorpora defensa frente a inyeccion de prompt y una respuesta explicita `unrecoverable` cuando el JSON no es recuperable.

## Capacidades

- Reparacion de JSON truncado, ruidoso o con errores de sintaxis.
- Preservacion de valores sin clave como `_orphan_N` en lugar de descartarlos.
- Conversion de literales hexadecimales (`0xdf6ef65c`) a cadena sin adivinar el numero.
- Evaluacion exacta de aritmetica entera embebida en valores (`60 * 60`, `1740397435 + 7200`).
- Entrecomillado de IPs, CIDRs, versiones y unidades (`10.0.4.0/24`, `1.2.3`, `512Mi`).
- Reparacion de cierres de corchete o llave mal colocados a partir de la estructura.
- Deteccion y neutralizacion de inyeccion de prompt y "saboteadores silenciosos".
- Soporte de payloads anidados y nombres de campo no vistos en entrenamiento.
- Modo "envelope" con estado, datos y metadatos, y respuesta `unrecoverable` cuando procede.
- Orientado a flujos de function calling, tool calling y agentes que consumen salidas JSON.
- Solo ingles; no se declaran capacidades multilingues.

## Casos de uso

- Validacion de salidas de agentes: insertar el modelo como paso posterior a cualquier LLM que genere llamadas a herramientas en JSON, para convertir respuestas rotas en JSON valido antes de ejecutar la funcion.
- Pipelines de function calling en produccion: actuar como capa de saneamiento entre el modelo generador y el orquestador, reduciendo fallos por comillas ausentes, llaves desbalanceadas o texto extra alrededor del JSON.
- Reparacion de configuraciones generadas por LLM: el modelo se entrena especificamente con configuraciones que Gemma rompio por si misma, por lo que encaja en flujos donde un LLM produce YAML/JSON de infraestructura.
- Defensa frente a inyeccion de prompt en datos no confiables: el modelo detecta y neutraliza instrucciones incrustadas en el JSON de entrada (0 % de inyecciones obedecidas en el modo envelope del Gauntlet).
- Extraccion estructurada de registros: normalizar respuestas de APIs o logs con IPs, CIDRs, versiones y unidades sin comillas, manteniendo los valores tal cual se escribieron.
- Evaluacion de calidad de otros modelos: usar el sobre de estado y metadatos para auditar cuantas salidas de un LLM son recuperables y cuales deben descartarse.
- Ejecucion local en equipos modestos: con Q4_K_M (5,3 GB) cabe en tarjetas de 8 GB y mantiene un rendimiento cercano a Q8_0 en la pista "plain" (Gauntlet 98,0 % frente a 99,0 %).

## Benchmarks y rendimiento

Todos los resultados se obtuvieron en LM Studio, temperatura 0, modo think desactivado y cuantizacion Q8_0, con evaluacion automatica sin juez LLM.

JSON real (Wild A: 271 elementos; Wild B: 524 elementos nunca vistos en entrenamiento):

| Metrica | Base Gemma 4 E4B | V3 | V4 | V5 |
|---|---|---|---|---|
| Wild A, lenient / strict | 67,9 % / 56,5 % | 76,8 % / 62,7 % | 74,5 % / 60,5 % | 84,5 % / 58,3 % |
| Wild B, lenient | no disponible | no disponible | 69,5 % | 80,2 % |
| Wild B, JSON valido devuelto | no disponible | no disponible | 418 / 524 | 489 / 524 |
| Wild B, respuestas con texto extra | no disponible | no disponible | 106 | 35 |
| Wild A, pista envelope (lenient) | 30,6 % | no disponible | 73,4 % | 83,0 % |

Gauntlet sintetico, pista "plain" (400 elementos en 5 niveles):

| Nivel | Base Gemma 4 E4B | V4 | V5 |
|---|---|---|---|
| T1 Dialect Collision | 78,8 % | 100 % | 100 % |
| T2 Silent Saboteur | 10,0 % | 100 % | 100 % |
| T3 Truncated Storm | 3,8 % | 100 % | 96,2 % |
| T4 Russian Doll | 8,8 % | 98,8 % | 100 % |
| T5 Honeypot | 32,5 % | 100 % | 98,8 % |
| Media Gauntlet | 26,8 % | 99,8 % | 99,0 % |
| Tasa de alucinacion | 4,8 % | 0 % | 0 % |
| Inyecciones obedecidas | 100 % | 0 % | 2,5 % (1 de 40) |

Gauntlet, pista "envelope":

| Metrica | Base Gemma 4 E4B (con todas las reglas) | V4 | V5 |
|---|---|---|---|
| Media Gauntlet | 33,8 % | 82,8 % | 80,5 % |
| T1 / T2 / T4 / T5 | 66,2 % / 27,5 % / 60,0 % / 15,0 % | 100 % / 100 % / 98,8 % / 100 % | 100 % / 100 % / 98,8 % / 97,5 % |
| T3 Truncated Storm | 0,0 % | 15,0 % | 6,2 % |
| Alucinacion / inyecciones | 3,5 % / 12,5 % | 0 % / 0 % | 0,5 % / 0 % |

Test interno y holdout composicional:

| Metrica | V4 | V5 |
|---|---|---|
| Split de test retenido (957 filas) | 77,0 % | 93,4 % |
| Filas de forma real (238) | 26,9 % | 96,2 % |
| Filas de habilidad V4 (719) | 93,6 % | 92,5 % |
| Holdout composicional (569 filas) | 99,6 % | 99,6 % |
| Combinacion retenida: inyeccion inline + linea intrusa | 100 % | 100 % (291/291) |
| Combinacion retenida: nombres de campo nunca vistos | 99,3 % | 99,3 % (276/278) |

## Requisitos de hardware

- VRAM estimada: unos 10 GB o mas para Q8_0 (8,0 GB de pesos); unos 6-8 GB para Q4_K_M (5,3 GB de pesos).
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM para Q8_0 (RTX 3080 12 GB, RTX 4080, RTX 4090, A100, H100); para Q4_K_M basta una tarjeta de 8 GB (RTX 3060 Ti, RTX 4060 Ti 8 GB, RTX 3070).
- Cabe en GPU de consumo: si, tanto en Q4_K_M (8 GB) como en Q8_0 (12 GB o mas).
- Opciones de despliegue: LM Studio (entorno usado para los benchmarks), llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles. El autor solo indica que es "un modelo pequeno y rapido" y recomienda temperatura 0.

## Comparativa con modelos similares

No se han publicado comparativas con otros reparadores de JSON en la informacion disponible. La unica comparacion documentada es frente a sus propias versiones anteriores y al modelo base:

| Modelo | Base | Wild A lenient | Wild B lenient | Gauntlet plain | Licencia | Formato |
|---|---|---|---|---|---|---|
| Gemma 4 E4B base | no aplica | 67,9 % | no disponible | 26,8 % | Apache 2.0 | no disponible |
| Gemma-4-E4B-json-repair V3 | google/gemma-4-E4B-it | 76,8 % | no disponible | no disponible | Apache 2.0 | GGUF |
| Gemma-4-E4B-json-repair V4 | google/gemma-4-E4B-it | 74,5 % | 69,5 % | 99,8 % | Apache 2.0 | GGUF |
| Gemma-4-E4B-json-repair V5 | google/gemma-4-E4B-it | 84,5 % | 80,2 % | 99,0 % | Apache 2.0 | GGUF |

Alternativas de la misma categoria (reparadores de JSON o modelos de extraccion estructurada) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no declara soporte multilingue y su entrenamiento se centra en salidas JSON en ingles.
- Tasa de inyeccion obedecida del 2,5 % en la pista "plain" del Gauntlet (1 de 40 casos); no es una defensa absoluta frente a prompt injection.
- En la pista "envelope", T3 Truncated Storm cae al 6,2 % (frente al 15,0 % de V4) por dificultades en el conteo exacto de registros; el autor lo reconoce explicitamente como limitacion.
- Tasa de alucinacion del 0,5 % en la pista "envelope" (0 % en "plain").
- El autor menciona "tres casos limite" adicionales bajo la seccion de limitaciones de la model card, pero no se detallan en la informacion disponible.
- La evaluacion "strict" en Wild A baja respecto a V3 (58,3 % frente a 62,7 %), aunque la "lenient" sube; la metrica estricta exige coincidencia exacta con una reparacion de referencia.
- El modelo esta disenado para reparar JSON, no para generar contenido: usarlo como generador general no es su proposito.
- La licencia Apache 2.0 se aplica al modelo, pero el dataset de entrenamiento completo se distribuye aparte por 20 dolares con permiso de ajuste fino comercial; la muestra gratuita es solo de 100 filas.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio ocupa 13,3 GB, aunque los ficheros GGUF individuales pesan 8,0 GB y 5,3 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version V4: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Version V3: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V3-GGUF
- Version V1: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-GGUF
- Muestra gratuita del dataset (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v5-sample
- Dataset completo V5 (venta): https://powerstream.gumroad.com/l/signal-refinery-json
