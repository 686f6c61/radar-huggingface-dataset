# mradermacher/ArchyCore-Msirda-4B-ZwZ-GGUF

## Resumen

ArchyCore-Msirda-4B-ZwZ-GGUF es una colección de cuantizaciones en formato GGUF del modelo ArchyCore-Msirda-4B-ZwZ, publicada por el usuario mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base fue publicado por el usuario medismera. A pesar de que el nombre comercial indica "4B", el recuento real de parámetros en safetensors es de 333.514.240 (aproximadamente 0,33 mil millones), lo que sugiere que la denominación "4B" no corresponde al tamaño efectivo del modelo o que el checkpoint publicado está truncado o es parcial.

La relevancia de esta ficha es limitada: se trata de una conversión de cuantización, no de un modelo original, y no se dispone de información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y su tamaño total es de 1,0 GB, coherente con un modelo de pequeño tamaño cuantizado en múltiples variantes.

La información disponible permite documentar únicamente los aspectos de empaquetado y las variantes de cuantización ofrecidas. Cualquier evaluación de capacidades, rendimiento o idoneidad para producción queda fuera del alcance de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 333.514.240 (según safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye presumiblemente en safetensors |
| Tamano del repo | 1,0 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ArchyCore-Msirda-4B-ZwZ. La model card del repositorio de cuantización no incluye detalles sobre tipo de transformer, mecanismos de atención, número de capas, dimensión de embeddings ni estrategia de entrenamiento. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El único dato técnico verificable es el recuento de parámetros del checkpoint en safetensors: 333.514.240. Este valor es incompatible con la denominación "4B" del nombre del modelo, lo que puede deberse a un error de nomenclatura, a que el checkpoint publicado sea una versión reducida o a que el recuento corresponda solo a una parte de los tensores. No es posible determinar la causa con la información disponible. Las cuantizaciones GGUF se han generado con la herramienta de mradermacher, que produce variantes estándar de llama.cpp (Q2_K a Q8_0, más IQ4_XS y f16).

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No hay indicios de soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma soporte multilingüe ni modos especiales (thinking, visión, audio).
- La única capacidad verificable es la de ser ejecutable mediante llama.cpp y herramientas compatibles con GGUF, derivada del formato de los pesos.

## Casos de uso

- Evaluación de cuantizaciones GGUF: el repositorio permite comparar el efecto de distintas cuantizaciones (Q2_K a Q8_0) sobre un mismo modelo base en entornos con llama.cpp, útil para estudiar la degradación de calidad según el nivel de compresión.
- Pruebas de integración con llama.cpp: sirve para validar pipelines de carga de modelos GGUF en herramientas como llama.cpp, Ollama o text-generation-webui antes de desplegar modelos mayores.
- Experimentación en hardware de gama baja: con 1,0 GB de repo y un checkpoint de ~0,33 mil millones de parámetros, las variantes Q4_K_M o Q5_K_M podrían ejecutarse en CPU o en GPUs con poca VRAM, aunque no se confirma su calidad.
- Docencia y demostraciones: un modelo de este tamaño permite ilustrar el flujo completo de cuantización y despliegue en un taller sin necesidad de infraestructura GPU.
- Benchmarking de cuantizaciones: comparar perplejidad o latencia entre Q2_K, Q4_K_M y Q8_0 sobre el mismo modelo base para calibrar el compromiso tamaño/calidad.
- Archivado de artefactos: conservar las variantes GGUF como referencia de una conversión concreta, dado que el modelo base podría cambiar o retirarse.

En ningún caso se recomienda su uso en producción sin antes validar el modelo base, su licencia y su comportamiento real, ninguno de los cuales está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un checkpoint de ~0,33 mil millones de parámetros, las variantes Q4_K_M y Q5_K_M ocuparían del orden de 0,2–0,3 GB, y la f16 alrededor de 0,7 GB, aunque estas cifras son estimaciones a partir del recuento de parámetros y no están confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM podría alojar las variantes cuantizadas, pero no hay datos de rendimiento que lo confirmen.
- Cabe en GPU consumer: probablemente sí, en modelos como GTX 1650, RTX 3050 o superiores, así como en CPU, pero sin datos verificados.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base ni sobre alternativas comparables de la misma categoría, y el nombre "4B" no concuerda con el recuento real de parámetros, lo que impide establecer una comparación fiable.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar si el uso comercial está permitido.
- El recuento real de parámetros (333.514.240) no coincide con la denominación "4B" del nombre, lo que genera incertidumbre sobre qué se está desplegando realmente.
- No hay información sobre sesgos, riesgo de alucinación ni calidad del modelo base.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar su comportamiento en conversaciones multi-turno o textos largos.
- El repositorio tiene cero descargas y cero likes, sin señales de validación por parte de la comunidad.
- Al ser una cuantización, las variantes de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto al modelo base.
- No se recomienda su uso en producción sin auditar previamente el modelo original y verificar la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-ZwZ-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-4B-ZwZ
