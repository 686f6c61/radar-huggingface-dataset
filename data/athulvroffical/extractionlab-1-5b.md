# athulvroffical/ExtractionLab-1.5B

## Resumen

ExtractionLab-1.5B es un repositorio experimental publicado por el usuario athulvroffical en Hugging Face, enmarcado dentro de un proyecto denominado ExtractionLab, orientado a la extraccion de informacion estructurada y a la evaluacion comparativa (benchmarking) de inferencia. Segun la propia model card, no se trata de un modelo entrenado desde cero ni de un fine-tuning nuevo: en su fase 1 el repositorio evalua el modelo base sin modificaciones, Qwen/Qwen2.5-1.5B-Instruct de Alibaba Qwen.

El interes practico del repositorio es, por tanto, el de un banco de pruebas reproducible para tareas de extraccion estructurada (JSON, campos tabulares, entidades) sobre un modelo pequeno de 1,5 mil millones de parametros, con licencia Apache 2.0 y pesos derivados de la familia Qwen2.5. La arquitectura, el contexto y las capacidades tecnicas corresponden a las del modelo base, no a una variante propia.

La relevancia actual es limitada: el repositorio no registra descargas ni interacciones, no incluye resultados de benchmarks en la informacion disponible y su model card es minima. Debe considerarse material de referencia experimental, no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no se detalla en la model card) |
| Parametros totales | 1,5 mil millones (aproximado, segun el nombre y el modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe arquitectura ni proceso de entrenamiento propios. Indica explicitamente que el repositorio es experimental y que la fase 1 evalua el modelo base sin modificaciones, Qwen2.5-1.5B-Instruct. Por tanto, la arquitectura subyacente es la de un transformer decoder-only de la familia Qwen2.5, con el post-entrenamiento de instrucciones ya aplicado por el autor original.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). Cualquier afirmacion sobre el entrenamiento del modelo base debe consultarse en la model card oficial de Qwen/Qwen2.5-1.5B-Instruct, no en este repositorio.

## Capacidades

- Generacion de texto e instrucciones: heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Extraccion de informacion estructurada: eje declarado del proyecto ExtractionLab (campos, JSON, entidades), aunque sin resultados publicados en la informacion disponible.
- Evaluacion comparativa de inferencia: el repositorio se presenta como banco de pruebas de benchmarking.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos estructurados de documentos: usar el modelo para convertir texto libre (facturas, correos, formularios) en JSON con un esquema fijo, aprovechando su tamano reducido para despliegues de bajo coste.
- Prototipado rapido de pipelines de extraccion: servir como baseline de referencia antes de evaluar modelos mayores, dentro del propio marco ExtractionLab.
- Benchmarking de inferencia en hardware modesto: medir latencia y throughput en GPUs de consumo con un modelo de 1,5B y comparar configuraciones de servido.
- Clasificacion y etiquetado de texto a pequena escala: tareas de categorizacion con salida estructurada en entornos con recursos limitados.
- Educacion e investigacion: estudiar el comportamiento de un modelo pequeno ajustado a instrucciones en tareas de extraccion, sin coste de licencia.
- Componente auxiliar en pipelines mayores: preprocesado o normalizacion de datos antes de pasar la informacion a un modelo de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,5B en precision completa (FP16) se situaria en torno a 3-4 GB de pesos, y menos con cuantizacion de 8 o 4 bits, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamano, un modelo de 1,5B es candidato a ejecutarse en GPUs de consumo, pero no hay validacion publicada en este repositorio.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExtractionLab-1.5B | 1,5B (aprox.) | no disponible | Apache 2.0 | Hugging Face, experimental |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Apache 2.0 | Hugging Face, modelo base oficial |
| Alternativas de 1-2B para extraccion estructurada | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentable con la informacion disponible es frente a su propio modelo base, Qwen2.5-1.5B-Instruct, del que no se diferencia en pesos segun la model card (fase 1 sin modificaciones). No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- No es un modelo nuevo: la fase 1 evalua el modelo base sin cambios, por lo que no aporta mejoras de calidad respecto a Qwen2.5-1.5B-Instruct.
- Ausencia total de resultados de benchmarks: no hay evidencia publicada del rendimiento en tareas de extraccion estructurada.
- Model card minima: faltan datos de contexto, idiomas, cuantizacion y formato de pesos, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; en extraccion estructurada puede generar campos inventados o JSON invalido si no se valida la salida.
- Sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Limitaciones de contexto e idioma: no disponibles; conviene consultar la model card de Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio es experimental.
- Sin traccion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/athulvroffical/ExtractionLab-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
