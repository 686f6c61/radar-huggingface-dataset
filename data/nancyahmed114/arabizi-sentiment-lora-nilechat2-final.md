# nancyahmed114/arabizi-sentiment-lora-nilechat2-final

## Resumen

`arabizi-sentiment-lora-nilechat2-final` es un adaptador LoRA publicado por el usuario `nancyahmed114` sobre el modelo base `MBZUAI-Paris/Nile-Chat-4B`, desarrollado por el instituto MBZUAI-Paris. Su proposito es la clasificacion de sentimiento en tres clases (negativa, neutra y positiva) de texto en arabizi egipcio, es decir, arabe dialectal egipcio escrito con caracteres latinos y digitos arabizi.

El adaptador se distribuye como pesos PEFT en formato safetensors y se carga sobre el modelo base mediante la libreria `peft` de Hugging Face. Con un ajuste LoRA de rango 8 aplicado a las proyecciones `q_proj` y `v_proj`, el adaptador ocupa un espacio minimo en disco (el repositorio figura con 0.0 GB) y aporta una mejora sustancial frente al modelo base sin adaptar: el macro F1 pasa de 0.801 a 0.970 y la exactitud de 0.806 a 0.969 sobre el conjunto de evaluacion del autor.

Su relevancia practica radica en cubrir una tarea y un registro linguistico poco atendidos: el arabizi egipcio aparece de forma masiva en redes sociales y mensajeria, pero los modelos multilingues generalistas rinden peor en texto no estandarizado. Este adaptador demuestra que un LoRA pequeño sobre un modelo arabe de 4 mil millones de parametros puede resolver la tarea con alta precision y coste de despliegue reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo causal de lenguaje (base: MBZUAI-Paris/Nile-Chat-4B) |
| Parametros totales | No disponible (adaptador LoRA con r=8, alpha=16; el modelo base tiene 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la determina el modelo base) |
| Tipos de cuantizacion | 4-bit NF4 con BitsAndBytes (usada en el ejemplo de entrenamiento e inferencia); el adaptador se carga en precision del modelo base |
| Idiomas soportados | ar (arabe; especializado en arabizi egipcio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango cargado sobre `MBZUAI-Paris/Nile-Chat-4B`, un modelo de lenguaje causal de 4 mil millones de parametros orientado al arabe. El ajuste aplica LoRA con rango 8 y alpha 16 sobre las matrices de proyeccion de consulta y valor (`q_proj` y `v_proj`) de la atencion. El entrenamiento se realizo con cuantizacion de 4 bits NF4 mediante BitsAndBytes, lo que reduce la huella de memoria durante el ajuste.

El procedimiento de entrenamiento consta de 3 epocas con parada temprana (paciencia de 3) y un esquema de balanceo de clases mediante muestreo ponderado por frecuencia inversa, calculado automaticamente a partir del recuento de clases del conjunto de entrenamiento. Este detalle es relevante porque los conjuntos de sentimiento en redes sociales suelen estar desbalanceados hacia las clases negativa y positiva. La tarea se formula como clasificacion en tres etiquetas: 0 = negative, 1 = neutral, 2 = positive. No se indica en la informacion disponible el numero de ejemplos de entrenamiento, la composicion del corpus ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativa, neutra, positiva) sobre texto en arabizi egipcio.
- Comprension de arabizi, escritura latina informal del arabe dialectal egipcio, con digitos y abreviaturas propias de redes sociales.
- Hereda del modelo base las capacidades de generacion de texto en arabe, aunque el adaptador esta orientado a la tarea de clasificacion.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada al arabe segun la etiqueta de idioma declarada (`ar`), con especializacion en el registro arabizi egipcio.

## Casos de uso

- Monitorizacion de opiniones en redes sociales egipcias: clasificar automaticamente publicaciones y comentarios escritos en arabizi para agregar sentimiento por campana, producto o tematica. El adaptador esta ajustado especificamente a este registro, con un macro F1 de 0.970, lo que lo hace adecuado frente a modelos multilingues generalistas que fallan en texto no estandarizado.
- Analisis de atencion al cliente en mensajeria: etiquetar conversaciones de usuarios egipcios que escriben en arabizi con caracteres latinos para priorizar incidencias de sentimiento negativo y medir la satisfaccion de forma continua.
- Investigacion en dialectologia y sociolinguistica: anotar grandes volumenes de corpus en arabizi egipcio con una etiqueta de polaridad fiable para estudios sobre percepcion y opinion en la region.
- Moderacion de comunidades y foros: filtrar mensajes con sentimiento negativo o abusivo en comunidades de habla arabe donde predomina el registro arabizi, como paso previo a revision humana.
- Cuadros de mando de marca para mercados de Egipto y Norte de Africa: alimentar paneles de reputacion de marca con sentimiento a nivel de publicacion, procesando volumen alto mediante el adaptador cargado en cuantizacion de 4 bits.
- Construccion de conjuntos de datos etiquetados: utilizar el modelo como preanotador en pipelines de datos para generar etiquetas de polaridad y acelerar la creacion de corpus mayores en arabizi, con revision humana posterior.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card, sobre el conjunto de evaluacion empleado, son los siguientes:

