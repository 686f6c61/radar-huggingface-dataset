# Liusuthu/RLT-3layers-4loops

## Resumen

RLT-3layers-4loops es un modelo de lenguaje causal en ingles desarrollado por Liusuthu, publicado en Hugging Face bajo el paradigma de "Rectified Looped Transformer" (RLT). Se trata de un transformer con pesos compartidos: un unico bloque de 3 capas se aplica de forma iterativa hasta 4 veces durante la inferencia, y en cada iteracion el modelo predice un punto final hacia el que mueve una fraccion 1/r del camino restante (donde r es el numero de loops pendientes). Esta formulacion busca aumentar la profundidad efectiva del computo sin incrementar el numero de parametros.

El modelo tiene 278.169.600 parametros totales, una longitud de contexto de 1.024 tokens y fue preentrenado desde cero sobre 6.881 millones de tokens del corpus deduplicado The Pile. Es un checkpoint de investigacion, no un modelo listo para produccion: no declara licencia de pesos, solo soporta ingles y su ventana de contexto es muy reducida en comparacion con los modelos actuales.

Su relevancia radica en el caracter experimental de la arquitectura looped transformer con rectificacion, asociada al paper arXiv:2611.16265 y a una pagina de proyecto del autor. Sirve como referencia para estudiar tecnicas de reutilizacion de capas y computo adaptativo en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer causal (Rectified Looped Transformer), 3 capas compartidas, hidden size 2.048, 32 cabezas de atencion |
| Parametros totales | 278.169.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible para los pesos; el codigo de inferencia incluido usa la licencia LoopFormer/nanoGPT y el tokenizador la licencia de OpenAI GPT-2 |
| Formato de pesos | safetensors (FP32), embeddings de entrada y salida atados |
| Loops de entrenamiento | 4 (presupuesto de inferencia por defecto: 4; configurable via `num_loops`) |
| Tokenizador | GPT-2 (vocabulario y merges de OpenAI) |
| Libreria | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con un unico bloque compartido de 3 capas (hidden size 2.048, 32 cabezas de atencion) que se reutiliza en bucle. En cada loop, el bloque predice un estado final (endpoint) y el modelo avanza una fraccion 1/r de la distancia entre el estado actual y esa prediccion, donde r es el numero de loops restantes. Este esquema de "rectificacion" distribuye el computo a lo largo de las iteraciones y permite ajustar el presupuesto de inferencia en tiempo de ejecucion mediante el parametro `num_loops`, sin cambiar los pesos.

El entrenamiento se realizo desde cero sobre el corpus deduplicado The Pile (EleutherAI/the_pile_deduplicated), con 6.881.280.000 tokens, 14.000 pasos y semilla 3407. La model card no documenta fases de RLHF, DPO ni ajuste fino por instrucciones, ni detalla la composicion exacta del dataset mas alla del corpus base. Los pesos se publican en FP32 con embeddings de entrada y salida atados, y el repositorio incluye la implementacion del modelo junto con el tokenizador GPT-2.

## Capacidades

- Generacion de texto causal en ingles a partir de un prompt.
- Computo adaptativo: el numero de loops de inferencia es configurable (`num_loops`), lo que permite intercambiar latencia por profundidad de computo.
- Razonamiento basico de siguiente token; no se documenta modo de pensamiento ni cadenas de razonamiento explicitas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni multimodalidad.
- No se documenta ajuste por instrucciones ni dialogo multi-turno.

## Casos de uso

- Investigacion sobre looped transformers: el checkpoint permite reproducir y extender los experimentos del paper arXiv:2611.16265, comparando el efecto de distintos valores de `num_loops` sobre la perplejidad y la calidad de generacion.
- Estudio de eficiencia parametrica: con 278 millones de parametros y 3 capas compartidas, sirve para analizar el equilibrio entre profundidad efectiva y numero de parametros en tareas de modelado de lenguaje.
- Generacion de texto de dominio general en ingles: completado de parrafos y continuaciones cortas sobre prompts, limitado a 1.024 tokens de contexto.
- Base para ajuste fino experimental: al ser un modelo pequeno (repo de 1,1 GB), puede ajustarse en una sola GPU consumer para tareas especificas de investigacion, siempre que se resuelva la licencia.
- Pruebas de decodificacion y muestreo: util para comparar estrategias de generacion (greedy, sampling) en un modelo de bajo coste computacional.
- Docencia y prototipado: ejemplo didactico de implementacion de un transformer con pesos compartidos y de integracion con `trust_remote_code` en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278 millones de parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En FP16/BF16 la huella de pesos baja a unos 0,56 GB, aunque no se distribuyen pesos en esos formatos de forma oficial.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Despliegue: la model card solo documenta uso con transformers y `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al requerir codigo personalizado la conversion a GGUF no esta garantizada.
- Latencia y throughput: no disponibles. Al ejecutar 4 loops por defecto sobre 3 capas, el coste computacional efectivo equivale aproximadamente a 12 capas por token, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLT-3layers-4loops | 278 M | 1.024 | Looped transformer, 3 capas compartidas, 4 loops | No disponible (pesos) | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Transformer causal denso, 12 capas | MIT | Hugging Face, ampliamente integrado |
| GPT-2 medium | 355 M | 1.024 | Transformer causal denso, 24 capas | MIT | Hugging Face, ampliamente integrado |
| Pythia-410M | 410 M | 2.048 | Transformer causal denso | Apache 2.0 | Hugging Face, EleutherAI |

La comparacion con GPT-2 y Pythia es por tamano y categoria (modelos pequenos de lenguaje en ingles); no se dispone de datos de rendimiento comparativos del RLT frente a ellos.

## Limitaciones y advertencias

- Ausencia de licencia declarada para los pesos: no hay autorizacion explicita de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene dialogos multi-turno.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, propio de un modelo pequeno entrenado sobre 6.881 millones de tokens.
- Sesgos potenciales heredados de The Pile (texto web, academico y de codigo), no evaluados en la model card.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; debe auditarse antes de usarlo en entornos sensibles.
- El comportamiento cambia con `num_loops`: los resultados no son directamente comparables entre configuraciones sin revalidar.
- No se documentan evaluaciones de seguridad, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liusuthu/RLT-3layers-4loops
- Paper: https://arxiv.org/abs/2611.16265
- Pagina de proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 (OpenAI): https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset The Pile deduplicado: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
