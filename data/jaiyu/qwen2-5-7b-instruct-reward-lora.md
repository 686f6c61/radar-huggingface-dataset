# jaiyu/Qwen2.5-7B-Instruct-reward-lora

## Resumen

Qwen2.5-7B-Instruct-reward-lora es un adaptador LoRA (PEFT) sobre el modelo Qwen2.5-7B-Instruct, desarrollado por el usuario jaiyu, especializado en una tarea muy concreta: asignar una puntuacion numerica de 1 a 7 (word rating) a palabras individuales, dentro del proyecto WorryWords / motivation rating. El adaptador no es un modelo generalista, sino un ajuste fino orientado a convertir el modelo base en un anotador automatico de valoraciones subjetivas por palabra, con el objetivo de aproximarse a la media de anotadores humanos.

El problema que resuelve es la evaluacion masiva y reproducible de palabras en una escala ordinal de 1 a 7. Con un conjunto de test bloqueado de 1.000 palabras nunca vistas durante el entrenamiento, el adaptador alcanza un MAE de 0,386, un RMSE de 0,489 y correlaciones de Pearson y Spearman de 0,887 y 0,883 respectivamente, frente a un MAE de 1,132 del modelo base en zero-shot. Es relevante porque demuestra que un adaptador LoRA de rango 16 y entrenado durante una sola epoca puede reducir el error de un modelo de 7B en mas de un 65 % en una tarea de regresion ordinal sobre texto corto.

