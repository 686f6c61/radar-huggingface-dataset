# mradermacher/Breeze-7B-Base-v1_0-GGUF

## Resumen

Breeze-7B-Base-v1_0 es un modelo de lenguaje de 7.487 millones de parametros desarrollado por MediaTek Research, derivado de la familia Mistral-7B y especializado en chino tradicional e ingles. Esta ficha cubre la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base resuelve la necesidad de un LLM de tamano medio con buen rendimiento en chino tradicional, un idioma con menos cobertura en la mayoria de modelos occidentales.

La relevancia de esta publicacion radica en que MediaTek Research entreno el modelo base sobre el checkpoint de Mistral-7B con un corpus adicional de chino tradicional, manteniendo la licencia Apache 2.0. La version GGUF de mradermacher ofrece 11 cuantizaciones estaticas desde Q2_K (3,0 GB) hasta f16 (15,1 GB), lo que facilita el despliegue en estaciones de trabajo y GPUs de consumo. Al ser un modelo base (no instruct), esta pensado para fine-tuning y para tareas de continuacion de texto, no para dialogo directo sin ajuste adicional.

El contexto y la arquitectura heredan las caracteristicas de Mistral-7B, aunque la model card del cuantizador no detalla estos datos. La ficha se completa con la informacion disponible en Hugging Face y en la model card del cuantizador, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B, segun el modelo base) |
| Parametros totales | 7.487.098.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh (chino tradicional), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Breeze-7B-Base-v1_0 de MediaTek Research se construye sobre la arquitectura de Mistral-7B, un transformer decoder-only con atencion de ventana deslizante (sliding window attention) y normalizacion RMSNorm. La model card del cuantizador no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados, pero el modelo base se presenta como un modelo bilingue chino tradicional/ingles afinado a partir de Mistral-7B. No se dispone de informacion sobre si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo base, es previsible que no incluya alineamiento conversacional.

La version cuantizada de mradermacher aplica cuantizacion estatica sobre los pesos en formato Hugging Face convertidos a GGUF, con un proceso de conversion identificado como `convert_type: hf` y `output_tensor_quantised: 1`. El autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (`Breeze-7B-Base-v1_0-i1-GGUF`), lo que sugiere que las versiones aqui listadas son cuantizaciones estaticas sin calibracion imatrix. No se detalla si hubo decodificacion especulativa ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto y continuacion de texto en chino tradicional e ingles, al ser un modelo base sin alineamiento instruct.
- Razonamiento y comprension lectora en ambos idiomas, heredados del entrenamiento sobre Mistral-7B mas el corpus adicional de chino tradicional.
- Capacidad de fine-tuning para tareas especificas (clasificacion, extraccion, resumen) al ser un modelo base.
- Soporte de tool calling / function calling: no disponible de forma nativa (modelo base, sin plantilla de herramientas).
- Soporte de agentes y multi-step reasoning: no disponible de forma nativa sin ajuste instruct.
- Capacidades multilingues limitadas a chino tradicional e ingles; no se declaran otros idiomas.
- Sin capacidades de vision, audio ni modo thinking.

## Casos de uso

- Fine-tuning para tareas de procesamiento de lenguaje natural en chino tradicional: el modelo base sirve como punto de partida para ajustar clasificadores, extractores de entidades o resumidores sobre corpus en chino tradicional, aprovechando su vocabulario y entrenamiento especifico en ese idioma.
- Generacion de texto en chino tradicional en produccion: con cuantizaciones Q4_K_M (4,6 GB) o Q5_K_M (5,4 GB) se puede desplegar en una GPU de consumo para tareas de continuacion de texto y generacion asistida.
- Traduccion chino tradicional-ingles: el modelo bilingue puede emplearse como base para sistemas de traduccion tras un ajuste fino supervisado, o directamente para traduccion zero-shot en tareas de continuacion.
- Investigacion academica sobre modelos bilingues de tamano medio: su licencia Apache 2.0 y su tamano de 7B lo hacen adecuado para experimentos reproducibles en entornos con recursos limitados.
- Despliegue en entornos con restricciones de hardware: las cuantizaciones Q2_K (3,0 GB) y Q3_K_S (3,4 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o en CPU mediante llama.cpp.
- Base para modelos especializados en dominios concretos de habla china: el modelo puede afinarse para atencion al cliente, analisis de documentos legales o generacion de contenido en chino tradicional, donde otros modelos de 7B tienen menor cobertura.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 11 variantes de cuantizacion, lo que permite estudiar el impacto de la cuantizacion en la perplejidad y calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni otras evaluaciones, y la model card del modelo base no se ha proporcionado en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,0 GB, Q3_K_S ~3,4 GB, Q3_K_M ~3,8 GB, Q3_K_L ~4,1 GB, IQ4_XS ~4,2 GB, Q4_K_S ~4,4 GB, Q4_K_M ~4,6 GB, Q5_K_S ~5,3 GB, Q5_K_M ~5,4 GB, Q6_K ~6,2 GB, Q8_0 ~8,1 GB, f16 ~15,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M; en GPUs de 4 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Breeze-7B-Base-v1_0 (esta ficha, GGUF) | 7,49B | no disponible | zh, en | Apache 2.0 | GGUF |
| Mistral-7B-v0.1 (base) | 7,24B | 8K (segun model card original) | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2-7B (base) | 7,62B | 32K (segun model card original) | multilingue (incluye zh) | Apache 2.0 | safetensors, GGUF |
| Yi-6B (base) | 6,06B | 4K (segun model card original) | zh, en | Apache 2.0 | safetensors, GGUF |

Nota: los datos de contexto y parametros de los modelos comparados provienen de sus model cards publicas y pueden variar; no se dispone de benchmarks comparativos en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no esta alineado para dialogo ni sigue instrucciones de forma fiable sin un ajuste fino adicional.
- Riesgo de alucinacion: como todo LLM, puede generar contenido factualmente incorrecto, especialmente en tareas de conocimiento sin contexto.
- Cobertura limitada de idiomas: solo se declaran chino tradicional e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al derivar de Mistral-7B y entrenarse con corpus web, es probable que herede sesgos de esos datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original y las condiciones de los datos de entrenamiento.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_S; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre la longitud de contexto real del modelo base en esta ficha; conviene consultar la model card de MediaTek-Research antes de desplegar con contextos largos.
- El repositorio tiene un tamano de 66,4 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio considerable; se recomienda descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Breeze-7B-Base-v1_0-GGUF
- Modelo base original: https://huggingface.co/MediaTek-Research/Breeze-7B-Base-v1_0
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Breeze-7B-Base-v1_0-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Breeze-7B-Base-v1_0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
