# hletrd/gemma-4-31B-it-Uncensored-NVFP4

## Resumen

gemma-4-31B-it-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt) del modelo google/gemma-4-31B-it, publicada por el usuario hletrd en Hugging Face. Se trata de la variante de 31B densa de la familia Gemma 4 de Google DeepMind, sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo de la version instruida y cuantizada a continuacion a FP4 para reducir el espacio de pesos a 32,6 GB, manteniendo los pesos de vision en BF16.

El modelo original es multimodal (entrada de texto e imagen, salida de texto), con una ventana de contexto de hasta 256K tokens en los modelos de tamano medio, soporte multilingue de mas de 140 idiomas, modos de razonamiento configurables y soporte nativo de function calling y rol `system`. La relevancia de esta ficha concreta es doble: por un lado, ofrece una via para ejecutar un modelo de 31B en hardware con memoria limitada gracias a la cuantizacion FP4; por otro, presenta un aviso importante del autor: este checkpoint no arranca en las versiones actuales de vLLM por desajustes en la configuracion de cuantizacion y en los nombres de capas.

El repositorio cuenta con 242 descargas y se publico el 19 de diciembre de 2026, con la ultima actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global), capas globales con Keys/Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 31B (segun el nombre del modelo base, google/gemma-4-31B-it) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de la familia Gemma 4; el autor indica una cache de 6,5 GB para 32K de contexto en esta cuantizacion |
| Tipos de cuantizacion | NVFP4 (ModelOpt), FP4 E2M1 con grupos de 16; pesos de vision en BF16 |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base Gemma 4) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante de 31B es densa. La familia emplea un mecanismo de atencion hibrida que intercala atencion local con ventana deslizante y atencion global completa, asegurando que la ultima capa sea siempre global. Las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. Los modelos son multimodales: procesan texto e imagen (con soporte de aspecto variable y resolucion variable en todos los tamanos) y, en los modelos E2B, E4B y 12B, tambien audio y video.

Esta variante concreta es un derivado "abliterated" del modelo instruido original (commit `842da3794eaa`), que posteriormente se cuantizo a NVFP4 con ModelOpt, dejando los pesos de vision en BF16. La model card no detalla el dataset de entrenamiento original ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se proporcionan en la informacion disponible. El proceso de abliteracion reduce la tasa de rechazo en HarmBench del 92,5% (185/200) del modelo original al 4,0% (8/200) en la version BF16 sin censura, manteniendo la tasa de rechazo seguro en XSTest en 0,0% (0/50) en ambos casos y en Alpaca safe refusal en 1,5% frente al 2,5% del original.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen, salida de texto.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y matemáticas.
- Soporte nativo de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad de vision con soporte de aspecto y resolucion variables (pesos de vision conservados en BF16).
- Capacidad de video y audio: no disponible en esta variante de 31B (solo en los modelos E2B, E4B y 12B segun la model card del modelo base).
- Comportamiento "uncensored": rechazo minimo ante peticiones potencialmente daninas (4,0% en HarmBench).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 256K tokens (segun la model card de Gemma 4), y el soporte nativo del rol `system` permite configurar el comportamiento de forma estructurada.
- Generacion de codigo en produccion: soporta tool calling nativo y puede integrarse en pipelines de CI/CD para revision y sugerencia de codigo; el formato FP4 reduce la memoria necesaria para servir el modelo.
- Agentes autonomos: su soporte de function calling y razonamiento multi-paso lo hace adecuado para flujos de agente que encadenan herramientas y decisiones; el modo de pensamiento configurable permite balancear latencia y calidad.
- Procesamiento de documentos con imagenes: la entrada multimodal con aspecto y resolucion variables permite extraer informacion de capturas, formularios o graficos en un mismo pipeline de texto e imagen.
- Analisis de contenido sin filtros restrictivos: el proceso de abliteration reduce las tasas de rechazo (4,0% en HarmBench frente al 92,5% del original), lo que lo hace util en investigacion sobre seguridad, red teaming y evaluacion de modelos sin bloqueos excesivos.
- Asistentes multilingues: con soporte de mas de 140 idiomas, es adecuado para atencion o documentacion en entornos con varios idiomas.
- Despliegue local con memoria limitada: los 32,6 GB de pesos en FP4 frente a un checkpoint BF16 completo reducen los requisitos de memoria para ejecutar un modelo de 31B en workstations y GPUs de consumo.

