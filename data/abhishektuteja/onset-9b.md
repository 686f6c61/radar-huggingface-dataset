# abhishektuteja/onset-9b

## Resumen

Onset 9B es un adaptador LoRA de 160 MB sobre el modelo base Qwen3.5-9B, publicado por el autor abhishektuteja para tareas de respuesta a alertas en entornos de guardia (on-call). El modelo recibe una alerta, investiga metricas, logs y trazas mediante herramientas y determina que servicio ha causado la incidencia. El problema que resuelve es el analisis de causa raiz (root-cause analysis) automatizado en operaciones SRE, un caso de uso donde los modelos generalistas suelen fallar porque no estan entrenados para recorrer datos operativos con llamadas a herramientas.

Su relevancia radica en el coste: segun las cifras publicadas por el autor, Onset 9B obtiene un 89% de acierto en identificar el servicio correcto y un 59% en identificar servicio y tipo de fallo, con un coste por ejecucion de 0,0015 dolares en GPU, frente a 0,145 dolares de un modelo de API de primer nivel con un 92% y 60%. La arquitectura es la heredada del transformer de Qwen3.5-9B con un adaptador LoRA especifico, y el entrenamiento combina SFT y GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-9B con adaptador LoRA (rank 16, solo capas de lenguaje) |
| Parametros totales | No disponible (modelo base de 9B; adaptador LoRA de 160 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA entrenado sobre Qwen3.5-9B con rango 16 y limitado a las capas de lenguaje. No modifica la arquitectura subyacente del transformer; el adaptador se carga junto al modelo base y requiere las herramientas y el prompt de Onset para funcionar como se describe en los resultados.

El entrenamiento tuvo dos fases. Primero, SFT con 411 investigaciones generadas por Claude Haiku y Claude Opus, cada una identificando el servicio correcto y habiendo consultado los datos propios de ese servicio. Despues, GRPO durante 200 pasos sobre incidentes de entrenamiento donde los intentos del modelo obtenian puntuaciones distintas; una respuesta correcta sin evidencia que la respaldara no recibia recompensa. El coste computacional fue de 34 minutos de SFT y 13,4 horas de GRPO sobre una GPU H200. Los datos de incidentes proceden de RCAEval (CC BY 4.0), modificados por Onset.

## Capacidades

- Generacion de texto orientada a investigacion operativa y diagnostico de incidencias.
- Uso de herramientas (tool calling) para consultar metricas, logs y trazas.
- Razonamiento multi-paso para recorrer datos de varios servicios antes de emitir un diagnostico.
- Identificacion del servicio responsable de una incidencia y, en menor medida, del tipo de fallo.
- Generacion de evidencia que respalde la respuesta (la recompensa de GRPO penalizaba respuestas sin evidencia).
- Capacidad de seguir un prompt y un conjunto de herramientas especificos de Onset.
- Modo de razonamiento (thinking) desactivable: los resultados publicados se midieron con thinking off.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Triaje de alertas en guardia: el modelo recibe una alerta, llama a herramientas de metricas, logs y trazas y devuelve el servicio responsable, lo que reduce el tiempo de primera respuesta en equipos SRE.
- Analisis de causa raiz automatizado: con 89% de acierto en servicio y 59% en servicio y tipo de fallo sobre 147 incidentes de test, puede integrarse como primer filtro antes de la revision humana.
- Enrutamiento de tickets e incidentes: al identificar el servicio causante, el sistema puede asignar automaticamente el incidente al equipo responsable.
- Asistente de post-mortem: el modelo puede generar un borrador con el servicio y la evidencia consultada, que el equipo completa con el analisis posterior.
- Automatizacion en pipelines de observabilidad: conectado a plataformas de metricas y logs mediante las herramientas de Onset, puede ejecutarse ante cada alerta entrante con un coste de 0,0015 dolares por ejecucion en GPU.
- Evaluacion de coste frente a APIs: para volumenes altos de alertas, el coste de GPU (0,0015 dolares por ejecucion en H200 a 3,50 dolares por hora, con cuatro ejecuciones simultaneas) es dos ordenes de magnitud inferior al de APIs de primer nivel.
- Deteccion de regresiones en sistemas de monitorizacion: al entrenarse sobre incidentes de sistemas demo, puede usarse para validar que las alertas de un sistema de staging apuntan al servicio correcto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 147 incidentes de test, con tres ejecuciones por incidente y ninguno usado en entrenamiento. Configuracion: vLLM 0.32.0, thinking off, temperatura 0,7, top_p 0,8, top_k 20 y presence penalty 1,5.

| Modelo | Servicio correcto | Servicio y tipo de fallo | Coste por ejecucion |
|---|---|---|---|
| Claude Opus 5.5 | 92% | 60% | 0,145 USD |
| Onset 9B | 89% | 59% | 0,0015 USD |
| Claude Haiku 5.5 | 89% | 54% | 0,007 USD |
| Qwen3.5-9B sin entrenar | 77% | 42% | 0,008 USD |

El coste de los modelos Claude corresponde al precio de API; el del modelo de 9B es tiempo de GPU a 3,50 dolares por hora en una H200, con cuatro ejecuciones simultaneas y sin contar el tiempo de arranque.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; al ser un adaptador sobre un modelo base de 9B, la huella dependera de la precision y la cuantizacion del modelo base.
- GPU utilizadas en la evaluacion: H200, con cuatro ejecuciones simultaneas para el calculo del coste por ejecucion.
- GPU de consumo: no confirmado en la informacion disponible; un modelo base de 9B cuantizado a 4 bits suele caber en tarjetas de 24 GB como la RTX 4090, pero este dato no esta publicado.
- Opciones de despliegue: vLLM (version 0.32.0 usada en los benchmarks); el adaptador es PEFT/LoRA y debe cargarse sobre Qwen3.5-9B con las herramientas y el prompt de Onset.
- Latencia y throughput: no disponibles; el coste por ejecucion se calculo sin incluir el tiempo de arranque.

## Comparativa con modelos similares

| Modelo | Servicio correcto | Servicio y tipo de fallo | Coste por ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claude Opus 5.5 | 92% | 60% | 0,145 USD | Propietaria | API |
| Onset 9B | 89% | 59% | 0,0015 USD | Apache 2.0 | Hugging Face (adaptador LoRA) |
| Claude Haiku 5.5 | 89% | 54% | 0,007 USD | Propietaria | API |
| Qwen3.5-9B sin entrenar | 77% | 42% | 0,008 USD | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Acierto conjunto de servicio y tipo de fallo de solo el 59% de las ejecuciones.
- Entrenado unicamente con incidentes grabados de tres sistemas demo, con un solo fallo por incidente; no ha trabajado sobre sistemas en produccion.
- En el unico sistema no visto en entrenamiento, paso de 74% a 88%, por debajo del umbral estricto fijado antes de la prueba.
- El autor recomienda que una persona revise la respuesta antes de actuar sobre ella.
- Solo soporta ingles.
- Depende del prompt y de las herramientas de Onset; el autor indica que debe usarse a traves de Onset para reproducir los resultados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el recompensado por evidencia en GRPO mitiga parcialmente respuestas correctas sin respaldo, pero no lo elimina.
- Licencia Apache 2.0 permisiva para uso comercial, sujeta a los terminos del modelo base Qwen3.5-9B.
- Creado el 2026-12-24 con 0 descargas y 0 likes en el momento de la consulta; el modelo no tiene validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/abhishektuteja/onset-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto: https://github.com/abhishektuteja01/onset
- Instructivo de ejecucion: https://github.com/abhishektuteja01/onset#run-the-trained-model
- Dataset RCAEval: https://doi.org/10.5281/zenodo.14590730
