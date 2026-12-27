# Linksas/lt-code-1b-base

## Resumen

LTCode1B es un modelo de lenguaje de 997,3 millones de parametros entrenado desde cero por el desarrollador Linksas, orientado a cuatro dominios concretos: lituano, ingles, codigo Python y matematicas. La motivacion declarada en la model card es que los modelos pequenos abiertos rinden mal en lituano porque reciben poco texto en ese idioma y lo fragmentan en demasiados tokens; en lugar de repartir capacidad entre decenas de idiomas, este proyecto concentra todo el presupuesto en esos cuatro ambitos.

Arquitectura de tipo Llama con 18 capas, hidden size 2048, FFN de 6400, atencion GQA (16 cabezas de query, 4 de KV) y RoPE con theta 500000, con embeddings atados y un tokenizador BPE propio de 49k tokens que separa digitos individuales. El checkpoint publicado es un modelo base temprano entrenado con 3,34B tokens (paso 13600), no un modelo conversacional.

Su relevancia ahora es experimental y temprana: es un ejercicio de entrenamiento from-scratch con stack PyTorch (torch.compile, Liger Kernel, prefetching asincrono de shards) y evaluaciones propias, con el autor anunciando como siguiente paso ampliar el entrenamiento a 20B+ tokens, extender el contexto a 16K y hacer fine-tuning para chat, codigo y matematicas paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 18 capas, hidden size 2048, FFN 6400, atencion GQA (16 cabezas Q / 4 KV), RoPE theta 500000 |
| Parametros totales | 997,3M (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (se menciona una extension futura a 16K) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Lituano (lt), ingles (en) y dominio de codigo Python y matematicas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (tag pytorch); no se indican GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer decoder-only de estilo Llama: 18 capas con hidden size de 2048, FFN de 6400, normalizacion, attencion por grupos (GQA) con 16 cabezas de query y 4 de clave/valor, y RoPE sobre theta 500000. Los embeddings estan atados. El tokenizador es un BPE de 49k tokens construido a medida para lituano, ingles y Python, con la particularidad de separar los digitos uno a uno, lo que se alinea con el objetivo de manejar matematicas basicas.

El entrenamiento es from-scratch en PyTorch con precision bf16, schedule WSD (warmup-stable-decay) y tasa de aprendizaje 3e-4, apoyado en torch.compile, GQA nativo, Liger Kernel y prefetching asincrono de shards. El checkpoint corresponde al paso 13600, con 3,34B tokens vistos. Antes de este modelo, el autor entrenó un modelo de 259M para validar el pipeline. No se detalla la composicion del dataset ni se menciona RLHF, DPO ni otro alineamiento posterior en la informacion disponible.

## Capacidades

- Generacion de texto de continuacion, al ser un modelo base no instruido.
- Conocimiento especializado en lituano e ingles, con capacidad declarada en Python y matematicas.
- Tokenizacion mejorada para lituano, gracias al BPE propio de 49k tokens.
- Separacion de digitos individuales en el tokenizador, orientada a calculo numerico.
- Capacidades conversacionales, tool calling, function calling y agentes: no disponibles ni anunciadas en el estado actual (el propio autor indica que el fine-tuning para chat es un paso futuro).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre tokenizacion en idiomas de bajos recursos: servir como referencia reproducible para comparar un BPE de 49k tokens especializado en lituano frente a tokenizadores multilingues genericos en terminos de fertilidad de tokens y longitud efectiva de contexto.
- Experimentacion academica con modelos base pequenos: usar el checkpoint para estudiar dinamicas de entrenamiento WSD, precision bf16 y tecnicas de kernel optimizado (Liger Kernel, GQA nativo) en presupuestos de 1B de parametros.
- Punto de partida para fine-tuning especifico en lituano: base con conocimiento linguistico concentrado en lituano que se puede adaptar con SFT a tareas concretas (clasificacion, extraccion, resumen) sin cargar capacidad de decenas de idiomas irrelevantes.
- Prototipado de tareas de codigo Python no conversacionales: completado de texto o re-ranking de candidatos en entornos de desarrollo, una vez verificado el rendimiento real del modelo con evaluaciones propias (el autor reporta 12% en su evaluacion Python BugFix, por lo que solo es adecuado para experimentos).
- Investigacion en entrenamiento de modelos de codigo y matematicas desde cero: el autor publica resultados intermedios y planea continuar hasta 20B+ tokens, de modo que el checkpoint actual permite reproducir y medir el efecto de escalar los datos.
- Evaluacion de infraestructura de entrenamiento: el tamaño de repo (325,3 GB) y el uso de prefetching asincrono de shards lo convierten en un caso practico para validar pipelines de shard distribuido en hardware modesto.
- Base para modelos de chat lituano en fase de investigacion: una vez ejecutados los pasos de fine-tuning anunciados (chat, codigo Python, matematicas paso a paso), el checkpoint base permitiria ajustar apenas en los dominios objetivo.

## Benchmarks y rendimiento

Resultados publicados por el autor a 3,34B tokens con su script determinista de 350 tareas. En LT Belebele y EN ARC-Easy (4 opciones) el azar es 25%.

| Benchmark | LTCode1B (3,34B tokens) | Referencia de azar |
|---|---|---|
| LT Belebele | 31% | 25% |
| EN ARC-Easy | 37% | 25% |
| Python BugFix (evaluacion propia) | 12% | No disponible |
| Math Basic (evaluacion propia) | 2% | No disponible |
| GSM8K | 0% | No disponible |
| Python MBPP | 0% | No disponible |

No se han publicado comparativas frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (997,3M parametros con embeddings atados), cabria esperar un rango aproximado de 2 GB en cuantizacion de 4 bits y 2-4 GB en bf16/fp16, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles; no hay pruebas publicadas de despliegue.
- Cabe en GPU de consumo: no verificado experimentalmente, aunque el tamaño del modelo y las herramientas habituales sugieren compatibilidad con RTX 30xx/40xx de 8 GB o mas, siempre que el checkpoint se convierta a un formato desplegable (no se ofrecen conversiones GGUF en el repo).
- Opciones de despliegue: el repo es PyTorch; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el tamaño del repo (325,3 GB) indica que incluye pesos en varios formatos o checkpoints intermedios, lo que puede complicar el despliegue; conviene revisar los ficheros antes de descargar.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencias genericas del segmento de modelos base pequenos de 1B de parametros, cabria considerar alternativas como Llama 3.2 1B, Qwen2.5-1.5B o SmolLM2-1.7B, pero no hay datos de este modelo que permitan una comparacion directa y rigurosa.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones ni dispone de alineamiento (no se menciona RLHF/DPO).
- Nivel de rendimiento muy bajo en las evaluaciones publicadas: 0% en GSM8K y MBPP, 2% en matematicas basicas y 12% en Python BugFix; no es apto para produccion en tareas de codigo o calculo.
- 31% en LT Belebele y 37% en EN ARC-Easy estan apenas por encima de un clasificador aleatorio de 4 opciones (25%).
- Entrenado con solo 3,34B tokens: fase temprana de un pipeline que el autor planea llevar a 20B+ tokens; cualquier uso hoy es experimental.
- Longitud de contexto no especificada; el autor anuncia como futuro una extension a 16K, por lo que el modelo actual tendra una ventana menor.
- Sin evaluaciones de sesgo, toxicidad ni alucinacion publicadas.
- Licencia Apache 2.0: permite uso comercial, pero sin garantias; el modelo base no esta probado en escenarios de produccion.
- El repo ocupa 325,3 GB, lo que supone una carga significativa de almacenamiento y descarga.
- El tokenizador personalizado puede introducir comportamientos inesperados frente a pipelines estandar de Llama/LlamaFactory.

## Enlaces

- Hugging Face: https://huggingface.co/Linksas/lt-code-1b-base
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la busqueda web; los resultados de busqueda devueltos corresponden a codigos promocionales de Google y BigCommerce, sin relacion con el modelo.
