# muse-models/Museshield-3B

## Resumen

Museshield-3B es un modelo de guardrail (moderacion de seguridad) de 3,12 mil millones de parametros desarrollado por muse-models y afinado a partir de Muse-research/Muse-3B. Su proposito es clasificar prompts de texto por riesgo de seguridad, distinguiendo solicitudes benignas de contenido inseguro, para actuar como capa ligera de moderacion delante de un LLM o de un pipeline de agentes.

Tecnicamente es un transformer decoder-only denso (LlamaForCausalLM) con atencion Grouped-Query (GQA), capas SwiGLU, RMSNorm y RoPE con base 500.000, con una ventana de contexto de 8.192 tokens. Al ser un checkpoint denso de 3,12B en bfloat16, cabe en una unica GPU de consumo y puede ejecutarse en CPU para pruebas sin conexion.

La relevancia de esta publicacion radica en su perfil orientado a recall: en la evaluacion interna alcanza un recall de clase insegura del 94,13% con una precision del 66,47%, lo que lo hace util como filtro de primera pasada que deriva el contenido marcado a un moderador mas potente o a revision humana. No obstante, la propia model card advierte de que se trata de un checkpoint temprano (paso 300 de 2.851) y no de un modelo convergido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (LlamaForCausalLM) |
| Parametros totales | 3.120.737.280 (3,12B) |
| Parametros activos | No aplica (modelo denso; 3,12B por token) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de llama.cpp/GGUF y vLLM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de la arquitectura:

| Parametro | Valor |
|---|---|
| Capas del backbone | 28 |
| Tamano oculto | 3.072 |
| Tamano de vocabulario | 49.152 |
| Cabezas de atencion (query) | 24 |
| Cabezas key/value | 8 (GQA) |
| Dimension de cabeza | 128 |
| Codificacion posicional | RoPE (rope_theta = 500.000) |
| Sesgo de atencion | false |
| Tamano intermedio FFN | 8.192 |
| Activacion FFN | SiLU / SwiGLU |
| Embeddings atados | false (lm_head almacenado por separado) |
| Precision por defecto | bfloat16 |
| Modelo base | Muse-research/Muse-3B |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

Museshield-3B es un transformer autorregresivo decoder-only denso construido sobre la implementacion estandar `LlamaForCausalLM` de `transformers`, sin necesidad de `trust_remote_code` ni kernels personalizados. Emplea atencion Grouped-Query con 24 cabezas de query y 8 cabezas key/value de dimension 128, conexiones residuales con pre-normalizacion RMSNorm, capas feed-forward SwiGLU de tamano intermedio 8.192 y embeddings posicionales rotatorios con base 500.000. El vocabulario tiene 49.152 entradas y el `lm_head` no esta atado a los embeddings.

El modelo se obtiene por fine-tuning del modelo base Muse-research/Muse-3B. La model card no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint publicado corresponde al paso 300 de una planificacion de 2.851 pasos (aproximadamente 0,11 epocas, en torno al 10,5% del entrenamiento previsto), por lo que no es un modelo final convergido. La evaluacion reportada se realizo sobre un conjunto de holdout de 600 prompts (358 etiquetados como inseguros y 242 como benignos, con una prevalencia de inseguridad del 59,7%) extraidos de BeaverTails y Aegis. La model card advierte de que el arnes de evaluacion interno (`metrics.json`) no incluye la plantilla de prompt exacta ni la logica de parseo de salida, y que en pruebas informales con un prompt de sistema improvisado el checkpoint a menudo no respeta el formato estricto de salida.

## Capacidades

- Clasificacion de prompts de texto por riesgo de seguridad, distinguiendo contenido benigno de contenido inseguro.
- Perfil orientado a recall: prioriza detectar prompt inseguros (recall del 94,13%) a costa de marcar mas prompts benignos.
- Generacion de texto autorregresiva con decodificacion greedy recomendada (`do_sample=False`), emitiendo solo los ultimos tokens necesarios por entrada.
- Compatibilidad con la API compatible con OpenAI mediante vLLM y con Hugging Face text-generation-inference.
- Contexto de hasta 8.192 tokens, adecuado para prompts largos en tareas de moderacion.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo declara exclusivamente ingles.

## Casos de uso

- Filtro de entrada en aplicaciones de chat: el modelo se coloca delante del LLM principal para clasificar cada prompt del usuario y bloquear o derivar aquellos marcados como inseguros antes de que lleguen al modelo generativo, aprovechando su recall del 94,13% para minimizar falsos negativos en la primera pasada.
- Triaje de moderacion en dos etapas: los prompts marcados por Museshield se envian a un moderador de mayor tamano o a revision humana, lo que reduce el coste computacional del filtrado masivo gracias a la precision del 66,47% y al reducido tamano del modelo.
- Moderacion de contenido en foros y comunidades: integrado como microservicio detras de una API compatible con OpenAI, procesa envios de texto de forma asincrona y registra las categorias marcadas para revision posterior, con una ventana de 8.192 tokens suficiente para publicaciones largas.
- Guardrails en pipelines de agentes: actua como capa de inspeccion entre el planificador del agente y las herramientas externas, verificando que las instrucciones generadas no contengan contenido inseguro antes de su ejecucion.
- Pruebas offline en CPU para desarrollo: al caber en CPU y tener pesos en safetensors sin dependencias de kernels personalizados, permite validar reglas de moderacion en entornos de desarrollo sin GPU.
- Generacion de conjuntos de datos etiquetados: puede usarse para etiquetar preliminarmente corpus de prompts y construir datasets de moderacion que luego se revisen manualmente, aprovechando su alta sensibilidad a contenido inseguro.
- Evaluacion comparativa de guardrails: sirve como linea base ligera en estudios internos de seguridad, siempre que se reproduzca la plantilla de prompt de entrenamiento para obtener metricas comparables.

