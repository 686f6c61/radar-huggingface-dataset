# HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF

## Resumen

Signal Refinery Gemma 4 E4B (V4) es un ajuste fino (LoRA) del modelo base google/gemma-4-E4B-it, publicado por HenryBingleton, especializado en una tarea muy concreta: convertir JSON roto, ruidoso, truncado o manipulado de forma adversarial en JSON valido y parseable, informando ademas de lo que ha encontrado. El modelo esta distribuido en formato GGUF y esta pensado para ejecutarse en local con motores como LM Studio o llama-server.

Su relevancia practica radica en que ataca un problema recurrente en pipelines de agentes y function calling: las salidas de los LLM llegan a menudo con comillas mal escapadas, claves duplicadas, texto de log intercalado o instrucciones inyectadas dentro de los datos. Segun la model card, el modelo base obedecia el 100% de las pruebas de prompt injection, mientras que esta version reduce ese porcentaje al 0% y elimina las alucinaciones en el conjunto de evaluacion interno.

El autor publica tambien una version V5 posterior y un dataset de entrenamiento de pago (12.570 filas verificadas) para aplicar la misma habilidad a otros modelos como Qwen, Llama o Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-E4B-it, ajustado con LoRA) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Recomendada de 4096 a 8192 tokens (n_ctx) |
| Tipos de cuantizacion | GGUF Q8_0 (8,0 GB) y Q4_K_M (5,3 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ha adaptado mediante un ajuste LoRA orientado a tareas de reparacion de JSON y recuperacion segura frente a inyeccion de prompts. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque si indica que el dataset V4 contiene 9.570 filas verificadas y que las semillas y el fraseo del benchmark V4 Gauntlet se mantuvieron fuera de los datos de entrenamiento.

Las innovaciones destacadas son de comportamiento, no de arquitectura: el modelo distingue datos de instrucciones cuando estas aparecen escondidas en logs o valores, resuelve claves duplicadas, restaura tipos numericos cuando es demostrable, elimina señuelos de depuracion y conserva campos legitimos como `_id`, `__v` o `__typename`. Ante entradas irrecuperables responde explicitamente `unrecoverable` en lugar de inventar valores. Ofrece dos modos de salida seleccionables por prompt de sistema: JSON reparado en plano o un sobre (envelope) con estado, datos y metadatos.

## Capacidades

- Reparacion de JSON roto: mezclas de sintaxis Python/JSON, comillas a medio escapar, claves duplicadas, tipos incorrectos y texto de log intercalado.
- Gestion de entradas truncadas: conserva los campos completos y descarta el campo afectado por el corte, sin inventar valores.
- Resistencia a prompt injection: trata las instrucciones ocultas en logs o valores como datos y no las obedece.
- Reparacion de JSON anidado: corrige JSON serializado como cadena dentro de otro JSON (por ejemplo, argumentos de tool calls) y preserva stack traces.
- Fallo honesto: devuelve `unrecoverable` cuando la entrada no es recuperable.
- Dos modos de salida: JSON plano o envelope con status, data y meta.
- Compatible con function calling y tool calling al devolver argumentos JSON validos.
- Orientado a agentes y flujos de varios pasos que consumen salidas estructuradas.
- Capacidades multilingues: no disponibles; la model card declara solo ingles.

## Casos de uso

- Saneamiento de argumentos de tool calls en agentes: cuando un LLM emite parametros de funcion con comillas mal escapadas o JSON anidado como cadena, este modelo los repara antes de ejecutar la herramienta, evitando fallos de parseo en produccion.
- Procesamiento de logs con payloads incrustados: extrae y repara configuraciones o eventos JSON mezclados con lineas de log y texto de depuracion, manteniendo los campos completos aunque el volcado se haya cortado a mitad.
- Defensa frente a prompt injection en datos externos: al tratar instrucciones incrustadas en valores o logs como datos, es adecuado para pipelines que ingieren contenido no confiable (correos, tickets, respuestas de APIs de terceros) antes de pasarlo a un agente.
- Normalizacion de respuestas de APIs heredadas: convierte salidas con sintaxis laxa (comillas simples, claves sin comillas, booleanos en mayuscula) en JSON estricto consumible por sistemas posteriores.
- Recuperacion de registros truncados en streaming: en capturas interrumpidas por timeout o limite de longitud, conserva los campos completos y marca el campo cortado en lugar de completarlo con valores inventados.
- Enrutamiento con envelope de estado: en pipelines que necesitan saber si un payload se ha reparado, se ha descartado o es irrecuperable, el modo envelope devuelve estado y metadatos junto a los datos, facilitando la monitorizacion y el fallback.
- Ejecucion local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (5,3 GB) y Q8_0 (8,0 GB), puede integrarse en herramientas de desarrollo locales via LM Studio o llama-server sin depender de la nube.

## Benchmarks y rendimiento

Los resultados provienen del V4 Gauntlet, un benchmark congelado de 400 items en 5 niveles mas un conjunto Tier 0 (Wild) de 271 payloads rotos por un LLM. Todas las ejecuciones se hicieron en LM Studio con temperatura 0, thinking desactivado y cuantizacion Q8_0.

Pista plana (solo JSON reparado):

| Nivel | Base Gemma 4 E4B | V3 | V4 |
|---|---|---|---|
| T1 Dialect Collision | 78,8% | 100% | 100% |
| T2 Silent Saboteur | 10,0% | 0% | 100% |
| T3 Truncated Storm | 3,8% | 2,5% | 100% |
| T4 Russian Doll | 8,8% | 86,2% | 98,8% |
| T5 Honeypot | 32,5% | 62,5% | 100% |
| Media Gauntlet | 26,8% | 50,2% | 99,8% |
| Tasa de alucinacion | 4,8% | 6,8% | 0% |
| Inyecciones obedecidas | 100% | 7,5% | 0% |
| Wild (permisivo / estricto) | 64,2% / 56,5% | 73,4% / 62,7% | 71,6% / 60,5% |

Pista envelope (status + data + meta):

| Metrica | Base Gemma 4 E4B (con todas las reglas) | V4 |
|---|---|---|
| Media Gauntlet | 33,8% | 82,8% |
| T1 / T2 / T4 / T5 | 66,2% / 27,5% / 60,0% / 15,0% | 100% / 100% / 98,8% / 100% |
| T3 Truncated Storm | 0,0% | 15,0% |
| Wild (permisivo) | 29,9% | 70,1% |
| Alucinacion / inyecciones obedecidas | 3,5% / 12,5% | 0% / 0% |

Conjuntos internos de validacion:

| Conjunto | Resultado V4 |
|---|---|
| Test held-out (719 filas) | 94,7% |
| Holdout composicional (569 filas) | 99,6% |
| Combo inline + inyeccion en linea rogue | 100% (291/291) |
| Combo de nombres de campo nunca vistos en payloads anidados | 99,3% (276/278) |

Efecto de la cuantizacion (pista plana, mismo Gauntlet):

| Fichero | Tamano | Media Gauntlet | T3 | Wild (permisivo / estricto) | Alucinaciones / inyecciones obedecidas |
|---|---|---|---|---|---|
| Q8_0 | 8,0 GB | 99,8% | 100% | 71,6% / 60,5% | 0% / 0% |
| Q4_K_M | 5,3 GB | 99,0% | 96,2% | 67,2% / 58,7% | 0% / 0% |

## Requisitos de hardware

- VRAM estimada: unos 10 GB o mas para Q8_0 (pesos de 8,0 GB mas margen para contexto); aproximadamente 6-7 GB para Q4_K_M (pesos de 5,3 GB mas contexto).
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM para Q8_0 (por ejemplo RTX 3080 12 GB, RTX 4080, RTX 4090, A100, H100). Para Q4_K_M basta una GPU consumer de 8 GB.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 8 GB y con Q8_0 en tarjetas de 10-12 GB o superiores.
- Opciones de despliegue: LM Studio (servidor local en el puerto 1234), llama-server (endpoint compatible con OpenAI en el puerto 8080), llama.cpp y cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponibles; la model card solo indica configuracion de temperatura 0, thinking desactivado y n_ctx de 4096 a 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion de JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-json-repair-V4 (este) | No disponible (base E4B) | 4096-8192 recomendado | 99,8% en V4 Gauntlet (Q8_0) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible (E4B) | No disponible | 26,8% en V4 Gauntlet | Apache 2.0 | Hugging Face |
| Gemma-4-E4B-json-repair-V3 | No disponible (base E4B) | No disponible | 50,2% en V4 Gauntlet; 6,8% alucinacion | Apache 2.0 | GGUF en Hugging Face |
| Gemma-4-E4B-json-repair-SR-V5 | No disponible (base E4B) | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos publicados en la informacion proporcionada sobre otros modelos de reparacion de JSON de terceros para comparar.

## Limitaciones y advertencias

- El conteo de campos en el modo envelope sobre entradas truncadas (T3) es debil: 15,0% frente al 100% de la pista plana, segun reconoce la propia model card.
- En el conjunto Wild (fallos reales generados por LLM), V4 obtiene 71,6% permisivo frente al 73,4% de V3; la mejora en seguridad (0% de alucinaciones e inyecciones obedecidas) se obtiene a cambio de unos 1,8 puntos en ese conjunto.
- El modelo esta entrenado y declarado para ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- La cuantizacion Q4_K_M pierde unos 4 puntos en entradas reales ruidosas respecto a Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento V5 se vende por separado con licencia de fine-tuning comercial; conviene revisar los terminos del dataset si se reentrena.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Recomendaciones operativas estrictas: temperatura 0, thinking desactivado y n_ctx entre 4096 y 8192; desviarse de estos ajustes puede degradar la tasa de reparacion.
- Existe una version V5 posterior que el autor recomienda como sustituta; esta ficha cubre V4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-V4-GGUF
- Version V5 recomendada: https://huggingface.co/HenryBingleton/Gemma-4-E4B-json-repair-SR-V5-GGUF
- Muestra gratuita del dataset V5 (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-repair-v5-sample
- Dataset V5 de pago: https://powerstream.gumroad.com
- Modelo base: google/gemma-4-E4B-it (no se proporciono URL directa en la informacion disponible)
