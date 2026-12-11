# hocky/kairos-inkling2-mini-v4-lora-rep2

## Resumen

Kairos-inkling2-mini-v4-lora-rep2 es un adaptador LoRA (PEFT) entrenado por el usuario hocky sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que se acoplan al modelo base para especializarlo en una tarea concreta: la competición Halo, segun las etiquetas de la model card (halo, halo-competition, ft-inkling). El adaptador se ha entrenado mediante SFT (supervised fine-tuning) sobre el dataset hocky/kairos-laugh.

El interes de esta publicacion no reside en la funcionalidad del adaptador en si, sino en su caracter de experimento de reproducibilidad: es un reentrenamiento con semilla 0 del adaptador hocky/kairos-inkling2-mini-v4-lora, ejecutado con la misma receta y los mismos datos. Segun el autor, sus pesos son byte-identicos a los del adaptador presentado y obtiene el mismo resultado de 80/161 en la prueba oficial de seleccion entre cuatro opciones.

La relevancia es, por tanto, metodologica: sirve para medir cuanto varian los resultados al reentrenar. El repositorio esta practicamente vacio en cuanto a documentacion tecnica (0.0 GB de tamano reportado, 0 descargas, 0 likes) y la model card remite al adaptador principal para resultados y uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo reportado: 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se suman a las proyecciones del modelo base thinkingmachines/Inkling-2-Mini. No se especifican en la informacion disponible el rango, el alpha, los modulos objetivo ni el resto de hiperparametros del adaptador. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre el dataset hocky/kairos-laugh, orientado a la competicion Halo.

El dato tecnico mas relevante es que se trata de un reentrenamiento con semilla 0, con la misma receta y datos que hocky/kairos-inkling2-mini-v4-lora. El autor afirma que los pesos resultantes son byte-identicos a los del adaptador presentado y que reproduce el mismo resultado de 80/161 en la prueba oficial de seleccion entre cuatro opciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Inkling-2-Mini, aunque no se detallan en la informacion disponible.
- Especializacion en la tarea de la competicion Halo: el adaptador esta afinado para la tarea evaluada en dicha competicion, segun las etiquetas de la model card.
- Seleccion entre opciones: el unico resultado reportado es la puntuacion 80/161 en la prueba oficial de seleccion entre cuatro opciones (4-way pick).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Reproducibilidad de experimentos de fine-tuning: el adaptador sirve como referencia para medir la varianza de un reentrenamiento con semilla fija respecto al adaptador original, comparando pesos y resultados en la misma prueba.
- Auditoria de adaptadores LoRA: al ser byte-identico al adaptador presentado, permite verificar que el pipeline de entrenamiento y publicacion es determinista y no introduce diferencias.
- Evaluacion en competiciones tipo Halo: util para participantes que quieran estudiar la receta de fine-tuning sobre Inkling-2-Mini y su rendimiento en la prueba de seleccion entre cuatro opciones.
- Base para experimentos de ablacion: al compartir receta y datos con el adaptador principal, sirve como punto de partida controlado para variar hiperparametros o datos y aislar su efecto.
- Docencia y formacion en PEFT: ejemplo minimo de publicacion de un adaptador LoRA con licencia apache-2.0, util para ilustrar el flujo de trabajo con la libreria peft.
- Integracion en pipelines de evaluacion automatica: el adaptador puede cargarse sobre Inkling-2-Mini para reproducir la puntuacion 80/161 y validar infraestructura de evaluacion.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Prueba oficial de seleccion entre cuatro opciones (4-way pick) | 80/161 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la libreria peft sobre el modelo base; no se especifican frameworks de servicio como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Resultado reportado |
|---|---|---|---|---|---|
| kairos-inkling2-mini-v4-lora-rep2 | LoRA sobre Inkling-2-Mini | no disponible | no disponible | apache-2.0 | 80/161 en 4-way pick |
| hocky/kairos-inkling2-mini-v4-lora | LoRA sobre Inkling-2-Mini | no disponible | no disponible | no disponible | 80/161 en 4-way pick (pesos byte-identicos) |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini, cuyas caracteristicas y licencia deben verificarse por separado.
- Documentacion minima: la model card remite al adaptador principal y no detalla hiperparametros, datos ni uso previsto.
- Rendimiento limitado a una tarea: el unico resultado reportado es la prueba de seleccion entre cuatro opciones (80/161); no hay evidencia de rendimiento general.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Uso comercial: la licencia del adaptador es apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base, que no se detalla en la informacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que conviene tener en cuenta al citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/hocky/kairos-inkling2-mini-v4-lora-rep2
- Adaptador principal: https://huggingface.co/hocky/kairos-inkling2-mini-v4-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
