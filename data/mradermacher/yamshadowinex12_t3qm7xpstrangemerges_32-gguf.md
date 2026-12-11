# mradermacher/YamshadowInex12_T3qm7xpStrangemerges_32-GGUF

## Resumen

YamshadowInex12_T3qm7xpStrangemerges_32-GGUF es una recopilación de cuantizaciones GGUF estáticas del modelo de fusión YamshadowInex12_T3qm7xpStrangemerges_32, publicado originalmente por MaziyarPanahi. El repositorio lo mantiene mradermacher, conocido en Hugging Face por generar versiones cuantizadas de modelos de terceros para su uso en herramientas como llama.cpp, Ollama o LM Studio. No se trata, por tanto, de un modelo entrenado desde cero, sino de una distribución de pesos ya fusionados (merge) en formato GGUF con distintos niveles de compresión.

El modelo subyacente es un transformer denso de 7.241.732.096 parámetros (aproximadamente 7,2 mil millones), orientado a generación de texto en inglés. Al tratarse de una fusión de modelos, no dispone de una model card técnica detallada que documente arquitectura interna, datos de entrenamiento o proceso de alineación; la información disponible se limita a los metadatos del repositorio y a la tabla de cuantizaciones ofrecida.

La relevancia de esta ficha radica en su utilidad práctica: permite desplegar un modelo de 7B en hardware de consumo mediante cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). Es un ejemplo típico del ecosistema de cuantización comunitaria, donde el valor no está en la innovación arquitectónica sino en la accesibilidad del modelo en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica la variante exacta en la informacion disponible) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se trata de un transformer denso de aproximadamente 7,2 mil millones de parametros, segun el recuento de tensores en Safetensors del modelo original. Al ser un merge (fusion) de modelos, el proceso de creacion consistio presumiblemente en la combinacion de pesos de dos o mas modelos mediante alguna tecnica de merging (como SLERP, TIES o DARE), aunque no se especifica cual.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La model card del repositorio de cuantizacion se limita a listar los ficheros GGUF y a remitir a la documentacion generica de TheBloke sobre el uso de este formato. No se dispone de informacion sobre la longitud de contexto del modelo base.

## Capacidades

- Generacion de texto en ingles: el modelo esta orientado a tareas de generacion de lenguaje natural, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no hay informacion que confirme capacidades especializadas en matematicas, programacion o razonamiento logico.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado local de generacion de texto: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB), el modelo puede ejecutarse en GPUs de consumo como la RTX 3060 o RTX 4060 Ti, permitiendo experimentar con generacion de texto sin depender de servicios en la nube.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q2_K (2,8 GB) permite cargar el modelo en GPUs con 4 GB de VRAM o incluso en CPU con RAM suficiente, util para pruebas de integracion en pipelines de CI.
- Generacion de texto offline en aplicaciones de escritorio: integrable mediante llama.cpp u Ollama en herramientas de escritorio que requieran generacion de texto sin conexion, con la ventaja de la licencia Apache 2.0.
- Experimentacion con tecnicas de merging: al ser un modelo fusionado, sirve como caso de estudio para investigadores que quieran evaluar el comportamiento de merges de 7B en tareas de generacion, comparando las distintas cuantizaciones.
- Fine-tuning ligero sobre GGUF: aunque el formato GGUF no es el ideal para entrenamiento, las versiones f16 o Q8_0 pueden servir como base para experimentos de adaptacion con LoRA en entornos de investigacion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion, lo que permite medir el impacto de la compresion en la perplejidad y la calidad de generacion, util para calibrar el trade-off calidad/tamano en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~2,8 GB (cabe en GPUs de 4 GB)
  - Q3_K_M: ~3,6 GB (cabe en GPUs de 4-6 GB)
  - Q4_K_M: ~4,5 GB (recomendada para GPUs de 6-8 GB)
  - Q5_K_M: ~5,2 GB (GPUs de 8 GB)
  - Q6_K: ~6,0 GB (GPUs de 8 GB)
  - Q8_0: ~7,8 GB (GPUs de 10-12 GB)
  - f16: ~14,6 GB (GPUs de 16-24 GB)
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100 para las versiones de mayor precision.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) en GPUs con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en Safetensors, transformers con text-generation-inference o vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| YamshadowInex12_T3qm7xpStrangemerges_32-GGUF | 7,2B | no disponible | Apache 2.0 | GGUF, Safetensors | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | Apache 2.0 | Safetensors, GGUF | Hugging Face, Ollama |
| Llama-3.1-8B-Instruct | 8,0B | 128k | Llama 3.1 Community License | Safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5-7B-Instruct | 7,6B | 128k | Apache 2.0 | Safetensors, GGUF | Hugging Face, Ollama |

La comparativa se limita a parametros, contexto, licencia y disponibilidad, ya que no hay datos de rendimiento del modelo Yamshadow en la informacion disponible. Los modelos alternativos citados cuentan con documentacion tecnica completa y benchmarks publicados, mientras que el modelo objeto de esta ficha carece de ellos.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no se documentan datos de entrenamiento, arquitectura interna, contexto maximo ni proceso de alineacion, lo que dificulta evaluar su calidad y sesgos.
- Riesgo de alucinacion: al no haber informacion sobre el proceso de entrenamiento ni evaluaciones, no es posible descartar alucinaciones en produccion.
- Idioma limitado al ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de modelos de terceros, conviene verificar las licencias de los modelos originales que lo componen.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar notablemente la coherencia del texto; se recomienda Q4_K_M o superior para uso real.
- Sin soporte de tool calling ni agentes: no hay evidencia de que el modelo soporte function calling, lo que limita su uso en pipelines de agentes.
- Repositorio de cuantizacion, no modelo original: para obtener documentacion completa, debe consultarse el repositorio base de MaziyarPanahi, que tampoco ofrece informacion detallada segun los metadatos disponibles.
- Fecha de actualizacion futura: el repositorio figura actualizado en 2026-12-11, lo que puede indicar revisiones posteriores no reflejadas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/YamshadowInex12_T3qm7xpStrangemerges_32-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_T3qm7xpStrangemerges_32
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#YamshadowInex12_T3qm7xpStrangemerges_32-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
