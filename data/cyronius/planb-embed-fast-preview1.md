# Cyronius/planb-embed-fast-preview1

## Resumen

`planb-embed-fast-preview1` es un modelo de embeddings multilingüe desarrollado por Cyronius, publicado como parte de la colección PlanB, orientada a pipelines de RAG ejecutables íntegramente en CPU. A diferencia de los embedders basados en transformers, este modelo no contiene ninguna capa de atención: construye cada representación a partir de tablas de búsqueda (lookup tables) para piezas de palabra, palabras completas y frases de dos y tres piezas, que después mezcla mediante tres capas pequeñas sobre grupos de cuatro piezas.

Su característica diferencial es que escribe directamente en el espacio vectorial de `Qwen/Qwen3-Embedding-8B`, del que fue destilado. Esto permite compartir un único índice vectorial entre este modelo, `planb-embed-20l-preview1` (un Qwen3-Embedding-0.6B ajustado) y el propio Qwen3-Embedding-8B, sin necesidad de reindexar documentos ni mantener índices separados por idioma.

Es relevante ahora porque demuestra una vía poco explorada para reducir el coste de la recuperación semántica en producción: elimina la GPU y la latencia de red, con aproximadamente 6 ms por búsqueda y entre 100 y 200 chunks por segundo en 4–8 núcleos de CPU, a cambio de unos 10 puntos de recall en búsquedas difíciles. El repositorio ocupa 3,0 GB, con 1.479.195.835 parámetros según los metadatos del Hub, y soporta inglés, español, portugués, francés e hindi bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sin transformer: tablas de búsqueda para piezas de palabra, palabras y frases de 2–3 piezas, con mezclador de 3 capas sobre grupos de 4 piezas |
| Parametros totales | 1.479.195.835 (metadatos del Hub; la mayoría son entradas de lookup) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre frases de hasta 3 piezas; no se declara ventana de contexto) |
| Tipos de cuantizacion | No disponible (el autor indica tablas en fp16 y cómputo en fp32; VRAM apenas aporta beneficio, se recomienda RAM o `mmap`) |
| Idiomas soportados | Inglés, español, portugués, francés e hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch); repo de 3,0 GB |

## Arquitectura y entrenamiento

El modelo prescinde por completo de bloques transformer. Cada texto se descompone en piezas y se representa mediante tablas de búsqueda para piezas de palabra, palabras completas y frases de dos y tres piezas; esas representaciones se mezclan después con tres capas pequeñas que operan sobre grupos de cuatro piezas. Al ser búsquedas dispersas, las tablas residen en RAM (o en memoria mapeada) y no se benefician de la VRAM de una GPU.

El entrenamiento se basa en destilación de los vectores producidos por `Qwen/Qwen3-Embedding-8B`, de modo que las salidas del modelo son comparables dentro del mismo espacio vectorial. El autor no publica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La etiqueta `preview1` indica que se trata de una versión preliminar de la colección.

En cuanto a la salida, el modelo permite dimensión 1024 (compacta) o 4096 (espacio completo del 8B), debiendo aplicarse el mismo corte en consulta y documento. El autor también menciona el uso de instrucción de consulta para codificar búsquedas.

## Capacidades

