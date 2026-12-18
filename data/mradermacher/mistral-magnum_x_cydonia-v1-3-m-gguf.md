# mradermacher/Mistral-magnum_X_Cydonia-v1.3-M-GGUF

## Resumen

Mistral-magnum_X_Cydonia-v1.3-M-GGUF es la version cuantizada en formato GGUF del modelo Mistral-magnum_X_Cydonia-v1.3-M, un merge de modelos de la familia Mistral creado por el usuario Kaoeiri y cuantizado por mradermacher. El modelo original ha sido generado mediante mergekit, una herramienta de fusion de pesos que combina varios modelos base para obtener un modelo resultante con capacidades agregadas. Con 22.247.282.688 parametros (aproximadamente 22,2 mil millones), se situa en la categoria de modelos de tamano medio-grande, adecuado para despliegue en GPUs de gama alta o configuraciones multi-GPU.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas en GGUF con distintos niveles de compresion (desde Q2_K de 8,4 GB hasta Q8_0 de 23,7 GB), lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs consumer con 12 GB de VRAM hasta estaciones de trabajo con 24 GB o mas. El modelo esta orientado a conversacion en ingles y su licencia no esta especificada en la informacion disponible, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (merge de modelos Mistral mediante mergekit) |
| Parametros totales | 22.247.282.688 (~22,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers/safetensors |
| Modelo base | Kaoeiri/Mistral-magnum_X_Cydonia-v1.3-M |
| Tamano del repositorio | 151,4 GB |
| Libreria | transformers |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo es un merge de pesos generado con mergekit, una herramienta que combina los tensores de varios modelos base mediante tecnicas de fusion (como SLERP, TIES, DARE o linear merge). Al tratarse de un merge, no existe un entrenamiento adicional desde cero: las capacidades del modelo resultante son una combinacion de las de los modelos originales que componen la fusion. La arquitectura subyacente es de tipo transformer, coherente con la familia Mistral, con aproximadamente 22,2 mil millones de parametros totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning adicional sobre el merge. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), lo que significa que los tensores se cuantizan de forma uniforme sin usar imatrix; existe una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Mistral-magnum_X_Cydonia-v1.3-M-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones, heredado de los modelos Mistral que componen el merge.
- Capacidad de codigo y matematicas: no documentada explicitamente, pero plausible por la familia base; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Chat conversacional en ingles: el modelo puede gestionar conversaciones multi-turno en ingles con un perfil de asistente generalista, aprovechando su tamano de ~22 B para mantener coherencia en dialogos largos. Es adecuado para prototipos de asistentes en entornos de habla inglesa.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (13,4 GB) y Q5_K_M (15,8 GB), puede ejecutarse en GPUs consumer de 16-24 GB con llama.cpp u Ollama, lo que permite experimentar con un modelo de 22 B sin infraestructura cloud.
- Evaluacion de merges de modelos: investigadores interesados en tecnicas de model merging pueden usar esta version cuantizada para comparar el comportamiento del merge frente a los modelos originales sin necesidad de cargar los pesos completos en fp16.
- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion de articulos, guiones o contenido editorial en ingles, con la ventaja de un coste de inferencia reducido al usar cuantizaciones Q4 o Q5.
- Fine-tuning ligero sobre el modelo base: aunque esta ficha describe la version GGUF, el modelo base en transformers (safetensors) puede servir como punto de partida para LoRA o QLoRA en tareas especificas en ingles.
- Servicio de inferencia con endpoints compatibles: los tags indican "endpoints_compatible", por lo que puede desplegarse en plataformas que consumen modelos GGUF via API compatible con OpenAI, como servidores locales con llama.cpp server.
- Pruebas de robustez y alucinacion: al ser un merge no documentado, puede usarse en entornos de evaluacion para medir como afecta la fusion de pesos a la tendencia a alucinar en comparacion con los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluyendo overhead de contexto):
  - Q2_K (8,4 GB): ~10-11 GB de VRAM.
  - Q3_K_M (10,9 GB): ~12-13 GB de VRAM.
  - Q4_K_S / Q4_K_M (12,8-13,4 GB): ~14-16 GB de VRAM.
  - Q5_K_M (15,8 GB): ~17-19 GB de VRAM.
  - Q6_K (18,4 GB): ~20-22 GB de VRAM.
  - Q8_0 (23,7 GB): ~25-27 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; A100 40 GB o H100 80 GB para Q8_0 y contextos largos; RTX 3090 (24 GB) como alternativa consumer para cuantizaciones medias.
- Cabe en GPU consumer: si, en GPUs de 16 GB o mas con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con GGUF; para el modelo base en transformers, vLLM o TGI si se dispone de VRAM suficiente en fp16/bf16 (aproximadamente 45 GB para pesos en fp16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-magnum_X_Cydonia-v1.3-M-GGUF (este) | ~22,2 B | No disponible | No disponible | GGUF | Hugging Face (247 descargas) |
| Mistral-magnum_X_Cydonia-v1.3-M (base) | ~22,2 B | No disponible | No disponible | safetensors/transformers | Hugging Face |
| Mistral-magnum_X_Cydonia-v1.3-M-i1-GGUF | ~22,2 B | No disponible | No disponible | GGUF con imatrix | Hugging Face |
| Mistral Small 22B (referencia de familia) | ~22 B | 32K (segun version) | Apache 2.0 (segun version) | safetensors, GGUF | Hugging Face |

La comparativa con modelos de la misma categoria es limitada porque no se dispone de datos de benchmarks ni de licencia del modelo base. La alternativa mas directa es el propio modelo base sin cuantizar y la version con cuantizaciones imatrix del mismo autor, que suele ofrecer mejor calidad por tamano. Frente a Mistral Small 22B, este merge no documenta contexto ni licencia, por lo que la comparacion cuantitativa no es posible con la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio del modelo base antes de usarlo en produccion.
- Modelo solo en ingles: los metadatos indican unicamente "en", por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Merge no documentado: al ser un merge de pesos sin model card detallada del autor original, se desconocen los modelos componentes, el metodo de fusion exacto y las capacidades resultantes verificadas.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion; los merges pueden heredar y amplificar sesgos o errores de los modelos originales.
- Contexto desconocido: no se documenta la longitud de contexto soportada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Cuantizaciones estaticas sin imatrix: las versiones de este repositorio no usan imatrix, por lo que a igualdad de tamano pueden perder mas calidad que las versiones i1-GGUF del mismo autor.
- Bajo numero de descargas (247) y cero likes: el modelo tiene poca validacion comunitaria, lo que reduce la confianza en su estabilidad en produccion.
- Repositorio muy grande (151,4 GB): descargar el repositorio completo es costoso; se recomienda descargar solo el archivo GGUF de la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Mistral-magnum_X_Cydonia-v1.3-M-GGUF
- Modelo base: https://huggingface.co/Kaoeiri/Mistral-magnum_X_Cydonia-v1.3-M
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Mistral-magnum_X_Cydonia-v1.3-M-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Mistral-magnum_X_Cydonia-v1.3-M-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
