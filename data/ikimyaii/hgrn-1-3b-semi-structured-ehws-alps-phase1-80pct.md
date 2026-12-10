# ikimyaii/HGRN-1.3B-semi-structured-EHWS-ALPS-phase1-80pct

## Resumen

HGRN-1.3B-semi-structured-EHWS-ALPS-phase1-80pct es una variante podada del modelo base fla-hub/hgrn-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. Se trata de un ejercicio de investigacion sobre poda semi-estructurada: el modelo conserva el 20% de los pesos en cada capa lineal podada, lo que equivale a una esparsidad medida del 79,99%. El objetivo no es ofrecer un modelo listo para produccion, sino documentar y comparar metodos de poda (EHWS frente a ELSA) sobre una arquitectura concreta.

La arquitectura subyacente es HGRN (Hierarchically Gated Recurrent Network), una red recurrente con compuertas jerarquicas que se apoya en la libreria flash-linear-attention. El modelo tiene 1.364.396.032 parametros totales y un repositorio de 8,2 GB, ya que los pesos se guardan en float32 con los ceros almacenados explicitamente. No se especifica la longitud de contexto del modelo base en la informacion disponible.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 9 descargas y sin licencia declarada. Su interes radica en los datos de perplexidad y evaluacion zero-shot que acompanan a la publicacion, que permiten comparar el impacto de distintas estrategias de poda sobre el mismo modelo base. El autor indica ademas que existe una version mejor del mismo experimento, en la que la fase 1 se detiene al 70% de poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network) con capas lineales podadas |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32, con ceros almacenados) |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/hgrn-1.3B-100B, una red HGRN implementada en la libreria flash-linear-attention. Sobre esa base se aplica el metodo EHWS en dos fases. La fase 1 poda cada capa por separado hasta el 80% mediante ADMM de estilo ALPS y despues reajusta los pesos conservados, usando 256 secuencias de C4. La fase 2 entrena el modelo completo con ADMM sobre una perdida combinada de entropia cruzada y destilacion de conocimiento (alpha 0.5), manteniendo la esparsidad del 80%.

Los hiperparametros de la fase 2 son: 128 rondas de 32 pasos, batch de 8, semilla 0, learning rate 6e-4 con decaimiento lineal, lambda 1e-2, Adam con beta2 0.95, pesos en fp32 y forward en bf16. Se usaron 32.768 secuencias de C4 de 2.048 tokens (los mismos datos que el codigo de ELSA). Las capas de normalizacion, los embeddings y el lm_head tambien se entrenan y no se podan. El autor indica que no ajusto los hiperparametros por modelo y que el entrenamiento completo tardo 3,3 horas en una A100 de 40 GB. Cada fila de cada capa lineal podada conserva exactamente el mismo numero de pesos (el top 20%), lo que constituye una poda semi-estructurada por filas.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo de lenguaje causal de 1,3B parametros.
- Razonamiento basico y respuesta a preguntas, aunque con degradacion notable frente al modelo denso (ver benchmarks).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).
- Requiere `trust_remote_code=True` y la libreria `flash-linear-attention` para cargarse.

## Casos de uso

- Investigacion sobre poda de redes neuronales: sirve como punto de comparacion reproducible frente a variantes ELSA y frente al modelo denso, con perplexidades y resultados zero-shot publicados.
- Estudio del compromiso entre esparsidad y calidad: permite analizar como afecta una poda del 80% por filas a tareas de sentido comun y lectura comprensiva (ARC, HellaSwag, OpenBookQA).
- Reproduccion de experimentos: el autor publica el codigo en GitHub y un `results.json` con la configuracion completa, lo que facilita replicar el pipeline EHWS.
- Benchmarking de kernels dispersos: al tener una esparsidad uniforme por fila (79,99%), es util para probar implementaciones de matmul disperso estructurado.
- Docencia y formacion: ejemplo didactico de ADMM aplicado a poda con destilacion de conocimiento.
- Evaluacion de infraestructura de inferencia: permite medir el coste real de almacenar ceros en float32 (8,2 GB de repositorio) frente a formatos comprimidos.
- No se recomienda su uso en produccion para generacion de texto, atencion al cliente ni generacion de codigo, dado el deterioro medido en benchmarks.

