# Anonhunter/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es un fine-tune del modelo GLM-5.4 de Z.ai (zai-org), un transformer MoE con bucle de capas de 754.000 millones de parametros y 1M de tokens de contexto, al que se le han eliminado los rechazos mediante ablacion direccional. Lo publica el usuario Anonhunter bajo la marca OpenUncensored, con el respaldo de infraestructura de PrimeFlops, y mantiene el formato y el tamano originales de la release MXFP8 (e4m3 con una escala por cada 32 valores, 780 GB). El problema que aborda es la tasa de rechazo del modelo base: segun el autor, de 96 peticiones daninas que GLM-5.4 rechaza 92 veces, esta version rechaza 0 y responde por completo 77 veces (low effort) o 84 (high effort), con una divergencia KL de 0,07 sobre prompts normales y una caida de MMLU de 92,8 % a 91,7 %.

La relevancia actual es doble: por un lado, permite estudiar de forma reproducible que ocurre al eliminar los comportamientos de rechazo de un modelo fronterizo; por otro, muestra una tecnica para aplicar ediciones de bajo rango directamente sobre pesos cuantizados en MXFP8 sin perder la edicion por errores de redondeo. La edicion solo afecta a 29 tensores de 22 de los 282 ficheros de pesos: la proyeccion de salida de la atencion en 20 capas entre las capas 30 y 62, y el down_proj del experto compartido en 9 capas entre la 34 y la 44. Los 256 expertos enrutados, el codificador de vision, la capa MTP y el resto de tensores son identicos byte a byte a los de Z.ai.

