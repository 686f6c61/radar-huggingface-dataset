# mradermacher/CulTURLU-Gemma4-E2B-GGUF

## Resumen

CulTURLU-Gemma4-E2B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo CulTURLU-Gemma4-E2B, publicado por el usuario mradermacher a partir del modelo base alojado en el repositorio ytu-ce-cosmos/CulTURLU-Gemma4-E2B. Por el nombre se deduce que deriva de la familia Gemma 4 en su variante E2B (presumiblemente una version de 2 mil millones de parametros efectivos), adaptada por la Universidad Tecnica de Yildiz (ytu-ce-cosmos) para fines culturales o de lengua turca, aunque la model card no aporta detalle sobre el ajuste realizado.

El proposito de este repositorio es exclusivamente la distribucion de pesos cuantizados para inferencia local eficiente con llama.cpp y derivados (Ollama, LM Studio, entre otros). El autor ha generado doce variantes de cuantizacion que cubren desde Q2_K hasta F16, lo que permite desplegar el modelo en hardware muy limitado o con mayor fidelidad numerica segun el caso.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay datos de arquitectura, licencia, idiomas, benchmarks ni pipeline declarados en la informacion disponible. Se recomienda consultar el repositorio del modelo base para obtener especificaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre sugiere familia Gemma 4, variante E2B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo en la documentacion proporcionada. El identificador "Gemma4-E2B" sugiere que se trata de un modelo de la familia Gemma 4 de Google, en una variante "E2B" (probablemente "Effective 2B", un modelo de 2 mil millones de parametros efectivos), pero no se confirma en la informacion disponible. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

La model card del repositorio indica unicamente que se trata de cuantizaciones estaticas del modelo `ytu-ce-cosmos/CulTURLU-Gemma4-E2B`, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. El campo `skip_mmproj: 1` sugiere que el modelo base podria incluir un proyector multimodal (mmproj) que no ha sido incluido en estas cuantizaciones, lo que implicaria que las versiones GGUF publicadas serian solo de texto.

## Capacidades

- Generacion de texto en formato GGUF para inferencia local con llama.cpp y compatible con Ollama, LM Studio y otros motores basados en GGUF.
- Capacidades derivadas del modelo base Gemma 4 (razonamiento, codigo, matematicas, multilingue): no confirmadas en la informacion disponible.
- Soporte multimodal: el campo `skip_mmproj: 1` indica que el proyector multimodal no se ha incluido en estas cuantizaciones, por lo que la capacidad de vision no estaria disponible en estos ficheros.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa: gracias a las cuantizaciones Q4_K_M, Q3_K_M y Q2_K, el modelo puede ejecutarse en CPU o en GPUs de gama media con poca VRAM, lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Despliegue en entornos con restricciones de red o privacidad: al ser un GGUF autocontenido, puede integrarse en aplicaciones de escritorio o en dispositivos edge donde no se permite el envio de datos a servicios externos.
- Experimentacion con modelos culturales o de lengua turca: si el ajuste de `ytu-ce-cosmos` esta orientado a contenidos culturales turcos, estas cuantizaciones permiten evaluar el comportamiento del modelo en ese dominio sin necesidad de infraestructura de GPU dedicada.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG) locales: el formato GGUF es compatible con servidores ligeros como llama.cpp server u Ollama, que exponen una API compatible con OpenAI y facilitan la conexion con frameworks de RAG.
- Comparativa de calidad entre cuantizaciones: el repositorio ofrece doce variantes, lo que permite medir el impacto de la cuantizacion (Q2_K frente a Q8_0 o F16) en tareas concretas antes de fijar una version para produccion.
- Educacion e investigacion: util como ejemplo practico de cuantizacion estatica con llama.cpp y para estudiar el compromiso entre tamano, velocidad y calidad en modelos de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta al desconocerse el numero de parametros. Como referencia orientativa, si el modelo base ronda los 2 mil millones de parametros, las cuantizaciones Q4_K_M ocuparian aproximadamente 1,2-1,5 GB, Q8_0 unos 2,2-2,5 GB y F16 unos 4-5 GB. Estas cifras son estimaciones basadas en el nombre "E2B" y no estan confirmadas en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano presumible, cabria en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en Apple Silicon con memoria unificada de 8 GB o superior.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion elegida y del tamano real del modelo (no confirmado).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria (por ejemplo, otras variantes de Gemma, Qwen 2.5 de 1,5-3B o Llama 3.2 de 1-3B).

## Limitaciones y advertencias

- Informacion muy escasa: la model card no incluye licencia, idiomas, arquitectura ni datos de entrenamiento, lo que impide evaluar riesgos legales y tecnicos con rigor.
- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial. Es imprescindible consultar la licencia del modelo base `ytu-ce-cosmos/CulTURLU-Gemma4-E2B` antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como cualquier modelo de lenguaje, es esperable cierto grado de alucinacion, especialmente en cuantizaciones agresivas como Q2_K o Q3_K_S.
- Perdida de calidad por cuantizacion: las variantes Q2_K, Q3_K_S y Q3_K_M pueden degradar notablemente el rendimiento en tareas de razonamiento y codigo en comparacion con Q5_K_M, Q6_K u Q8_0.
- Sin soporte multimodal en estos ficheros: el campo `skip_mmproj: 1` indica que el proyector multimodal no esta incluido, por lo que las capacidades de vision del modelo base (si las tuviera) no estarian disponibles.
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda revisar la model card del modelo base.
- Contexto e idiomas: no disponibles; no se puede confirmar la longitud de contexto efectiva ni el grado de soporte multilingue.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa de la calidad de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CulTURLU-Gemma4-E2B-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma4-E2B
