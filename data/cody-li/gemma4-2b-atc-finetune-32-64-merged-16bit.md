# cody-li/gemma4-2b-atc-finetune-32-64-merged-16bit

## Resumen

`cody-li/gemma4-2b-atc-finetune-32-64-merged-16bit` es un ajuste fino (finetune) del modelo `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits de la familia Gemma 4 de Google con aproximadamente 2.000 millones de parametros. El modelo ha sido entrenado por el usuario `cody-li` (la model card indica "xl-24" como desarrollador) utilizando Unsloth y la libreria TRL de Hugging Face, y posteriormente fusionado y exportado en precision de 16 bits, lo que explica que el repositorio ocupe 10,3 GB frente al tamano del modelo base cuantizado.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva capacidades multimodales de vision (procesamiento de imagenes junto con texto), heredadas del Gemma 4 E2B instruct. El nombre del repositorio sugiere un ajuste especifico sobre un dominio o tarea concreta ("atc-finetune-32-64"), aunque la model card no documenta que significa ese identificador ni que dataset se utilizo.

Es relevante como ejemplo de flujo de trabajo de ajuste fino eficiente con Unsloth sobre un modelo Gemma 4 pequeno y multimodal, con licencia Apache 2.0, lo que facilita su reutilizacion y estudio. No obstante, la documentacion publicada es muy limitada y el modelo tiene un uso practico escaso (7 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | Aproximadamente 2.000 millones (indicado en el nombre "2b") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base es 4 bits (bnb-4bit); este repositorio esta fusionado en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Gemma 4 E2B instruct, adaptada por Unsloth para entrenamiento con menor consumo de memoria. La arquitectura subyacente es la de Gemma 4 en su variante E2B, un transformer multimodal capaz de procesar imagenes y texto (pipeline `image-text-to-text`), con aproximadamente 2.000 millones de parametros.

El ajuste fino se realizo con Unsloth y TRL, segun indica la model card ("trained 2x faster with Unsloth and Huggingface's TRL library"), y el resultado se fusiono y exporto en 16 bits (sufijo `merged-16bit`). No se documentan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado (SFT) especificas. Tampoco se detalla si el ajuste congelo capas o utilizo LoRA/QLoRA, aunque el uso de Unsloth con un modelo cuantizado en 4 bits sugiere un flujo de QLoRA.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Procesamiento de imagenes y texto (pipeline `image-text-to-text`), heredado del modelo base Gemma 4 E2B instruct.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Gemma 4, aunque no verificadas en este finetune concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede mantener conversaciones multi-turno basicas gracias a su naturaleza instruct y su pipeline conversacional, adecuado para pruebas de concepto.
- Procesamiento de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede usarse para tareas de vision-lenguaje como descripcion de imagenes o respuesta a preguntas sobre imagenes, aunque su tamano reducido limita la precision.
- Experimentos academicos de ajuste fino eficiente: sirve como referencia para reproducir flujos de QLoRA con Unsloth sobre modelos Gemma 4 cuantizados y fusionar los pesos en 16 bits.
- Evaluacion de tecnicas de cuantizacion y fusion: permite comparar el rendimiento del modelo base en 4 bits frente a la version fusionada en 16 bits en tareas concretas.
- Integracion en pipelines de transformers: compatible con la libreria `transformers` y con `text-generation-inference` (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructura estandar de Hugging Face.
- Base para nuevos ajustes finos: al estar en 16 bits y con licencia Apache 2.0, puede reutilizarse como punto de partida para otros finetunes sin las restricciones de una version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en 16 bits y con ~2.000 millones de parametros, se estiman aproximadamente 4-5 GB de VRAM para los pesos, mas overhead de activaciones y contexto (no disponible un valor exacto).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; en entornos profesionales, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en consumer GPU: si, en cualquier GPU con 8 GB o mas de VRAM en 16 bits; en cuantizaciones de 4 u 8 bits cabria en GPUs de 6 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-2b-atc-finetune-32-64-merged-16bit | ~2B | No disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face (7 descargas) |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (modelo base) | ~2B | No disponible | Si | Apache 2.0 | Hugging Face |
| Gemma 4 E2B instruct (original de Google) | ~2B | No disponible | Si | Apache 2.0 (segun el repo) | Hugging Face |

La comparativa se limita al propio modelo base y a la variante original de Gemma 4 E2B, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4, hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no evaluado; modelos de ~2B parametros suelen presentar mayor tasa de alucinacion que modelos mayores.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia de Gemma 4 original de Google, ya que la model card solo cita Apache 2.0.
- Caveats para produccion: documentacion muy escasa (sin dataset, sin hiperparametros, sin evaluacion), uso minimo (7 descargas), y el identificador "atc-finetune-32-64" no esta explicado, por lo que se desconoce la tarea objetivo del ajuste. No se recomienda su uso en produccion sin una evaluacion propia previa.
- El pipeline `image-text-to-text` sugiere capacidades de vision, pero no se detalla su calidad ni el procesador de imagenes utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-2b-atc-finetune-32-64-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
