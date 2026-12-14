# AlinaGonch/llama32-3b-squad-ratio-0.10-seed-42

## Resumen

`AlinaGonch/llama32-3b-squad-ratio-0.10-seed-42` es un checkpoint de la familia Llama 3.2 de 3.000 millones de parametros, presumiblemente derivado del modelo base publicado por Meta y ajustado por la autora sobre el conjunto de datos SQuAD (Stanford Question Answering Dataset). El nombre del repositorio codifica tres decisiones de experimentacion: la base (`llama32-3b`), el dataset (`squad`), una fraccion de datos del 10 % (`ratio-0.10`) y una semilla fija (`seed-42`). Se trata, por tanto, de un artefacto de investigacion reproducible mas que de un modelo de proposito general listo para produccion.

El repositorio tiene un tamano de 0,2 GB, lo que resulta coherente con pesos en `safetensors` de un modelo de 3B cuantizado o con un subconjunto de tensores, pero no con un checkpoint completo en precision nativa (que rondaria los 6 GB en fp16). Esta discrepancia debe tenerse en cuenta antes de intentar cargarlo. La model card es la plantilla autogenerada de Hugging Face y no contiene informacion sustantiva: no se documentan hiperparametros, datos de entrenamiento, metricas ni licencia.

La relevancia de esta ficha es acotada: sirve para identificar rapidamente que el modelo no dispone de documentacion tecnica verificable y que cualquier uso en produccion requeriria una auditoria previa del contenido del repositorio y de la licencia heredada de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, inferida del nombre del repositorio) |
| Parametros totales | 3.000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la familia Llama 3.2 de 3B soporta 131.072 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la ficha de Hugging Face no la declara) |
| Formato de pesos | safetensors (unico formato listado en los tags) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm pre-normativa y activacion SwiGLU, con un tokenizador de 128.256 entradas. Esta descripcion se infiere del identificador del modelo, no de documentacion aportada por la autora, que no incluye ninguna seccion tecnica completada.

Respecto al ajuste, el nombre del repositorio sugiere un fine-tuning supervisado sobre SQuAD con un 10 % del dataset y semilla 42. No se especifican el numero de pasos, la tasa de aprendizaje, el regimen de precision, la composicion exacta del subconjunto ni si se aplicaron tecnicas de preferencia (RLHF/DPO). La etiqueta `arxiv:1910.09700` corresponde al articulo de Lacoste et al. sobre estimacion de emisiones de carbono, citado en la plantilla de la model card, y no a un paper del modelo; no debe interpretarse como referencia metodologica del entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B.
- Respuesta a preguntas extractivas y generativas, objetivo declarado por el nombre del repositorio (SQuAD).
- Razonamiento basico y tareas de comprension lectora de complejidad media.
- Generacion de codigo y matematicas elementales, en la medida en que el ajuste sobre SQuAD no haya degradado las capacidades originales (no verificado).
- Soporte de tool calling y function calling: no disponible para este checkpoint concreto; el modelo base Llama 3.2 lo soporta, pero el fine-tuning puede haberlo alterado.
- Modo thinking, vision y audio: no disponibles.
- Capacidades multilingues: no documentadas; el modelo base cubre ocho idiomas oficiales, pero no hay confirmacion de que se conserven tras el ajuste.

## Casos de uso

- Evaluacion de olvido catastrofico en fine-tuning: el checkpoint permite medir cuanto se degradan las capacidades generales del modelo base tras ajustar sobre un subconjunto pequeno de SQuAD, comparando antes y despues en un conjunto de tareas heterogeneo.
- Reproducibilidad de experimentos academicos: la semilla fija (42) y el ratio explicito (0,10) permiten replicar el protocolo y compararlo con otras semillas o fracciones de datos en estudios de scaling de datos de ajuste.
- Linea base para question answering extractivo: util como referencia de baja cota en la evaluacion de sistemas de QA sobre SQuAD, especialmente en entornos con recursos de computo limitados.
- Prototipado de pipelines de RAG: sirve para validar la fontaneria de recuperacion y generacion antes de sustituir el generador por un modelo mayor, dado su bajo coste de inferencia.
- Docencia y formacion: ejemplo didactico de como se estructura un repositorio de fine-tuning en Hugging Face y de por que una model card incompleta impide la reutilizacion responsable.
- Pruebas de integracion con `transformers`: al ser un checkpoint compatible con la libreria, permite verificar el pipeline de carga, tokenizacion y generacion en entornos de CI sin coste elevado de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion completada, no se reportan metricas sobre SQuAD (EM/F1) ni sobre conjuntos generales como MMLU o GSM8K, y no existe comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en fp16 para 3B parametros; en torno a 2,5-3 GB con cuantizacion de 4 bits (estimacion teorica, no verificada para este checkpoint).
- GPU recomendadas: A100 40 GB o H100 para evaluacion por lotes; L4, A10G o RTX 4090 para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (unica libreria declarada), con posibilidad de conversion a vLLM, TGI o llama.cpp/Ollama, aunque esta ultima requiere generar el GGUF a partir de los pesos, ya que el repositorio solo contiene `safetensors`.
- Latencia y throughput: no disponibles. El tamano del repositorio (0,2 GB) impide confirmar que los pesos esten completos, por lo que las estimaciones de rendimiento serian especulativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AlinaGonch/llama32-3b-squad-ratio-0.10-seed-42` | 3B (inferido) | no disponible | no disponible | Hugging Face, 0 descargas |
| `meta-llama/Llama-3.2-3B` | 3B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, ampliamente utilizado |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, con ajuste por instrucciones |
| `Qwen/Qwen2.5-3B` | 3B | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparacion se limita a parametros y contexto porque no hay metricas publicadas de este checkpoint. Frente al modelo base, la diferencia practica es el ajuste sobre SQuAD y la ausencia de documentacion; frente a Qwen2.5-3B, la licencia de este ultimo es mas permisiva para uso comercial, aunque la licencia de Llama 3.2 permite uso comercial con restricciones de atribucion y de usuarios mensuales.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no contiene informacion sobre datos, hiperparametros, evaluacion ni limitaciones; no es posible auditar el proceso de entrenamiento.
- La licencia no esta declarada en el repositorio. Si el checkpoint deriva de Llama 3.2, hereda la Llama 3.2 Community License, que impone obligaciones de atribucion y restricciones adicionales; usarlo comercialmente sin confirmar la licencia es un riesgo legal.
- El tamano del repositorio (0,2 GB) es incompatible con un checkpoint completo de 3B en fp16, lo que sugiere pesos incompletos, cuantizados o un fallo de subida. Debe verificarse la integridad antes de cualquier uso.
- El ajuste sobre un 10 % de SQuAD puede inducir sobreajuste al formato extractivo y degradar la generacion abierta, el razonamiento y el soporte multilingue del modelo base; no hay evaluacion que lo descarte.
- Riesgo de alucinacion: no cuantificado para este checkpoint; el ajuste sobre QA extractivo no elimina la tendencia a inventar respuestas cuando la informacion no esta en el contexto.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- No se debe asumir soporte de tool calling, agentes o contexto largo solo por pertenecer a la familia Llama 3.2; estas capacidades deben verificarse empiricamente.
- Fecha de creacion declarada como 2026-08-27, posterior a la fecha de esta ficha; conviene contrastar los metadatos del repositorio antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlinaGonch/llama32-3b-squad-ratio-0.10-seed-42
- Modelo base de referencia: https://huggingface.co/meta-llama/Llama-3.2-3B
- Version ajustada por instrucciones: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Articulo citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Documentacion de `transformers`: https://huggingface.co/docs/transformers
