# mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF

## Resumen

AEON4-35B-A3B-LIBERATED-BF16-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base AEON4-35B-A3B-LIBERATED-BF16, publicado por la organizacion AEON-7. No se trata de un modelo entrenado desde cero por mradermacher, sino de una conversion a formatos cuantizados pensados para su ejecucion en llama.cpp y entornos compatibles con GGUF.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (patron "35B-A3B"), aunque esta inferencia procede unicamente de la nomenclatura y no esta confirmada por la model card, que no aporta informacion tecnica sobre arquitectura, datos de entrenamiento ni licencia.

La relevancia de este repositorio radica en que ofrece una bateria amplia de niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de x-f16 e IQ4_XS) para un modelo de gran tamano nominal, lo que facilita su despliegue en hardware con VRAM limitada. El repositorio ocupa 1,5 GB, un dato que no es coherente con un modelo de 35.000 millones de parametros en BF16 y que sugiere que el contenido real puede ser parcial o que el tamano declarado no refleja los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura sugiere MoE) |
| Parametros totales | No disponible (la nomenclatura indica 35B, sin verificar) |
| Parametros activos | No disponible (la nomenclatura indica A3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura del modelo base. Los metadatos de la conversion indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los archivos se generaron a partir de pesos en formato Hugging Face mediante una herramienta de cuantizacion tipo llama.cpp.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El sufijo "LIBERATED" en el nombre del modelo base es habitual en modelos derivados de otros mediante ajuste fino o eliminacion de restricciones, pero no se documenta el proceso en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos con VRAM limitada: las cuantizaciones Q2_K a Q4_K permiten cargar el modelo en GPUs de consumo o incluso en CPU mediante llama.cpp, aunque el rendimiento real depende del tamano efectivo de los pesos, que no esta confirmado.
- Despliegue en servidores sin GPU: los formatos GGUF de baja cuantizacion son compatibles con llama.cpp en CPU, lo que facilita prototipos y pruebas en entornos sin acelerador.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre una misma base.
- Integracion en aplicaciones de escritorio: herramientas como Ollama o LM Studio consumen archivos GGUF directamente, lo que simplifica la distribucion de un asistente local.
- Investigacion sobre modelos derivados: el modelo base pertenece a la categoria "LIBERATED", por lo que puede interesar a investigadores que estudian el efecto de ajustes finos sobre modelos existentes.
- Pipelines de generacion de texto por lotes en entornos con recursos acotados: las variantes Q4_K_M o Q5_K_M ofrecen un equilibrio habitual entre calidad y consumo de memoria en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (1,5 GB) no permite estimar la VRAM necesaria para un modelo de 35.000 millones de parametros, ya que en Q4_K_M un modelo de ese tamano suele superar los 18-20 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real de los pesos.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables en la misma categoria.

## Limitaciones y advertencias

- La model card no documenta licencia, idiomas, arquitectura ni datos de entrenamiento, lo que impide evaluar su idoneidad para uso comercial.
- El nombre "LIBERATED" sugiere que el modelo base puede derivar de otro modelo con restricciones de uso; conviene verificar la licencia del modelo original antes de desplegarlo.
- El tamano del repositorio (1,5 GB) es incoherente con un modelo de 35.000 millones de parametros en BF16, lo que puede indicar pesos incompletos, shards ausentes o un error en los metadatos.
- No hay evidencia de evaluaciones de calidad, sesgos o tasas de alucinacion.
- El modelo no tiene descargas ni likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- Las cuantizaciones de muy baja precision (Q2_K, Q3_K_S) suelen degradar de forma notable la calidad en modelos grandes; se recomienda Q4_K_M o superior si el hardware lo permite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF
- Modelo base: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
