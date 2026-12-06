# mradermacher/Nidum-gemma-3-27B-it-Uncensored-GGUF

## Resumen

Nidum-gemma-3-27B-it-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo lemuralabs/Gemma-3-27B-it-Uncensored, un ajuste fino del Gemma 3 de 27.000 millones de parametros de Google orientado a eliminar el comportamiento de rechazo (uncensoring) del modelo original. El trabajo de cuantizacion lo firma mradermacher, un autor prolifico en el ecosistema GGUF conocido por publicar versiones estaticas e imatrix de modelos populares para su uso en llama.cpp y herramientas compatibles.

El modelo base conserva la arquitectura transformer de Gemma 3 con 27.009.346.304 parametros totales y capacidades multimodales (el repositorio incluye ficheros mmproj para el proyector de vision). Al tratarse de una cuantizacion, no aporta mejoras de rendimiento sobre el modelo original: su valor esta en empaquetar los pesos en formatos de 2 a 8 bits para que puedan ejecutarse en hardware de consumo, desde GPUs con 12 GB hasta estaciones con 24 GB o mas.

Es relevante para desarrolladores que necesitan desplegar un modelo de 27B con capacidades conversacionales y multimodales en local, sin dependencia de API, y que aceptan las implicaciones de un modelo sin censura. La licencia es la Gemma original, lo que impone restricciones de uso comercial que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), multimodal con proyector de vision |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 27B) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants imatrix en repositorio i1-GGUF |
| Idiomas soportados | en (segun la model card) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Gemma 3 27B instruct, un transformer denso con atencion multimodal (vision y texto) desarrollado por Google. La model card del repositorio de cuantizacion no detalla el dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO adicionales; solo indica que se trata de una version "uncensored" del modelo instruct, lo que implica la eliminacion o reduccion del comportamiento de rechazo ante peticiones que el modelo original filtraria.

La cuantizacion se ha realizado con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando quants estaticos que preservan la estructura del tokenizador y del proyector multimodal. No se documentan innovaciones arquitectonicas propias: el valor tecnico esta en la fidelidad de la conversion a GGUF y en la disponibilidad de un amplio rango de tamanos (desde 10,6 GB en Q2_K hasta 28,8 GB en Q8_0) para adaptarse a distintos presupuestos de VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Gemma 3 27B instruct.
- Razonamiento y respuesta a instrucciones en ingles (idioma declarado en la model card).
- Procesamiento de imagenes mediante el proyector multimodal incluido (ficheros mmproj Q8_0 y f16).
- Comportamiento sin censura: menor probabilidad de rechazo ante peticiones que el modelo original bloquearia.
- Compatibilidad con llama.cpp y ecosistema GGUF (Ollama, LM Studio, koboldcpp, etc.).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este ajuste concreto.
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional de 27B: con el quant Q4_K_M (16,6 GB) puede ejecutarse en una GPU de 24 GB como la RTX 4090, ofreciendo respuestas de calidad cercana al modelo completo sin depender de API externa.
- Investigacion sobre alineacion y censura: el modelo permite estudiar como varia el comportamiento de rechazo entre el Gemma 3 original y su version uncensored, util para analisis de sesgos y seguridad en LLMs.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que el modelo original rechazaria por contenido sensible, con la advertencia de que el contenido generado debe revisarse.
- Procesamiento de imagenes en local: usando los ficheros mmproj junto con un quant de texto, se pueden describir imagenes o extraer informacion de documentos escaneados en un entorno sin conexion.
- Prototipado rapido en estaciones de trabajo: los quants Q2_K (10,6 GB) y Q3_K_S (12,3 GB) permiten probar el modelo en GPUs de 12-16 GB antes de escalar a quants mayores.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta Q8_0, lo que facilita medir la degradacion de calidad por nivel de cuantizacion en tareas concretas.
- Fine-tuning posterior o destilacion: partir de los pesos safetensors del modelo base (no del GGUF) para adaptaciones adicionales, usando el GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~10,6 GB; Q3_K_S ~12,3 GB; Q4_K_M ~16,6 GB; Q5_K_M ~19,4 GB; Q6_K ~22,3 GB; Q8_0 ~28,8 GB.
- El proyector multimodal anade 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) valida para Q4 y Q5.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui; vLLM y TGI no consumen GGUF de forma nativa (requieren el modelo base en safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nidum-gemma-3-27B-it-Uncensored-GGUF | 27,0B | no disponible | gemma | GGUF | Version uncensored cuantizada; vision via mmproj |
| Gemma 3 27B IT (original) | 27,0B | no disponible | gemma | safetensors, GGUF | Modelo oficial con filtros de seguridad |
| Mistral Small 3 (24B) | 24B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa densa con licencia permisiva |
| Qwen2.5 32B Instruct | 32,5B | no disponible | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Mayor tamano y licencia mas laxa |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sensible, ofensivo o inseguro que el Gemma 3 original bloquearia; requiere revision humana en produccion.
- Riesgo de alucinacion inherente a los LLM de 27B, no mitigado por el ajuste fino.
- Idioma declarado unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar.
- La model card no documenta el dataset de ajuste fino ni los metodos de alineacion, lo que dificulta evaluar sesgos introducidos.
- Los quants de baja calidad (Q2_K, Q3_K_M) degradan notablemente la coherencia; mradermacher recomienda Q4_K_S o superior para uso real.
- No hay datos de benchmarks ni de contexto maximo verificados para este ajuste concreto.
- El repositorio ocupa 188,1 GB; la descarga completa no es necesaria, basta con el quant elegido y, si se usa vision, el mmproj correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nidum-gemma-3-27B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/lemuralabs/Gemma-3-27B-it-Uncensored
- Quants imatrix: https://huggingface.co/mradermacher/Nidum-gemma-3-27B-it-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nidum-gemma-3-27B-it-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de quant (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
