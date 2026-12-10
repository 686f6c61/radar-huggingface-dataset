# johnnyasantoss/inkling-2-mini-uncensored-stq-3bpw

## Resumen

Inkling 2 Mini Uncensored STQ 3BPW es un artefacto de pesos publicado en Hugging Face por el usuario johnnyasantoss bajo licencia Apache 2.0. Por el nombre se deduce que se trata de una variante "uncensored" (sin los ajustes de alineamiento habituales) de un modelo base denominado "Inkling 2 Mini", cuantizado a 3 bits por peso mediante la técnica STQ (probablemente una variante de cuantización estática o "static quantization"). El sufijo "mini" sugiere un modelo de tamaño reducido dentro de una familia mayor.

La información disponible es extremadamente escasa: la model card únicamente contiene la declaración de licencia, sin descripción del modelo base, arquitectura, datos de entrenamiento ni resultados de evaluación. El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica que se trata de una publicación reciente y sin validación por parte de la comunidad. La fecha de creación y actualización es la misma (2026-12-09), sin revisiones posteriores.

Dado que no se especifica el modelo original sobre el que se ha aplicado la cuantización, ni el proceso de "uncensoring", ni los detalles técnicos de STQ, esta ficha debe interpretarse como una descripción del artefacto disponible y no como una evaluación de sus capacidades reales. Se recomienda precaución antes de utilizarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el sufijo "mini" sugiere un modelo pequeño, pero no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits por peso (STQ), segun el nombre del repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (presumiblemente safetensors o GGUF, pero no se confirma) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base "Inkling 2 Mini". El nombre no corresponde a ninguna familia de modelos ampliamente conocida (Llama, Mistral, Qwen, Gemma, Phi, etc.), por lo que no es posible inferir si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización STQ a 3 bits por peso no está descrito en la model card. La etiqueta "uncensored" indica que el autor ha eliminado o revertido el alineamiento de seguridad del modelo original, pero no se especifica la metodología (abliteration, fine-tuning con datos sin filtrar, merging de capas, etc.). Sin esta información, no es posible evaluar la fidelidad de la cuantización ni el impacto del proceso de "uncensoring" sobre el rendimiento.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por el nombre, se presume generación de texto, pero no se confirma.
- No se indica soporte de tool calling, function calling ni razonamiento multi-paso.
- No se indica soporte multilingüe ni modo de razonamiento (thinking mode).
- No se indica soporte de visión, audio ni otras modalidades.
- La etiqueta "uncensored" sugiere que el modelo no aplica filtros de seguridad, pero esto no constituye una capacidad técnica verificable.

## Casos de uso

Dada la ausencia de documentación técnica, los casos de uso solo pueden plantearse de forma hipotética y condicionada a una validación previa:

- Experimentación con cuantización a 3 bits: el artefacto puede servir para estudiar el impacto de STQ a 3 bpw sobre la calidad de generación, comparando con el modelo base sin cuantizar.
- Investigación sobre alineamiento y seguridad: un modelo "uncensored" permite estudiar el comportamiento de modelos sin filtros, siempre en entornos controlados y con las salvaguardas adecuadas.
- Despliegue en hardware muy limitado: si el modelo base es pequeño, la cuantización a 3 bits podría permitir inferencia en GPUs de gama baja o incluso en CPU, aunque no se confirman requisitos.
- Pruebas de robustez y red teaming: útil para evaluar la eficacia de clasificadores de seguridad externos frente a modelos sin alineamiento.
- Prototipado rápido en local: si el formato de pesos es compatible con llama.cpp u Ollama, podría usarse para prototipos sin conexión.
- Benchmarking de técnicas de cuantización: comparar STQ 3 bpw con otras técnicas (GPTQ, AWQ, GGUF Q3_K) sobre el mismo modelo base.

En todos los casos, la falta de documentación y de validación por la comunidad exige pruebas propias antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el número de parámetros del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependería del tamaño del modelo base y del formato de pesos.
- Opciones de despliegue: no documentadas; si los pesos están en formato GGUF, sería compatible con llama.cpp y Ollama, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable sin conocer el modelo base. A modo orientativo, cualquier comparación requeriría identificar primero la familia de origen:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini Uncensored STQ 3BPW | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de 3 bpw de familias conocidas (p. ej. Llama 3.2 1B/3B, Qwen2.5 1.5B/3B, Gemma 2 2B) | 1-3B | 8K-128K | licencias variables | Hugging Face |

La comparación real no está disponible.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se puede verificar arquitectura, tamaño, contexto ni proceso de entrenamiento.
- El proceso de "uncensoring" elimina los filtros de seguridad, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones orientadas al público sin salvaguardas externas.
- Riesgo elevado de alucinación no cuantificado, agravado por la cuantización a 3 bits, que suele degradar la coherencia en modelos pequeños.
- La cuantización a 3 bpw puede producir pérdida de calidad significativa frente al modelo original; no se aportan métricas de degradación.
- Cero descargas y cero likes: sin validación por parte de la comunidad, lo que aumenta el riesgo de artefactos defectuosos o mal etiquetados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre la legalidad del proceso de "uncensoring".
- No se especifican idiomas soportados; el rendimiento en castellano es desconocido.
- La fecha de creación (2026) y la falta de actualizaciones sugieren un proyecto sin mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnnyasantoss/inkling-2-mini-uncensored-stq-3bpw
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