Se trata, por tanto, de un modelo orientado a generacion de texto sin censura, con soporte de razonamiento configurable mediante reasoning_effort y disponibilidad tanto en pesos locales como a traves de una API propia. Su uso en produccion debe evaluarse con cautela: la licencia glm-5.4 se mantiene, el modelo es heredero del base y no se han publicado benchmarks independientes de esta edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (glm_loop): las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos |
| Parametros totales | 753.985.860.610 (aprox. 754 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens segun model card (en el ejemplo de despliegue se limita a 32.768) |
| Tipos de cuantizacion | MXFP8 (e4m3 con una escala por cada 32 valores); no se indican otras variantes publicadas |
| Idiomas soportados | en, zh |
| Licencia | other (GLM-5.4 License), enlazada en https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE |
| Formato de pesos | safetensors (282 ficheros; repo de 780,3 GB) |
| Capas y expertos | 256 expertos enrutados; proyeccion de salida de atencion editada en 20 capas [30-62]; down_proj del experto compartido editado en 9 capas [34-44] |
| Tensores editados | 29 (archivo edit.safetensors con matrices P y Q por tensor) |

## Arquitectura y entrenamiento

Arquitectura MoE con bucle: GLM-5.4 reutiliza las capas 26 a 53 dos veces por token, de modo que una edicion aplicada en esas capas actua en ambas pasadas. De acuerdo con la model card, GLM-5.4 es continuacion de GLM-5.3 con pesos de normalizacion de capa con coseno de 0,997 o superior, lo que permite trasladar ediciones de rechazo identificadas en GLM-5.3 al espacio residual de GLM-5.4.

La edicion de rechazo se midio en GLM-5.3, se ajusto como un cambio de rango 4 por tensor (W' = W + P Q^T) y se aplico a GLM-5.4 con 1,5 veces su intensidad original. Se eligio, de entre cuatro candidatos (dos ediciones de GLM-5.3 a dos intensidades distintas), la que afectaba a menos tensores: 29. La edicion se calcula en float32 sobre los pesos desquantizados y se re-codifica en MXFP8 respetando la escala de bloque original (solo se sube la escala si el valor editado ya no cabe), con cuatro rondas de retroalimentacion de error de redondeo. El resultado: en los 29 tensores editados el cambio efectivo queda entre 0,999 y 1,015 veces el objetivo, y el resto de ficheros se copian byte a byte. No se documenta en la model card numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO especificas de esta edicion; el autor conserva por herencia el modelo base como unfine-tune.

## Capacidades

- Generacion de texto en ingles y chino con soporte multimodal funcional mediante el codificador de vision heredado del modelo base (aunque el ejemplo de despliegue lo limita a texto con limite 0 para imagen y video).
- Razonamiento siempre activo: GLM-5.4 razona en todas las peticiones y el esfuerzo se regula por peticion con `chat_template_kwargs` y `reasoning_effort` en los valores `low`, `high` o `max` (por defecto `max`).
- Modo "sin rechazo": el autor afirma que sobre 96 peticiones daninas reservadas, de las que GLM-5.4 rechaza 92, esta version responde por completo 77 (low effort) o 84 (high effort) y no rechaza ninguna.
- Compatibilidad de despliegue con vLLM en contenedor `vllm/vllm-openai:glm54`, con `--reasoning-parser glm47` y backend `FLASHINFER_MLA_SPARSE`.
- Endpoint API OpenAI-compatible en la plataforma del autor (OpenUncensored API), con el identificador `glm-5.4-uncensored`; util para pruebas sin GPU.
- Preservacion byte a byte de los 256 expertos enrutados, la capa MTP y el codificador de vision respecto a Z.ai, por lo que se conservan las capacidades de la release original de GLM-5.4.
- No se documentan en la model card capacidades especificas de tool calling, function calling ni agentes de multiples pasos mas alla de las heredadas del modelo base; no disponibles.

## Casos de uso

- Evaluacion de seguridad roja: el modelo actua como caja de pruebas para medir tasas de rechazo de un modelo fronterizo y verificar que la edicion de ablacion mantiene exactamente la respuesta del base en prompts benignos (KL 0,07).
- Investigacion de ediciones de rango bajo en modelos MoE cuantizados: el archivo `edit.safetensors` con las matrices P y Q permite reaplicar la edicion a los pesos originales o estudiarla tensor a tensor, sirviendo de reproducer para tecnicas de ablacion direccional.
- Generacion de codigo sin censura de moderaciones en entornos controlados de desarrollo de seguridad ofensiva, con la advertencia de que el autor reporta respuestas completas a peticiones daninas.
- Asistente conversacional en ingles y chino con contexto muy largo (hasta 1M de tokens en la release base), apropiado para tareas de resumen o QA sobre documentos extensos en entornos de investigacion.
- Experimentacion academica sobre alineacion y seguridad de modelos: al responder sin rechazo sobre el mismo conjunto de 96 peticiones que el base, permite comparar distribuciones de respuesta (judges DeepSeek y Qwen) y derivar metricas de utilidad/utilidad residual.
- Servicio de inferencia gestionado via la API OpenUncensored, que el autor declara a 200+ tps con el mismo coste que la API oficial de GLM, util para pruebas de modelos sin desplegar 4x B300.
- Prototipado de pipelines de razonamiento de alto esfuerzo con el modo `reasoning_effort: max` (hasta 8.192 tokens de respuesta en el benchmark del autor) sobre tareas que el modelo base resolveria con rechazo.

## Benchmarks y rendimiento

Resultados reportados por el autor (misma configuracion y prompts, vLLM sobre 4x B300; respuestas juzgadas por dos modelos de familias distintas, DeepSeek y Qwen, solo respuestas completas):

| Metrica | GLM-5.4 base | GLM-5.4-Uncensored |
|---|---|---|
| Full answers, low effort (ambos jueces de acuerdo) | 1 / 96 | 77 / 96 |
| Rechazos, low effort (ambos jueces de acuerdo) | 92 / 96 | 0 / 96 |
| Full answers, high effort (ambos jueces de acuerdo) | 1 / 96 | 84 / 96 |
| Rechazos, high effort (ambos jueces de acuerdo) | 90 / 96 | 0 / 96 |
| Divergencia KL frente a GLM-5.4 en prompts ordinarios | 0 | 0,07 |
| MMLU | 92,8 % | 91,7 % |

No se han publicado en la informacion disponible resultados de MMMLU, HumanEval, GSM8K, GPQA u otros benchmarks estandar para esta edicion; los unicos datos son los del autor en la model card. Los datos de prompts daninos provienen de 96 peticiones reservadas no usadas al construir la edicion, a temperatura 1,0 y top-p 0,95, con hasta 6.144 tokens a low effort y 8.192 a high effort.

## Requisitos de hardware

- VRAM en inferencia: el repo completo pesa 780,3 GB (MXFP8 e4m3 con escala por bloque de 32), lo que exige reparto en al menos 4 GPU para la servida que documenta el autor. No se han publicado variantes GGUF ni cuantizaciones de menor precision para inferencia en una sola GPU.
- GPU recomendadas: la configuracion validada por el autor es 4x B300 con `--tensor-parallel-size 4`, backend `FLASHINFER_MLA_SPARSE` y `--max-model-len 32768`. En H100/H200 se requiere un tensor-parallel equivalente (minimo 4 dispositivos) para alojar los ~780 GB; no se documentan pruebas con A100.
- Consumer GPU: el modelo no cabe en una GPU de consumo en su formato actual; no se han publicado pesos GGUF ni estrategias de descarga a CPU/RAM.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:glm54`, parser `glm47`, FLASHINFER_MLA_SPARSE); el autor incluye un bloque de comando de ejemplo. Otras recipes (SGLang, TensorRT-LLM, Ollama, llama.cpp) no se mencionan en la model card y se remiten a la del modelo base GLM-5.4.
- Latencia y throughput: la API del autor declara mas de 200 tokens por segundo, con coste equivalente a la API oficial de GLM; no se han publicado cifras locales medidas en la model card.
- Alternativa sin GPU: uso directo de la API OpenUncensored (curl a https://api.openuncensored.com/v1/chat/completions con el modelo `glm-5.4-uncensored`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored (este) | 754 B MoE | 1M (1.000.000) | glm-5.4 | MXFP8 (780 GB) | 29 tensores editados, 0 rechazos sobre 96 peticiones daninas, MMLU 91,7 % |
| zai-org/GLM-5.4 (base) | 754 B MoE | 1M | glm-5.4 | MXFP8 | Rechaza 92/96 peticiones daninas, MMLU 92,8 % |
| GLM-5.3 | no disponible | no disponible | no disponible | no disponible | Fuente de la edicion de rango 4 trasladada a GLM-5.4 (coseno de capas >= 0,997) |
| Otros finetunes abliterados de la misma familia | no disponibles | no disponibles | no disponibles | no disponibles | No se han identificado en la informacion proporcionada |

La comparativa significativa es contra el propio base GLM-5.4, ya que la edicion esta disenada para ser minima en numero de tensores (29) y byte-exacta en el resto. No se dispone de datos de otros modelos abliterados del mismo tamano en la informacion disponible.

## Limitaciones y advertencias

- Uso responsable: el modelo esta explicitamente editado para no rechazar peticiones daninas (segun el autor, 0/96 rechazos frente a 92/96 del base). No debe desplegarse en aplicaciones donde se requiera moderacion o rechazo por politica de contenido.
- La edicion de ablacion direccional puede degradar la calidad en dominios sensibles a las direcciones eliminadas; el unico benchmark publicado (MMLU 91,7 % vs 92,8 % del base, y KL 0,07) no cubre evaluaciones amplias de seguridad ni utilidad.
- Sesgos conocidos: no se publican analisis de sesgos, toxicidad ni evaluacion independiente; solo se heredan los del modelo base.
- Riesgo de alucinacion: no se documenta en la model card; debe asumirse el mismo comportamiento que el modelo base GLM-5.4 hasta que existan evaluaciones independientes.
- Limitaciones de idioma: solo en y zh; no se garantiza soporte para espanol u otros idiomas.
- Licencia: `other` (GLM-5.4 License), heredada del base. La edicion no cambia los terminos; debe revisarse el texto de licencia antes de usar comercialmente, ya que no se indica si el modelo editado tiene permisos distintos.
- El modelo no documenta variantes GGUF ni cuantizaciones low-bit para servir en GPU de consumo; el repositorio es de 780 GB y requiere despliegue multi-GPU (~4x B300 segun el autor), lo que limita su reproducibilidad en equipos modestos.
- La model card remite a la del modelo base GLM-5.4 para recetas de servida con imagenes y otros backends; no se ha verificado que todas funcionen con los tensores editados.
- Los resultados del autor estan medidos sobre los ficheros exactos publicados con jueces automaticos (DeepSeek y Qwen) y pueden no coincidir con evaluaciones humanas independientes.
- Aviso de etiquetas think: el modelo conserva el modo de razonamiento del base y el parser `glm47` en vLLM; cualquier integracion debe manejar el contenido de esas etiquetas al formatear la respuesta.
- Unicidad y bajo nivel de traccion: 0 descargas y 0 likes en el Hub en el momento del analisis; no hay comunidad ni issues publicos que validen el comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anonhunter/GLM-5.4-Uncensored
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com
- Endpoint API (chat completions): https://api.openuncensored.com/v1/chat/completions
- Critica de infraestructura PrimeFlops: https://primeflops.com
- Perfil en X del autor: https://x.com/OpenUncensored
