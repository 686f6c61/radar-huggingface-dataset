# latentport/LPBridge-Qwen3.5-4b-Qwen3.5-9b

## Resumen

LPBridge-Qwen3.5-4b-Qwen3.5-9b es un puente de estado (*state bridge*) direccional desarrollado por Simon P. Villani bajo el proyecto LatentPort. No se trata de un modelo de lenguaje independiente, sino de un artefacto de pesos de aproximadamente 22,9 millones de parametros que traduce el estado interno de atencion (claves y valores), el historial de convolucion, la memoria recurrente y el estado oculto terminal de Qwen3.5-4B hacia el espacio de representacion de Qwen3.5-9B. El objetivo es que el modelo grande pueda continuar una conversacion sin volver a procesar (*prefill*) todo el contexto historico.

El problema que resuelve es el coste computacional del prefill en escenarios de cambio de modelo: cuando se quiere escalar de un modelo rapido de 4B a uno mas capaz de 9B a mitad de sesion, el enfoque habitual exige reprocesar el prefijo completo en el destino. Este puente permite capturar el prefijo una sola vez en el origen y transferirlo, reduciendo el trabajo de prefill en el modelo destino.

Es relevante ahora porque propone una primitiva de optimizacion de inferencia poco comun (transferencia de estado entre modelos de distinto tamano) y compatible con multiples backends (bf16, nf4 y gguf), lo que facilita su integracion en pipelines donde se combinan modelos pequenos y grandes. Su licencia Apache-2.0 y su publicacion en el Hub lo hacen evaluable de inmediato, aunque el propio autor advierte de que la validacion a gran escala quedo truncada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de puente (state bridge) direccional: traduce KV cache, historial de convolucion, memoria recurrente y estado oculto terminal entre Qwen3.5-4B y Qwen3.5-9B |
| Parametros totales | 22.925.376 (pesos completos del puente segun metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (heredada de los modelos base; no se especifica en la ficha) |
| Tipos de cuantizacion | bf16-compatible, nf4-compatible, gguf |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (los modelos base conservan sus licencias upstream) |
| Formato de pesos | safetensors (`step0064.safetensors`) y soporte GGUF mediante libreria nativa de LatentPort |

## Arquitectura y entrenamiento

El artefacto es un transformador aprendido de forma direccional que opera sobre el estado interno de los modelos Qwen. Concretamente, traduce las claves y valores de atencion, el historial de convolucion, la memoria recurrente y el estado oculto terminal generados por Qwen3.5-4B al espacio de representacion de Qwen3.5-9B. No modifica ni reentrena los modelos base: estos se obtienen por separado y el puente actua como capa intermedia.

El entrenamiento se describe como calibracion inicial seguida de *continuation training*, con un checkpoint liberado (`step0064.safetensors`, SHA-256 `7a2ae07911662520dc38a59b11f1e49917942777563beb0d10f9809c5c1679cd`). No se detalla el numero de tokens, la composicion del dataset ni la presencia de RLHF o DPO; esa informacion no esta disponible. El autor compara el checkpoint liberado con el "parent calibrado" (el escritor previo al entrenamiento de continuacion) y reporta que ambos empatan en las pruebas pequenas realizadas. Se incluye un runner de referencia independiente para reproducir la evaluacion.

## Capacidades

- Transferencia de estado KV cache entre Qwen3.5-4B y Qwen3.5-9B sin rehacer el prefill del prefijo historico.
- Transferencia de historial de convolucion y memoria recurrente (componentes recurrentes del estado).
- Transferencia del estado oculto terminal para continuar la generacion en el modelo destino.
- Compatible con tres backends: bf16, nf4 y gguf (este ultimo requiere libreria nativa de LatentPort y ficheros de modelo cualificados).
- API de sesion compuesta (`port.composite.session()`) para gestionar conversaciones de forma automatica en el limite entre modelos.
- Funciona con `thinking=False`; las evaluaciones reportadas se hicieron con modo de razonamiento desactivado.
- No es un modelo generador autonomo: no produce texto por si mismo, sino que habilita al modelo destino a continuar.

## Casos de uso

- Escalado dinamico de modelo en produccion: atender la primera parte de una conversacion con Qwen3.5-4B (mas barato) y, al detectar una consulta compleja, transferir el estado a Qwen3.5-9B sin reprocesar la ventana completa, ahorrando el coste de prefill.
- Atencion al cliente multi-turno larga: mantener un prefijo conversacional capturado en el modelo pequeno y pasarlo al grande cuando cambia la dificultad de la consulta, sin perder el historial.
- Enrutamiento por coste/tarea en agentes: usar el modelo 4B para pasos simples y el 9B para pasos de razonamiento, transfiriendo el estado entre pasos con `port.composite.session()`.
- Servicios de chat con presupuesto de latencia variable: reservar el modelo grande solo para turnos criticos y evitar el coste de prefill completo en cada promocion de modelo.
- Investigacion sobre transferencia de estado entre modelos: usar el runner de referencia y los ficheros `latentport.json` y `bridge_config.json` para reproducir evaluaciones de paridad de recall y calidad de respuesta entre modelos de distinto tamano.
- Evaluacion de infraestructura de inferencia: comparar costes de prefill con y sin transferencia en entornos con GPUs limitadas, midiendo la reduccion de trabajo de procesamiento del prefijo.

## Benchmarks y rendimiento

Las pruebas disponibles son paneles pequenos del autor (cuatro prompts por categoria, con NF4 y thinking desactivado). Se comparan el checkpoint liberado, el parent calibrado, Qwen3.5-9B nativo (con conversacion completa) y Qwen3.5-9B solo pregunta:

| Habilidad | Checkpoint liberado | Parent calibrado | 9B nativo | 9B solo pregunta |
|---|---:|---:|---:|---:|
| Codigo | 4/4 | 4/4 | 4/4 | 0/4 |
| Razonamiento | 4/4 | 4/4 | 4/4 | 0/4 |
| Preguntas sobre documento | 3/4 | 3/4 | 4/4 | 0/4 |
| Seguimiento de instrucciones | 3/4 | 3/4 | 4/4 | 1/4 |
| Total cuatro categorias | 14/16 | 14/16 | 16/16 | 1/16 |

En una pantalla separada de recall de un hecho, el checkpoint liberado, el parent y el 9B nativo respondieron 12/12 correctamente; el 9B solo pregunta respondio 6/12. El checkpoint liberado empató con el parent en ambas pantallas. En una prueba de codigo mas dura registraron cero aciertos en las primeras 15 comparaciones de cada brazo; la evaluacion completa quedo truncada. No hay MMLU, HumanEval, GSM8K u otras metricas publicadas.

## Requisitos de hardware

- El puente pesa aproximadamente 0,2 GB en el repositorio, por lo que su inferencia es ligera; el cuello de botella es la memoria de los modelos base (Qwen3.5-4B y Qwen3.5-9B) que se ejecutan en paralelo o secuencialmente.
- Para NF4, el modelo 4B cabria en GPUs consumer de 12-16 GB; el 9B en NF4 es víable en 16-24 GB como RTX 4090 o similar. En BF16, el 9B requeriria del orden de 18-20 GB solo para pesos, lo que exige GPUs profesionales como A100 40 GB, L40S o H100.
- El autor valido los backends en una NVIDIA L40S.
- Recomendaciones: RTX 4090 (24 GB) para NF4/GGUF en 9B, A100/H100/L40S para BF16 y despliegue de mayor escala.
- El backend GGUF requiere una libreria nativa compatible de LatentPort y ficheros de modelo cualificados; no se indica compatibilidad con vLLM, llama.cpp, TGI u Ollama en la ficha.
- Latencia y throughput: no disponibles; el beneficio esperado es la reduccion del prefill en el modelo destino, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Categoria |
|---|---|---|---|---|
| LPBridge-Qwen3.5-4b-Qwen3.5-9b | 22,9 M (puente) | No disponible | Apache-2.0 | Puente de estado entre modelos |
| Qwen3.5-4B | No disponible | No disponible | No disponible | Modelo generador base |
| Qwen3.5-9B | No disponible | No disponible | No disponible | Modelo generador base |
| Alternativas de puentes de estado | No disponible | No disponible | No disponible | No se conocen comparables publicados en la informacion disponible |

No se dispone de otros artefactos equivalentes auditados; la comparativa directa con alternativas queda no disponible.

## Limitaciones y advertencias

- Es un transformado direccional de estado, no un modelo de lenguaje autonomo ni un puente bidireccional (no hay 9B a 4B).
- La compatibilidad esta fijada a la pareja concreta Qwen3.5-4B a Qwen3.5-9B y a las revisiones registradas en `latentport.json`.
- No se soportan estados residentes compactados ni *bounded-suffix* del modelo fuente para traduccion.
- Los resultados se basan en paneles pequenos (cuatro prompts por categoria), por lo que no establecen capacidad amplia; la evaluacion completa quedo truncada y la mejora sobre el parent calibrado no esta verificada.
- Las comprobaciones de humo de runtime no cualifican la calidad de las respuestas entre backends.
- El modo de razonamiento debe desactivarse (`thinking=False`). No se ha validado con thinking activo.
- Sesgos y riesgo de alucinacion: heredados de los modelos base; no hay analisis publicados en la ficha.
- Licencia Apache-2.0 para los pesos y el codigo del puente, pero los modelos base y las dependencias de runtime conservan sus licencias upstream; comprobar esas condiciones antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.5-9b
- GitHub del proyecto: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentacion de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Modelo base Qwen3.5-4B: no disponible
- Modelo base Qwen3.5-9B: no disponible
- Contacto del autor: simon@latentport.com; perfil: https://au.linkedin.com/in/simon-villani