## Benchmarks y rendimiento

Perplexidad (codigo de evaluacion de ELSA, WikiText-2 y C4, fp16, una ejecucion con semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| Este modelo (EHWS por filas) | 46,49 | 34,58 |
| ELSA por filas | 58,79 | 40,30 |
| ELSA no estructurado | 54,72 | 35,98 |

Precision zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,1894 |
| arc_easy | 0,5644 | 0,3859 |
| boolq | 0,5758 | 0,6046 |
| hellaswag | 0,3828 | 0,2826 |
| openbookqa | 0,2300 | 0,1320 |
| rte | 0,5379 | 0,5162 |
| winogrande | 0,5288 | 0,5264 |
| media | 0,4376 | 0,3767 |

El autor senala una version mejor del mismo experimento, con la fase 1 detenida al 70%, que obtiene 40,31 en WikiText-2 y 29,82 en C4.

## Requisitos de hardware

- VRAM estimada: los pesos se publican en float32 con ceros almacenados, por lo que el repositorio ocupa 8,2 GB; la inferencia en fp32 requeriria del orden de 5,5 GB solo para pesos (1,36B parametros x 4 bytes), mas overhead de activaciones y KV cache. En bf16 serian unos 2,7 GB.
- El entrenamiento documentado se ejecuto en una A100 de 40 GB (3,3 horas), lo que da una referencia del pico de memoria usado durante el pipeline.
- GPU consumer: por tamano, cabria en GPUs con 8 GB o mas de VRAM, aunque no se han publicado mediciones concretas de inferencia.
- Opciones de despliegue: la carga requiere `transformers` con `trust_remote_code=True` y la libreria `flash-linear-attention`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 (ppl) | C4 (ppl) | Licencia |
|---|---|---|---|---|---|
| Este modelo (EHWS 80%) | 1,36B | no disponible | 46,49 | 34,58 | no disponible |
| HGRN-1.3B-semi-structured-ELSA-80pct | 1,36B (aprox.) | no disponible | 58,79 | 40,30 | no disponible |
| HGRN-1.3B-unstructured-ELSA-80pct | 1,36B (aprox.) | no disponible | 54,72 | 35,98 | no disponible |
| fla-hub/hgrn-1.3B-100B (denso) | 1,3B | no disponible | 11,81 | 16,09 | no disponible |

Las tres alternativas son variantes del mismo modelo base publicadas por el mismo autor, por lo que la comparacion aisla el efecto del metodo de poda y no el de la arquitectura.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplexidad en WikiText-2 pasa de 11,81 a 46,49 y la media zero-shot cae de 0,4376 a 0,3767.
- Caidas especialmente acusadas en arc_easy (0,5644 a 0,3859), hellaswag (0,3828 a 0,2826) y openbookqa (0,2300 a 0,1320).
- Riesgo elevado de alucinacion y de respuestas incoherentes por el nivel de poda aplicado.
- Licencia no declarada: no hay garantia de uso comercial y conviene contactar con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles de los benchmarks.
- Longitud de contexto no disponible en la informacion proporcionada.
- Pesos almacenados en float32 con ceros explicitos: el repositorio ocupa 8,2 GB y no aprovecha el ahorro de memoria que cabria esperar de una esparsidad del 80%.
- Dependencia de `flash-linear-attention` y de `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- El autor advierte de que existe una version mejor del mismo experimento (fase 1 al 70%), por lo que esta variante queda como referencia intermedia.
- Un solo run con semilla 0: no hay intervalos de confianza ni repeticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-ALPS-phase1-80pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Version mejorada (fase 1 al 70%): https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-80pct
- Variante ELSA por filas: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-80pct
- Variante ELSA no estructurada: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-80pct-lam1e-3
- Codigo EHWS (poda semi-estructurada): https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
