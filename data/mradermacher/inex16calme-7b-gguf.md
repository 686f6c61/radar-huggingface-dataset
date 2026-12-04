# mradermacher/Inex16Calme-7B-GGUF

## Resumen

Inex16Calme-7B-GGUF es la versión cuantizada en formato GGUF del modelo Inex16Calme-7B, un merge de modelos de 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) creado por el usuario automerger mediante la herramienta mergekit en su variante lazymergekit. El modelo resultante es un modelo de lenguaje de tipo transformer, presumiblemente basado en la familia Mistral o similar dado su tamaño, aunque la model card no especifica la arquitectura base concreta. La cuantización ha sido realizada por mradermacher, un conocido proveedor de cuantizaciones GGUF en Hugging Face.

Este repositorio no contiene el modelo original, sino una colección de cuantizaciones estáticas en formato GGUF que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), pasando por diversas variantes K-quant e IQ. El modelo está pensado para su uso con llama.cpp y herramientas compatibles con GGUF, lo que permite ejecutarlo en hardware de consumo. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su naturaleza de merge experimental: al ser un automerge generado por mergekit, representa un ejemplo de la práctica de combinar pesos de modelos existentes para obtener capacidades híbridas. Sin embargo, la información pública es muy limitada: no hay datos de benchmarks, no se especifica la longitud de contexto, ni la composición del dataset de entrenamiento, ni los modelos que se fusionaron para crearlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no especificada, presumiblemente Mistral/Llama de 7B) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura exacta no está documentada en la información disponible. Se trata de un merge de modelos generado con mergekit en modalidad lazymergekit, lo que implica que los pesos de dos o más modelos se combinan mediante alguna estrategia de fusión (probablemente linear, SLERP o TIES, aunque no se especifica). El resultado es un modelo denso de aproximadamente 7,24 mil millones de parámetros, consistente con la arquitectura de un transformer decoder-only de la familia Mistral o Llama 2/3 de 7B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Al ser un merge, el modelo hereda las capacidades de los modelos originales fusionados, pero no ha sido sometido a un entrenamiento adicional documentado. La model card del repositorio cuantizado no incluye detalles sobre la estrategia de merge ni sobre los modelos constituyentes, más allá de la referencia al modelo base `automerger/Inex16Calme-7B`.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente para el idioma inglés, por lo que su rendimiento en otros idiomas no está garantizado.
- Razonamiento y generación de código: al estar basado en un transformer de 7B, se espera que herede capacidades genéricas de generación de texto y código de los modelos fusionados, aunque no hay evaluación publicada que lo confirme.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni modo thinking.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma de la model card.

## Casos de uso

- Experimentación con merges de modelos: investigadores que estudien el efecto de la fusión de pesos pueden utilizar este modelo como caso de estudio para comparar el comportamiento de un automerge frente a sus constituyentes, aunque se desconoce cuáles son.
- Inferencia local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q4_K_S (4,2 GB), el modelo puede ejecutarse en GPUs con 8 GB de VRAM o en CPU con llama.cpp, lo que lo hace adecuado para pruebas de concepto en entornos sin infraestructura dedicada.
- Generación de texto en inglés para prototipos: en aplicaciones donde se requiera un modelo de 7B con licencia Apache 2.0 y no se necesiten garantías de rendimiento específicas, puede servir como modelo de relleno en pipelines de generación.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, puede integrarse en productos comerciales sin obligación de compartir modificaciones, a diferencia de licencias copyleft.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que permite medir el impacto de la cuantización en la perplejidad y la calidad de generación para un mismo modelo base.
- Fine-tuning posterior sobre GGUF: aunque no es el flujo habitual, herramientas como llama.cpp permiten cierto grado de adaptación (LoRA) sobre modelos GGUF, lo que podría usarse para especializar el modelo en dominios concretos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (Q2_K) y 15 GB (f16), pasando por 4,5 GB para Q4_K_M y 7,8 GB para Q8_0. A estas cifras hay que añadir el espacio para el contexto KV cache, que depende de la longitud de contexto no documentada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para las cuantizaciones más grandes; GPUs con 8 GB (RTX 3070, RTX 4060) pueden ejecutar Q4_K_S o Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo de 8-16 GB. La variante f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación de GGUF), LM Studio, text-generation-webui con el loader de llama.cpp. No es compatible directamente con vLLM ni TGI en formato GGUF sin conversión.
- Latencia y throughput estimados: no disponibles. Dependen del hardware y de la cuantización; como referencia general, un 7B en Q4_K_M en una RTX 4090 puede superar los 100 tokens/s, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inex16Calme-7B-GGUF | 7,24B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Mistral-7B-Instruct-v0.2-GGUF | 7,24B | 32k | Apache 2.0 | GGUF | Hugging Face (TheBloke, mradermacher) |
| Llama-3.1-8B-Instruct-GGUF | 8,03B | 128k | Llama 3.1 Community | GGUF | Hugging Face (varios) |
| Zephyr-7B-beta-GGUF | 7,24B | 32k | MIT | GGUF | Hugging Face |

La comparación es limitada porque no se dispone de benchmarks del modelo evaluado. Mistral-7B-Instruct y Zephyr-7B-beta son alternativas consolidadas con contextos documentados de 32k tokens y licencias permisivas. Llama-3.1-8B-Instruct ofrece un contexto mucho mayor (128k) pero con licencia comunitaria con restricciones. Inex16Calme-7B carece de documentación sobre contexto y rendimiento, lo que lo sitúa en desventaja frente a estas alternativas para uso en producción.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un merge de modelos no identificados, los sesgos heredados son desconocidos.
- Riesgo de alucinación: no evaluado. Sin benchmarks ni evaluación de fidelidad, no se puede estimar su tasa de alucinación.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero al ser un merge de modelos cuyas licencias originales no se detallan, existe un riesgo no verificado de que los modelos constituyentes impongan condiciones adicionales (por ejemplo, si alguno fuera Llama 2). Se recomienda precaución antes de un uso comercial en producción.
- Caveat para producción: la falta de documentación sobre arquitectura base, contexto, datos de entrenamiento y benchmarks hace que este modelo no sea recomendable para entornos de producción sin una evaluación propia exhaustiva. Es un artefacto experimental de la comunidad de merges.
- El repositorio tiene 59 descargas y 0 likes, lo que indica una adopción muy baja y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Inex16Calme-7B-GGUF
- Modelo base: https://huggingface.co/automerger/Inex16Calme-7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Inex16Calme-7B-GGUF
- Repositorio de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
