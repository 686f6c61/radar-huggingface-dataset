# Kyriah/Hippo-V1

## Resumen

Hippo Encoder V1 es un modelo de extraccion de caracteristicas (feature-extraction) desarrollado por Kyriah, afinado sobre el encoder de embeddings `perplexity-ai/pplx-embed-v1-0.6b`. Su proposito no es generar texto, sino convertir un pasaje de entre 1 y 90 tokens en una matriz ordenada de forma `[2 + P + C, 1024]`: dos tokens centinela, P tokens especiales aprendidos y C tokens de la fuente, todos procesados por el mismo encoder bidireccional. Cada fila conserva los 1024 valores completos, lo que permite usar el resultado como una representacion estructurada con memoria de nodos.

La relevancia del modelo es experimental: explora el "framing" explicito de contexto mediante tokens especiales insertados antes del texto fuente, con un selector que elige automaticamente P entre 12, 18, 24 y 30 (o un valor explicito de 0 a 30). El propio autor lo declara un checkpoint experimental: la cabeza de deteccion de limites solo acierta ambos offsets en 63 de 120 casos sinteticos, y la mejora frente al checkpoint anterior en cambios factuales es nula (16 aciertos frente a 16 en 32 tripletas).

El modelo tiene licencia Apache 2.0, soporta unicamente ingles y se distribuye en safetensors con un repositorio de aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (derivado de pplx-embed-v1-0.6b) con prefijo de tokens especiales aprendidos |
| Parametros totales | No disponible (el modelo base se denomina 0.6b, pero la ficha no detalla el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1 a 90 tokens fuente, mas 2 centinelas y hasta 30 tokens especiales (P de 0 a 30) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hippo.safetensors`) mas pesos del donante PPLX en revision fijada |

## Arquitectura y entrenamiento

Hippo reutiliza el backbone bidireccional del donante `perplexity-ai/pplx-embed-v1-0.6b` y le antepone dos tokens centinela y P tokens especiales aprendidos antes de los C tokens de la fuente. Todas las filas atraviesan el mismo encoder y se devuelven sin pooling, conservando las 1024 dimensiones por fila. El paquete publico incluye el prefijo aprendido, el selector de P, las capas superiores actualizadas, la normalizacion final y una cabeza de deteccion de limites (`boundary head`).

El entrenamiento parte del checkpoint V1 step 8.000 (repositorio `Kyriah/Hippo-Encoder-V1`) mas 2.000 actualizaciones adicionales con semilla 1701. Se reanudo con estado AdamW nuevo, el backbone inferior de 20 capas congelado y los objetivos existentes de evento, cambio, alineacion y limite. En expectativa, la mitad de las observaciones recibio un P aleatorio de {1, 5, 15, 30} y el resto uso el selector. Se excluyeron familias completas que superasen 90 tokens fuente en cualquier vista. El selector de P se basa en embeddings de tokens y un proxy de carga de eventos entrenado, por lo que puede aprender sesgos de longitud o de dataset.

## Capacidades

- Extraccion de caracteristicas: convierte un pasaje en una matriz `[2 + P + C, 1024]` con offsets de framing explicitos (`context_start`).
- Framing variable de contexto: acepta P explicito de 0 a 30 o seleccion automatica entre 12, 18, 24 y 30; P=0 funciona como control estructural.
- Memoria estructurada: separa tokens centinela, nodos especiales y tokens fuente en filas diferenciadas.
- Deteccion de limites: cabeza entrenada para predecir offsets de inicio y fin de contexto (rendimiento limitado, ver benchmarks).
- Procesamiento bidireccional con mascaras y padding verificados en el smoke test publico.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de representaciones.

## Casos de uso

- Recuperacion de informacion con contexto estructurado: usar las filas de contexto (`node.tokens[context_start:]`) como vectores por token en pipelines de busqueda densa, aprovechando que el framing separa explicitamente el contexto del resto de la secuencia.
- Investigacion sobre role binding y negacion: el modelo permite experimentar con representaciones no pooled para medir si los tokens especiales mejoran la sensibilidad a cambios de rol o negacion en pasajes cortos (menos de 90 tokens).
- Clasificacion de pasajes cortos: alimentar las filas de contexto a un clasificador ligero para tareas de etiquetado a nivel de token o de pasaje en ingles.
- Experimentos de framing controlado: comparar P explicito (por ejemplo P=0 frente a P=15) para aislar el efecto del prefijo de tokens especiales en tareas de similitud semantica.
- Validacion de pipelines de embedding: el script `smoke.py --evaluate` sirve como test de regresion de formas, offsets, padding, mascaras y desbordamiento antes de integrar el encoder en un sistema mayor.
- Analisis de similitud entre parafrasis y ediciones: replicar el protocolo de las 32 tripletas (cambios de rol, fecha, negacion y entidad) para evaluar sensibilidad factual de representaciones no pooled.

## Benchmarks y rendimiento

Prediccion de limites (10 secuencias sinteticas por combinacion P/C, 120 en total, mismas anchuras forzadas):

| Predictor | Ambos exactos | Contexto exacto | MAE contexto | MAE ambos punteros |
|---|---:|---:|---:|---:|
| Hippo V1 | 63/120 | 52,50 % | 6,283 | 3,142 |
| Hippo anterior | 34/120 | 28,33 % | 11,383 | 6,071 |
| Constante (2, 32) | 30/120 | 25,00 % | 17,250 | 8,625 |

Cambios factuales (32 tripletas: 8 de rol, 8 de fecha, 8 de negacion, 8 de entidad; similitud coseno por token mas cercano en ambos sentidos sobre filas de contexto):

| Encoder | Victorias / empates / derrotas |
|---|---:|
| Hippo V1 | 16 / 0 / 16 |
| Hippo anterior | 16 / 0 / 16 |
| PPLX (sin prefijo) | 22 / 0 / 10 |

Hippo V1 gano los 8 casos de negacion y los 8 de entidad, y perdio los 8 de fecha y los 8 de rol. PPLX gano 8 de fecha, 8 de entidad, 6 de negacion y 0 de rol. El autor advierte que las fixtures son sinteticas y pequenas, con posible solapamiento de plantillas y atajos lexicos. En las ultimas 200 actualizaciones de entrenamiento la precision conjunta fue del 99,38 %, pero la cabeza no transfirio de forma fiable a esas secuencias sinteticas. En inferencia (A100-SXM4-40GB, batch 1, FP32, P explicito, 5 calentamientos y 50 llamadas sincronizadas por forma) los datos de latencia y pico de memoria aparecen truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,5 GB en safetensors y el modelo base es de clase 0.6B, por lo que en FP32 rondaria los 2,4 GB de pesos mas activaciones.
- GPU recomendadas: el autor valido en NVIDIA A100-SXM4-40GB; por tamano, tambien deberia caber en GPUs consumer de gama media-alta (por ejemplo RTX 4090) en FP32 o FP16.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4-8 GB de VRAM libres, aunque no hay mediciones publicadas para esas tarjetas.
- Opciones de despliegue: ejecucion local en Python 3.12 con `requirements.txt`, `smoke.py` y el modulo `hippo` (`load`, `encode`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la tabla de inferencia de la model card esta truncada).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hippo Encoder V1 | Encoder de representaciones con framing | 1-90 tokens fuente + P hasta 30 | Apache 2.0 | Hugging Face (Kyriah/Hippo-V1) | Experimental; 63/120 en limites; 16/32 en cambios factuales |
| PPLX embed v1 0.6b (donante) | Encoder de embeddings | No disponible | No disponible en la informacion | Hugging Face (perplexity-ai) | Sin prefijo; 22/32 en cambios factuales |
| Hippo anterior (V1 step 8.000) | Encoder con framing | No disponible | No disponible en la informacion | Hugging Face (Kyriah/Hippo-Encoder-V1) | Usa normalmente 30 especiales; 34/120 en limites; 16/32 en cambios factuales |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor indica que la cabeza de limites no transfiere de forma fiable (7/30 aciertos con P=15 en casos sinteticos) y que el control de longitud total igualada solo llego a 8/16 frente al objetivo de 15/16.
- Sin mejora semantica demostrada: en las 32 tripletas de cambios factuales, Hippo V1 empata con el Hippo anterior (16/32) y queda por debajo de PPLX (22/32).
- Sesgos del selector de P: al basarse en embeddings de tokens y un proxy de carga de eventos entrenado, puede aprender senales de longitud o de dataset en lugar de la estructura real del pasaje.
- Solo ingles y pasajes muy cortos (1-90 tokens fuente); no apto para documentos largos sin troceado.
- La metrica de similitud por token mas cercano es limitada para cambios de rol (palabras reutilizadas en orden invertido), segun reconoce el autor.
- Fixtures sinteticas y pequenas: posibles solapamientos de plantillas, atajos lexicos y exposicion previa del donante durante su preentrenamiento.
- El repositorio no incluye el localizador del checkpoint anterior ni las cabezas privadas de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Kyriah/Hippo-V1
- Modelo base (donante): https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b
- Revision fijada del donante: https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b/tree/2c4d510dd4a732063c31a0f70193e35067b51fd8
- Checkpoint anterior: https://huggingface.co/Kyriah/Hippo-Encoder-V1