- Extracción de características y generación de embeddings de texto para consultas y documentos (`feature-extraction`).
- Compatibilidad de índice con Qwen3-Embedding-8B y con `planb-embed-20l-preview1`, lo que permite mezclar modelos sobre un único índice vectorial.
- Alto rendimiento en títulos y búsquedas cortas en inglés.
- Soporte multilingüe en inglés, español, portugués, francés e hindi.
- Evaluación publicada en recuperación hindi (MIRACL Hindi dev: 77,1 % en top-10 y nDCG@10 de 44,4 sobre 20.000 pasajes y 350 preguntas).
- Inferencia en CPU en proceso, sin servicio de embeddings por red.
- Búsqueda vectorial por similitud (producto escalar entre vectores normalizados por el modelo, según el ejemplo del autor).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica en centros educativos: sobre un corpus privado de cursos, el modelo recupera títulos y consultas cortas con Recall@10 de 91,40 % en títulos y 49,09 % en búsquedas en inglés sobre tarjetas en inglés, alcanzando decenas de miles de documentos por hora en CPU.
- Ingesta masiva en pipelines de RAG: con 100–200 chunks/s en 4–8 núcleos, se pueden vectorizar decenas de millones de fragmentos de documentación sin alquilar GPU.
- Asistente de soporte dentro de la aplicación: codificar la consulta del usuario en el mismo proceso que la aplicación con 6 ms de latencia mediana evita salto de red y permite respuestas interactivas.
- Búsqueda de manuales técnicos multilingües: el modelo tiene pesos para inglés, español, portugués, francés e hindi y comparte espacio con Qwen3-Embedding-8B, lo que permite reindexar solo documentos críticos con el modelo grande.
- Filtrado de primer nivel antes de un reranker: usarlo como etapa rápida de recuperación y delegar los candidatos dudosos a `planb-slotrag-preview1` o a Qwen3-Embedding-8B, manteniendo un solo índice.
- Despliegues en entornos sin GPU: servicios en contenedores CPU o dispositivos de borde donde el presupuesto de memoria permite 3 GB en RAM.
- Recuperación en aplicaciones de e-learning: esta es la evaluación pública del modelo (búsqueda sobre descripciones y títulos de cursos) y refleja su comportamiento en ese dominio concreto.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la evaluación privada de búsqueda de cursos del autor. Recall@10 en porcentaje, con 1024 dimensiones y cada modelo codificando tanto búsquedas como documentos:

| Modelo | Títulos | Búsqueda en inglés, tarjeta en inglés | Búsqueda en inglés, tarjeta con texto no inglés | Búsqueda no inglesa | Todas las descripciones |
|---|---:|---:|---:|---:|---:|
| `planb-embed-fast-preview1` | 91,40 | 49,09 | 36,02 | 41,79 | 43,00 |
| Qwen3-Embedding-0.6B reentrenado al espacio del 8B (28 capas) | 93,12 | 54,19 | 50,67 | 53,73 | 52,60 |
| Qwen3-Embedding-8B de serie | 93,01 | 53,22 | 54,92 | 56,72 | 54,10 |

Comprobación de índice compartido: usando este modelo solo para las consultas frente a documentos codificados por Qwen3-Embedding-8B se obtiene 47,5 en «todas las descripciones», por encima de 43,00 cuando codifica ambos lados.

Hindi (MIRACL Hindi dev, 350 preguntas sobre 20.000 pasajes): pasaje relevante en el top 10 para el 77,1 % de las preguntas y nDCG@10 de 44,4; el 0.6B reentrenado al espacio del 8B obtiene 87,4 % en top-10.

Rendimiento medido en un AMD Ryzen AI Max+ 395 con PyTorch 2.15 (cómputo en fp32), incluyendo tokenización, sobre 400 fragmentos de 300–1.200 caracteres en lotes de 64:

| Hilos de CPU | Chunks/s | Latencia de búsqueda (mediana) | Latencia de búsqueda (p95) |
|---:|---:|---:|---:|
| 1 | 37,8 | 9,5 ms | 10,4 ms |
| 4 | 101,6 | 6,3 ms | 6,6 ms |
| 8 | 201,2 | 6,1 ms | 6,4 ms |

Referencia: `planb-embed-20l-preview1` obtiene 2,0 chunks/s y 16,2 búsquedas/s en 4 núcleos en bf16; Qwen3-Embedding-8B de serie tarda unos 1,4 s por búsqueda en 8 hilos de CPU.

## Requisitos de hardware

