# electroglyph/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario electroglyph. Se trata de una conversion a llama.cpp de los pesos originales de nokeepai/Qwen4-35B-A3B-Unbound, un modelo de arquitectura MoE (mezcla de expertos) con 35.037.607.040 parametros totales y 3.000 millones de parametros activos por token, segun la nomenclatura A3B. El modelo base pertenece a la familia Qwen4 y esta distribuido bajo licencia Apache 2.0.

La relevancia de esta publicacion es fundamentalmente practica: ofrece los pesos en cuantizaciones de 4 y 3 bits (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL) generadas con las recetas de cuantizacion por tensor de Unsloth y una matriz de importancia (imatrix), lo que permite ejecutar un modelo de 35.000 millones de parametros en hardware mas modesto que el requerido por los pesos completos. El repositorio ocupa 84,3 GB, aunque cada archivo individual es mucho menor.

Un detalle tecnico critico es que estos GGUF contienen unicamente el backbone linguistico: la inferencia requiere una tabla engram separada, descargada aparte del directorio de Unsloth, y un build de llama.cpp con soporte para Qwen4 y la opcion `--ple`. Sin esa tabla, el modelo no es funcional. La model card no proporciona informacion sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4; tag `qwen4_moe` |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_XL (recetas Unsloth con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE): de los 35.037.607.040 parametros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. El tag `qwen4_moe` confirma la familia arquitectonica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio de cuantizacion no incluye esos datos.

La innovacion tecnica destacable de esta publicacion concreta es el proceso de cuantizacion: se emplean las recetas por tensor de Unsloth junto con una matriz de importancia (imatrix), que pondera la cuantizacion segun la relevancia de cada peso para preservar la calidad en bits bajos. Ademas, el modelo requiere un mecanismo auxiliar denominado engram, una tabla externa que debe cargarse junto al backbone mediante la opcion `--ple` de llama.cpp. Este diseno separa el backbone linguistico de la tabla engram, lo que condiciona tanto el despliegue como la gestion de artefactos.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo thinking: no confirmado en la informacion disponible.
- Vision o audio: no disponible; los tags no indican modalidad adicional.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia estandar.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones IQ4 o Q3, el modelo puede ejecutarse en GPUs de consumo alto o en configuraciones multi-GPU, permitiendo experimentar con un MoE de 35.000 millones de parametros sin infraestructura de centro de datos.
- Prototipado de asistentes conversacionales: el tag `conversational` y la naturaleza MoE lo hacen adecuado para construir chatbots multi-turno en entornos de desarrollo donde se prioriza la latencia por token activado.
- Evaluacion comparativa de cuantizaciones: al ofrecer cuatro niveles (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL), permite medir el impacto de la precision en la calidad de salida sobre una misma base.
- Investigacion sobre arquitecturas MoE: util para estudiar el comportamiento de un modelo con 3.000 millones de parametros activos frente a modelos densos de tamano comparable.
- Integracion en pipelines con llama.cpp: el formato GGUF y `llama-server` permiten exponer el modelo como API compatible con endpoints en herramientas internas.
- Generacion de codigo en entornos controlados: si se confirman las capacidades de la familia Qwen4, podria integrarse en asistentes de programacion autoalojados, aunque esto no esta verificado en la informacion disponible.
- Fine-tuning y experimentation: la licencia Apache 2.0 facilita su uso como base para ajustes posteriores en proyectos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 84,3 GB, pero cada archivo GGUF individual es sustancialmente menor. Las cuantizaciones IQ4 y Q3 reducen el peso del backbone, aunque debe sumarse la tabla engram (en el ejemplo, Q8_0).
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo, se requieren GPUs con VRAM alta o configuraciones multi-GPU; una RTX 4090 de 24 GB probablemente no sea suficiente para el modelo completo, aunque no hay confirmacion.
- Cabe en GPU de consumo: no confirmado; depende de la cuantizacion y de si se usa offloading parcial.
- Opciones de despliegue: llama.cpp (obligatorio, con soporte Qwen4 y `--ple`), `llama-server`; el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este) | 35.037.607.040 | 3.000 M | no disponible | Apache 2.0 | GGUF |
| nokeepai/Qwen4-35B-A3B-Unbound | 35.037.607.040 | 3.000 M | no disponible | Apache 2.0 | safetensors (base) |
| unsloth/Qwen4-35B-A3B-GGUF | 35.037.607.040 | 3.000 M | no disponible | Apache 2.0 | GGUF (incluye engram) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de otras familias.

## Limitaciones y advertencias

- Dependencia de artefacto externo: el GGUF no es autocontenido; requiere descargar una tabla engram separada y un build de llama.cpp con soporte Qwen4 y `--ple`. Sin ella, la inferencia falla.
- Sin benchmarks publicados: no hay evidencia verificable de calidad en tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Idiomas no declarados: se desconoce el soporte multilingue real y el comportamiento en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones especificas en la informacion disponible.
- Sesgos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad de los pesos convertidos.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- Contexto desconocido: no se puede planificar el uso en escenarios de contexto largo sin confirmar la ventana real del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Directorio de engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Repositorio GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
