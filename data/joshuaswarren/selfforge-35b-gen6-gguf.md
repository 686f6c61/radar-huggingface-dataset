# joshuaswarren/SelfForge-35B-Gen6-GGUF

## Resumen

SelfForge-35B-Gen6-GGUF es la version cuantizada en formato GGUF del modelo SelfForge-35B-Gen6, publicado por el usuario joshuaswarren. El modelo base se presenta en la model card como un "soup" de pesos promocionado con proporciones 0,80/0,20 (WSD soup), es decir, una mezcla de checkpoints derivada de un proceso de entrenamiento con warmup-stable-decay. El repositorio GGUF esta pensado para su uso con llama.cpp y ofrece dos cuantizaciones: Q4_K_M (aproximadamente 21 GB) y Q8_0 (aproximadamente 37 GB).

El modelo tiene 55.518.065.792 parametros totales segun los metadatos del Hub, lo que corresponde a un modelo denso de aproximadamente 55,5 B de parametros, aunque el nombre comercial lo etiqueta como "35B". La model card menciona que el conversor utilizado registra la arquitectura `Qwen4MoeForConditionalGeneration`, lo que sugiere una arquitectura tipo Qwen4 MoE, si bien no se detalla el numero de parametros activos ni la configuracion exacta de expertos. La licencia es Apache 2.0.

La relevancia de esta publicacion es limitada pero concreta: permite ejecutar el modelo base en entornos con llama.cpp (version b13494 o superior) sin necesidad de pesos en precision completa, reduciendo el requisito de memoria a unos 21 GB en Q4_K_M. No obstante, la informacion publicada es muy escasa: no hay datos de contexto, idiomas, benchmarks ni detalles de entrenamiento mas alla de la mencion al WSD soup y a dos metricas internas (canary 47/50 frente a 46/50 de Gen-4, y OptBench-v4 +0,0031).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card indica que el conversor registra `Qwen4MoeForConditionalGeneration`, lo que apunta a una arquitectura Qwen4 de tipo MoE |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (~21 GB) y Q8_0 (~37 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible sobre la arquitectura es minima. Los metadatos del Hub indican 55.518.065.792 parametros totales, y la model card senala que la conversion se realizo con llama.cpp `b13494`, "first tag whose qwen4exp converter registers `Qwen4MoeForConditionalGeneration`". Esto sugiere que el modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, pero no se publican el numero de expertos, los parametros activos por token, la dimension oculta ni la longitud de contexto.

Respecto al entrenamiento, la model card describe el modelo base como un "promoted 0.80/0.20 WSD soup", es decir, una mezcla de pesos con proporciones 0,80/0,20 obtenida mediante un esquema warmup-stable-decay. Se mencionan dos metricas internas: un resultado "canary" de 47/50 frente a 46/50 de la generacion Gen-4, y una mejora en "OptBench-v4" de +0,0031. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica que el modelo esta orientado a dialogos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia compatible con endpoints.
- Ejecucion local con llama.cpp: los pesos GGUF permiten inferencia en CPU y GPU mediante llama.cpp version b13494 o superior.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no disponibles en la informacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q4_K_M (~21 GB), el modelo puede cargarse en una GPU consumer de gama alta o en un equipo con suficiente RAM, permitiendo generar texto conversacional sin depender de APIs externas.
- Despliegue en servidores con llama.cpp: la compatibilidad con llama.cpp b13494 o superior permite integrar el modelo en servicios propios mediante el servidor de llama.cpp, exponiendo una API compatible con OpenAI para aplicaciones conversacionales.
- Evaluacion comparativa de "model soups": el modelo base documenta una mezcla WSD 0,80/0,20 con metricas internas (canary 47/50, OptBench-v4 +0,0031), por lo que puede servir como referencia en experimentos de fusion de checkpoints.
- Prototipado de chatbots conversacionales: la etiqueta `conversational` y la disponibilidad en GGUF facilitan pruebas rapidas de dialogos multi-turno en entornos de desarrollo.
- Investigacion sobre cuantizacion: al ofrecer Q4_K_M y Q8_0 del mismo modelo base, permite estudiar el impacto de la cuantizacion en la calidad de salida comparando ambas versiones.
- Uso en entornos sin GPU dedicada: la version Q4_K_M puede ejecutarse en CPU con llama.cpp, aunque con latencias mayores, lo que resulta util para pruebas offline o entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia numerica de la model card son las metricas internas del modelo base: canary 47/50 (frente a 46/50 de Gen-4) y OptBench-v4 +0,0031, sin definicion publica de dichos benchmarks ni comparacion con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB para Q4_K_M y aproximadamente 37 GB para Q8_0, segun los tamanos indicados en la model card (sin contar overhead de contexto y KV cache).
- GPU recomendadas: no disponibles en la informacion publicada. Por tamano de pesos, Q4_K_M encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090 o A10G) y Q8_0 requiere GPUs de 40-48 GB (A100 40GB, L40S) o superiores.
- Cabe en GPU consumer: Q4_K_M si, en GPUs de 24 GB o mas; Q8_0 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: llama.cpp (version b13494 o superior, requisito explicito de la model card); no se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo base se compara internamente con su generacion anterior (Gen-4), con una diferencia de 47/50 frente a 46/50 en la metrica canary.

## Limitaciones y advertencias

- Informacion muy escasa: no se publican longitud de contexto, idiomas soportados, parametros activos ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: el campo de idiomas del Hub esta vacio; no hay garantia de soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento, no documentadas.
- Requisito de version: es necesario llama.cpp b13494 o superior; versiones anteriores pueden no reconocer la arquitectura `Qwen4MoeForConditionalGeneration`.
- Discrepancia de nomenclatura: el nombre indica "35B" pero los metadatos del Hub registran 55.518.065.792 parametros totales; conviene verificar la configuracion real del modelo antes de planificar recursos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-GGUF
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6
- llama.cpp (herramienta de conversion e inferencia): https://github.com/ggml-org/llama.cpp
