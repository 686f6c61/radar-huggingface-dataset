# meepen/Marrow-1.5-30B-NVFP4

## Resumen

Marrow-1.5-30B-NVFP4 es la version cuantizada en NVFP4 (FP4 de 4 bits con escalas micro FP8 E4M3 y group size de 16) del modelo multimodal meepen/Marrow-1.5-30B, desarrollado por el usuario meepen. El modelo base es un modelo de 30.000 millones de parametros orientado a generacion de texto, roleplay y escritura creativa, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y una arquitectura denominada Muse-Glimmer. La cuantizacion se ha realizado con llm-compressor y el formato compressed-tensors, pensado para ejecutarse en vLLM sobre hardware NVIDIA Blackwell con nucleos tensoriales FP4 nativos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con pesos de 4 bits en GPUs de consumo de la generacion Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark), reduciendo el peso en disco a aproximadamente 23,4 GB frente a los ~60 GB que ocuparia en BF16. El modelo soporta seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se distribuye bajo licencia Apache 2.0.

Es importante senalar que el autor advierte de que la verificacion de la cuantizacion se realizo en hardware AMD ROCm mediante llm-compressor, pero no se ha probado la ejecucion real de los kernels FP4 en Blackwell, por lo que puede haber problemas de carga en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer (transformer multimodal con torre de vision); detalles internos no disponibles |
| Parametros totales | 30.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, group size 16, micro-escalas FP8 E4M3, formato compressed-tensors); torre de vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Marrow-1.5-30B emplea una arquitectura denominada Muse-Glimmer, que segun la model card incluye un modo de razonamiento nativo ("thinking") y un parser de razonamiento especifico (`muse_glimmer`) para vLLM. El pipeline es image-text-to-text, lo que implica la presencia de una torre de vision (`vision_tower.*`), un adaptador de vision (`vision_adapter.*`) y una proyeccion (`vision_projection`), todos ellos mantenidos en BF16 durante la cuantizacion. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion (estandar o lineal) ni detalles del entrenamiento del modelo base.

En cuanto al proceso de cuantizacion, se aplico RTN FP4 a todas las capas `Linear` del modelo de lenguaje (`q/k/v/o/gate_proj` y `mlp.gate/up/down_proj`), con escalas de activacion globales calibradas usando 64 muestras conversacionales de 512 tokens procedentes de HuggingFaceH4/ultrachat_200k. Las embeddings, las normas y la cabeza de salida (`lm_head`) se mantuvieron en BF16. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en seis idiomas (ingles, frances, italiano, japones, coreano y ruso).
- Razonamiento con modo "thinking" nativo (etiquetas think), activable mediante el parser `muse_glimmer` en vLLM.
- Escritura creativa y roleplay, con parametros de muestreo recomendados especificos (temperature 0.8, top_p 0.95, min_p 0.05).
- Procesamiento de imagenes y texto (image-text-to-text) gracias a la torre de vision conservada en BF16.
- Soporte de tool calling / function calling (`--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer` en vLLM).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Generacion de codigo y matematicas: no se documenta de forma explicita en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta explicitamente orientado a roleplay y escritura creativa, con parametros de muestreo recomendados para sesiones largas (repetition_penalty opcional de 1.05 a 1.08). Su ventana de contexto no esta documentada, por lo que habria que validarla antes de sesiones muy extensas.
- Asistentes conversacionales multilingues: cubre seis idiomas (en, fr, it, ja, ko, ru), adecuado para atencion al cliente o chatbots en esos mercados sin necesidad de modelos separados por idioma.
- Descripcion y analisis de imagenes: al ser un modelo image-text-to-text con torre de vision en BF16, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de capturas y documentos escaneados.
- Agentes con tool calling: el soporte de function calling y el parser `muse_glimmer` permiten integrarlo en pipelines de agentes que invocan APIs externas o herramientas de busqueda.
- Generacion de codigo asistida: aunque no se documenta de forma especifica, el modo thinking y el tool calling lo hacen utilizable en asistentes de programacion; seria necesario validar su rendimiento en benchmarks de codigo antes de usarlo en produccion.
- Despliegue en GPU de consumo Blackwell: gracias a la cuantizacion NVFP4 y un peso de ~23,4 GB, es viable ejecutarlo en una RTX 5090 o RTX PRO 6000 con vLLM, lo que permite prototipar un modelo de 30B en estaciones de trabajo locales.
- Generacion de prosa y contenido editorial: el tag `prose` y los parametros de muestreo orientados a creatividad sugieren su uso para redaccion literaria, guiones o contenido de ficcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (`meepen/Marrow-1.5-30B`) para consultar los benchmarks completos y la metodologia, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,4 GB en pesos NVFP4; a ello hay que sumar la cache KV (configurable en FP8 con `--kv-cache-dtype fp8`), las activaciones y los buffers de vision en BF16. Como referencia orientativa, se necesitarian del orden de 28-32 GB de VRAM para contexto moderado, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: NVIDIA Blackwell con nucleos tensoriales FP4 nativos (`sm_100+`), es decir, RTX 5090, RTX PRO 6000, B200 y DGX Spark, segun la propia model card.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y RTX PRO 6000; no es compatible de forma nativa con generaciones anteriores (Ampere, Ada) porque los kernels NVFP4 requieren Blackwell.
- Opciones de despliegue: vLLM es la opcion documentada y recomendada (con `--kv-cache-dtype fp8`, `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`). Tambien es compatible con transformers. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor no ha probado la ejecucion real de los kernels en Blackwell, por lo que no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base (contexto, arquitectura interna, rendimiento) que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion disponible no incluye modelos comparables documentados.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marrow-1.5-30B-NVFP4 | 30B (no verificado) | no disponible | NVFP4 (W4A4, group 16) | Apache 2.0 | Hugging Face (meepen) |
| Marrow-1.5-30B (base) | 30B (no verificado) | no disponible | BF16 | Apache 2.0 | Hugging Face (meepen) |
| Alternativas de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo es ejecutable de forma nativa en hardware NVIDIA Blackwell (`sm_100+`); en GPUs anteriores no funcionara con los kernels FP4 de vLLM.
- El autor advierte de que la verificacion de la cuantizacion se hizo en AMD ROCm con llm-compressor y que no ha probado la ejecucion real en Blackwell; pueden aparecer problemas de carga o de kernels.
- La cuantizacion W4A4 con group size 16 puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas sensibles como matematicas, codigo o razonamiento largo; no hay datos publicados que cuantifiquen esa perdida.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar sesiones largas o documentos extensos con garantias.
- La torre de vision se mantiene en BF16, por lo que el consumo de memoria en tareas multimodales es mayor que el sugerido por el tamano del repositorio.
- El recuento de parametros de 30B proviene del nombre del modelo y no esta verificado; no debe usarse para inferir VRAM exacta.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, seguridad o tasas de alucinacion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la ficha del modelo base por si hubiera condiciones adicionales no recogidas en esta informacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un lanzamiento muy reciente y sin validacion comunitaria.

## Enlaces

- Modelo cuantizado: https://huggingface.co/meepen/Marrow-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Repositorio llm-compressor: no disponible en la informacion proporcionada
- Documentacion de vLLM: no disponible en la informacion proporcionada
