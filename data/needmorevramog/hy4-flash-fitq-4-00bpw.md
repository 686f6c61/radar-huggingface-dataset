# needmorevramog/Hy4-Flash-FITQ-4.00bpw

## Resumen

Hy4-Flash-FITQ-4.00bpw es una cuantizacion del checkpoint instruct Hy4 Flash de Tencent, convertido al formato FITQ 1.0 con un objetivo de 4,00 bits por peso. Lo publica el usuario needmorevramog, no Tencent, y su interes esta en que reduce el peso en disco del modelo original en BF16 a 146,77 GB manteniendo una fidelidad alta respecto al checkpoint de referencia: un 96,27 % de coincidencia top-1 en predicciones y un incremento de perplejidad de solo el 1,07 %. Es una release de cuantizacion, no un modelo nuevo, y esta pensada para entornos que ya dispongan de un runtime FITQ 1.0 compatible con la arquitectura Hy4 Flash.

El modelo base, tencent/Hy4-flash, es un modelo de generacion de texto de tipo instruct con soporte conversacional. La model card de esta conversion no detalla la arquitectura interna ni el numero de parametros del modelo original, aunque la presencia de cuatro tablas Engram de n-gramas cuantizadas en 8 bits (64,68 GB del total) indica una arquitectura hibrida que combina atencion con un mecanismo de memoria n-grama. El resto del fichero FITQ ocupa 82,09 GB.

La relevancia de esta ficha es practica: documenta una opcion de despliegue de bajo peso para Hy4 Flash, con metricas de fidelidad verificables frente al BF16 y un formato propietario (FITQ 1.0) que condiciona fuertemente el stack de inferencia. No hay datos publicados sobre benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy4-flash; incluye cuatro tablas Engram de n-gramas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion se hizo con conversaciones de hasta 4.096 tokens) |
| Tipos de cuantizacion | FITQ 1.0 a 4,00 bits por peso; tablas Engram en int8row (8 bits por fila) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | FITQ 1.0 (fichero unico .fitq); requiere configuracion y tokenizer junto a los pesos |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura del modelo base mas alla de mencionar las cuatro tablas Engram de n-gramas, que en esta release se cuantizan con `int8row`. No se especifica si el transformer subyacente es denso o MoE, ni el numero de capas, cabezas o dimensiones ocultas. Tampoco hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo original uso RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica de esta release es el propio proceso de cuantizacion FITQ 1.0. El autor evaluo la fidelidad sobre 183.083 posiciones de token de asistente en 103 conversaciones reservadas de hasta 4.096 tokens, comparando las predicciones del modelo cuantizado con las del checkpoint BF16 original. Los resultados indican una divergencia KL media de 0,018183 nats/token en sentido forward y 0,018040 en sentido reverse, con solo 55 cambios de prediccion en posiciones de alta confianza (probabilidad BF16 >= 90 %) sobre 118.212 casos, es decir, un 0,0465 %.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuestas instruct: el checkpoint base es una version instruct, aunque la model card no detalla capacidades especificas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas en la model card ni en los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Memoria n-grama mediante tablas Engram, que el modelo base incorpora y que esta release cuantiza en 8 bits.

## Casos de uso

- Despliegue en servidores con VRAM limitada: al reducir el modelo a 146,77 GB en disco y 4,00 bits por peso, permite servir Hy4 Flash en nodos con menos memoria que la version BF16, siempre que se use un runtime FITQ 1.0.
- Evaluacion de fidelidad de cuantizaciones: las metricas de KL y coincidencia top-1 publicadas sirven como referencia para equipos que comparan formatos de cuantizacion antes de adoptar uno en produccion.
- Investigacion sobre arquitecturas con memoria n-grama: las tablas Engram cuantizadas permiten estudiar el comportamiento de estos mecanismos con un coste de almacenamiento menor.
- Fine-tuning o adaptacion posterior: el checkpoint instruct cuantizado puede servir de base para experimentos que no requieran la precision completa del BF16, aunque el formato FITQ limita las herramientas disponibles.
- Generacion de texto conversacional en entornos controlados: con conversaciones de hasta 4.096 tokens, encaja en asistentes de chat internos donde la latencia y el coste de memoria son criticos.
- Pruebas de regresion de pipelines: la verificacion `sha256sum -c` y las metricas de fidelidad permiten validar descargas e integraciones en CI antes de desplegar.
- Archivado y distribucion: el fichero unico de 146,77 GB simplifica la transferencia frente a un checkpoint multi-shard en BF16.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia top-1 con BF16 | 96,27 % |
| Prediccion top-1 de BF16 dentro del top-5 de FITQ | 99,97 % |
| Divergencia KL forward media | 0,018183 nats/token |
| Divergencia KL forward p95 / p99 | 0,084374 / 0,321704 nats/token |
| Divergencia KL reverse media | 0,018040 nats/token |
| Cambios en alta confianza (prob. BF16 >= 90 %) | 55 / 118.212 (0,0465 %) |
| Perplejidad BF16 -> FITQ | 1,3195 -> 1,3336 (+1,07 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion se realizo sobre 183.083 posiciones de token en 103 conversaciones reservadas de hasta 4.096 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el fichero FITQ ocupa 146,77 GB en disco, por lo que la inferencia requiere un nodo con memoria suficiente para cargar los pesos cuantizados y el estado de activaciones.
- GPU recomendadas: no especificadas en la model card; por el tamano del fichero, se necesitan GPUs de clase servidor (A100 80 GB, H100 80 GB o superiores) o configuraciones multi-GPU.
- Cabe en consumer GPU: no, dado el tamano de 146,77 GB del fichero.
- Opciones de despliegue: exclusivamente un runtime FITQ 1.0 que soporte Hy4 Flash. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-FITQ-4.00bpw (esta release) | no disponible | no disponible | FITQ 1.0, 4,00 bpw | Tencent Hy License 1.0 | Hugging Face, 0 descargas |
| tencent/Hy4-flash (BF16) | no disponible | no disponible | safetensors (BF16) | Tencent Hy License 1.0 | Hugging Face |
| Otras cuantizaciones de Hy4 Flash | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el fichero `.fitq` solo se puede usar con un runtime FITQ 1.0 compatible con Hy4 Flash; no es un GGUF ni un safetensors estandar.
- Fidelidad no perfecta: aunque la coincidencia top-1 es del 96,27 %, hay un 3,73 % de posiciones donde la prediccion difiere del BF16, con un incremento de perplejidad del 1,07 %.
- Riesgo de alucinacion: no evaluado en la model card; no hay datos sobre sesgos ni tasas de alucinacion.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingue.
- Licencia: la Tencent Hy License 1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar; la conversion se distribuye con la licencia upstream incluida.
- Contexto: no se documenta la ventana de contexto oficial; la evaluacion solo cubre hasta 4.096 tokens.
- Reputacion del publicador: el repositorio tiene 0 descargas y 0 likes, y no procede del desarrollador original (Tencent), por lo que conviene verificar la integridad con el checksum SHA-256 indicado.
- Sin benchmarks de tareas: no hay resultados de MMLU, HumanEval ni GSM8K que permitan comparar la calidad real del modelo.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/needmorevramog/Hy4-Flash-FITQ-4.00bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