## Benchmarks y rendimiento

El autor ha retirado las puntuaciones de precision que publico inicialmente en la model card, porque se midieron con una escala separada por capa, mientras que vLLM fusiona algunas capas y usa una unica escala por grupo; ademas, los textos de prueba carecian del token de inicio `<bos>` que espera Gemma 4. No hay, por tanto, resultados de benchmarks de precision fiables en la informacion disponible. Los unicos datos publicados son las metricas de rechazo del proceso de abliteration:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal |
|---|---:|---:|---:|
| google/gemma-4-31B-it | 92,5% (185/200) | 0,0% (0/50) | 2,5% |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 32,6 GB; la cache para un contexto de 32K ocupa 6,5 GB adicionales (segun el autor).
- GPU recomendadas: el formato NVFP4 (FP4) esta pensado para GPUs con soporte de FP4, como las de la generacion Blackwell de NVIDIA; no se proporcionan modelos concretos en la informacion disponible.
- GPU de consumo: no disponible para confirmar; el volumen total (32,6 GB de pesos + cache) supera la VRAM tipica de una RTX 4090 de 24 GB, por lo que no cabe en una unica GPU de consumo estandar sin offloading.
- Opciones de despliegue: el autor indica que este repositorio no arranca en las versiones actuales de vLLM (problema conocido del 23 de diciembre de 2026 por nombres de capas y escalas); sugiere usar el modelo original google/gemma-4-31B-it o los archivos GGUF de hletrd/gemma-4-31B-it-Uncensored-GGUF con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-NVFP4 | 31B (denso, FP4) | hasta 256K (407,409) | Sin benchmarks de precision fiables; rechazo 4,0% en HarmBench | apache-2.0 | Hugging Face (242 descargas) |
| google/gemma-4-31B-it | 31B (denso, BF16) | hasta 256K (407,409) | Referencia del modelo base; rechazo 92,5% en HarmBench | Apache 2.0 (segun model card) | Hugging Face, oficial |
| hletrd/gemma-4-31B-it-Uncensored (BF16) | 31B (denso, BF16) | hasta 256K (407,409) | Sin benchmarks de precision fiables; rechazo 4,0% en HarmBench | apache-2.0 | Hugging Face |
| hletrd/gemma-4-31B-it-Uncensored-GGUF | 31B (denso, GGUF) | hasta 256K (407,409) | No disponible | apache-2.0 | Hugging Face; ejecutable con llama.cpp |

## Limitaciones y advertencias

- El repositorio no arranca en las versiones actuales de vLLM (problema conocido del 23 de diciembre de 2026): la configuracion de cuantizacion no coincide con los nombres de capas de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona. El autor advierte de que la precision en vLLM sera menor que la anunciada y anuncia una version corregida.
- Las puntuaciones de precision publicadas originalmente han sido retiradas por el propio autor por metodologia incorrecta; no hay datos de calidad fiables sobre esta cuantizacion.
- El proceso de abliteration elimina en gran medida los mecanismos de rechazo (HarmBench 4,0% frente a 92,5% del original); esto implica una reduccion sustancial de las salvaguardas frente a contenido danino y supone un riesgo si se despliega sin filtros adicionales.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas: la model card del modelo base declara mas de 140 idiomas, pero no se detalla el rendimiento por idioma ni el impacto de la cuantizacion FP4 en cada uno.
- Uso comercial: la licencia declarada es apache-2.0, compatible con uso comercial; sin embargo, el modelo base procede de Google DeepMind y la model card enlaza a la licencia especifica de Gemma 4, por lo que conviene revisar ambas condiciones.
- Impacto de la cuantizacion: los pesos de vision se mantienen en BF16, pero los pesos de lenguaje en FP4 pueden degradar tareas sensibles a la precision; no hay evaluacion publicada de esta degradacion.
- Sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pesos BF16 sin censura: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Archivos GGUF: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind: https://deepmind.google/models/gemma/