- RAM: las tablas ocupan aproximadamente 3,0 GB en fp16, por lo que se recomienda un mínimo de 4–6 GB de RAM libre para el proceso. La VRAM apenas aporta beneficio; el autor sugiere mantener las tablas en RAM o mapeadas.
- CPU: 1 núcleo ya ofrece búsquedas de ~9,5 ms; 4–8 núcleos alcanzan 101,6–201,2 chunks/s para ingesta.
- GPU: no es necesaria. La evaluación se realizó en CPU (Ryzen AI Max+ 395) con PyTorch 2.15 en fp32.
- Despliegue: el modelo se ejecuta en proceso mediante `FastEmbedder` del propio repositorio (`from embed import FastEmbedder`, con parámetro `threads`), usando torch, numpy, tokenizers, safetensors y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 6,1–9,5 ms por búsqueda según hilos; p95 de 6,4–10,4 ms.
- Throughput: 37,8 chunks/s con 1 hilo, 101,6 con 4 y 201,2 con 8.

## Comparativa con modelos similares

| Modelo | Tipo y tamaño | Espacio vectorial | Recall@10 (todas las descripciones) | Licencia | CPU (4 hilos, aprox.) |
|---|---|---:|---:|---|---|
| `planb-embed-fast-preview1` | Lookup tables, 1.479 M de parámetros, 3,0 GB | Qwen3-Embedding-8B | 43,00 | Apache 2.0 | 101,6 chunks/s; 6,3 ms/búsqueda |
| `planb-embed-20l-preview1` | Transformer de 20 capas, 485 M parámetros (999 MB en bf16) | Qwen3-Embedding-8B | No disponible | No disponible | 2,0 chunks/s; 16,2 búsquedas/s |
| Qwen3-Embedding-0.6B reentrenado al espacio del 8B | Transformer de 28 capas, ~0,6 B | Qwen3-Embedding-8B | 52,60 | No disponible | No disponible |
| Qwen3-Embedding-8B de serie | Transformer, 8 B | Qwen3-Embedding-8B | 54,10 | No disponible | ~1,4 s/búsqueda en 8 hilos |

La comparativa está limitada a los datos aportados por el autor del modelo. No hay cifras de benchmarks públicos estándar (MMLU, MTEB, etc.) para este modelo.

## Limitaciones y advertencias

- Calidad inferior a los modelos de referencia: pierde 9,60 puntos de Recall@10 frente a Qwen3-Embedding-8B en «todas las descripciones» (43,00 frente a 54,10) y 11,10 frente al 0.6B reentrenado (52,60). El mayor déficit aparece en tarjetas con texto no inglés (36,02 frente a 54,92) y en búsquedas no inglesas (41,79 frente a 56,72).
- Contexto fraseológico corto: solo ve frases de hasta tres piezas, por lo que penaliza descripciones largas o parafraseadas y coincidencias entre idiomas.
- Sesgos: el autor no documenta análisis de sesgos. La evaluación se limita a un corpus privado de cursos y a MIRACL Hindi, sin datos públicos de robustez o toxicidad.
- Riesgo de alucinación: no aplica como generador, ya que es un modelo de embeddings; sin embargo, los vectores son aproximaciones de un destilado sin transformer y no garantizan la semántica de frases complejas.
- Versión preliminar: la etiqueta `preview1` advierte de que la API y los pesos pueden cambiar sin compatibilidad hacia atrás.
- Licencia: Apache 2.0 permite uso comercial, pero no se aclaran las obligaciones derivadas de la destilación de Qwen3-Embedding-8B; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Uso de dimensión: debe usarse la misma dimensión en consulta y documento (1024 o 4096); mezclar dimensiones invalida la comparación.
- No dispone de soporte para tool calling, agentes ni razonamiento multietapa; su uso es exclusivamente de recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/Cyronius/planb-embed-fast-preview1
- Colección PlanB: https://huggingface.co/collections/Cyronius/planb-6b3310d9c3ba1867c9614817
- Modelo hermano (20 capas): https://huggingface.co/Cyronius/planb-embed-20l-preview1
- Modelo de reranking y síntesis: https://huggingface.co/Cyronius/planb-slotrag-preview1
- Modelo base del espacio vectorial: https://huggingface.co/Qwen/Qwen3-Embedding-8B
