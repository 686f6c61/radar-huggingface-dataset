# mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF

## Resumen

Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF es la version cuantizada en formato GGUF de un modelo multimodal de vision-lenguaje (VLM) derivado de la familia Gemma 4 de 12B, publicado por mradermacher a partir del checkpoint base master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated. El checkpoint original ha sido modificado mediante "abliteration" y un ajuste orientado a retirar las capas de rechazo del modelo, de modo que el resultado es un modelo "uncensored" que responde a peticiones que el modelo base tenderia a declinar. El repositorio incluye cuantizaciones estaticas en GGUF mas un suplemento multimodal (mmproj) para habilitar la entrada de imagenes en llama.cpp y entornos compatibles.

El modelo cuenta con 11.907.350.576 parametros totales (aproximadamente 12B), se distribuye bajo licencia Apache 2.0 y esta etiquetado para ingles (`en`). Su relevancia practica radica en que permite ejecutar localmente un VLM de 12B en GPUs de consumo: la cuantizacion Q4_K_M ocupa 7,5 GB y la Q8_0 12,8 GB, frente a los 83,7 GB del repositorio completo con todas las variantes. No se dispone de informacion publicada sobre longitud de contexto, composicion de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de vision-lenguaje; familia Gemma) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 83,7 GB con todas las variantes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de las etiquetas `multimodal` y `vlm` y la referencia a la familia Gemma 4. Las etiquetas de la model card estatica confirman que se generaron cuantizaciones estaticas con `quantize_version: 2` y `output_tensor_quantised: 1`, y que la conversion es de tipo Hugging Face. El checkpoint de origen (`master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated`) ha sido sometido a abliteration, una tecnica que elimina la direccion de rechazo en los pesos de atencion/MLP, y a un ajuste adicional para reducir la tendencia del modelo a negarse a cumplir peticiones. El suplemento multimodal (`mmproj-*.gguf`) es el proyector que permite pasar imagenes al modelo en llama.cpp.

No hay datos publicados en la informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. Tampoco se detalla si hay decodificacion especulativa, atencion lineal o mecanismos de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen + texto), segun las etiquetas `multimodal`, `vlm` y `conversational`.
- Modelo modificado para reducir rechazos ("uncensored" / "abliterated"), lo que permite responder a peticiones que el modelo Gemma original tenderia a declinar.
- Soporte en llama.cpp y derivados (Ollama, LM Studio, etc.) mediante los ficheros GGUF y el mmproj, con `endpoints_compatible` en las etiquetas del Hub.
- Uso en pipelines `transformers`/`gguf` segun `library_name: transformers`.
- Capacidad de tool calling, agentes, multi-step reasoning o modo thinking: no documentada en la informacion disponible.
- Idiomas: solo ingles (`en`); no se documentan capacidades multilingues adicionales.

## Casos de uso

- Generacion local de descripciones de imagenes: cargando el GGUF y el mmproj-f16 en llama.cpp, el modelo procesa imagenes y produce texto en un portatil con GPU de 8-12 GB, sin depender de API externa.
- Procesamiento de documentos escaneados en un entorno aislado: la variante Q4_K_M (7,5 GB) cabe en una RTX 4060 Ti de 16 GB o en una RTX 4090 y permite extraer texto y responder preguntas sobre facturas o formularios.
- Prototipado de asistentes conversacionales sin restricciones de contenido: para investigacion en seguridad o analisis de robustez, la version abliterated permite estudiar respuestas sin el filtro de rechazo del modelo original.
- Evaluacion de tecnicas de abliteration y del impacto de la cuantizacion GGUF en modelos VLM: el repositorio ofrece hasta 11 cuantizaciones distintas, lo que facilita estudios comparativos de degradacion de calidad.
- Despliegue en aplicaciones `endpoints_compatible`: el tag del Hub indica compatibilidad con endpoints tipo OpenAI, lo que permite sustituir un endpoint de chat multimodal por este modelo autoalojado.
- Investigacion academica con modelos de 12B en GPU de consumo: la combinacion de cuantizacion Q5_K_M (8,6 GB) y proyector Q8_0 (0,3 GB) permite correr inferencia multimodal con calidad cercana al original en una RTX 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales; unicamente hace referencia a una grafica externa de perplejidad (`quantpplgraph.png`) para comparar tipos de cuantizacion.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin KV cache): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Anadir ~0,2-0,3 GB para el mmproj.
- Cabe en GPU de consumo: Q4_K_M cabe en GPUs de 8 GB justas (RTX 3060 Ti/4060) con contexto corto; Q5_K_M y Q6_K recomiendan 10-12 GB (RTX 3080 12GB, RTX 4070 Ti); Q8_0 requiere 16 GB o mas (RTX 4080/4090, RTX 4060 Ti 16GB).
- GPU recomendadas para produccion: A100 80GB, H100, L40S o RTX 4090, aunque el modelo es preferentemente de despliegue local por su tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp (con soporte mmproj); tambien es posible cargar el checkpoint original con `transformers` si se dispone de VRAM suficiente (~24 GB en bf16/fp16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF | 11,9B | no disponible | en | Apache 2.0 | GGUF | Abliterated, multimodal, multiples quants |
| master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated | 11,9B | no disponible | en | Apache 2.0 | safetensors (checkpoint original) | Modelo base sin cuantizar |
| mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF | 11,9B | no disponible | en | Apache 2.0 | GGUF (imatrix) | Variante con cuantizacion imatrix/weighted |
| Gemma 4 12B original | 12B (aprox.) | no disponible | multilingue (segun familia) | Gemma Terms (no confirmado) | varios | Modelo oficial con filtros de seguridad |

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", no existe garantia de que rechace peticiones daninas o ilegales; no deberia desplegarse en produccion orientada al publico sin una capa de moderacion adicional.
- La eliminacion de la direccion de rechazo suele degradar ligeramente las capacidades de razonamiento, seguimiento de instrucciones y coherencia a largo plazo en comparacion con el modelo base; no hay benchmarks publicados que lo cuantifiquen.
- La model card solo declara soporte de ingles; el uso en castellano puede degradar notablemente la calidad.
- Riesgo de alucinacion presente, agravado por la modificacion de pesos y por la ausencia de datos de evaluacion.
- La licencia declarada es Apache 2.0, pero al derivar de Gemma 4 conviene verificar las condiciones reales del modelo original (Gemma Terms of Use) antes de uso comercial; la model card no aclara esta cadena de licencias.
- La model card original es una plantilla generada automaticamente por mradermacher; la documentacion tecnica es practicamente inexistente.
- El repositorio ocupa 83,7 GB por acumular todas las cuantizaciones; conviene descargar solo el fichero deseado y el mmproj correspondiente.
- La cuantizacion Q3_K_M esta marcada en la propia model card como "lower quality".

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated
- Variante imatrix: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-i1-GGUF
- Pagina de descarga de cuantizaciones: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-12B-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (referencia citada): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
