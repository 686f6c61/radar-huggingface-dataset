# electroglyph/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una publicacion de pesos cuantizados en formato GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored, una variante "uncensored" (sin los filtros de alineamiento habituales) de la familia Qwen4 de Alibaba. El modelo emplea una arquitectura Mixture of Experts con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que permite un coste de inferencia por token muy inferior al de un denso de su mismo tamano. Esta publicacion concreta la firma electroglyph, un tercero, y redistribuye los pesos bajo licencia Apache 2.0.

La relevancia practica de esta ficha esta en el formato: se ofrecen cuatro cuantizaciones GGUF generadas con las recetas de cuantizacion por tensor e importance matrix de Unsloth (UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL y UD-Q4_K_XL), pensadas para ejecucion con llama.cpp. Un detalle critico es que los ficheros contienen unicamente el backbone linguistico: la inferencia exige descargar por separado una "engram table" compatible (el autor remite al directorio de Unsloth) y usar un build de llama.cpp con soporte para Qwen4 y para el flag `--ple`. Sin esa tabla adicional, el modelo no funciona.

El modelo esta pensado para desarrolladores que quieren desplegar un MoE de 35B en hardware modesto mediante cuantizacion agresiva, y para quienes necesitan un modelo conversacional sin rechazos por politicas de contenido. No obstante, la informacion publicada es muy escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (deducido del sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_XL (recetas Unsloth con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere engram table separada en GGUF |

## Arquitectura y entrenamiento

La unica informacion tecnica disponible es el tag `qwen4_moe` y el nombre del modelo, que confirman una arquitectura Mixture of Experts con 35B de parametros totales y aproximadamente 3B activos. Se desconoce el numero de expertos, el numero de expertos activados por token, la dimension del modelo, el numero de capas, el tipo de atencion y la funcion de activacion. Tambien se desconoce la longitud de contexto nativa.

El elemento diferenciador de esta publicacion es el uso de "engram tables" como componente separado del backbone: los ficheros GGUF distribuidos aqui contienen solo el cuerpo linguistico y necesitan una tabla de engramas compatible cargada mediante el flag `--ple` de llama.cpp. El autor remite a la tabla Q8_0 de Unsloth como ejemplo funcional. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni sobre si se aplicaron fases de RLHF, DPO u otro tipo de alineamiento. La etiqueta "uncensored" sugiere que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo Qwen4 original, pero no se documenta el metodo.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no documentadas explicitamente en esta publicacion.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante APIs compatibles con el esquema de endpoints habitual.
- Ejecucion local con llama.cpp y llama-server.
- Capacidad de operar sin filtros de rechazo por contenido (variante uncensored).
- Soporte de tool calling, agentes, vision o audio: no disponible (no documentado).
- Capacidades multilingues: no disponible (no se lista ningun idioma).

## Casos de uso

- Despliegue local de un MoE de 35B en una sola GPU de consumo: gracias a las cuantizaciones UD-IQ4_XS y UD-Q3_K_XL, el modelo puede cargarse con llama.cpp en GPUs de 24 GB o incluso menos, manteniendo el coste por token de un modelo de ~3B activos.
- Servicio conversacional autoalojado: con `llama-server` y los flags documentados (`-ngl 999` y `--ple`), se puede exponer un endpoint compatible con clientes OpenAI para un chatbot interno sin dependencia de la nube.
- Experimentacion con alineamiento y seguridad: al ser una variante uncensored, sirve para estudiar el comportamiento del modelo sin filtros, comparar respuestas frente al Qwen4 original y evaluar tecnicas de red-teaming en un entorno controlado.
- Investigacion sobre arquitecturas MoE: permite medir el rendimiento real de un MoE de 35B/3B activos en hardware asequible y comparar el throughput frente a densos de tamano similar.
- Generacion de codigo en pipelines locales: integrable en flujos de CI/CD o asistentes de IDE autoalojados donde la latencia y el coste por token importan, aunque la calidad en codigo no esta verificada con benchmarks.
- Prototipado de agentes y automatizaciones: el tag `endpoints_compatible` facilita conectarlo a frameworks de agentes que consumen APIs estilo OpenAI, siempre que se valide el soporte real de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B en Q4 ronda los 18-22 GB de pesos; en Q3, aproximadamente 14-17 GB. Estas cifras son estimaciones, no datos del autor.
- La engram table adicional (ejemplo Q8_0 de Unsloth) anade consumo de memoria no cuantificado en la informacion disponible.
- GPU recomendadas: no documentadas. Por tamano de pesos cuantizados, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberian poder alojar las variantes IQ4 y Q3; GPUs profesionales (A100, H100) quedan sobredimensionadas para el modelo cuantizado pero ofrecen mayor throughput.
- Cabe en GPU de consumo: probable en las cuantizaciones Q3 y Q4 con 24 GB de VRAM, sujeto al consumo extra de la engram table y del contexto.
- Opciones de despliegue: llama.cpp / llama-server (unico soportado oficialmente segun la model card). vLLM, TGI u Ollama no estan documentados para esta publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| electroglyph/Qwen4-35B-A3B-uncensored (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors |
| unsloth/Qwen4-35B-A3B-GGUF (upstream de cuantizaciones) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los filtros de seguridad: puede generar contenido nocivo, ofensivo o ilegal sin rechazo. No es apta para aplicaciones de cara al publico sin una capa de moderacion propia.
- Riesgo elevado de alucinacion: no hay benchmarks ni evaluaciones publicadas que permitan caracterizar la fiabilidad factual.
- Dependencia critica de la engram table: sin la tabla compatible y un build de llama.cpp con soporte `--ple`, el modelo no arranca. La tabla no se incluye en este repositorio.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingue ni la ventana de contexto maxima.
- Sesgos: no documentados, pero heredados previsiblemente del modelo base Qwen4 y del proceso de desalineamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base y la engram table pueden tener condiciones adicionales que deben verificarse.
- Repositorio con solo 132 descargas y 0 likes: ecosistema de validacion muy limitado, sin evidencia de uso en produccion.
- El tag `region:us` y la fecha de creacion (diciembre de 2026) deben tratarse con cautela; verificar la integridad de los ficheros antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Directorio de engram tables de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
