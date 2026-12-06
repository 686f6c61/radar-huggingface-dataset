# dkingtutcd/direct-synthesis-epochs-1

## Resumen

`dkingtutcd/direct-synthesis-epochs-1` es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 E4B instructivo, publicado por el usuario dkingtutcd en Hugging Face. El modelo parte de la version cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) y se ha reentrenado y exportado en precision FP16, lo que da como resultado un checkpoint de aproximadamente 8.000 millones de parametros (7.996.156.490 segun los pesos en safetensors) y un repositorio de 16 GB.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino personal con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica sobre el dataset de entrenamiento, hiperparametros o resultados. La model card se limita a indicar que se entreno con Unsloth y TRL, y que hereda la licencia Apache 2.0 del modelo base.

A efectos practicos, el interes esta en que demuestra el flujo de trabajo de Unsloth para adaptar un Gemma 4 multimodal (pipeline image-text-to-text) en hardware asequible y reexportarlo en FP16 para despliegue con transformers o TGI. No obstante, al no publicarse datos de evaluacion, cualquier uso en produccion requiere una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 4 E4B; no confirmada en la informacion) |
| Tipos de cuantizacion | Pesos publicados en FP16; el modelo base era bnb-4bit. Se pueden generar GGUF/AWQ con herramientas externas, pero no se ofrecen en el repo |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Gemma 4 E4B instructivo multimodal (entrada imagen-texto, salida texto). La arquitectura subyacente corresponde a la familia Gemma 4, pero la informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni el codificador visual. No se especifica si emplea tecnicas como atencion lineal, decodificacion especulativa o mezcla de expertos.

El entrenamiento se realizo con la libreria Unsloth y TRL de Hugging Face, partiendo del checkpoint cuantizado en 4 bits de Unsloth y exportando el resultado en FP16. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros (learning rate, epochs, batch size). El nombre del repositorio ("epochs-1") sugiere una unica epoca de entrenamiento, pero es una inferencia, no un dato confirmado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instructivo.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas multimodales basicas.
- Razonamiento y generacion de codigo: presumiblemente presente por herencia de Gemma 4, aunque no hay evaluacion que lo confirme en este checkpoint.
- Soporte de tool calling / function calling: no confirmado para este fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card declara unicamente ingles.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion.

## Casos de uso

- Prototipado de asistentes multimodales en ingles: el modelo acepta imagen y texto, por lo que sirve para construir demos de descripcion de imagenes o respuesta a preguntas visuales en entornos de investigacion, siempre validando la calidad del fine-tuning.
- Experimentacion academica con fine-tuning de Gemma 4: al estar exportado en FP16 y con licencia Apache 2.0, es util como punto de partida para reproducir el flujo Unsloth + TRL en un modelo de ~8B.
- Generacion de descripciones de productos a partir de fotos: en un catalogo de comercio electronico en ingles, el modelo podria generar texto descriptivo a partir de imagenes, con revision humana obligatoria por la falta de benchmarks.
- Educacion y accesibilidad: conversion de imagenes (diagramas, capturas) en explicaciones textuales para materiales didacticos en ingles.
- Base para ajustes finos posteriores: al ser un checkpoint FP16 limpio, puede servir como inicializacion para nuevos fine-tunings especificos de dominio.
- Evaluacion comparativa de tecnicas de cuantizacion: util para medir la perdida de calidad entre el base bnb-4bit y esta exportacion FP16 en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 18-24 GB para contexto moderado).
- VRAM estimada en cuantizacion 8 bits: ~8-10 GB; en 4 bits (si se genera GGUF/AWQ): ~5-7 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para FP16 sin restricciones; RTX 4090 (24 GB) puede alojar FP16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 en FP16 con contexto reducido, y en RTX 3090/4080 mediante cuantizacion a 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM (previa conversion), llama.cpp/Ollama solo si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| direct-synthesis-epochs-1 (este) | ~8B | no disponible | imagen-texto | Apache 2.0 | Hugging Face, 0 descargas |
| Gemma 4 E4B-it (base) | ~8B | no disponible | imagen-texto | Gemma terms (no Apache en el original; este fine-tuning declara Apache 2.0) | Hugging Face, oficial |
| Llama 3.2 11B Vision | 11B | 128k | imagen-texto | Llama Community License | Hugging Face, ampliamente usado |
| Qwen2-VL 7B | 7B | 128k | imagen-texto | Apache 2.0 | Hugging Face, muy popular |

La comparacion de rendimiento no es posible: este checkpoint no publica evaluaciones y su base es un modelo de la familia Gemma 4 cuyos datos de benchmarks no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, curvas de perdida ni ejemplos de salida; la calidad del fine-tuning es desconocida.
- Dataset de entrenamiento no documentado: riesgo de sobreajuste, olvido catastrofico o sesgos introducidos por datos no publicados.
- Idioma: declarado solo en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por la falta de validacion de este checkpoint.
- Licencia: se declara Apache 2.0, pero conviene verificar la compatibilidad con los terminos del modelo base Gemma original antes de uso comercial.
- Repositorio sin traccion (0 descargas, 0 likes): sin comunidad que reporte errores ni mantenga el modelo.
- Fecha de creacion futura (2026-12-06): metadato anomalo que sugiere posible error de publicacion o cuenta de pruebas.
- Soporte de tool calling y contexto largo no confirmados: no asumir estas capacidades en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/dkingtutcd/direct-synthesis-epochs-1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
