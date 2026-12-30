# empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF

## Resumen

OpenFrontier-4B-Spark2.6-SFT-GGUF es la version cuantizada en formato GGUF de OpenFrontier-4B-Spark2.6-SFT, un modelo de 4.112.079.360 parametros publicado por Empero (empero.org) para su ejecucion en llama.cpp y runtimes compatibles. Deriva del modelo base Spark-X2.6-4B de XHToken, que fue sometido a un proceso de eliminacion de rechazos (abliterated) por FrostWolfAI, y posteriormente afinado con supervisión (SFT) sobre el dataset OpenFrontier-10K de aimar00.

La release es de carácter empírico y de investigación: el objetivo declarado es medir que efecto tiene un dataset viral sobre un modelo una vez evaluado. Los resultados publicados por el autor muestran un deterioro en matemáticas respecto al modelo fuente (85 de 128 problemas correctos en MATH-500 frente a 106 del original en sus mejores ajustes, p < 0,001), por lo que el uso recomendado en esa tarea es el modelo fuente.

El repositorio incluye cuatro cuantizaciones (Q8_0, Q4_K_M, BF16 y Q2_K) sobre un total de 17,1 GB, con plantilla de chat embebida, bloques de razonamiento con etiquetas think y un modo de ejecución documentado para llama-server. La licencia es la Empero Research License v1.0, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (bosquejo declarado: Spark-X2.6-4B); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 16384 tokens en el ejemplo de ejecucion oficial (limite maximo no disponible) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q2_K (receta personalizada para Q2_K) |
| Idiomas soportados | en |
| Licencia | empero-research-license-1.0 (uso no comercial en investigacion; uso comercial requiere licencia separada) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 4,1 mil millones de parametros. El checkpoint fuente, Spark-X2.6-4B, pertenece a XHToken; FrostWolfAI publicó una variante abliterated (sin rechazos) bajo Apache-2.0, y Empero aplicó un ajuste fino supervisado (SFT) sobre el conjunto OpenFrontier-10K. La cuantizacion GGUF se generó con llama.cpp, commit `358311e5`, y las variantes Q4_K_M y Q2_K se produjeron con una matriz de importancia construida a partir de texto de Wikipedia y ejemplos del dataset.

Para Q2_K no se empleó la receta estándar: las primeras capas del modelo no toleran compresión de 2 bits, de modo que las seis primeras capas se mantienen a 4 bits. Segun el autor, esta variante aun asi eleva la perplejidad hasta 27,60 (frente a 16,92 en BF16) y en algunas respuestas imprime una etiqueta think de cierre suelta. No se documentan detalles de RLHF, DPO, composicion del dataset ni numero de tokens de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en inglés, con plantilla de chat embebida en el archivo GGUF.
- Modo de razonamiento: cada respuesta comienza con un bloque delimitado por etiquetas think, que debe eliminarse antes de exponer la salida al usuario final.
- Afinamiento SFT orientado a tareas de razonamiento y matemáticas derivadas de OpenFrontier-10K, aunque el autor reporta peor rendimiento en matemáticas que el modelo fuente.
- Capacidad de responder preguntas simples en pruebas de comprobación: 4 de 4 correctas en Q8_0, Q4_K_M y BF16; 3 de 4 en Q2_K.
- Soporte de generacion multirronda con `--jinja` en llama-server (ejemplo oficial con contexto de 16384 tokens).
- Tool calling / function calling: no disponible en la documentacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Soporte multilingue: limitado a inglés según los metadatos.

## Casos de uso

- Investigacion academica de cuantizacion: comparar perplejidad y fiabilidad entre BF16, Q8_0, Q4_K_M y Q2_K sobre el mismo modelo, usando las cifras publicadas (16,92 / 17,02 / 18,64 / 27,60) como referencia reproducible en llama.cpp.
- Estudios sobre abliteration y seguridad: analizar el comportamiento de un modelo sin mecanismos de rechazo para cuantificar el impacto en tasas de cumplimiento de solicitudes sensibles, dentro de un entorno de laboratorio aislado.
- Ejecucion local en hardware de consumo: desplegar la cuantizacion Q4_K_M (2,600 GB) en una GPU de 8 GB o en CPU con llama-server para tareas de generacion de texto en inglés.
- Evaluacion de protocolos de evaluación: usar el checkpoint como caso de estudio para reproducir el hallazgo de que una receta de SFT puede degradar el rendimiento en MATH-500 (85/128 frente a 106/128), sirviendo como base para diseñar controles experimentales.
- Integracion en pipelines de investigación con llama.cpp: por su formato GGUF y su commit de referencia `358311e5`, encaja en entornos de laboratorio que requieran control exacto de version del runtime y de los ajustes de muestreo (`temperature=0.6`, `top_p=0.95`, `top_k=50`).
- Docencia y formación en inferencia local: ilustrar el coste de cuantizaciones extremas (Q2_K) comparando perplejidad y respuestas en un aula o taller practico con recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron sobre el checkpoint bf16 (no sobre los GGUF), salvo la perplejidad y la prueba de cuatro preguntas, que sí se realizaron en llama.cpp.

