# mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Omni-Agent-Qwen3.5-9B-Uncensored, publicada por el usuario mradermacher. El repositorio contiene unicamente los pesos cuantizados en multiples precisiones (desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS), generados mediante un proceso automatizado de conversion desde el modelo original alojado en la cuenta master-is-six. No se trata, por tanto, de un modelo entrenado por el autor del repositorio, sino de una distribucion derivada pensada para inferencia local con llama.cpp y herramientas compatibles.

La informacion publica disponible es muy limitada: la model card del repositorio solo documenta los parametros del proceso de cuantizacion (version 2, conversion desde formato HF, lista de quants generados) y no incluye descripcion del modelo base, datos de entrenamiento, licencia ni idiomas soportados. El nombre sugiere un modelo de aproximadamente 9.000 millones de parametros (prefijo "9B"), presumiblemente derivado de la familia Qwen3.5 y con un ajuste orientado a agentes y a eliminar restricciones de contenido ("uncensored"), pero ninguno de estos extremos puede confirmarse con la documentacion disponible.

El dato de parametros reportado en safetensors (456.010.480, es decir, unos 456 millones) es incompatible con la denominacion "9B" del nombre del modelo, lo que sugiere que la cifra corresponde a un subconjunto de tensores o a un artefacto del proceso de conversion, no al total real del modelo. Esta discrepancia debe tenerse en cuenta antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, sin confirmar) |
| Parametros totales | no disponible (el nombre indica 9B; safetensors reporta 456.010.480, dato inconsistente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2, output_tensor_quantised 1) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. Por la nomenclatura ("Qwen3.5-9B") cabe inferir una arquitectura transformer de la familia Qwen con aproximadamente 9.000 millones de parametros, pero la model card del repositorio GGUF no confirma ni el tipo de atencion, ni el numero de capas, ni la dimension oculta, ni si emplea mecanismos como atencion lineal o decodificacion especulativa.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del corpus, fases de ajuste supervisado, RLHF o DPO. El sufijo "Uncensored" sugiere un ajuste fino orientado a reducir rechazos o filtros de contenido, pero se desconoce la metodologia empleada y el dataset utilizado. La unica informacion tecnica verificable es la relativa a la cuantizacion: conversion desde el checkpoint original en formato Hugging Face, cuantizacion estatica de version 2 con tensores de salida cuantizados, y generacion de doce variantes de precision.

## Capacidades

- Generacion de texto: capacidad basica esperada de cualquier modelo de la familia, sin confirmacion documental.
- Razonamiento y codigo: no disponible; el nombre "Omni-Agent" sugiere orientacion a tareas de agente, pero no hay evidencia en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: presumiblemente por el nombre del modelo, sin confirmar.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: los ficheros GGUF de 4 a 6 bits permiten ejecutar el modelo con llama.cpp u Ollama en GPUs de consumo, util para prototipado sin conexion.
- Evaluacion de modelos "uncensored" en entornos controlados: investigadores que estudian el comportamiento de modelos con filtros reducidos pueden comparar las distintas cuantizaciones (Q2_K frente a Q8_0) para medir el impacto de la precision en la calidad de respuesta.
- Despliegue en CPU: las variantes Q4_K_M y Q5_K_M, con menor huella de memoria, permiten ejecucion en servidores sin GPU para tareas de generacion de texto por lotes.
- Pruebas de pipelines de agentes: si el modelo base soporta tool calling, las cuantizaciones Q6_K y Q8_0 conservan mejor la fidelidad numerica para validar flujos multi-paso antes de pasar a produccion.
- Benchmarking de cuantizacion: el repositorio ofrece doce variantes del mismo modelo, lo que facilita estudios comparativos de degradacion por precision en tareas de razonamiento y codigo.
- Uso educativo: como ejemplo practico de conversion HF a GGUF y de distribucion de cuantizaciones estaticas en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no confirmarse el tamano real del modelo. Si se asume un modelo de 9B, las cuantizaciones Q4_K_M ocuparian del orden de 5-6 GB y Q8_0 alrededor de 9-10 GB; estas cifras son estimaciones teoricas, no datos del repositorio.
- GPU recomendadas: no disponible. Para un modelo de 9B en Q4, una RTX 3060 de 12 GB o superior seria suficiente; en Q8, se requeriria una RTX 4090 (24 GB) o una A100/H100 para servicio concurrente.
- Cabe en GPU de consumo: presumiblemente si, en las cuantizaciones bajas y medias (Q2 a Q6), sujeto a confirmacion del tamano real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La ausencia de licencia, idiomas, contexto y benchmarks impide establecer una comparacion rigurosa con alternativas de la misma categoria. Como referencia cualitativa, cabria comparar con otras cuantizaciones GGUF de modelos de 8-9B (por ejemplo, de las familias Llama 3.1 8B o Qwen2.5 7B), pero no se dispone de datos del modelo base para sostener la comparacion.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse el repositorio original master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored antes de cualquier despliegue.
- El sufijo "Uncensored" implica un ajuste que reduce filtros de seguridad; el modelo puede generar contenido inapropiado, ofensivo o danino sin rechazo, lo que exige moderacion externa en produccion.
- Existe una discrepancia entre el nombre (9B) y el recuento de parametros reportado (456 millones); el tamano real del modelo no esta confirmado.
- Riesgo elevado de alucinacion en las cuantizaciones bajas (Q2_K, Q3_K_S), que degradan la coherencia y la fidelidad factual.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento adecuado en aplicaciones multilingues o con contextos largos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion (diciembre de 2026) y la denominacion "Qwen3.5" deben verificarse contra el repositorio original, ya que no se confirman en la documentacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo original: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
