# mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Qwen4-35B-A3B-Uncensored-Heretic-v3, publicado por OS-Software. Se trata de un derivado "uncensored" y "heretic" de la familia Qwen4, una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token, segun indica el nombre del modelo.

El repositorio contiene unicamente pesos cuantizados en formato GGUF, pensados para inferencia local con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.). No incluye pesos en precision completa ni safetensors del modelo original. El objetivo de este tipo de publicaciones es facilitar el despliegue del modelo en hardware de consumo mediante cuantizaciones de 1 a 6 bits.

La relevancia de esta ficha es limitada: el repositorio no aporta model card descriptiva, no declara licencia, idiomas ni pipeline, y no cuenta con descargas ni interacciones en el momento de la consulta. Ademas, el nombre "Qwen4" no corresponde a ninguna generacion publicada oficialmente por Alibaba Qwen en la informacion disponible, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun nomenclatura A3B del nombre; no confirmada en la model card |
| Parametros totales | 56.376.690.560 (dato real de safetensors del repo base) |
| Parametros activos | aproximadamente 3 mil millones (inferido del sufijo A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible proviene de los metadatos del repositorio: se trata de cuantizaciones ponderadas con imatrix (importance matrix) de un modelo base alojado en OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3. El sufijo "i1" indica el uso de una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision, una practica habitual en el ecosistema GGUF.

No se dispone de informacion sobre la arquitectura exacta (numero de capas, dimension del modelo, numero de expertos, mecanismo de atencion), el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o fine-tuning de alineacion. El calificativo "Heretic" sugiere un proceso de ablacion o desalineacion deliberada de las capas de rechazo, pero no se documenta el metodo. Tampoco se especifica el contexto nativo del modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere uso mediante APIs de inferencia.
- Capacidad de razonamiento, codigo y matematicas: no confirmada en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 24-48 GB de VRAM o RAM unificada, aunque el tamano real de 56.000 millones de parametros totales exige memoria considerable incluso con cuantizacion agresiva.
- Experimentacion con modelos desalineados o sin censura: investigadores interesados en estudiar el comportamiento de modelos con capas de rechazo ablacionadas pueden usar estas cuantizaciones para pruebas controladas en entornos aislados.
- Prototipado de chatbots conversacionales offline: la etiqueta "conversational" y el formato GGUF permiten integrar el modelo en aplicaciones de escritorio sin conexion mediante bindings de llama.cpp.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes (desde IQ1_S hasta Q6_K), lo que facilita estudios de degradacion de calidad frente a tamano en un mismo modelo.
- Investigacion sobre sesgos y seguridad: al tratarse de un modelo "uncensored", puede emplearse como caso de estudio en auditorias de alineacion y evaluaciones de seguridad de LLM.
- Pruebas de inferencia en CPU: las variantes de 2 y 3 bits permiten ejecutar el modelo en servidores sin GPU, con latencia alta pero funcional para tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repo (89,3 GB para el conjunto de todas las cuantizaciones), una cuantizacion Q4_K_M de un modelo de 56.000 millones de parametros suele ocupar del orden de 30-35 GB, y las variantes de 2 bits alrededor de 15-20 GB; estos valores son estimaciones, no datos del autor.
- GPU recomendadas: no disponibles. Por tamano, serian necesarias GPU con 24 GB o mas (RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100) para las cuantizaciones de 4 bits o superiores.
- Cabe en GPU de consumo: parcialmente; las cuantizaciones de 2-3 bits podrian caber en GPU de 16-24 GB, con posible offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion verificable sobre modelos comparables de la misma familia o categoria en la documentacion proporcionada, y el nombre "Qwen4" no corresponde a una generacion oficial confirmada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base en OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3.
- El calificativo "uncensored" y "Heretic" implica que las capas de rechazo han sido probablemente eliminadas o reducidas, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion sin filtros externos.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la ausencia de documentacion sobre entrenamiento y evaluacion.
- No hay informacion sobre idiomas soportados ni sobre la longitud de contexto, lo que impide garantizar un rendimiento adecuado en castellano o en contextos largos.
- El modelo no cuenta con descargas ni validacion de la comunidad en el momento de la consulta (0 descargas, 0 likes), lo que reduce la confianza en su calidad y reproducibilidad.
- El nombre "Qwen4" no coincide con ninguna generacion publicada oficialmente por Alibaba Qwen segun la informacion disponible; existe riesgo de que se trate de un modelo renombrado o de una creacion no oficial.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; no se recomiendan para tareas que requieran rigor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Heretic-v3-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
