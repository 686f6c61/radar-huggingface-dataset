# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF es una cuantizacion GGUF realizada por mradermacher sobre el modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional. El modelo base es una variante del Qwen4 de Alibaba con arquitectura Mixture-of-Experts (MoE), 35B parametros totales y aproximadamente 3B parametros activos por token, a la que se le ha aplicado una edicion de pesos (weight edit) para eliminar la direccion de rechazo (refusal direction) sin reentrenamiento, siguiendo tecnicas de representacion engineering. El resultado es un modelo "abliterated" orientado a uso agentico y conversacional, con capacidades declaradas de vision, razonamiento y modo thinking.

Este repositorio concreto no contiene los pesos completos del modelo, sino un conjunto de cuantizaciones GGUF generadas con imatrix (cuantizacion con matriz de importancia) para su uso en llama.cpp y herramientas compatibles. El repo pesa 0,4 GB y, segun los metadatos reales de safetensors, el modelo cuenta con 97.310.637 parametros, lo que contrasta con los 35B indicados en el nombre; esta discrepancia debe tenerse en cuenta al evaluar el modelo.

La relevancia actual radica en su caracter "uncensored" (sin rechazos) y su enfoque en flujos agenticos, lo que lo hace atractivo para investigadores que necesitan modelos sin capas de rechazo para experimentacion, aunque con importantes advertencias de seguridad y licencia que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4, con edicion de pesos para eliminacion de rechazo |
| Parametros totales | 35B segun nombre del modelo; 97.310.637 segun safetensors del repo |
| Parametros activos | Aproximadamente 3B (indicado en el nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) derivada de Qwen4, con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Incluye modulos declarados de vision (mmproj) y soporte de modo thinking y razonamiento multi-paso, ademas de capacidades agenticas. La innovacion principal es la edicion de pesos (weight-edit) para eliminar la direccion de rechazo (refusal direction) sin reentrenamiento, una tecnica de representacion engineering que modifica el comportamiento del modelo en capas especificas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

Las cuantizaciones de este repositorio se generaron con imatrix (matriz de importancia) para mejorar la calidad de las cuantizaciones de baja precision. El autor indica que los archivos mmproj (para vision) se encuentran en el repositorio estatico asociado, no en este. Los metadatos de safetensors del repo indican 97.310.637 parametros, un dato que no concuerda con el nombre del modelo y que conviene verificar contra el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo thinking (etiquetas think) para tareas de razonamiento multi-paso.
- Capacidades agenticas y soporte declarado de tool calling por los tags del modelo.
- Vision: el modelo base incluye modulos mmproj para procesamiento de imagenes.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Multilingue: limitado a ingles segun la model card.
- Sin capas de rechazo (uncensored/abliterated), lo que permite generar contenido que otros modelos filtrarian.

## Casos de uso

- Investigacion en seguridad y alineacion: estudiar el efecto de la eliminacion de la direccion de rechazo comparando el modelo base con esta variante abliterated en tareas controladas.
- Experimentacion con tecnicas de representacion engineering: analizar como la edicion de pesos afecta al comportamiento en capas intermedias y a la coherencia general.
- Desarrollo de agentes conversacionales: el soporte de tool calling y razonamiento multi-paso permite construir flujos agenticos que requieren contexto largo y decisiones encadenadas.
- Procesamiento de imagenes y texto combinados: gracias a los modulos mmproj, puede emplearse en tareas de vision-lenguaje como descripcion de imagenes o respuesta a preguntas visuales.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion o guiones donde los filtros de rechazo resultan limitantes.
- Evaluacion comparativa de cuantizaciones: los multiples niveles de cuantizacion (desde IQ1 hasta Q6_K) permiten medir el impacto de la precision en tareas de razonamiento y generacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones de baja precision permiten ejecutar un MoE de 35B en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion; un MoE de 35B en Q4_K_M requiere aproximadamente 20-22 GB, en Q2_K alrededor de 12-14 GB, y en Q6_K cerca de 28-30 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 40GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4_K_M o inferiores; RTX 3090 (24 GB) similar.
- Cabe en GPU consumer: si, en cuantizaciones Q4 o inferiores con GPUs de 24 GB; las cuantizaciones IQ1/IQ2 podrian caber en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponibles; al ser MoE con aproximadamente 3B activos, la velocidad de generacion deberia ser superior a la de un denso de 35B, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE abliterated con vision |
| Qwen4-35B-A3B (base, sin edicion) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con filtros de rechazo |
| Otros MoE abliterated de la familia Qwen | variable | variable | variable | GGUF | Variantes sin rechazo, sin vision confirmada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo puede degradar la coherencia y la calidad general del modelo, ademas de eliminar salvaguardas de seguridad.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; no apto para produccion sin moderacion externa.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Discrepancia entre los 35B del nombre y los 97.310.637 parametros de safetensors; verificar antes de usar.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion que lo cuantifiquen.
- El repositorio solo contiene cuantizaciones y el archivo imatrix; los pesos completos y los modulos mmproj estan en otros repositorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
