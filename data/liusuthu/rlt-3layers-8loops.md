# Liusuthu/RLT-3layers-8loops

## Resumen

RLT-3layers-8loops es un modelo de lenguaje causal en ingles desarrollado por Liusuthu, publicado en Hugging Face bajo la arquitectura de "Rectified Looped Transformer" (RLT). Se trata de un experimento de investigacion que explora una variante de transformer con pesos compartidos: un unico bloque de 3 capas se reutiliza en 8 iteraciones o "loops" durante la inferencia, de modo que el modelo aplica repetidamente la misma pila de capas sobre su propia representacion. El checkpoint liberado tiene 278.169.600 parametros y fue entrenado desde cero sobre el corpus deduplicado The Pile.

La innovacion principal es el mecanismo de "rectificacion" entre loops: en cada iteracion el bloque compartido predice un estado final y, si quedan r loops por ejecutar, el modelo avanza una fraccion 1/r de la distancia entre el estado actual y esa prediccion. El presupuesto de computo en inferencia es configurable mediante el parametro num_loops, lo que permite intercambiar calidad por coste sin cambiar los pesos.

Es relevante como pieza de investigacion sobre eficiencia de parametros y computo adaptativo, no como modelo de produccion: su ventana de contexto es de solo 1.024 tokens, esta entrenado unicamente en ingles y el repositorio no declara licencia para los pesos. El modelo se distribuye con codigo de inferencia propio (custom_code) que requiere trust_remote_code=True.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Looped Transformer (transformer causal con bloque compartido de 3 capas y 8 loops) |
| Parametros totales | 278.169.600 |
| Parametros activos | no disponible (no es MoE; el bloque de 3 capas se reutiliza en cada loop) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos liberados en FP32 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible para los pesos; el codigo de inferencia incluido tiene licencia LoopFormer/nanoGPT y el tokenizador la licencia de GPT-2 |
| Formato de pesos | safetensors (FP32), con embeddings de entrada y salida atados |

## Arquitectura y entrenamiento

El modelo es un transformer causal con un unico bloque compartido de 3 capas, hidden size 2.048 y 32 cabezas de atencion, que se aplica en 8 iteraciones sucesivas. En cada loop el bloque produce una prediccion de estado final y el modelo se desplaza hacia ella una fraccion 1/r del trayecto restante, donde r es el numero de loops pendientes. Este esquema de rectificacion progresiva es la aportacion central frente a los looped transformers convencionales, y permite ajustar el numero de loops en inferencia (por defecto 8) sin reentrenar.

El entrenamiento se realizo desde cero sobre EleutherAI/the_pile_deduplicated, con un total de 6.881.280.000 tokens, 14.000 pasos y semilla 3407. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base de continuacion de texto. El tokenizador es el vocabulario y merges de GPT-2. El repositorio incluye la implementacion del modelo junto con los pesos, y requiere Transformers 4.57.3 o compatible con custom_code.

## Capacidades

- Generacion de texto causal en ingles (continuacion de prompt, no dialogo ajustado).
- Razonamiento iterativo implicito mediante los loops del bloque compartido, con presupuesto de computo ajustable via num_loops.
- Control del coste de inferencia: reducir num_loops (por ejemplo, a 4) disminuye el computo a costa de calidad.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso guiado por herramientas.
- Multilingue limitado: solo ingles.
- Sin vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre looped transformers: reproduccion de los experimentos del paper y comparacion del efecto del numero de loops en la perplejidad, usando el checkpoint como referencia.
- Experimentos de computo adaptativo: medir la relacion calidad-latencia variando num_loops en un mismo prompt, util para estudiar early-exit y presupuestos dinamicos.
- Generacion de texto corto en ingles: continuacion de parrafos, resumenes de fragmentos y completado de plantillas dentro de la ventana de 1.024 tokens.
- Baseline academico: modelo de 278 M parametros con arquitectura no estandar para comparar frente a transformers densos de tamano similar en tareas de lenguaje.
- Prototipado en CPU o GPU de gama baja: el tamano reducido y los pesos FP32 permiten ejecutarlo en entornos modestos para pruebas de concepto.
- Estudio de eficiencia de parametros: analisis de cuanto rendimiento se obtiene reutilizando 3 capas frente a apilar capas independientes con el mismo presupuesto.
- Docencia y divulgacion: ejemplo didactico de weight sharing y rectificacion de estados en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,1 GB solo para pesos (278 M parametros x 4 bytes), mas activaciones y cache KV; en la practica, menos de 2 GB para contexto corto.
- En FP16/BF16: alrededor de 0,6 GB de pesos; la conversion no esta documentada oficialmente pero es viable desde safetensors.
- GPU recomendadas: cualquier GPU con 4 GB o mas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers con trust_remote_code=True (unica via documentada); no hay conversion oficial a GGUF, por lo que llama.cpp, Ollama y vLLM no estan soportados de serie.
- Latencia y throughput: no disponibles; dependen del numero de loops y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLT-3layers-8loops | 278 M | 1.024 | Looped transformer con 3 capas compartidas y 8 loops | no disponible | Hugging Face, requiere custom_code |
| GPT-2 small | 124 M | 1.024 | Transformer denso de 12 capas | MIT | Amplia, con ecosistema GGUF y vLLM |
| GPT-2 medium | 355 M | 1.024 | Transformer denso de 24 capas | MIT | Amplia |
| Pythia-410M | 410 M | 2.048 | Transformer denso | Apache 2.0 | Amplia, con checkpoints intermedios |

La comparacion de rendimiento frente a estos modelos no esta disponible porque el autor no publica benchmarks. La diferencia clave es arquitectonica: RLT reutiliza un bloque de 3 capas en 8 pasadas, mientras que los modelos citados apilan capas independientes.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato de chat de forma fiable.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera deficiente.
- Riesgo alto de alucinacion y de generar texto incoherente en dominios especializados, dado el entrenamiento limitado a 6.900 millones de tokens.
- Licencia de los pesos no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; conviene auditar la implementacion antes de usarla.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa.
- No hay soporte oficial en llama.cpp, Ollama ni vLLM, lo que limita el despliegue en produccion.
- La fecha de creacion del repositorio (2026-12-11) y la referencia arXiv 2611.16265 deben verificarse antes de citarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liusuthu/RLT-3layers-8loops
- Paper: https://arxiv.org/abs/2611.16265
- Pagina del proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 (OpenAI): https://huggingface.co/openai-community/gpt2
- Dataset de entrenamiento: https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
