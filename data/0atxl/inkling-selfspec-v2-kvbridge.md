# 0atxl/inkling-selfspec-v2-kvbridge

## Resumen

Inkling Self-Spec v2.1 (variante `linear`) es una revision de pesos publicada por el usuario 0atxl que implementa un puente KV residual de rango 128 para las capas en bucle de `thinkingmachines/Inkling-2-Mini`. El artefacto no es un modelo completo, sino un complemento de inferencia: actua como puente de cache KV entre iteraciones de las capas recurrentes para habilitar decodificacion especulativa auto-generada (self-speculative decoding) sobre el modelo base.

El problema que aborda es la sobrecarga de recomputar la cache KV en arquitecturas con capas en bucle, donde cada iteracion necesita una cache distinta. El puente sustituye progresivamente la cache stock por una representacion de baja dimensionalidad (rango 128) durante la generacion, manteniendo la precision del modelo base a cambio de un coste de memoria menor.

Es relevante porque permite acelerar la inferencia de modelos con capas recurrentes sin reentrenar el modelo completo, y porque el autor publica mediciones bloqueadas y limitaciones en un dataset de evaluacion separado. El repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV residual lineal de rango 128 para las capas en bucle del modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador de bajo rango; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto corresponde a una revision de pesos concreta (`15b1f71ff1fc06a041d046a6e7af6c4c2b09357c`), variante `linear`, que consiste en un puente KV residual de rango 128 aplicado a las capas en bucle de `thinkingmachines/Inkling-2-Mini`. El autor menciona dos variantes candidatas: una lineal y otra con compuerta LayerNorm+SiLU. La variante lineal se entreno con una funcion de perdida KV de MSE normalizada, sin el termino coseno adicional que usa la variante con compuerta.

El entrenamiento se realizo durante tres epocas con un calendario de learning rate coseno hasta cero y un curriculum de sustitucion que va de 0,5 a 0,85. La seleccion final no se hizo por la metrica de KL en held-out, sino por una regla preregistrada de `cal_50` correct-sum. El autor reporta que la variante con compuerta alcanzo un KL held-out de 0,1017 frente a 0,1079 de la lineal, pero la regla preregistrada selecciono la lineal. Con reemplazo completo de la cache KV sobre `cal_50`, la lineal retuvo el 100,00% de la precision stock y la con compuerta el 88,24%.

## Capacidades

- Complemento de decodificacion especulativa para modelos con capas en bucle (loop layers).
- Puente de cache KV entre iteraciones con representacion de rango 128.
- Curriculum de sustitucion de cache KV en inferencia (0,5 a 0,85).
- Reduccion de memoria de cache KV frente a la cache stock del modelo base.
- No se describen capacidades propias de generacion, razonamiento, codigo, vision, tool calling ni agentes: dependen del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas capacidades no se detallan en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion: usar el puente para sustituir la cache KV stock por la representacion lineal de rango 128 durante la decodificacion especulativa, reduciendo el coste de recomputar caches en las capas en bucle.
- Evaluacion de decodificacion especulativa auto-generada: integrar el adaptador en un pipeline de vLLM o similar que soporte self-speculative decoding y medir la tasa de aceptacion sobre el modelo base.
- Servicio de inferencia con presupuesto de VRAM ajustado: el puente reduce la huella de cache KV frente a la cache stock, util para servir el modelo base en GPU de menor memoria.
- Replicacion de resultados de investigacion: cargar los pesos de la revision (`15b1f71ff1fc06a041d046a6e7af6c4c2b09357c`) junto a `RESULTS.md` del dataset de evaluacion para reproducir las mediciones bloqueadas sobre `cal_50` y `train2`.
- Experimento de comparacion de variantes: evaluar la variante lineal frente a la variante con compuerta LayerNorm+SiLU en el mismo objetivo de KL y precision, comprobando la diferencia reportada (0,1079 frente a 0,1017).
- Integracion en frameworks de investigacion sobre arquitecturas recurrentes: validar el puente como base para otros modelos con capas en bucle bajo la misma licencia Apache 2.0.

## Benchmarks y rendimiento

El autor reporta las siguientes mediciones en la model card y en `RESULTS.md`:

| Metrica | Lineal (seleccionada) | Con compuerta (LayerNorm+SiLU) |
|---|---|---|
| KL held-out | 0,1079 | 0,1017 |
| Precision retenida con reemplazo completo de KV en `cal_50` | 100,00% | 88,24% de la precision stock |
| Regla de seleccion preregistrada (`cal_50` correct-sum) | Seleccionada | No seleccionada |

Nota del autor sobre la evaluacion: una traza de `train2` (`py2-mbpp_val-14`) duplico el item de test `python-51`. El autor reporta tanto la replicacion original de 200 items como la sensibilidad emparejada limpia de n=199, y aclara que no se trata de un reajuste limpio ni de un holdout independiente.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base y de la longitud de contexto.
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones despliegue: no se especifican en la informacion proporcionada; la decodificacion especulativa con puentes KV suele requerir integracion con un runtime que soporte self-speculative decoding.
- Latencia y throughput: no disponibles; no se reportan mediciones de velocidad en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0atxl/inkling-selfspec-v2-kvbridge (variante lineal) | No disponible | No disponible | KL held-out 0,1079; 100,00% accuracy retenida en `cal_50` | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| 0atxl/inkling-selfspec-v2-kvbridge (variante con compuerta LayerNorm+SiLU) | No disponible | No disponible | KL held-out 0,1017; 88,24% de la precision stock | Apache 2.0 | Mencionada en la model card, no como repositorio independiente |
| thinkingmachines/Inkling-2-Mini (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado como base_model) |

No se han publicado comparativas con modelos similares en la informacion disponible. Los unicos elementos comparables son las dos variantes del puente y el modelo base.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere `thinkingmachines/Inkling-2-Mini` y un runtime que soporte la inyeccion de cache KV en las capas en bucle.
- Las cifras de precision se reportan sobre `cal_50` y `train2`, no sobre un holdout independiente; el autor lo advierte explicitamente.
- Se detecto una duplicacion de item de test (`py2-mbpp_val-14` duplico `python-51`); las mediciones limpias corresponden a n=199, no al n=200 original.
- El proceso de seleccion entre variantes priorizo la regla preregistrada sobre el KL held-out; la variante con compuerta tenia mejor KL (0,1017 frente a 0,1079).
- Descargas y likes son 0 en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se reportan datos de sesgo, alucinacion, limites de idioma ni comportamiento en produccion.
- Licencia Apache 2.0: permite uso comercial, pero cualquier uso en produccion debe verificar el cumplimiento de la licencia del modelo base.
- No se especifican requisitos de hardware, formatos de pesos ni cuantizaciones, lo que limita la planificacion de despliegue.

## Enlaces

- Repositorio del modelo: https://huggingface.co/0atxl/inkling-selfspec-v2-kvbridge
- Resultados y limitaciones: https://huggingface.co/datasets/0atxl/inkling-selfspec-v2-evals/blob/main/RESULTS.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
