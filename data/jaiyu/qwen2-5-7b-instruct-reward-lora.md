# jaiyu/Qwen2.5-7B-Instruct-reward-lora

## Resumen

`jaiyu/Qwen2.5-7B-Instruct-reward-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el usuario `jaiyu`. No es un modelo completo, sino un ajuste fino ligero (0,2 GB de pesos) orientado a una tarea muy concreta: asignar una puntuacion de 1 a 7 a palabras individuales dentro de un esquema de "word-ratings" (etiquetas `word-ratings`, `worrywords`, `reward`).

El adaptador se entrena sobre datos de WorryWords / motivacion con particiones bloqueadas: 1.000 palabras de test reservadas que no se tocaron ni en entrenamiento ni en seleccion de modelo. El resultado declarado en test es MAE 0,386, RMSE 0,489, Pearson 0,887 y Spearman 0,883 frente a la media de anotadores humanos en escala 1-7, lo que supone una mejora sustancial respecto al modelo base en zero-shot (MAE 1,132, Pearson 0,509 sobre 308 palabras de validacion).

Su relevancia es acotada pero clara: sirve como funcion de recompensa o estimador de puntuacion lexica alineado con juicio humano, y demuestra que un LoRA de rango 16 entrenado en una sola epoca puede convertir un instruct generalista de 7B en un regresor de ratings razonablemente fiable. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en disco; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 soporta multiples idiomas; el adaptador no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| LoRA r / alpha / dropout | 16 / 32 / 0,05 |
| Learning rate | 0,0001 |
| Batch efectivo | 16 |
| Epocas planificadas / ejecutadas | 3 / 1 |
| Semilla | 42 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros con atencion causal estandar. El LoRA emplea rango 16, alpha 32 y dropout 0,05, con learning rate 1e-4, batch efectivo 16 y semilla 42. Se planificaron 3 epocas pero solo se ejecuto 1: la model card indica que se detuvo tras la primera epoca para liberar la GPU para otra ejecucion (Open-Jev reward run), y que la validacion de la epoca 1 ya era fuerte.

El entrenamiento usa el prompt zero-shot numero 0 del experimento de rating del 2026-07-13 (`qwen_prompt0.json`), consistente en un mensaje de sistema mas un mensaje de usuario con el formato `Word: <word>`, y el modelo responde con un JSON `{"<word>": <rating>}`. Los datos provienen de WorryWords / motivacion con particiones bloqueadas: 1.000 palabras de test nunca vistas durante entrenamiento ni seleccion de modelo. No se menciona RLHF, DPO ni decodificacion especulativa; la innovacion tecnica relevante es simplemente el ajuste supervisado de un LoRA para regresion de ratings en escala 1-7.

## Capacidades

- Estimacion de puntuaciones de 1 a 7 para palabras individuales, alineadas con la media de anotadores humanos.
- Salida estructurada en JSON con el formato `{"<word>": <rating>}`.
- Regresion lexica como funcion de recompensa o señal de puntuacion en pipelines de evaluacion.
- Herencia de las capacidades del modelo base Qwen2.5-7B-Instruct (generacion de texto, razonamiento, codigo, tool calling, multilingue), aunque el adaptador esta especializado en la tarea de rating y no se documenta su comportamiento fuera de ella.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito para este adaptador.

## Casos de uso

- Puntuacion lexica automatizada: dado un listado de palabras (por ejemplo, terminos de un cuestionario de preocupaciones o motivacion), el adaptador devuelve un rating 1-7 por palabra en JSON, replicando la media de anotadores humanos con MAE 0,386 en test.
- Funcion de recompensa en pipelines de RL o evaluacion: el score 1-7 puede usarse como señal escalar para ordenar candidatos o filtrar generaciones en tareas donde el lexico importa (por ejemplo, deteccion de palabras asociadas a preocupacion).
- Filtrado y priorizacion de vocabulario: en construccion de diccionarios o taxonomias, el modelo permite ordenar miles de terminos por intensidad percibida sin anotacion humana adicional, con Pearson 0,887 frente a humanos.
- Validacion de cuestionarios psicometricos: comparar ratings predichos con ratings recogidos en estudios para detectar items anomalos o sesgados antes de un piloto.
- Generacion de datos sinteticos etiquetados: usar el adaptador para pre-etiquetar palabras en un corpus nuevo y reservar la anotacion humana solo para los casos de mayor incertidumbre (por ejemplo, predicciones en los extremos de la escala).
- Integracion en pipelines de NLP como componente de scoring: combinado con el modelo base para tareas de analisis de sentimiento a nivel de palabra o para calibrar listas de palabras clave en sistemas de moderacion o analisis de riesgo.

## Benchmarks y rendimiento

Resultados declarados en la model card para la tarea de rating 1-7 (prediccion frente a media de anotadores humanos):

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (palabras bloqueadas) | 1000 | 0,386 | 0,489 | 0,887 | 0,883 |
| Validacion, epoca 1 | 760 | 0,387 | 0,488 | 0,889 | 0,887 |
| Validacion, zero-shot 7B | 308 | 1,132 | 1,359 | 0,509 | 0,473 |

La mejora del adaptador frente al base en zero-shot es de aproximadamente 0,75 puntos de MAE y de casi 0,38 puntos de correlacion de Pearson sobre el subconjunto de validacion medido. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,2 GB; el modelo base Qwen2.5-7B-Instruct en bfloat16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion 4 bits alrededor de 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en produccion con el base en bfloat16; RTX 4090 (24 GB) suficiente para el base en bfloat16 o en cuantizacion 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 con el base en bfloat16 o 8 bits, y en GPUs de 8-12 GB si se cuantiza el base a 4 bits (por ejemplo, RTX 3060 12 GB o RTX 4070).
- Opciones de despliegue: el adaptador se carga con `peft.PeftModel.from_pretrained` sobre el base en `transformers`; para servirlo se puede usar vLLM con soporte LoRA, TGI o llama.cpp/Ollama fusionando previamente el adaptador en el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros adaptadores de rating en la informacion disponible. Como referencia estructural, se compara con el propio modelo base y con alternativas genericas de la misma categoria:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaiyu/Qwen2.5-7B-Instruct-reward-lora | 7B + LoRA r=16 | No disponible | MAE 0,386 en test (n=1000) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base, zero-shot) | 7B | No disponible en la informacion | MAE 1,132 (n=308 validacion) | Apache 2.0 | Hugging Face |
| Otros adaptadores de rating sobre Qwen2.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (rating 1-7 de palabras) y no se documenta su comportamiento fuera de ese dominio; usarlo como modelo de proposito general daria resultados degradados.
- El entrenamiento se detuvo tras 1 de las 3 epocas planificadas, por lo que no hay evidencia de que el modelo este completamente convergido ni de su comportamiento en epocas posteriores.
- La validacion zero-shot del base solo cubre 308 palabras (frente a 760 en la epoca 1 y 1.000 en test), por lo que la comparacion base vs. adaptador no es sobre el mismo conjunto exacto.
- El prompt de entrenamiento es fijo (`Word: <word>` con mensaje de sistema); desviarse de ese formato puede degradar la precision de la salida JSON.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico del adaptador; al heredar el base Qwen2.5-7B-Instruct, arrastra los sesgos y tasas de alucinacion de este.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar las condiciones del modelo base y de los datos de WorryWords antes de un despliegue en produccion.
- El repo tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, sin evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Qwen2.5-7B-Instruct-reward-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
