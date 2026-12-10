# mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-Abliterated, publicada por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Nanbeige 4.3, un modelo de lenguaje de aproximadamente 3.000 millones de parametros, que en este caso ha sido sometido a un proceso de "abliteracion" (eliminacion o supresion de la direccion de rechazo en el espacio de activaciones) por parte del autor original del checkpoint, alfiwillianz. El resultado es un modelo que, en teoria, responde a solicitudes que el modelo base rechazaria.

Esta ficha describe el repositorio de cuantizaciones GGUF generado con la herramienta de cuantizacion de mradermacher, que incluye una amplia variedad de niveles de cuantizacion (desde IQ1_S hasta Q6_K) orientados a ejecucion en CPU y GPU de consumo mediante llama.cpp y ecosistemas compatibles. El repositorio no incluye pesos en safetensors ni informacion sobre el pipeline o la licencia del modelo base.

La relevancia de esta publicacion es limitada y practica: ofrece una via para ejecutar un modelo de 3B abliterado en hardware modesto. No obstante, la ausencia de documentacion sobre el modelo base, la licencia y los datos de entrenamiento obliga a tratar esta ficha con cautela y a verificar el checkpoint original antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin confirmar) |
| Parametros totales | aproximadamente 3.000 millones (segun el nombre del modelo); el campo de parametros del repo indica 1.421.266, probablemente un recuento parcial o erroneo |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp a partir del checkpoint original) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Nanbeige4.3-3B en la documentacion proporcionada. Por el nombre se infiere un transformer de aproximadamente 3.000 millones de parametros, pero no se confirma ni el tipo de atencion, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El proceso de "abliteracion" aplicado por alfiwillianz consiste en la supresion de la direccion de rechazo en el espacio de activaciones, una tecnica de edicion de pesos que no requiere reentrenamiento completo y que altera el comportamiento de seguridad del modelo.

Las cuantizaciones de este repositorio se han generado con el flujo habitual de mradermacher: conversion desde el checkpoint original en formato Hugging Face a GGUF y cuantizacion con imatrix (matriz de importancia ponderada), segun indican las etiquetas de la model card. Se ofrecen variantes de 1 a 6 bits, incluyendo cuantizaciones IQ (importancia) y K-quants. No se documenta el numero de tokens de entrenamiento, la composicion del corpus ni innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto autoregresiva, condicionada por la arquitectura del modelo base (no documentada en detalle).
- Comportamiento "abliterado": se espera que el modelo no aplique los rechazos tipicos del modelo original ante solicitudes sensibles, aunque no se cuantifica el grado de exito.
- Ejecucion local en CPU y GPU de consumo mediante llama.cpp y runtimes compatibles con GGUF.
- Soporte de cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS) para entornos con memoria muy limitada.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling, function calling, agentes y modo thinking: no disponibles ni confirmados.

## Casos de uso

- Experimentacion con tecnicas de abliteracion: investigadores que estudian la supresion de direcciones de rechazo pueden comparar el comportamiento del modelo base frente a esta variante cuantizada en un entorno local.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de 3B en portatiles con 8-16 GB de RAM mediante llama.cpp u Ollama.
- Pruebas de concepto de generacion de texto en entornos sin GPU: las variantes IQ2 e IQ3 reducen el modelo a pocos gigabytes, lo que facilita su uso en Raspberry Pi o mini-PC.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 niveles distintos, lo que permite medir la degradacion de calidad frente al tamano en un mismo modelo.
- Filtrado y generacion de texto creativo sin restricciones de contenido, en contextos donde el operador asume la responsabilidad editorial del output.
- Docencia y demostraciones de cuantizacion: util para explicar el impacto de las matrices de importancia (imatrix) y los formatos K-quant frente a IQ-quant en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6-0,8 GB para IQ1_S, 1,0-1,3 GB para IQ2_M, 1,6-2,0 GB para Q3_K_M, 2,0-2,5 GB para Q4_K_M, 2,6-3,0 GB para Q5_K_M y 3,2-3,8 GB para Q6_K (estimaciones segun el recuento de parametros de 3B, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para las cuantizaciones de 4-6 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas de VRAM para Q4_K_M y superiores; las variantes IQ2 e IQ3 caben en GPUs integradas y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el checkpoint original en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-i1-GGUF | ~3B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Checkpoint original alfiwillianz/Nanbeige4.3-3B-Abliterated | ~3B | no disponible | no disponible | safetensors | Hugging Face |
| Modelo base Nanbeige4.3-3B | ~3B | no disponible | no disponible | safetensors | no confirmado en la informacion |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los rechazos del modelo, lo que puede producir contenido danino, ofensivo o legalmente problematico. El operador asume la responsabilidad del uso.
- Ausencia total de informacion sobre la licencia del modelo base: no se puede confirmar si el uso comercial esta permitido. Verificar el checkpoint original antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados ni la calidad multilingue.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de 3B, agravado por las cuantizaciones de muy baja precision (IQ1, IQ2), que degradan la coherencia.
- El campo de parametros del repositorio (1.421.266) no coincide con el nombre del modelo (~3B); tratar las estimaciones de tamano con cautela.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Las cuantizaciones IQ de 1-2 bits pueden producir degradacion severa en tareas de razonamiento y codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Checkpoint original: https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
