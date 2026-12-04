# ghostinthekernel/Anything-2-4B-LoRA

## Resumen

Anything-2-4B-LoRA es un ajuste fino mediante LoRA del modelo p-e-w/Qwen3-4B-Instruct-2507-heretic, que a su vez deriva del Qwen3-4B-Instruct-2507 de Alibaba. Lo publica el usuario ghostinthekernel en Hugging Face bajo licencia Apache 2.0. El repositorio contiene unicamente los pesos del adaptador LoRA (0,3 GB), no el modelo fusionado completo, y esta etiquetado para su uso con transformers y text-generation-inference.

El modelo hereda la arquitectura transformer densa de Qwen3 con 4.000 millones de parametros y una ventana de contexto larga (los Qwen3 de la familia 2507 soportan 262.144 tokens nativos, aunque la model card no lo explicita). El prefijo "heretic" en el modelo base indica que este ha sido sometido a un proceso de ablacion de direcciones de rechazo para reducir el comportamiento de censura, una tecnica popularizada por p-e-w en la comunidad open source.

La relevancia de esta ficha es limitada: se trata de un adaptador sin documentacion tecnica, sin datos de entrenamiento declarados, sin benchmarks y con cero descargas en el momento de la consulta. Es util principalmente como ejemplo de flujo de trabajo LoRA con Unsloth sobre la familia Qwen3, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste LoRA sobre el modelo base |
| Parametros totales | 4.000 millones (heredados del base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen3-4B-Instruct-2507 soporta 262.144 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos del adaptador en safetensors; la cuantizacion depende del modelo base y de la fusion) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente los pesos del adaptador LoRA, no un checkpoint fusionado. El modelo base es p-e-w/Qwen3-4B-Instruct-2507-heretic, un Qwen3-4B-Instruct-2507 modificado para eliminar direcciones de activacion asociadas al rechazo de peticiones ("abliterated" o "heretic"). La arquitectura subyacente es la de Qwen3: transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y soporte nativo de modo pensamiento en las variantes Instruct.

El autor declara que el entrenamiento se realizo con Unsloth, lo que implica un ajuste LoRA de bajo rango optimizado para velocidad y memoria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el rango del adaptador, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta el objetivo del ajuste ni el dominio de los datos utilizados, por lo que no es posible evaluar que capacidades concretas se han modificado respecto al modelo base.

## Capacidades

- Generacion de texto en ingles, heredada del Qwen3-4B-Instruct-2507.
- Razonamiento multi-paso y modo pensamiento (etiquetas think) propios de la familia Qwen3 Instruct.
- Generacion de codigo y matematicas a nivel de un modelo de 4B.
- Soporte de tool calling y function calling heredado del base.
- Capacidades de agente y razonamiento encadenado segun el modelo base.
- Multilingue limitado: la model card solo declara ingles, aunque el base Qwen3 cubre mas idiomas.
- Comportamiento de rechazo reducido por la variante heretic del modelo base.

## Casos de uso

- Experimentacion con LoRA: sirve como ejemplo de adaptador entrenado con Unsloth sobre Qwen3, util para estudiar el flujo de trabajo y comparar configuraciones de ajuste.
- Investigacion sobre alineacion y censura: al partir de una variante heretic, permite estudiar como un ajuste fino adicional modifica las respuestas del modelo base en dominios sensibles.
- Prototipado rapido en local: fusionado con el base y cuantizado a 4 bits, cabe en GPUs de consumo para pruebas de generacion de texto en ingles.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base soporta tool calling, por lo que puede integrarse en asistentes de IDE tras fusionar y servir el adaptador.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un LoRA no documentado frente al modelo base en tareas estandar.
- Base para nuevos ajustes: el adaptador puede servir como punto de partida para experimentos posteriores con TRL o Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni tampoco comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA por si solo ocupa unos 0,3 GB; para inferencia hay que fusionarlo con el modelo base de 4B, lo que requiere aproximadamente 8 GB en FP16, 4-5 GB en cuantizacion de 8 bits y 2,5-3 GB en 4 bits.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para FP16; A100 o H100 para despliegues con contexto largo.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM tras fusion y cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags), vLLM, llama.cpp u Ollama tras convertir a GGUF el modelo fusionado.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Anything-2-4B-LoRA | 4B (LoRA sobre Qwen3-4B) | no disponible (base: 262.144) | Apache 2.0 | Adaptador sin documentacion ni benchmarks |
| p-e-w/Qwen3-4B-Instruct-2507-heretic | 4B | 262.144 | Apache 2.0 | Modelo base sin censura, con model card detallada |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Apache 2.0 | Modelo original de Alibaba, con benchmarks publicados |
| Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | Alternativa de tamano similar con restricciones de uso |

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describen datos de entrenamiento, hiperparametros ni objetivo del ajuste.
- Sin benchmarks: no hay evidencia de que el adaptador mejore al modelo base en ninguna tarea.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion por parte de la comunidad.
- El modelo base heretic ha reducido sus mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino sin filtros.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en tareas de conocimiento factual.
- Idioma declarado unicamente ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- La licencia Apache 2.0 se hereda del base, pero el autor no aporta garantias sobre el contenido generado.
- Para uso en produccion seria necesario fusionar el adaptador, cuantizarlo y evaluarlo de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ghostinthekernel/Anything-2-4B-LoRA
- Modelo base: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
