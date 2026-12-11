# hocky/kairos-inkling2-mini-v4-lora-rep1

## Resumen

Kairos Inkling2 Mini v4 LoRA rep1 es un adaptador LoRA (PEFT) entrenado por el usuario hocky sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que se cargan sobre el modelo base para especializarlo en una tarea concreta: la competicion "halo". El autor lo describe como un reentrenamiento "identico" (seed-0, misma receta y mismos datos) del adaptador hocky/kairos-inkling2-mini-v4-lora, realizado para medir la variabilidad que introduce el reentrenamiento.

La relevancia de esta ficha es metodologica mas que de rendimiento: el autor documenta que los pesos del adaptador resultante son byte a byte identicos a los del adaptador presentado originalmente y que obtiene la misma puntuacion de 80/161 en la prueba oficial de seleccion entre 4 opciones. Es decir, el reentrenamiento es determinista en este caso, lo que aporta informacion util sobre reproducibilidad de recetas de SFT con LoRA.

Al ser un adaptador de rango bajo sobre un modelo base no especificado en detalle en la informacion disponible, la mayor parte de las especificaciones tecnicas (parametros totales, contexto, cuantizaciones, idiomas) dependen del modelo base thinkingmachines/Inkling-2-Mini, cuyos datos no se incluyen en la informacion proporcionada. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; el tamano del repo es 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo base thinkingmachines/Inkling-2-Mini, usando el dataset hocky/kairos-laugh. La model card indica que se trata de un reentrenamiento con semilla 0, con la misma receta y los mismos datos que el adaptador hocky/kairos-inkling2-mini-v4-lora, y que su proposito es cuantificar cuanto varia el resultado al reentrenar.

El resultado reportado es que los pesos del adaptador son byte a byte identicos a los del adaptador presentado y que la evaluacion oficial de seleccion entre 4 opciones arroja el mismo 80/161. No se detalla en la informacion disponible el rango del LoRA, la tasa de aprendizaje, el numero de pasos, el volumen de tokens de entrenamiento ni la composicion del dataset hocky/kairos-laugh. Tampoco se documenta el uso de RLHF o DPO; la unica tecnica declarada es SFT con LoRA.

## Capacidades

- Especializacion en la tarea de la competicion "halo", segun las etiquetas halo y halo-competition.
- Seleccion entre 4 opciones (4-way pick), evaluada oficialmente con una puntuacion de 80/161.
- Ajuste fino supervisado (SFT) sobre el modelo base Inkling-2-Mini, heredando las capacidades del base en la medida en que este las tenga; dichas capacidades no estan detalladas en la informacion disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de SFT con LoRA: sirve como referencia de reentrenamiento determinista, ya que el autor documenta pesos byte a byte identicos y la misma puntuacion, lo que permite validar pipelines de entrenamiento.
- Auditoria de variabilidad de recetas: util para equipos que quieran medir cuanto cambia un adaptador al reentrenarlo con la misma semilla y datos antes de adoptar una receta en produccion.
- Evaluacion de competiciones tipo "halo": el adaptador esta orientado a la tarea de seleccion entre 4 opciones de esa competicion, por lo que puede emplearse como linea base en dicha evaluacion.
- Investigacion sobre adaptadores de bajo rango: al ser un LoRA ligero (repo de 0.0 GB), es adecuado para estudiar el comportamiento de PEFT sobre el modelo base Inkling-2-Mini sin replicar el modelo completo.
- Docencia y formacion en fine-tuning: ejemplo minimo y documentado de SFT con LoRA y de publicacion de resultados de evaluacion.
- Comparacion de adaptadores: puede usarse junto al adaptador original kairos-inkling2-mini-v4-lora para contrastar reproducibilidad entre ejecuciones.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Prueba oficial de seleccion entre 4 opciones (4-way pick) | 80/161 | Mismo resultado que el adaptador original kairos-inkling2-mini-v4-lora |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al modelo base mediante la libreria peft (por ejemplo, con transformers y peft); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| kairos-inkling2-mini-v4-lora-rep1 | LoRA sobre Inkling-2-Mini | no disponible | no disponible | 80/161 en 4-way pick | Apache 2.0 |
| kairos-inkling2-mini-v4-lora | LoRA sobre Inkling-2-Mini | no disponible | no disponible | 80/161 en 4-way pick | no disponible |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base thinkingmachines/Inkling-2-Mini para funcionar.
- El alcance esta limitado a la tarea de la competicion "halo"; no hay evidencia de rendimiento en tareas generales.
- No se documentan sesgos conocidos, pero al derivar de un modelo base no evaluado en la informacion disponible, estos son desconocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Apache 2.0 se declara a nivel de adaptador; conviene verificar la licencia del modelo base antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el artefacto es de tamano minimo; conviene comprobarlo antes de usarlo en produccion.
- La puntuacion de 80/161 corresponde a una evaluacion especifica de la competicion y no es extrapolable a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-inkling2-mini-v4-lora-rep1
- Adaptador original: https://huggingface.co/hocky/kairos-inkling2-mini-v4-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