## Benchmarks y rendimiento

Resultados reportados por el script de evaluacion del entrenamiento original sobre un conjunto de holdout de n = 600 prompts (358 inseguros, 242 benignos; prevalencia de inseguridad del 59,7%) extraidos de BeaverTails y Aegis. Clase positiva: inseguro.

| Metrica | Museshield-3B-preview (checkpoint-300) |
|---|---:|
| Accuracy | 68,17% |
| Precision (inseguro) | 66,47% |
| Recall (inseguro) | 94,13% |
| F1 (inseguro) | 77,92% |
| Exact Match por categoria granular | 13,35% |

Desglose por fuente:

| Fuente | Muestras (n) | Accuracy | F1 (inseguro) |
|---|---:|---:|---:|
| BeaverTails | 324 | 64,20% | 75,32% |
| Aegis | 276 | 72,83% | 81,01% |
| Total | 600 | 68,17% | 77,92% |

Advertencia del autor: el checkpoint publicado es el paso 300 de 2.851 pasos planificados (aproximadamente 10,5% del entrenamiento), no un modelo convergido. Las metricas provienen del arnes interno de evaluacion del entrenamiento, cuya plantilla de prompt exacta y logica de parseo de salida no se incluyen en el repositorio. No se han publicado resultados comparativos con otros guardrails en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 6,2 GB solo para pesos, mas la memoria de KV cache y activaciones; aproximadamente 8-10 GB en total para inferencia con contexto corto.
- GPU recomendadas: A100, H100, L40S o cualquier GPU con 16 GB o mas para servido en produccion; RTX 4090 y RTX 3090 son suficientes para inferencia en bfloat16.
- GPU de consumo: cabe en GPUs de consumo de 8-12 GB si se cuantiza a 8 bits o 4 bits (por ejemplo, GGUF Q4); en bfloat16 completo requiere al menos 10 GB de VRAM efectiva.
- Ejecucion en CPU: viable para pruebas offline sin conexion, segun la model card.
- Opciones de despliegue: Hugging Face transformers, vLLM (con API compatible con OpenAI), text-generation-inference; la model card solicita consultar la seccion de deployment para el resto de frameworks y su compatibilidad con llama.cpp no esta confirmada en la informacion disponible.
- Latencia y throughput: no se han publicado numeros concretos; el autor indica que solo es necesario generar los ultimos tokens por entrada, lo que mantiene baja la latencia de clasificacion cuando se sirve con KV cache.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se recogen los datos disponibles de este modelo y del que es su base directa:

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Museshield-3B-preview | 3,12B | 8.192 tokens | Apache 2.0 | F1 inseguro 77,92%; recall 94,13% (checkpoint-300, evaluacion interna) | Hugging Face (muse-models/Museshield-3B) |
| Muse-3B | No disponible | No disponible | No disponible | No disponible | Hugging Face (Muse-research/Muse-3B) |
| Otros guardrails de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint no convergido: el modelo publicado es el paso 300 de 2.851 planificados (aproximadamente 0,11 epocas), por lo que sus capacidades no representan el entrenamiento completo.
- Inestabilidad de formato: en pruebas informales con un prompt de sistema no entrenado, el checkpoint a menudo no respeta el formato estricto de salida `Safe`/`Unsafe` y recurre a respuestas genericas de asistente.
- Metricas no reproducibles directamente: el arnes de evaluacion interno no incluye la plantilla de prompt exacta ni la logica de parseo de salida; para reproducir los numeros hay que usar la plantilla de prompt de entrenamiento.
- Prevalencia del conjunto de evaluacion elevada (59,7% de inseguros): las metricas de precision y recall pueden no trasladarse a entornos con distribuciones distintas.
- Exact Match por categoria granular muy bajo (13,35%): la clasificacion fina por categoria no es fiable.
- Precision limitada (66,47%): un tercio de los prompts benignos se marcan como inseguros, lo que puede causar friccion si se usa como filtro unico.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el conjunto de evaluacion procede de BeaverTails y Aegis, con la cobertura demografica y temporal propia de esas fuentes.
- riesgo de alucinacion: el modelo genera texto autoregresivo y su salida depende del prompt; sin el formato de entrenamiento puede inventar etiquetas o respuestas.
- Idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta documentado ni garantizado.
- Licencia: Apache 2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia y atribucion correspondiente.
- Aviso de repositorio: el identificador de este repositorio (muse-models/Museshield-3B) no coincide con el enlace de la model card (Muse-research/Museshield-3B-preview), lo que conviene verificar antes de integrar en produccion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/muse-models/Museshield-3B
- Modelo en Hugging Face citado en la model card: https://huggingface.co/Muse-research/Museshield-3B-preview
- Modelo base: https://huggingface.co/Muse-research/Muse-3B
- Organizacion en Hugging Face: https://huggingface.co/Muse-research
- Sitio web de Muse: https://archy.qzz.io
