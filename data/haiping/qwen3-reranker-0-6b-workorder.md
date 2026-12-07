# haiping/Qwen3-Reranker-0.6B-WorkOrder

## Resumen

Qwen3-Reranker-0.6B-WorkOrder es un ajuste fino del reranker Qwen3-Reranker-0.6B de Alibaba Qwen, publicado por el usuario haiping en Hugging Face. Su proposito concreto es ordenar y puntuar ordenes de trabajo historicas de reparacion del hogar frente a una nueva solicitud de servicio, de modo que un sistema de recuperacion pueda presentar al tecnico los casos pasados mas relevantes. Cubre tres tipos de juicio: recuperar el mismo problema, excluir registros descartados por el solicitante y razonar sobre condiciones que relacionan estancias o elementos.

El modelo parte de una arquitectura transformer densa de aproximadamente 596 millones de parametros (595.776.512 segun los pesos en safetensors) y hereda del modelo base el formato de prompt y la funcion de puntuacion: la probabilidad del token "yes" frente a "no" en la ultima posicion. Se ha entrenado con LoRA sobre las proyecciones de atencion y MLP, con los pesos base congelados, y los adaptadores se han fusionado en los pesos finales. El resultado es un reemplazo directo del modelo base en BF16, mas una variante en FP8 para el motor de inferencia velox.