| Metrica | Baseline (Nile-Chat-4B sin adaptar) | Fine-tuned (adaptador LoRA) |
|---|---|---|
| Macro F1 | 0.801 | 0.970 |
| Accuracy | 0.806 | 0.969 |

No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni detalles sobre el tamano o la naturaleza del conjunto de evaluacion.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA es de rango 8 y apenas anade memoria; el requisito dominante es el del modelo base de 4B. En cuantizacion 4-bit NF4 (como en el ejemplo de la model card) se estima un consumo en torno a 3-4 GB de VRAM para los pesos, mas overhead de contexto y activaciones.
- En precision bfloat16 completa, el modelo base de 4B requiere aproximadamente 8-10 GB de VRAM, dependiendo de la longitud de contexto.
- GPU recomendadas: A100, H100, L40S o cualquier GPU con 16 GB o mas para precision completa; para cuantizacion 4-bit bastan GPUs de 8-12 GB.
- Cabe en GPU de consumo: si, en cuantizacion 4-bit cabe en tarjetas de 8 GB como RTX 3060 Ti o RTX 4060, y con holgura en RTX 4090 (24 GB) para mayor longitud de contexto o lotes mayores.
- Opciones de despliegue: Hugging Face Transformers con PEFT y BitsAndBytes (ruta documentada en la model card). No hay ficheros GGUF publicados en la informacion disponible, por lo que llama.cpp u Ollama requeririan fusionar el adaptador en el modelo base y convertir los pesos. vLLM y TGI requeririan, en principio, fusionar el adaptador con `merge_and_unload` para servirlo como modelo estandar.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de alternativas comparables en la informacion proporcionada. Como referencia de categoria, el propio modelo base `MBZUAI-Paris/Nile-Chat-4B` sin adaptar obtiene un macro F1 de 0.801 y una exactitud de 0.806 en la misma tarea y conjunto de evaluacion, frente a 0.970 y 0.969 del adaptador. No se conocen en la informacion disponible otros adaptadores publicados para clasificacion de sentimiento en arabizi egipcio con los que comparar parametros, contexto, licencia o disponibilidad.

## Limitaciones y advertencias

- El adaptador esta especializado en una tarea concreta (clasificacion de sentimiento en tres clases) y en un registro concreto (arabizi egipcio); no debe esperarse buen rendimiento en otros dialectos arabes ni en arabe estandar escrito en caracteres arabes sin verificar.
- La licencia figura como no disponible en la informacion proporcionada; antes de un uso comercial es imprescindible consultar los terminos del repositorio y la licencia del modelo base `MBZUAI-Paris/Nile-Chat-4B`.
- El repositorio figura con 0.0 GB de tamano y 0 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- El tamano y la composicion del conjunto de entrenamiento y de evaluacion no se detallan, por lo que las metricas declaradas (macro F1 0.970, exactitud 0.969) no son directamente interpretables en terminos de generalizacion ni comparables con benchmarks publicos.
- No se documentan evaluaciones de sesgo, robustez ante ruido ortografico ni riesgos de alucinacion; al tratarse de un clasificador de polaridad, el riesgo principal es la asignacion incorrecta de etiquetas, no la generacion de texto libre, pero conviene supervisar el rendimiento por clases y el desbalanceo remanente.
- El uso del adaptador requiere cargar primero el modelo base y despues el adaptador PEFT; un despliegue sencillo exige fusionar pesos, lo que anade un paso de conversion no documentado.
- La longitud de contexto no se indica en la informacion disponible; para textos largos debe consultarse la especificacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nancyahmed114/arabizi-sentiment-lora-nilechat2-final
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Perfil del autor: https://huggingface.co/nancyahmed114
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria BitsAndBytes: https://github.com/bitsandbytes-foundation/bitsandbytes
