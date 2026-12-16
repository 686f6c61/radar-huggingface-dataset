# namazifard/TTM-Qwen3-8B

## Resumen

TTM-Qwen3-8B es un adaptador LoRA (PEFT) publicado por el usuario namazifard sobre el modelo base Qwen/Qwen3-8B, fijado a la revision `b968826d9c46dd6066d109eabc6255188de91218`. No es un modelo de proposito general: es un "lector" especializado que responde preguntas de monitorizacion del dataset CoTWatch, es decir, puntua cuestiones sobre el razonamiento (cadena de pensamiento) de Qwen3-8B leyendo el prompt y el prefijo de razonamiento como texto.

El adaptador se entreno con LoRA de rango 16 y un formato de reflexion de tres turnos, usando una ventana de contexto de sujeto de 128 tokens tanto en entrenamiento como en la evaluacion empaquetada. El checkpoint seleccionado fue el paso 1.000, elegido por validacion sobre CoTWatch, tras ver 64.000 presentaciones de entrenamiento procedentes de 66.240 filas de texto derivadas de la mezcla MonitorAO.

Su relevancia es acotada pero concreta: sirve como componente de evaluacion o monitorizacion de razonamiento dentro del ecosistema CoTWatch, no como asistente general. El repositorio ocupa 1,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; rango 16 |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de contexto de sujeto de 128 tokens en entrenamiento y evaluacion empaquetada; contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B mediante LoRA de rango 16. El lector de texto emplea un formato de reflexion de tres turnos y opera con una ventana de contexto de sujeto de 128 tokens. El checkpoint final (paso 1.000) se selecciono por validacion sobre CoTWatch.

Los datos de entrenamiento corresponden a la ejecucion `E1-W128`, con 66.240 filas de texto preparadas derivadas de la mezcla MonitorAO: 43.200 filas del bloque E y 23.040 del bloque F. El checkpoint seleccionado en el paso 1.000 habia visto 64.000 presentaciones de entrenamiento. El SHA-256 de la mezcla de origen es `6142f691cec92b69546888ba00e0e391a0bf2fc2d00a3f393c4496cd3e7937c9`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Puntuacion de preguntas de monitorizacion de CoTWatch sobre el razonamiento de Qwen3-8B.
- Lectura del prompt y del prefijo de razonamiento como texto a traves de la interfaz de puntuacion de CoTWatch.
- Formato de reflexion de tres turnos para estructurar la respuesta del lector.
- Capacidad especializada y acotada: las respuestas no se transfieren de forma fiable a preguntas fuera de distribucion (held-out).
- No se documentan capacidades de generacion general, codigo, matematicas, vision, tool calling, agentes ni multilingueismo en la informacion disponible.

## Casos de uso

- Monitorizacion de cadenas de razonamiento en pipelines de evaluacion: el adaptador puntua preguntas de CoTWatch sobre el razonamiento de Qwen3-8B, integrandose en la interfaz de puntuacion del proyecto para auditar trazas de razonamiento.
- Investigacion en seguridad y alineamiento: permite medir propiedades del razonamiento de un modelo base de 8B mediante un lector entrenado especificamente para esas preguntas, dentro de experimentos reproducibles con la mezcla MonitorAO.
- Evaluacion comparativa de checkpoints: al estar fijado a una revision concreta de Qwen3-8B, sirve para comparar el comportamiento de distintos checkpoints del modelo base bajo el mismo lector y las mismas preguntas.
- Calibracion de umbrales de decision: los umbrales y la calibracion provienen de validacion en distribucion, por lo que el adaptador es adecuado para fijar decisiones de monitorizacion en ese regimen.
- Reproduccion de experimentos: el repositorio incluye la receta de carga local con `PeftModel.from_pretrained` y la revision exacta del modelo base, lo que facilita replicar resultados en entornos aislados (`local_files_only=True`).
- Analisis de sujetos no adversariales: la evaluacion documentada usa sujetos no adversariales, de modo que el caso de uso realista es el analisis de trazas benignas, no la deteccion de ataques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint 1.000 fue seleccionado por validacion sobre CoTWatch, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 1,4 GB en disco; la inferencia requiere cargar ademas el modelo base Qwen/Qwen3-8B, cuyo consumo depende de la precision y cuantizacion elegidas (no documentadas).
- GPU recomendadas: no disponibles en la informacion. Al tratarse de un modelo base de 8B, el requisito practico lo marca Qwen3-8B, no el adaptador.
- Cabe en GPU de consumo: no disponible en la informacion; depende del modelo base y de su cuantizacion.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`AutoModelForCausalLM` + `PeftModel.from_pretrained`), con la revision del modelo base fijada. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (lectores especializados de monitorizacion de razonamiento sobre Qwen3-8B) ni datos de rendimiento para establecer comparaciones.

## Limitaciones y advertencias

- El lector esta especializado en las preguntas de CoTWatch y sus respuestas no se transfieren de forma fiable a preguntas held-out.
- La calibracion y los umbrales de decision provienen de validacion en distribucion; su uso fuera de esa distribucion no esta garantizado.
- La evaluacion se realizo con sujetos no adversariales, por lo que no hay evidencia de robustez frente a entradas adversariales.
- La ventana de contexto de sujeto es de 128 tokens en entrenamiento y evaluacion empaquetada, lo que limita el material de razonamiento que el lector puede procesar.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un adaptador de puntuacion, el riesgo principal es la extrapolacion indebida a preguntas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3-8B tiene su propia licencia que debe respetarse al desplegar el conjunto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documentan idiomas soportados; el adaptador opera sobre texto en el formato de la interfaz de CoTWatch.

## Enlaces

- Repositorio del modelo: https://huggingface.co/namazifard/TTM-Qwen3-8B
- Dataset CoTWatch: https://huggingface.co/datasets/namazifard/CoTWatch
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Interfaz de puntuacion CoTWatch (GitHub): https://github.com/namazifard/cotwatch
