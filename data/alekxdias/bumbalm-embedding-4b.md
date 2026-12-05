# alekxdias/BumbaLM-Embedding-4B

## Resumen

BumbaLM-Embedding-4B es un modelo de embeddings especializado en textos juridicos brasilenos, derivado del modelo Qwen3-Embedding-4B mediante un ajuste fino contrastivo con LoRA. Lo desarrolla alekxdias en el marco de un Trabajo de Conclusion de Curso de Ingenieria de Computacion en la Universidad Estadual de Maranhao (UEMA, 2026), dentro del Laboratorio de Inteligencia Computacional y Programacion (LINCProg). Su proposito es mejorar la recuperacion semantica de fragmentos de sentencias judiciales a partir de la ementa (resumen oficial) del acordao.

El modelo parte de la arquitectura transformer de Qwen3-Embedding-4B, con 4.000 millones de parametros, last-token pooling y vectores normalizados de 2.560 dimensiones, y anade un adaptador LoRA (rank 16) entrenado sobre 100.000 acordaos del Tribunal de Justicia del Estado de Rio Grande do Sul (TJRS). El resultado es un modelo que supera tanto al modelo base como a BM25 en la tarea de recuperacion de sentencias, con mejoras especialmente marcadas en el dominio del tribunal de entrenamiento.

Es relevante porque demuestra que un ajuste LoRA relativamente ligero (un checkpoint de 216 pasos sobre 390) puede mejorar de forma sustancial un modelo de embeddings generalista en un dominio vertical como el juridico, y porque libera pesos con licencia Apache 2.0, lo que facilita su integracion en sistemas de busqueda legal en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-Embedding-4B) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 4.000 millones (modelo base) + adaptador LoRA rank 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso fragmentos de 768 tokens con solapamiento de 128) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3-Embedding-4B) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura transformer de Qwen3-Embedding-4B, que emplea last-token pooling y produce embeddings normalizados de 2.560 dimensiones. Sobre esa base se aplica un adaptador LoRA de rank 16, alfa 32 y dropout 0,05, insertado en todas las proyecciones lineales. El entrenamiento es contrastivo: cada consulta es la ementa de un acordao y el positivo es un fragmento del inteiro teor del mismo acordao, habiendose eliminado del fragmento la copia de la ementa para evitar filtraciones.

Los datos proceden de una muestra de 100.000 acordaos del TJRS, divididos por acordao en 80% entrenamiento, 10% validacion y 10% prueba. Se construyeron 50.000 tuplas con cinco negativos aleatorios por tupla (fragmentos de otros acordaos) ademas de los negativos del propio lote. Se uso la funcion de perdida Cached Multiple Negatives Ranking Loss con escala 50, tasa de aprendizaje 1e-4, calentamiento del 5%, agendamiento coseno y precision bf16, durante una epoca con 128 tuplas por paso. El checkpoint final es el paso 216 de 390, seleccionado por nDCG@10 en validacion. El trabajo comparo negativos del lote, negativos aleatorios y negativos dificiles minados con el modelo base; este repositorio contiene la variante de negativos aleatorios, que obtuvo los mejores resultados.

## Capacidades

- Generacion de embeddings de frases y fragmentos de texto para tareas de similitud semantica y recuperacion.
- Recuperacion de fragmentos de sentencias judiciales a partir de la ementa del acordao.
- Soporte de instruccion de consulta especifica ("query") para separar el espacio de consultas del de documentos.
- Especializacion en portugues juridico brasileno (acordaos del TJRS).
- Compatible con la libreria sentence-transformers y con el ecosistema PEFT.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingue limitada al portugues segun la model card.

## Casos de uso

- Busqueda semantica en bases de jurisprudencia: indexar fragmentos de acordaos y recuperar los mas relevantes para una ementa o consulta del usuario, aprovechando el ajuste especifico al dominio juridico brasileno.
- Sistemas de recuperacion aumentada (RAG) para asistentes legales: usar el modelo como recuperador de pasajes antes de pasar el contexto a un LLM generativo, mejorando la precision de las citas jurisprudenciales.
- Agrupacion y deduplicacion de sentencias: generar embeddings de acordaos completos (fragmentados y agregados) para detectar casos similares o duplicados en un repositorio judicial.
- Clasificacion y enrutamiento de consultas legales: comparar la consulta del ciudadano con ementas de referencia para dirigirla al area del derecho o al tribunal competente.
- Analisis de similitud entre tribunales: evaluar la coherencia de criterios comparando fragmentos de acordaos de distintos tribunales, aunque con cautela por el sesgo hacia el TJRS.
- Construccion de motores de busqueda internos para despachos y juzgados: desplegar el modelo con sentence-transformers sobre un corpus propio de sentencias para acelerar la localizacion de precedentes.
- Evaluacion de recuperadores juridicos: usar el checkpoint como referencia en experimentos de recuperacion (nDCG@10) en el dominio legal brasileno.

## Benchmarks y rendimiento

Recuperacion de acordaos a partir de la ementa (nDCG@10):

| Evaluacion | BM25 | Qwen3-Embedding-4B | BumbaLM-Embedding-4B |
|---|---|---|---|
| Teste del TJRS (9.999 consultas, fragmentos de 10.000 acordaos) | 0,3549 | 0,3195 | 0,4120 |
| TJDFT, tribunal fuera del entrenamiento (1.000 consultas, 5.000 acordaos) | 0,6913 | 0,6215 | 0,7280 |
| Benchmark JUA, media de cinco colecciones | 0,386 | 0,426 | 0,432 |

En el benchmark JUA, Qwen3-Embedding-4B y BumbaLM se evaluaron con la misma instruccion; el valor de BM25 es el reportado por los autores del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 4.000 millones de parametros en bf16 requiere del orden de 8 GB solo para pesos, mas memoria para activaciones y el adaptador LoRA.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar GPUs de gama alta de consumo (RTX 3090, RTX 4090) y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 16 GB o mas de VRAM, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: sentence-transformers (recomendado por el autor, requiere peft); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 TJRS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BumbaLM-Embedding-4B | 4.000 M + LoRA | no disponible | 0,4120 | Apache 2.0 | Hugging Face |
| Qwen3-Embedding-4B | 4.000 M | no disponible | 0,3195 | no disponible en la informacion | Hugging Face |
| BM25 (referencia lexica) | no aplica | no aplica | 0,3549 | no aplica | no aplica |

No se dispone de datos de otros modelos de embeddings juridicos brasilenos en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El entrenamiento uso acordaos de un unico tribunal estatal (TJRS); fuera de ese tipo de documento el beneficio frente al modelo base es pequeno (mejora marginal en JUA: 0,432 frente a 0,426).
- La relevancia se definio por el acordao de origen de la ementa, sin anotacion humana, lo que puede introducir ruido en la evaluacion y en el entrenamiento.
- El modelo no sustituye el analisis juridico y debe usarse como apoyo a la busqueda.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de recuperar fragmentos poco relevantes fuera del dominio entrenado.
- Limitacion idiomatica: solo portugues; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Embedding-4B.
- El repositorio contiene unicamente el adaptador LoRA; es necesario descargar el modelo base para su uso.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alekxdias/BumbaLM-Embedding-4B
- Modelo base Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
