# ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct

## Resumen

Qwen2.5-7B-Instruct es un modelo de lenguaje causal de 7.610 millones de parametros (6.530 millones sin contar los embeddings) desarrollado originalmente por Alibaba Cloud (equipo Qwen) y publicado bajo licencia Apache 2.0. Este repositorio concreto, alojado por ExclusiveMoviesOfficial, es una copia byte a byte de los pesos del modelo original en la revision `a09a35458c702b33eeacc393d103063234e8bc28`: no ha sido entrenado, ajustado ni modificado por el publicador. Es relevante porque ofrece el comportamiento del Qwen2.5-7B-Instruct original con verificacion de integridad declarada (12 archivos comparados por sha256).

El modelo pertenece a la familia Qwen2.5, que abarca modelos base e instruidos de 0,5 a 72 mil millones de parametros. Esta variante de 7B incorpora mejoras sobre Qwen2 respecto a conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos y salidas estructuradas (JSON, tablas). Soporta contexto completo de 131.072 tokens con generacion de hasta 8.192 tokens y cobertura multilingue de mas de 29 idiomas, aunque la model card del repositorio declara unicamente `en` en el campo de idiomas.

La arquitectura es un transformer causal con RoPE, SwiGLU, RMSNorm y sesgo en las proyecciones QKV de atencion, con 28 capas y atencion GQA (28 cabezas de consulta, 4 de clave/valor). Es un modelo denso, no MoE, orientado a chat y generacion de texto, con soporte de tool calling y despliegue en vLLM, TGI y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV; 28 capas; GQA (28 cabezas Q, 4 KV) |
| Parametros totales | 7.615.616.512 (7,61B); 6,53B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens completos; generacion de hasta 8.192 tokens. `config.json` por defecto a 32.768 tokens; extension a 131K mediante YaRN (factor 4.0) |
| Tipos de cuantizacion | No especificados en la informacion disponible (pesos en safetensors, presumiblemente bf16/fp16 por el tamano del repo de 15,2 GB; cuantizaciones GGUF/AWQ no listadas en este repo) |
| Idiomas soportados | La model card original declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros); los metadatos del repo declaran solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal con 28 capas, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con query-key-value bias. Usa Grouped Query Attention con 28 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de memoria del KV cache en inferencia. El contexto nativo del `config.json` es de 32.768 tokens; para alcanzar los 131.072 tokens se aplica YaRN (paper arXiv:2309.00071) con factor 4.0 y `original_max_position_embeddings` de 32768.

El entrenamiento consta de dos fases: preentrenamiento y postentrenamiento (instruccion). La model card original atribuye las mejoras en codigo y matematicas al uso de modelos expertos especializados en esos dominios durante el entrenamiento, y menciona mejoras en seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados y robustez ante diversidad de system prompts. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO, aunque la designacion "Instruct" y las referencias a postentrenamiento implican tecnicas de alineacion no especificadas aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y conocimiento general mejorados respecto a Qwen2.
- Generacion de codigo y matematicas, con mejoras atribuidas a modelos expertos especializados.
- Seguimiento de instrucciones robusto ante distintos system prompts y configuracion de roles (role-play).
- Generacion de textos largos de mas de 8K tokens.
- Comprension y generacion de datos estructurados, especialmente JSON y tablas.
- Soporte de contexto largo hasta 131.072 tokens mediante YaRN.
- Capacidades multilingues en mas de 29 idiomas segun la model card original.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 131K tokens con YaRN), lo que permite incorporar historial extenso o documentacion de producto en el prompt sin truncar.
- Generacion de codigo en produccion: su mejora en codigo y su capacidad de generar salidas estructuradas lo hacen adecuado para asistentes de programacion y generacion de parches, integr integrable en pipelines via la API de transformers o vLLM.
- Extraccion de datos estructurados: dado su rendimiento declarado en JSON y tablas, sirve para convertir texto libre en registros JSON validables en procesos ETL.
- Generacion de documentacion tecnica larga: con generacion de hasta 8.192 tokens, puede redactar informes o articulos extensos en una sola pasada.
- Chatbots multilingues: la cobertura declarada de mas de 29 idiomas permite desplegar un unico modelo para soporte en varios idiomas, aunque conviene validar el rendimiento en espanol dado que los metadatos del repo solo listan `en`.
- Procesamiento de contratos o expedientes largos: con la configuracion YaRN puede analizar documentos de decenas de miles de tokens, resumirlos o responder preguntas sobre ellos.
- Prototipado rapido en investigacion: al ser un modelo denso de 7B con licencia Apache 2.0, es facil de desplegar en una sola GPU y de comparar como baseline frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite al blog de Qwen2.5 (`https://qwenlm.github.io/blog/qwen2.5/`) para los resultados detallados de evaluacion, pero no incluye cifras concretas en el texto proporcionado. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 15,2 GB solo para pesos, mas KV cache y activaciones; en la practica se recomiendan 24 GB o mas para contexto moderado.
- En cuantizacion de 8 bits: en torno a 8 GB de pesos; en 4 bits: en torno a 4 GB de pesos. Estas cuantizaciones no estan publicadas en este repositorio y requeririan conversion propia.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto limitado; en GPUs de 16 GB o menos seria necesario cuantizar.
- Opciones de despliegue: transformers (version igual o superior a 4.37.0, requerida para evitar el error `KeyError: 'qwen2'`), vLLM (recomendado por los autores, con soporte de YaRN estatico), text-generation-inference, y frameworks compatibles con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; los autores remiten a la pagina de benchmark de velocidad de la documentacion de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (este repo) | 7,61B | 131.072 (32.768 nativo + YaRN) | Apache 2.0 | Copia byte a byte del original de Alibaba Cloud |
| Qwen2.5-7B-Instruct (original) | 7,61B | 131.072 (32.768 nativo + YaRN) | Apache 2.0 | Mismo modelo; fuente de los pesos |
| Qwen2-7B-Instruct | 7,6B aprox. | 32.768 nativo (hasta 131K con YaRN) | Apache 2.0 | Generacion anterior; menor conocimiento y peor codigo/matematicas segun la model card |
| Alternativas de 7-8B de otros fabricantes | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Este repositorio es una copia no modificada de los pesos de Qwen/Qwen2.5-7B-Instruct; el publicador no aporta entrenamiento, evaluacion ni garantias propias. La reproducibilidad y el soporte dependen del repositorio original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en este repositorio.
- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse antes de uso en produccion.
- Limitacion de contexto: el `config.json` por defecto esta configurado a 32.768 tokens; para textos mas largos hay que activar YaRN manualmente, y los autores advierten que el YaRN estatico de vLLM puede degradar el rendimiento en textos cortos.
- Limitacion de idioma: los metadatos del repositorio declaran solo `en`; la cobertura multilingue de 29 idiomas proviene de la model card original y no esta verificada en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar la atribucion a los autores originales y revisar la licencia del repositorio fuente.
- Requiere `transformers>=4.37.0`; versiones anteriores fallan al cargar la arquitectura `qwen2`.
- El soporte de tool calling no esta confirmado en la informacion disponible; verificar antes de disenar agentes que dependan de function calling.
- Fecha de creacion del repositorio (2026-12-06) y actualizacion (2026-12-09): comprobar que la revision citada sigue disponible en el repositorio fuente.

## Enlaces

- Repositorio Hugging Face de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-7B-Instruct
- Repositorio original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Documentacion de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper de YaRN: https://arxiv.org/abs/2309.00071
- Paper de Qwen2 (referencia arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Chat de Qwen: https://chat.qwenlm.ai/
- Licencia: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