| Metrica | BF16 (fuente) | BF16 (SFT) | Q8_0 | Q4_K_M | Q2_K |
|---|---:|---:|---:|---:|---:|
| Perplejidad (muestra Wikipedia, menor es mejor) | no disponible | 16,92 | 17,02 | 18,64 | 27,60 |
| Preguntas correctas (4 preguntas simples) | no disponible | 4 de 4 | 4 de 4 | 4 de 4 | 3 de 4 |
| MATH-500 (128 problemas, ajustes por defecto del autor) | 101 | 85 | no medido | no medido | no medido |
| MATH-500 (128 problemas, `temperature=1.0, top_p=0.95`, sin top-k) | 106 | 72 | no medido | no medido | no medido |

Diferencia entre modelo fuente y SFT con cada uno en su mejor configuración: 106 frente a 85 (p < 0,001). Diferencia con ajustes por defecto: 101 frente a 85 (p = 0,007). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sobre el tamano decimal de cada archivo): BF16 8,230 GB; Q8_0 4,375 GB; Q4_K_M 2,600 GB; Q2_K 1,890 GB, más la memoria necesaria para el contexto activo (16384 tokens en el ejemplo oficial) y el overhead del runtime.
- GPU recomendadas: no se especifican en la documentacion; por tamano, Q4_K_M y Q8_0 son viables en GPU de consumo de 8-16 GB (por ejemplo RTX 3060/4060/4090) y en profesionales como A100 o H100 para cargas concurrentes.
- Cabe en GPU de consumo: sí, para Q2_K, Q4_K_M y Q8_0 con contexto moderado; BF16 requiere al menos 12-16 GB de VRAM para el peso más el contexto.
- Opciones de despliegue: llama.cpp (único runtime probado por el autor, con commit `358311e5` y `llama-server`); el autor indica que los archivos pueden cargarse directamente en Ollama y LM Studio con los mismos ajustes de muestreo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Spark2.6-SFT (este, GGUF) | 4,11 B | 16384 en ejemplo oficial | MATH-500: 85/128 (ajustes por defecto) | Empero Research License v1.0 (no comercial) | Hugging Face, GGUF |
| empero-ai/OpenFrontier-4B-Spark2.6-SFT | 4,11 B | no disponible | MATH-500: 85/128 | Empero Research License v1.0 | Hugging Face (checkpoint SFT) |
| FrostWolfAI/Spark-X2.6-4B-abliterated | ~4 B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| XHToken/Spark-X2.6-4B | ~4 B | no disponible | MATH-500: 101/128 (ajustes por defecto) u 106/128 con `temperature=1.0, top_p=0.95` | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: el modelo fuente tiene los rechazos eliminados y añadido no incluye entrenamiento de seguridad. No debe desplegarse sin evaluacion y salvaguardas propias.
- Licencia restrictiva: Empero Research License v1.0 limita el uso a investigacion no comercial; cualquier uso comercial exige licencia separada de Empero (hello@empero.org). El modelo fuente Spark-X2.6-4B-abliterated mantiene su propia licencia Apache-2.0, que esta licencia no modifica.
- Degradacion matemática medida: 85/128 frente a 106/128 del modelo fuente en MATH-500 con los mejores ajustes (p < 0,001). El propio autor recomienda usar el modelo fuente para matemáticas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la documentacion; un modelo de 4 B sin datos de evaluación de veracidad presenta ese riesgo de forma general.
- Idioma: solo inglés, lo que limita su uso en castellano u otras lenguas.
- Q2_K: cuantizacion claramente inferior (perplejidad 27,60), con receta no estándar y aparicion ocasional de una etiqueta think de cierre suelta.
- Modo de razonamiento: las respuestas incluyen un bloque delimitado por etiquetas think que consume contexto y debe filtrarse antes de mostrarse al usuario final.
- Runtime verificado: solo llama.cpp con el commit `358311e5`; en Ollama y LM Studio el autor indica compatibilidad pero no aporta pruebas de ejecucion.
- Contexto: el ejemplo oficial usa 16384 tokens; no se documenta el limite maximo soportado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Modelo base (SFT): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- Modelo fuente abliterated: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio del autor: https://empero.org
