# ANTRUhub/ANTRU

## Resumen

ANTRU es un modelo publicado en Hugging Face por el usuario ANTRUhub bajo licencia Apache 2.0. La model card no proporciona información técnica sobre arquitectura, tamaño, contexto ni datos de entrenamiento: se limita a una nota del autor pidiendo que no se creen cuantizaciones ni re-subidas del modelo, y a indicar que fue entrenado manualmente en una GPU de portátil con 2 GB de VRAM.

Por la escasa documentación disponible, no es posible determinar qué problema resuelve ni qué capacidades ofrece. El repositorio no registra descargas ni likes en el momento de la consulta, y no declara pipeline, idiomas ni formato de pesos.

Esta ficha se limita a reflejar los datos verificables del repositorio e indica explícitamente "no disponible" en todos aquellos parámetros que la model card no documenta. Cualquier evaluación de idoneidad para producción requeriría inspeccionar los archivos del repositorio y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor desaconseja explicitamente crear cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, SSM u otra), el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento.

La única información disponible sobre el proceso de entrenamiento es la declaración del autor en la model card: el modelo fue entrenado de forma manual en una GPU de consumo con 2 GB de memoria, a lo largo de varias sesiones nocturnas. Este dato sugiere un modelo de tamaño reducido, pero no permite inferir parámetros concretos ni la técnica de ajuste empleada. No se documenta el uso de RLHF, DPO ni ninguna otra etapa de alineación.

## Capacidades

- No se documentan capacidades específicas en la model card.
- No se confirma soporte de generación de texto, razonamiento, código, matemáticas ni visión.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma la existencia de modo thinking ni de etiquetas think.

## Casos de uso

No es posible recomendar casos de uso concretos sin información verificable sobre las capacidades del modelo. Los escenarios habituales (atención al cliente, generación de código, extracción de información, resumen de documentos, clasificación, asistentes conversacionales) no pueden validarse con los datos disponibles.

Cualquier evaluación práctica debería partir de la descarga de los pesos, la inspección de la configuración (`config.json`) y la ejecución de pruebas controladas antes de considerar su integración en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor indica que el entrenamiento se realizó en una GPU de 2 GB, lo que sugiere que la inferencia podría caber en hardware de gama baja, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada, aunque el dato de entrenamiento apunta a que sí para el tamaño entrenado.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el autor pide no crear cuantizaciones, lo que limita el uso de formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La ausencia de datos sobre parámetros, contexto y rendimiento impide establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto o idioma.
- El autor solicita explícitamente que no se creen cuantizaciones ni re-subidas del modelo. Esta petición no forma parte de la licencia Apache 2.0, que permite la redistribución y modificación, pero conviene tenerla en cuenta por respeto a la voluntad del autor y para evitar conflictos en la comunidad.
- Si se construye sobre el modelo, el autor pide atribución clara a ANTRUhub con enlace al repositorio original.
- El repositorio no registra descargas ni interacciones, y la documentación es mínima: no hay garantía de mantenimiento, soporte ni corrección de errores.
- La licencia Apache 2.0 permite uso comercial, pero la falta de especificaciones técnicas hace desaconsejable su uso en producción sin una evaluación previa exhaustiva.
- No se dispone de información sobre el formato de los pesos, lo que impide confirmar la compatibilidad con frameworks de inferencia estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU
- Perfil del autor: https://huggingface.co/ANTRUhub
