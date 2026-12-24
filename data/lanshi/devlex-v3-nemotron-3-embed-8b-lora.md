# lanshi/devlex-v3-nemotron-3-embed-8b-lora

## Resumen

DevLex v3 es un adaptador LoRA de PEFT entrenado sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16`, orientado a recuperación de terminología (terminology-retrieval) a partir de expresiones vagas de usuario. Lo publica el usuario `lanshi` en Hugging Face y su tarea declarada es `feature-extraction`, es decir, generar embeddings para búsqueda semántica en un catálogo cerrado de conceptos.

El adaptador se ha entrenado con el catálogo DevLex de 300 conceptos verificados (6 dominios × 50) más 1.500 consultas vagas generadas por IA con Qwen4-35B, alcanzando 11.392 muestras de entrenamiento y 4.612 de validación. El repositorio contiene únicamente el adaptador (171 MB, repo de 0,2 GB): los pesos completos del modelo base de 8B parámetros no se incluyen y deben cargarse por separado.

Su relevancia radica en la mejora medida sobre el modelo base en el benchmark v3 de 3.000 conceptos y 15.000 consultas vagas: +0,0907 en R@1 (de 0,6331 a 0,7238) y +0,0695 en NDCG@5 (de 0,7697 a 0,8392). Es un adaptador pequeño (0,56 % de parámetros entrenables) que mejora sustancialmente una tarea de recuperación concreta sin modificar los pesos del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de embeddings Nemotron-3-Embed-8B; pooling por media |
| Parametros totales | 7.997.247.488 en el modelo base; 44.564.480 entrenables en el adaptador (0,56 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto nativo; la configuración de entrenamiento usó max sequence length de 192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base está en BF16 |
| Biblioteca | peft |
| Tamaño del adaptador | 171 MB |
| Tamaño del repo | 0,2 GB |
| Modelo base | nvidia/Nemotron-3-Embed-8B-BF16 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16, alpha=32, dropout de 0,05 y objetivos all-linear sobre el modelo `nvidia/Nemotron-3-Embed-8B-BF16`. La configuración incluye pooling por media (mean pooling) para obtener el vector de embedding. Los parámetros entrenables suman 44.564.480 sobre un total de 7.997.247.488.

Entrenamiento: 6 épocas, batch 16 con grad-accum 2, learning rate 1e-4, max sequence length 192, 2.136 pasos globales, 18.549,8 segundos (5 h 09 min) y pico de VRAM de 21.302,7 MB en una A800-SXM4-80GB. La pérdida de validación bajó de 0,798827 a 0,1100. La cobertura de hard negatives es de 1,0. Datos: 11.392 muestras de entrenamiento, 4.612 de validación y 1.500 filas adicionales de consultas vagas generadas por IA (300 conceptos × 5) sobre un catálogo de 300 conceptos verificados en 6 dominios. No consta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de texto para recuperación semántica (pipeline `feature-extraction`).
- Recuperación de terminología y conceptos a partir de expresiones vagas de usuario en un catálogo cerrado.
- Discriminación de hard negatives: la evaluación reporta un win rate de 0,9991 frente a negativos difíciles.
- Pooling por media configurado para la representación vectorial.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- Idiomas soportados: no disponibles en la información proporcionada.
- No se indica capacidad de generación de texto, código o matemáticas; el uso declarado es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en catálogos técnicos: indexar descripciones y conceptos como embeddings y recuperar el concepto correcto a partir de consultas informales, donde el adaptador aporta R@1 de 0,7238 frente a 0,6331 del base.
- Resolución de consultas vagas en asistentes de documentación: cuando el usuario escribe una descripción imprecisa, el modelo devuelve los conceptos candidatos más próximos para que el sistema los presente o enlace.
- Enrutado de preguntas a bases de conocimiento: clasificar o dirigir una consulta hacia el subdominio correspondiente usando los 6 dominios del catálogo, con embeddings comparados por similitud.
- Deduplicación y normalización de terminología: detectar si dos términos distintos corresponden al mismo concepto del catálogo mediante comparación de embeddings.
- Sistemas de autocompletado y sugerencia de términos en interfaces de búsqueda: usar los top-k recuperados (R@5 de 0,9311) para ofrecer alternativas mientras el usuario escribe.
- Evaluación y re-ranking en pipelines RAG: incorporar el adaptador como primer filtro de recuperación para reducir el número de documentos candidatos antes de un modelo generador.
- Gestión de glosarios internos: mantener un catálogo de conceptos verificados y usar el adaptador para asignar nuevas entradas a conceptos existentes.

## Benchmarks y rendimiento

Protocolo v3: catálogo candidato de 3.000 conceptos (500 por dominio), 15.000 consultas vagas generadas con IA (5 por concepto, 2.500 por dominio) y 4.612 consultas de validación. Queries generadas con Qwen4-35B-A3B y filtradas contra datos de entrenamiento; sin fugas de propio término, sin duplicados exactos y sin solapamiento con entrenamiento.

| Metrica | Modelo base | LoRA fine-tuned | Delta |
|---|---:|---:|---:|
| R@1 (benchmark) | 0,6331 | 0,7238 | +0,0907 |
| R@3 (benchmark) | 0,8231 | 0,8884 | +0,0653 |
| R@5 (benchmark) | 0,8811 | 0,9311 | +0,0500 |
| MRR@5 (benchmark) | 0,7322 | 0,8081 | +0,0759 |
| NDCG@5 (benchmark) | 0,7697 | 0,8392 | +0,0695 |
| R@1 (validación) | 0,7901 | 0,9235 | +0,1334 |
| Win rate hard-neg (validación) | 0,9838 | 0,9991 | +0,0153 |
| Margen hard-neg (validación) | 0,2248 | 0,6110 | +0,3862 |

Métricas por tarea `ai_vague` del adaptador: R@1=0,7238, R@3=0,8884, R@5=0,9311, MRR@5=0,8081, NDCG@5=0,8392. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia sobre el modelo base completo de 8B parámetros en BF16: el entrenamiento con LoRA consumió un pico de 21.302,7 MB, por lo que la inferencia del base en precisión nativa requiere GPU de gama alta.
- GPU utilizada en entrenamiento: A800-SXM4-80GB. Por tamaño, son adecuadas A100 80GB y H100 para carga completa en BF16.
- No cabe en GPU consumer de gama media en BF16; se pospone a cuantización del base, dato no disponible.
- Despliegue: debe cargarse con `peft` y `transformers` (`PeftModel.from_pretrained` sobre `AutoModel.from_pretrained` del base). No se informa de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Conviene revisar la licencia del modelo base antes de desplegar en producción; la licencia del adaptador figura como no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| lanshi/devlex-v3-nemotron-3-embed-8b-lora | 8B base + 44,5M LoRA | Entrenamiento a 192 tokens | R@1 0,7238, NDCG@5 0,8392 (benchmark v3) | No disponible | Hugging Face |
| nvidia/Nemotron-3-Embed-8B-BF16 (base) | 8B | No disponible | R@1 0,6331, NDCG@5 0,7697 (benchmark v3) | No disponible | Hugging Face |
| devlex v2 | No disponible | No disponible | No directamente comparable (catálogo de 300 conceptos y 720 consultas) | No disponible | Hugging Face (colección DevLex) |

No hay en la información proporcionada otros modelos de embeddings comparables con cifras publicadas.

## Limitaciones y advertencias

- El benchmark v3 y el catálogo candidato proceden de IA y extracción web: 2.700 de los 3.000 conceptos son candidatos pendientes de revisión humana.
- Las 15.000 consultas de evaluación cubren un catálogo cerrado de 3.000 conceptos y no sustituyen a registros reales de consultas en producción.
- Las puntuaciones no son comparables entre v2 y v3 por cambios en tamaño de catálogo y tipo de consultas.
- Entrenamiento con una sola semilla y una única receta: no se cuantifica la incertidumbre entre semillas.
- El repositorio contiene solo el adaptador: es necesario descargar el modelo base de 8B, con su carga de memoria y sus propios términos de licencia.
- Licencia del adaptador e idiomas soportados no disponibles: verificar antes de uso comercial.
- Riesgo de alucinación de recuperación: al tratarse de un modelo de embeddings, devuelve los conceptos más próximos del catálogo; si la consulta no corresponde a ningún concepto, siempre devolverá candidatos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/lanshi/devlex-v3-nemotron-3-embed-8b-lora
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Colección de adaptadores DevLex: https://huggingface.co/collections/lanshi/devlex-fine-tuned-adapters-6b2a7f4206b3e853ed4f6fb3
- Dataset de resultados de evaluación comparativa: https://huggingface.co/datasets/lanshi/devlex-eval-results