Su relevancia es acotada pero clara: demuestra como un reranker pequeno y especializado puede mejorar de forma sustancial la precision en un dominio vertical (reparacion del hogar) manteniendo casi intacta la capacidad de recuperacion general. El salto en la categoria "exclude" (de 0,52 a 0,92 de exactitud en el conjunto de validacion retenido) es el dato mas llamativo de la model card. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-Reranker-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales) y FP8 (variante para velox, con proyecciones down del MLP en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y `.vi` para el motor velox |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del reranker Qwen3-Reranker-0.6B, un transformer denso de unos 596 millones de parametros. La tarea es de ranking de texto: dado un par consulta-documento, el modelo produce una puntuacion calculada como P("yes") a partir de los logits `[no, yes]` del ultimo token, siguiendo el formato de prompt del modelo base. La instruccion de entrenamiento fue "Given a description, retrieve past records about the same subject with the same kind of issue"; la consulta es la nueva solicitud ("New request: ...") y el documento es una orden de trabajo pasada ("Request: ... | Technician: ...").

El entrenamiento uso LoRA con r=16 y alpha=32 sobre las proyecciones q, k, v, o, gate, up y down, con los pesos base congelados, learning rate 2e-4, batch de 32 y 1,2 epocas sobre 99.337 pares. Los adaptadores se fusionaron y despues se aplico una interpolacion: los pesos publicados son `base + 0,5 * (fine-tuned - base)`, una tecnica que conserva buena parte de la ganancia de dominio reduciendo la perdida de capacidad de recuperacion general. Los datos son exclusivamente sinteticos, generados a partir de una taxonomia de 52 elementos y 249 tuplas (elemento, averia, causa), e incluyen ordenes con sintomas cruzados (el problema reportado difiere del hallado por el tecnico). Las etiquetas retrieve, exclude y reason se derivan por reglas sobre la taxonomia, con filas de destilacion que preservan las puntuaciones del modelo base en pares sin etiquetar. No se uso ningun dato de cliente real y se eliminaron solicitudes con Jaccard de palabras >= 0,6 respecto a las descripciones de evaluacion.

## Capacidades

- Ranking y puntuacion de pares consulta-documento en el dominio de reparacion del hogar (fontaneria, climatizacion, calderas, conductos, calentadores, piscinas, puertas, ventanas, puertas de garaje, tejados, canalones, interiores y exteriores, armarios, electrodomesticos, control de plagas y limpieza).
- Distincion de tres tipos de coincidencia: retrieve (mismo elemento y mismo tipo de problema), exclude (problema con algo descartado de forma explicita) y reason (condicion relacional, por ejemplo un problema en una estancia causado por un elemento de otra).
- Manejo de ordenes con sintomas cruzados, donde el sintoma reportado no coincide con la causa encontrada por el tecnico.
- Cobertura de ordenes de inspeccion, reparacion, mantenimiento y reemplazo.
- Puntuacion calibrada con umbral operativo de 0,3 sobre P(yes), segun la evaluacion del autor.
- Integracion con el motor de inferencia velox mediante un importador especifico (`velox import-qwen3-reranker`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision ni tool calling; es un modelo exclusivamente de ranking.

## Casos de uso

- Triaje de solicitudes de reparacion: al recibir una nueva peticion de un cliente, el modelo puntua las ordenes historicas y devuelve las mas parecidas para que el agente de atencion identifique casos previos en segundos. El umbral de 0,3 permite filtrar candidatos con una precision medida de 0,84 en la categoria retrieve.
- Deteccion de problemas ya descartados: cuando el cliente indica explicitamente que el problema no proviene de un elemento concreto ("fuga en el bano, no del inodoro"), la categoria exclude del modelo (0,92 de exactitud en validacion retenida) evita que el tecnico repita diagnosticos descartados.
- Diagnostico relacional entre estancias: para solicitudes del tipo "un problema en una habitacion causado por un elemento de otra", la categoria reason permite recuperar ordenes con esa estructura causal, aunque el autor advierte que es el caso mas debil para un reranker de 0,6B.
- Segunda etapa de un pipeline RAG interno: el modelo se situa tras un recuperador inicial (por ejemplo, busqueda lexica o embeddings) para reordenar los 20-50 candidatos mejor posicionados; el autor demuestra esta configuracion combinada con un modelo de chat de 27B que juzga los mejores candidatos, alcanzando 0,892 en el conjunto retenido.
- Enrutamiento de ordenes a tecnicos especializados: al clasificar la orden por elemento y tipo de averia, el sistema puede asignar al especialista adecuado (fontaneria, HVAC, electrodomesticos) usando las ordenes historicas mas similares como referencia.
- Estimacion de coste y duracion: recuperar ordenes pasadas con el mismo elemento y averia proporciona una base historica para presupuestar reparaciones y planificar visitas.
- Mantenimiento preventivo: agrupar solicitudes recurrentes sobre el mismo elemento (por ejemplo, calderas o canalones) para detectar patrones y programar inspecciones.
- Despliegue en produccion con velox: la variante FP8 permite servir el modelo con menor huella de memoria en el motor velox, manteniendo las proyecciones down del MLP en BF16.

## Benchmarks y rendimiento

Reranker solo, PyTorch BF16, exactitud con umbral 0,3 sobre el conjunto retenido (40 descripciones, 492 pares):

| Modelo | retrieve | exclude | reason |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0,81 | 0,52 | 0,81 |
| este modelo | 0,84 | 0,92 | 0,83 |

Ruta de texto completa (este reranker mas un modelo de chat de 27B que juzga los mejores candidatos para retrieve y reason; las exclusiones usan solo el reranker):

| Configuracion | retenido | dev |
|---|---|---|
| reranker base en la misma ruta | 0,789 | 0,879 |
| este modelo | 0,892 | 0,912 |

Recuperacion de dominio general, nDCG@10 sobre 50 consultas, reordenando pools juzgados por humanos:

| Modelo | SciFact | NFCorpus | DuRetrieval |
|---|---|---|---|
| Qwen3-Reranker-0.6B | 0,733 | 0,329 | 0,945 |
| este modelo | 0,713 | 0,329 | 0,924 |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,2 GB solo para pesos (596 M de parametros), mas memoria para activaciones y contexto; en la practica, entre 2 y 4 GB segun longitud de secuencia y batch. La variante FP8 reduce la huella de los pesos a aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en BF16 con batches pequenos. Para servir en produccion con concurrencia, se recomienda una GPU de datacenter (A100, H100, L40S) o una consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante), dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (formato Hugging Face), motor velox mediante `velox import-qwen3-reranker` con la variante FP8, y servidores compatibles con endpoints (el repo incluye la etiqueta `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-WorkOrder | 595,8 M | no disponible | Reparacion del hogar (fine-tune) | Apache-2.0 | Hugging Face |
| Qwen3-Reranker-0.6B | no disponible | no disponible | General | Apache-2.0 | Hugging Face |
| Rerankers generales de ~0,5-1B (p. ej. familia BGE o Jina) | ~0,1-1B | variable | General | variable | Hugging Face |

La comparacion directa con el modelo base esta documentada en la model card: la mejora es clara en exclude (0,52 a 0,92) y moderada en retrieve (0,81 a 0,84) y reason (0,81 a 0,83), con una perdida pequena en recuperacion general (SciFact 0,733 a 0,713; DuRetrieval 0,945 a 0,924; NFCorpus sin cambios). No se dispone de datos de benchmarks frente a otros rerankers de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos; la redaccion real de las solicitudes de clientes puede diferir de la generada por la taxonomia.
- El conjunto retenido de la categoria reason es muy pequeno: 12 descripciones con 35 positivos, por lo que la cifra de 0,83 tiene alta incertidumbre estadistica.
- La coincidencia por causa raiz compartida con sintomas distintos sigue siendo el caso mas debil para un reranker de 0,6B; el autor recomienda apoyarse en un modelo mayor para esos juicios en produccion.
- Riesgo de sesgo de dominio: el modelo esta especializado en reparacion del hogar y puede degradar su rendimiento fuera de ese ambito; la evaluacion general muestra una perdida pequena pero real.
- Riesgo de alucinacion no aplica en el sentido generativo (no produce texto libre), pero si puede asignar puntuaciones altas a documentos incorrectos cuando la redaccion de la solicitud es ambigua.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de cambios.
- Para produccion, conviene calibrar el umbral de P(yes) con datos propios, ya que el valor de 0,3 se ha fijado sobre un corpus sintetico concreto.
- El modelo no soporta tool calling, agentes ni generacion; debe combinarse con un LLM si se necesita razonamiento en lenguaje natural sobre los candidatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/Qwen3-Reranker-0.6B-WorkOrder
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