El repositorio ocupa 0,2 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo base de aproximadamente 7.600 millones de parametros. Esta publicado bajo licencia Apache 2.0 y pensado para cargarse mediante la libreria peft sobre Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) adaptador sobre transformer decoder-only Qwen2.5-7B-Instruct; r=16, alpha=32, dropout=0,05 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct; la model card no la especifica) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | No disponible (la model card no los declara; el modelo base Qwen2.5 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre Qwen2.5-7B-Instruct, un transformer decoder-only. La configuracion de PEFT es r=16, alpha=32 y dropout 0,05, con una tasa de aprendizaje de 1e-4, batch efectivo de 16 y semilla 42. El entrenamiento se realizo sobre datos de WorryWords / motivation rating con splits bloqueados: 1.000 palabras de test fueron apartadas y nunca tocadas durante el entrenamiento ni durante la seleccion del modelo.

Solo se ejecuto una epoca, pese a tener tres planificadas, con la nota del autor de que el entrenamiento se detuvo para liberar la GPU para el experimento Open-Jev reward y que la validacion de la epoca 1 ya era solida. La validacion sobre 760 palabras arrojo MAE 0,387, RMSE 0,488, Pearson 0,889 y Spearman 0,887, frente a un modelo de referencia zero-shot de 7B sobre 308 palabras con MAE 1,132, RMSE 1,359, Pearson 0,509 y Spearman 0,473. El prompt utilizado es el prompt 0 zero-shot del experimento de rating de 2026-07-13 (qwen_prompt0.json), con mensajes system y user del tipo `Word: <word>`, y el modelo responde en formato JSON `{"<word>": <rating>}`. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Tarea especifica de prediccion de valoracion ordinal de palabras en escala 1-7, devolviendo una respuesta JSON con el formato `{"<word>": <rating>}`.
- Evaluacion masiva de palabras individuales mediante barbatch o llamadas secuenciales al modelo con el prompt de entrenamiento.
- Regresion sobre juicio subjetivo agregado (media de anotadores humanos), medida con MAE, RMSE y correlaciones de Pearson y Spearman.
- Hereda del modelo base Qwen2.5-7B-Instruct las capacidades generales de generacion de texto e instrucciones, aunque el adaptador no ha sido entrenado ni evaluado para otras tareas.
- No se documenta soporte de tool calling, uso de agentes, capacidades multilingues especificas ni modo de razonamiento, mas alla de lo que aporta el modelo base sin garantia tras el ajuste.
- No incluye vision ni audio.

## Casos de uso

- Anotacion psicometrica o de opinion a escala: puntuar listas de palabras (por ejemplo, de WorryWords) en una escala 1-7 para estimar el juicio medio de anotadores humanos a bajo coste y con buena correlacion de rango (Spearman 0,883 en test).
- Investigacion en psicologia y linguistica: replicar experimentos de valoracion léxica o motivacional sobre miles de estimulos sin necesidad de reclutar anotadores, usando el MAE de 0,386 como cota de precision frente a la media humana.
- Filtrado y priorizacion de estimulos en experimentos: cribar un banco amplio de palabras para seleccionar las que se situan en los extremos de la escala antes de una validacion humana.
- Generacion de datos sinteticos de entrenamiento: usar las valoraciones predichas como etiquetas aproximadas para entrenar clasificadores o modelos mas pequenos en la misma tarea.
- Evaluacion comparativa de prompts y modelos: reproducir el protocolo prompt 0 con un modelo de 7B afinado como referencia estable para comparar con otros modelos o adaptadores (Open-Jev reward, etc.).
- Auditoria de sesgo en juicios lexicos: evaluar sistematicamente diferencias en valoracion por tipo de palabra y detectar sesgos antes de usos aplicados.
- Deteccion de carga emocional o preocupacion en un lexico: clasificar o ordenar palabras por intensidad (worry) para alimentar sistemas de moderacion o analisis de riesgo basados en vocabulario.

## Benchmarks y rendimiento

El autor publica resultados especificos de la tarea de word rating. La tabla compara el adaptador en test y validacion con el modelo base zero-shot:

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (1.000 palabras, split bloqueado) | 1000 | 0,386 | 0,489 | 0,887 | 0,883 |
| Validacion, epoca 1 | 760 | 0,387 | 0,488 | 0,889 | 0,887 |
| Referencia 7B zero-shot (prompt anterior) | 308 | 1,132 | 1,359 | 0,509 | 0,473 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM en bfloat16 para el modelo base de 7B: aproximadamente 15-16 GB (7,6B x 2 bytes) mas activaciones y cache KV; no es apto para GPU consumer de 8 GB sin cuantizacion.
- En cuantizacion 4 bits: no documentada por el autor; estimacion tecnica habitual para un 7B en ese rango, 5-6 GB, sin garantia de soporte por parte del repositorio.
- GPU recomendadas: A100 40/80 GB, H100, o GPU consumer con al menos 16-24 GB (RTX 4090, RTX 3090, A10G) para inferencia en bfloat16.
- Cabe en consumer GPU de 24 GB (RTX 3090/4090) con bfloat16 y cadenas cortas; no en GPU de 8 GB sin cuantizacion.
- Opciones de despliegue: transformers con peft (`AutoModelForCausalLM` + `PeftModel.from_pretrained`), segun el ejemplo de la model card; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- El adaptador suma aproximadamente 0,2 GB de pesos, por lo que la huella dominante es la del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La categoria es muy especifica (adaptadores LoRA para regresion ordinal de palabras sobre Qwen2.5-7B-Instruct). Los unicos datos comparables publicados por el autor son el modelo base zero-shot y el run denominado Open-Jev reward, del que no se aportan metricas.

| Modelo | Base | Contexto | Tarea y resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaiyu/Qwen2.5-7B-Instruct-reward-lora | Qwen2.5-7B-Instruct | No disponible | Word rating 1-7; MAE 0,386, Pearson 0,887 en 1.000 palabras | Apache 2.0 | Hugging Face (36 descargas) |
| Qwen2.5-7B-Instruct zero-shot | Qwen2.5-7B-Instruct | No disponible | Misma tarea; MAE 1,132, Pearson 0,509 (n=308) | Apache 2.0 | Hugging Face |
| Open-Jev reward run | No disponible | No disponible | No disponible | No disponible | No disponible |

Otros adaptadores de terceros para la misma tarea no están disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en la tarea word rating 1-7 con un prompt concreto (prompt 0 del experimento 2026-07-13). Cambiar el formato o el system prompt puede degradar el rendimiento.
- Se entreno una sola epoca con 760 palabras de validacion y 1.000 de test; el ajuste puede sobreajustar al estilo de anotacion de WorryWords y no generalizar a otras escalas o dominios lexicales.
- Riesgo de alucinacion o de salida fuera de formato: la model card no documenta validacion estructural de la respuesta JSON ni comportamiento ante palabras fuera de distribucion.
- Sesgos del dataset subyacente (WorryWords / motivation rating) y del modelo base no evaluados ni documentados.
- Idiomas soportados no declarados; las metricas provienen de palabras presumiblemente en ingles, pero la model card no lo explicita.
- En produccion conviene validar el parseo de la salida JSON, el rango 1-7 en el que se recorta, y evaluar el error en el subconjunto concreto de palabras a puntuar antes de sustituir anotacion humana.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el despliegue requiere tambien cumplir la licencia del modelo base Qwen2.5-7B-Instruct.
- La model card no especifica longitud de contexto, cuantizaciones soportadas ni requisitos de hardware; las estimaciones de VRAM son tecnicas y no provienen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-reward-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- Dataset WorryWords / motivation rating y referencias a `jev_pipeline.metrics.compare_predictions`, `qwen_prompt0.json` y Open-Jev: no disponible (no se encontraron enlaces en la informacion proporcionada)
