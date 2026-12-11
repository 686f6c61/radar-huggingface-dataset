# cbrigance/granite-4.1-8b-heretic

## Resumen

Granite-4.1-8b-heretic es una variante "abliterated" del modelo IBM Granite 4.1 de 8 mil millones de parametros, publicada por el usuario cbrigance en Hugging Face. El termino "heretic" hace referencia a la tecnica de abliteration, un procedimiento de edicion de pesos que elimina o atenua las direcciones de activacion asociadas al rechazo de contenido, de modo que el modelo responde a peticiones que el modelo original tenderia a declinar. El resultado es un fine-tuning derivado del checkpoint oficial `ibm-granite/granite-4.1-8b`, con la misma arquitectura y tokenizador, pero con el comportamiento de seguridad alterado.

El modelo conserva los 8.380.551.168 parametros del original (dato confirmado en los safetensors) y se distribuye bajo licencia Apache 2.0, aunque con la etiqueta `not-for-all-audiences` por el contenido que puede generar. Esta pensado para investigacion sobre alineamiento, estudios de robustez y experimentacion con tecnicas de edicion de pesos, no para despliegues de produccion orientados al publico general. El acceso esta restringido en Hugging Face y requiere aceptar condiciones.

La relevancia de esta ficha es acotada: se trata de un derivado de la comunidad con muy poca traccion (4 descargas, 0 likes en el momento de la consulta) y sin documentacion tecnica publicada por el autor. La mayor parte de los datos tecnicos deben atribuirse al modelo base de IBM, ya que el autor no aporta informacion adicional sobre el proceso de abliteration aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 4.1) |
| Parametros totales | 8.380.551.168 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (atribuible al modelo base; consultar la model card de IBM Granite 4.1) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en BF16/FP16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | en (segun la etiqueta del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 16,8 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | ibm-granite/granite-4.1-8b |
| Etiquetas especiales | abliterated, heretic, not-for-all-audiences |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base IBM Granite 4.1 de 8B, un transformer decoder-only denso. El autor no documenta cambios estructurales: el checkpoint mantiene el mismo numero de parametros (8.380.551.168) y el mismo tokenizador que el original, por lo que la intervencion se limita a la modificacion de pesos. La tecnica "heretic" (abliteration) consiste en identificar las direcciones de activacion que median en el comportamiento de rechazo y proyectar los pesos para eliminarlas o reducirlas, sin reentrenamiento supervisado completo.

No hay informacion publicada sobre el dataset de calibracion usado para calcular las direcciones de rechazo, el numero de capas intervenidas, la magnitud de la proyeccion ni si se aplico un fine-tuning posterior para recuperar capacidades. Tampoco se documentan datos de entrenamiento adicionales, RLHF o DPO especificos de esta variante. Cualquier afirmacion sobre el proceso de alineamiento del modelo base debe consultarse en la model card oficial de IBM Granite 4.1, no en este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Razonamiento y respuesta a instrucciones, con la salvedad de que el comportamiento de rechazo ha sido modificado.
- Generacion de codigo y matematicas en la medida en que el modelo base las soporte (no verificado en esta variante).
- Soporte de tool calling y function calling: no documentado por el autor; debe asumirse el del modelo base, sin garantia.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta variante.
- Multilingue: la etiqueta del repo indica unicamente ingles; no se confirman otros idiomas.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- Capacidad diferencial: responde a peticiones que el modelo base rechazaria, por diseno de la abliteration.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas de esta variante con las del Granite 4.1 original para estudiar que direcciones de activacion codifican el rechazo y como afecta la abliteration a la utilidad general.
- Evaluacion de robustez de filtros: usar el modelo como generador adversarial controlado para probar clasificadores de contenido y sistemas de moderacion en un entorno de laboratorio.
- Estudio de degradacion de capacidades: medir en benchmarks estandar (MMLU, GSM8K, HumanEval) cuanto rendimiento se pierde tras la edicion de pesos frente al checkpoint oficial.
- Experimentacion con tecnicas de edicion de pesos: reproducir o comparar el metodo heretic con otras aproximaciones de abliteration sobre la misma base de 8B.
- Generacion de datos sinteticos para entrenamiento de clasificadores: producir ejemplos que activen filtros de seguridad para ampliar datasets de moderacion.
- Analisis de sesgos y toxicidad: caracterizar que tipo de contenido emerge cuando se elimina la capa de rechazo, con fines academicos y de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tasas de rechazo antes y despues de la abliteration. Cualquier cifra de rendimiento del modelo base debe consultarse en la documentacion oficial de IBM Granite 4.1 y no es trasladable sin verificacion a esta variante.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits (GGUF Q4): en torno a 4,5-5 GB, cabe en GPUs consumer de 8 GB como RTX 3060 Ti, 4060 Ti o superiores.
- GPUs recomendadas: A100 40/80 GB, H100 para inferencia en BF16 a gran escala; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090/4080 para cuantizaciones de 8 bits.
- Despliegue: transformers (formato nativo), vLLM y TGI para serving en BF16/FP16, llama.cpp y Ollama tras conversion a GGUF, y cuantizaciones AWQ/GPTQ para vLLM.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion, sin datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| cbrigance/granite-4.1-8b-heretic | 8,38B | no disponible | Apache 2.0 | Gated | Abliterated, solo ingles, sin benchmarks publicados |
| ibm-granite/granite-4.1-8b | 8,38B | consultar model card oficial | Apache 2.0 | Abierto | Modelo base oficial, alineado y documentado |
| Otras variantes abliterated de 8B (p. ej. Llama 3 8B abliterated) | ~8B | variable | segun base | variable | Misma tecnica sobre otras familias; comparacion cualitativa |

La comparacion directa con el modelo base es la mas informativa: mismo tamano y licencia, pero con comportamiento de rechazo alterado y sin garantias de rendimiento. Frente a otras variantes abliterated de la comunidad, la diferencia principal es la familia base (Granite frente a Llama o Qwen), no el metodo.

## Limitaciones y advertencias

- El modelo esta disenado para eludir rechazos de seguridad; puede generar contenido danino, ofensivo o ilegal. La etiqueta `not-for-all-audiences` lo indica explicitamente.
- No es apto para despliegues de produccion orientados al publico general ni para aplicaciones donde se requiera moderacion fiable.
- La abliteration suele degradar capacidades generales (razonamiento, codigo, instrucciones); el grado de degradacion no esta medido en esta variante.
- Riesgo elevado de alucinacion y de respuestas inseguras, agravado por la ausencia de evaluaciones publicadas.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial del codigo y pesos, pero el autor no ofrece garantias y el contenido generado puede violar normativa de moderacion de plataformas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automatica.
- Traccion minima (4 descargas, 0 likes): no hay comunidad, issues ni soporte; el mantenimiento no esta garantizado.
- El checkpoint se actualizo por ultima vez el 26 de noviembre de 2026; verificar integridad y procedencia antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/granite-4.1-8b-heretic
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
