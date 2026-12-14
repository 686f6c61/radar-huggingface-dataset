# dant5050/Numeran-Qwen4-35B-A3B

## Resumen

Numeran-Qwen4-35B-A3B es una publicacion no oficial (repositorio de usuario `dant5050`) de los pesos del modelo Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de vision desarrollado originalmente por el equipo Qwen (Alibaba). El modelo resuelve tareas multimodales de imagen-texto a texto, razonamiento de largo horizonte, generacion de codigo y flujos agenticos, y resulta relevante por su arquitectura hibrida de atencion lineal y atencion dispersa, que le permite operar con una ventana de contexto nativa de 1.048.576 tokens con una huella de cache reducida.

La arquitectura combina capas Gated DeltaNet (atencion lineal) con capas de Qwen Sparse Attention dentro de un esquema Mixture of Experts de 256 expertos (8 enrutados + 1 compartido activos). El modelo declara 35B parametros con 3B activados, mas 20B de embeddings n-gram y 2B del modulo MTP (Multi-Token Prediction). Los metadatos del Hub reportan 56.823.261.843 parametros totales en los pesos y un tamano de repositorio de 113,7 GB.

El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0. El repositorio es una copia de pesos con fecha de creacion 2026-12-12, sin descargas ni valoraciones en el momento de redactar esta ficha, por lo que debe tratarse como una redistribucion de la publicacion oficial de Qwen y no como un modelo entrenado por el autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision y modulo MTP |
| Parametros totales | 35B (LM) + 20B n-gram embedding + 2B MTP; 56.823.261.843 en pesos segun metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de vision y una disposicion de 40 capas organizada como 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La dimension oculta es 2048, con embedding de tokens de 248.320 (con padding) y un embedding n-gram de 10.000.000 de bigramas/trigramas insertado en la capa 2. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activos y dimension intermedia de experto 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un modulo MTP de 1 capa entrenado con multiples pasos (actualizado el 2026-12-07 para mejorar la velocidad de generacion sin cambiar los pesos principales). El entrenamiento declara fases de pre-entrenamiento y post-entrenamiento, pero la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de computo o memoria de acelerador.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, orientado a tareas sostenidas de varios pasos.
- Procesamiento de imagen y texto de entrada (`image-text-to-text`) mediante codificador de vision.
- Generacion y edicion de codigo, con enfasis declarado en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas y de razonamiento multi-paso, con niveles de esfuerzo de razonamiento (effort levels) claramente separados y thinking mas conciso.
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas de interaccion y menor coste total por tarea.
- Modulo MTP para decodificacion multi-token y mayor velocidad de generacion.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible (la model card menciona herramientas integradas solo en el servicio Qwen Cloud).
- Idiomas soportados: no disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de capturas o especificaciones visuales, aprovechando el codificador de vision y su contexto de 1.048.576 tokens para mantener el estado completo de un proyecto mediano en una sola sesion.
- Analisis de repositorios completos: con contexto nativo de un millon de tokens y atencion hibrida de bajo coste de cache, es adecuado para tareas de revision de codigo, busqueda de dependencias y refactorizaciones que abarcan multiples ficheros.
- Agentes autonomos de larga duracion: los niveles de esfuerzo de razonamiento y la reduccion de rondas de interaccion lo hacen apto para pipelines agenticos que ejecutan tareas de principio a fin con supervision minima.
- Asistencia documental multimodal: extraccion y sintesis de informacion de documentos con imagenes, tablas y diagramas (por ejemplo, informes financieros o manuales tecnicos) en una unica pasada.
- Modelado 3D y prototipado de videojuegos: generacion de scripts y assets descritos en texto o imagenes de referencia, segun el enfasis declarado en herramientas creativas profesionales.
- Despliegue autoalojado en produccion: al ser un MoE con 3B parametros activos, permite servir cargas concurrentes con vLLM o SGLang en hardware de centro de datos sin escalar el coste de computo al tamano total del modelo.
- Procesamiento de series temporales de imagenes o videovigilancia textual: el contexto largo y la entrada visual permiten resumir secuencias extensas de capturas o fotogramas en un solo prompt.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en el texto proporcionado. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con `min_pixels` de 4096x32x32). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (113,7 GB de repositorio), por lo que requiere multiples GPU o una GPU de 141 GB o superior.
- Cuantizacion a 8 bits: en torno a 57 GB, viable en una H100 80 GB o A100 80 GB.
- Cuantizacion a 4 bits: en torno a 29-32 GB, viable en una RTX 5090 (32 GB) o A6000 48 GB; en GPUs consumer de 24 GB requeriria cuantizaciones mas agresivas y offload.
- GPUs recomendadas: H100/H200, A100 80 GB, B200 para produccion; RTX 5090 o A6000 para prototipado cuantizado.
- Despliegue: Transformers, vLLM, SGLang y TokenSpeed segun la model card; llama.cpp, Ollama y TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles; la model card solo afirma mejoras cualitativas de velocidad por la atencion hibrida y el modulo MTP.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Numeran-Qwen4-35B-A3B | 35B (3B) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Repositorio no oficial en HF |
| Qwen4-35B-A3B (oficial) | 35B (3B) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Publicacion oficial de Qwen y API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial y servicio gestionado |

No se dispone de datos de rendimiento comparado ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: `dant5050/Numeran-Qwen4-35B-A3B` es una redistribucion de los pesos de Qwen4-35B-A3B; conviene verificar la integridad y procedencia frente al repositorio oficial de Qwen antes de usarlo en produccion.
- Sin descargas ni valoraciones: no hay evidencia de uso de la comunidad sobre esta copia concreta.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no aporta tasas ni evaluaciones especificas.
- Idiomas soportados: no disponibles; el rendimiento fuera de los idiomas principales de Qwen no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor del repositorio no ofrece garantias sobre los pesos redistribuidos.
- Dependencia de frameworks: la eficiencia declarada depende de usar versiones recientes de vLLM, SGLang o TokenSpeed; otros motores pueden degradar el rendimiento.
- El modulo MTP se actualizo el 2026-12-07; mezclar versiones antiguas y nuevas del modulo puede afectar a la velocidad de generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dant5050/Numeran-Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
