# mradermacher/CTRL-26B-A3B-i1-GGUF

## Resumen

CTRL-26B-A3B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base expedient-ai/CTRL-26B-A3B. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parametros totales y unos 3 mil millones activos por token, aunque esta informacion no se confirma en la documentacion disponible del repositorio. El repositorio es un artefacto de cuantizacion: no contiene el modelo original, sino conversiones a distintos niveles de precision para su uso con llama.cpp y herramientas compatibles.

La relevancia de este repositorio es practica: permite ejecutar un modelo de gran tamano en hardware modesto mediante cuantizacion. El autor ha generado un conjunto amplio de variantes (desde IQ1_S hasta Q6_K), lo que facilita el ajuste entre calidad y consumo de memoria. No obstante, la informacion publica es muy limitada: no se declara licencia, idiomas, pipeline ni resultados de evaluacion, y el propio repositorio tiene un tamano de 0,1 GB, lo que sugiere que las cuantizaciones de mayor tamano podrian no estar completas o que el modelo base es mas pequeno de lo que el nombre indica.

El dato de parametros totales registrado en safetensors (22.657.976) es llamativamente bajo frente a los 26B que sugiere el nombre, por lo que debe interpretarse con cautela: podria tratarse de un error de metadatos o de un modelo base con una convencion de nombres distinta a la esperada. Se recomienda verificar el repositorio original antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 22.657.976 segun safetensors; el nombre indica 26B (dato contradictorio) |
| Parametros activos | no disponible (el nombre sugiere 3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre CTRL-26B-A3B sigue la convencion habitual de los modelos de mezcla de expertos, donde "26B" indicaria parametros totales y "A3B" parametros activos por token, pero no hay confirmacion en la model card. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: el autor indica que se trata de cuantizaciones con imatrix y pesos ponderados ("weighted/imatrix quants"), generadas con quantize_version 2 y convert_type hf. La etiqueta "nicoboss" aparece en los metadatos, lo que podria referirse a la herramienta o al pipeline de conversion empleado. No se documenta ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de lenguaje, aunque no se detalla en la documentacion.
- Razonamiento y codigo: no disponible.
- Matematicas: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

No se han publicado descripciones de capacidades en la informacion disponible; las anteriores son inferencias genericas y no deben tomarse como confirmadas.

## Casos de uso

- Despliegue local en hardware de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de gama alta o incluso en CPU con suficiente RAM, algo inviable con el modelo en precision completa.
- Experimentacion e investigacion: los multiples niveles de cuantizacion (de IQ1_S a Q6_K) permiten estudiar la degradacion de calidad segun la precision, util para trabajos sobre compresion de modelos.
- Prototipado rapido en entornos sin GPU: las variantes de baja precision (Q2_K, IQ2_M) reducen el requisito de memoria y facilitan pruebas iniciales en portatiles.
- Integracion en pipelines con llama.cpp: el formato GGUF es compatible con servidores de inferencia ligeros, lo que permite montar endpoints de prueba sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: util para medir perplejidad y calidad entre variantes antes de elegir una para produccion.
- Fine-tuning o destilacion sobre el modelo base: el repositorio original (expedient-ai/CTRL-26B-A3B) seria el punto de partida adecuado, no estas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el numero real de parametros es contradictorio. Como referencia orientativa para un modelo de 26B en MoE con 3B activos: Q4_K_M requeriria del orden de 16-18 GB, IQ2_M en torno a 9-10 GB y Q6_K cerca de 22-24 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: no disponible. Para un modelo de este tamano, serian razonables una RTX 4090 (24 GB) para cuantizaciones Q4-Q5, o A100/H100 para precisiones mayores.
- Cabe en GPU de consumo: probablemente si en cuantizaciones bajas (Q2-Q3) en GPUs de 8-12 GB, y en Q4 en GPUs de 16-24 GB, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial; es imprescindible consultar la licencia del modelo base (expedient-ai/CTRL-26B-A3B) antes de cualquier despliegue.
- Contradiccion en el numero de parametros: los metadatos de safetensors indican 22,6 millones, mientras que el nombre sugiere 26 mil millones. Esto puede indicar un error de publicacion o un modelo distinto al esperado.
- Repositorio de solo 0,1 GB: inusualmente pequeno para cuantizaciones de un modelo de 26B, lo que sugiere que las variantes podrian estar incompletas o que el modelo base es mucho menor.
- Sin benchmarks ni evaluaciones: no hay evidencia publica de calidad, por lo que no se recomienda su uso en produccion sin validacion propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado para este modelo.
- Sesgos: desconocidos, al no documentarse los datos de entrenamiento.
- Idiomas: no declarados; el rendimiento fuera del ingles (o del idioma de entrenamiento) es incierto.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS) degradan notablemente la calidad y no deberian usarse en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/CTRL-26B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B
