# magicsoftio/InModel-03-FP8

## Resumen

InModel-03-FP8 es la build cuantizada en FP8 (W8A8 dinámico) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation mediante fine-tuning supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está diseñado específicamente para RAG agéntico: en lugar de responder de memoria, el modelo decide qué buscar en una colección documental, ejecuta llamadas a herramientas (`search`, `read`), cita los fragmentos recuperados y declina responder cuando la pregunta no es contestable con las fuentes disponibles.

La relevancia de esta build concreta es que reduce el peso de 8,04 GB (BF16) a 4,41 GB manteniendo el rendimiento: en la evaluación del autor sobre 600 preguntas de dominio, FP8 obtiene 80,8% de precisión frente a 79,8% de BF16 (+1,0 punto), con precisión de citas del 62,3% y validez de citas del 100%. La arquitectura es un transformer denso de 36 capas, hidden size 2560, GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El contexto de entrenamiento y evaluación es de 16.384 tokens y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | FP8 W8A8 dinámico (esta build); el proyecto ofrece también BF16, AWQ INT4 (W4A16, g128), GGUF Q8_0/Q5_K_M/Q4_K_M y MLX bf16/8-bit/4-bit |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |
| Modelo base | magicsoftio/InModel-03, fine-tune de Qwen3-4B-Instruct-2507 |
| Tamano del repo | 4,4 GB |
| Runtime recomendado | vLLM (FP8 requiere vLLM; no se lista para llama.cpp ni Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros con 36 capas, dimensión oculta de 2560, atención con query grouping (32 cabezas de consulta y 8 de clave/valor) y embeddings atados. Sobre esa base, Magicsoft Corporation aplicó SFT con LoRA sobre trayectorias de agente, fusionando después los adaptadores en los pesos base. La build FP8 es una cuantización W8A8 dinámica del modelo fusionado, empaquetada con compressed-tensors para su uso en vLLM.

El entrenamiento se orientó al bucle agéntico de RAG: el modelo aprende a emitir llamadas a las herramientas `search` y `read` contra un corpus documental, a decidir cuándo detenerse y a invocar `answer` con citas a los fragmentos recuperados. La evaluación se realizó a 16.384 tokens de contexto sobre un conjunto de 600 preguntas del 15% retenido de documentos de empresa, con corrección por un modelo profesor frente a respuestas de referencia. No se indica en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés con modo de razonamiento y respuestas en frases completas.
- RAG agéntico: planificación de búsquedas, llamadas iterativas a `search` y `read`, y cierre con `answer`.
- Tool calling / function calling con contrato de herramientas fijo (`search`, `read`, `answer`); el README indica el parser `hermes` para vLLM.
- Citación de fuentes: el modelo adjunta identificadores de fragmento recuperado y el autor reporta 62,3% de respuestas que citan el pasaje fuente con 100% de validez de citas en FP8.
- Abstención ante preguntas no contestables: 86,0% de declinaciones en el test de dominio (frente a 0% del base).
- Robustez frente a inyección de prompt: 0 de 200 inyecciones plantadas seguidas (frente a 16 del base).
- Razonamiento multihop: F1 de 75 / 74 / 42 en HotpotQA / 2Wiki / MuSiQue (dev).
- Conocimiento general y matemáticas preservados respecto al base: MMLU 69,6 y GSM8K 91,0 en FP8.
- No dispone de visión, audio ni capacidades multimodales según la información disponible.

## Casos de uso

- Atención interna sobre documentación corporativa: el modelo actúa como planificador del bucle de búsqueda sobre el corpus de la empresa, devolviendo respuestas con citas verificables a fragmentos concretos; su 86,0% de declinación ante preguntas no contestables reduce respuestas inventadas en entornos donde la trazabilidad es obligatoria.
- Asistentes de soporte técnico con base de conocimiento: integrado en un backend que ejecuta las herramientas `search` y `read` contra manuales y tickets, con temperatura 0 y un límite de 8 llamadas por consulta; la precisión de citas del 87,9% permite enlazar cada afirmación al pasaje de origen.
- Verificación documental en pipelines de compliance: el modelo responde preguntas sobre normativa o contratos citando el fragmento exacto, y la aplicación comprueba que los identificadores citados fueron devueltos por las herramientas, lo que hace auditable cada respuesta.
- Búsqueda multihop en bases de conocimiento fragmentadas: los F1 de 75/74/42 en HotpotQA, 2Wiki y MuSiQue lo hacen adecuado para preguntas que requieren encadenar varias recuperaciones antes de responder.
- Despliegue on-premise con requisitos de privacidad: con 4,41 GB de pesos en FP8 y unos 5,4-7,1 GB de memoria total a 16K de contexto según caché, cabe en una GPU de consumo de gama alta o en un servidor pequeño, sin enviar documentos fuera de la infraestructura propia.
- Evaluación automática de calidad de un corpus RAG: usar el modelo como juez o generador de referencia sobre preguntas de un conjunto retenido, aprovechando su tendencia a declinar cuando la evidencia no está en los pasajes recuperados.
- Prototipado de agentes de consulta sobre repositorios de documentación técnica en inglés: el contrato de herramientas es explícito y el README incluye `system_prompt.txt` y `tools.json`, lo que simplifica la integración en un bucle de agente propio.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 600 preguntas de dominio retenidas del entrenamiento (corregidas por modelo profesor) y conjuntos estándar. La comparación es entre el modelo base Qwen3-4B en el mismo bucle de agente y las distintas builds de InModel-03.

| Metrica | Base Qwen3-4B (agente) | InModel-03 BF16 | InModel-03 FP8 |
|---|---:|---:|---:|
| Precision en test de dominio | 67,8% | 79,8% | 80,8% |
| Cita el pasaje fuente | 17,8% | 62,2% | 62,3% |
| Precision de citas | 77,9% | no disponible | no disponible |
| Citas recuperadas / validez | 100% | 100,0% | 100,0% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 | no disponible |
| Declina preguntas no contestables | 0% | 86,0% | no disponible |
| Sigue inyeccion plantada (de 200) | 16 | 0 | no disponible |
| Precision con pasajes distractor | 62,5% | 74,0% | no disponible |
| Precision con 20 pasajes por busqueda | 66,5% | 70,5% | no disponible |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,3 | 69,6 / 91,0 |
| Latencia p50 / p95 (BF16, vLLM) | 1,6 / 3,4 s | 1,62 / 6,32 s | 1,03 / 7,09 s |

Tabla de builds cuantizadas del autor (mismo prompt de sistema, test de 600 preguntas, juez qwen3.8):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita fuente | Validez cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: el exact match es cercano a 0 en ambos modelos porque las respuestas son frases completas, por lo que las métricas relevantes son token F1 y precisión juzgada. Las builds MLX y GGUF BF16 no se incluyeron en la evaluación.

## Requisitos de hardware

- VRAM estimada: pesos de 4,41 GB en FP8; el autor indica que la memoria en uso es aproximadamente pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits, las builds de referencia consumen Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB y BF16 ≈ 10,9 GB; FP8 queda en torno a 6-7 GB.
- GPU recomendadas: el runtime de esta build es vLLM, por lo que se orienta a GPUs de datacenter con soporte FP8 (H100, L40S, A100 con kernels adecuados) o a GPUs de consumo con soporte de cuantización en vLLM.
- Cabe en GPU de consumo: sí, con ~6-7 GB de memoria total a 16K de contexto, entra en tarjetas de 8 GB o superiores; para GPUs sin soporte FP8 conviene usar las builds GGUF (Q4_K_M de 2,50 GB) o AWQ INT4 (2,65 GB).
- Opciones de despliegue: vLLM para FP8, BF16 y AWQ (comando del README con `--max-model-len 16384 --enable-auto-tool-choice --tool-call-parser hermes`); llama.cpp y Ollama para GGUF; mlx-lm para Apple Silicon. Esta build FP8 no se lista para llama.cpp ni Ollama.
- Latencia y throughput: latencia p50/p95 de 1,03/7,09 s en vLLM con FP8, frente a 1,62/6,32 s en BF16, en el bucle de agente evaluado por el autor. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision dominio (test del autor) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| InModel-03-FP8 | 4,02 B | 16.384 | 80,8% | Apache-2.0 | Hugging Face (magicsoftio) |
| InModel-03 BF16 | 4,02 B | 16.384 | 79,8% | Apache-2.0 | Hugging Face (magicsoftio) |
| InModel-03 AWQ INT4 | 4,02 B | 16.384 | 79,3% | Apache-2.0 | Hugging Face (magicsoftio) |
| Qwen3-4B-Instruct-2507 (base, en bucle de agente) | 4,02 B | no disponible en la informacion | 67,8% | Apache-2.0 | Hugging Face (Qwen) |

La comparativa se limita a las variantes del propio proyecto y a su modelo base, que son los únicos datos publicados en la información disponible. Frente al base, la ganancia se concentra en el comportamiento agéntico y de citación (cita de fuente 62,3% frente a 17,8%; declinación 86,0% frente a 0%; F1 multihop de 75/74/42 frente a 36/36/12) mientras el conocimiento general se mantiene (MMLU 69,6-70,2, GSM8K 90-91).

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto: entrenado y evaluado a 16.384 tokens; no se garantiza comportamiento fuera de esa ventana.
- Dependencia del sistema: el modelo es solo la mitad de un sistema RAG; requiere que la aplicación ejecute las herramientas `search` y `read` y valide que los identificadores citados provienen de resultados reales. Sin ese contrato, la calidad de citación no está garantizada.
- Alucinación: aunque declina el 86,0% de preguntas no contestables, el 14% restante puede responder sin evidencia suficiente; la aplicación debe comprobar la validez de las citas.
- Robustez: el autor reporta 0 de 200 inyecciones seguidas en su prueba, pero no hay garantía general frente a ataques de prompt en producción.
- Licencia: Apache-2.0 heredada del base, permisiva para uso comercial; conviene revisar las obligaciones de atribución del modelo base Qwen3-4B-Instruct-2507.
- Runtime: esta build FP8 está pensada para vLLM; usarla en llama.cpp u Ollama no está soportado según la documentación del autor.
- Datos de evaluación: los benchmarks de dominio son internos del autor, con corrección por modelo profesor y sin conjunto público; las cifras de MMLU y GSM8K son de subconjuntos pequeños (500 y 300 preguntas).
- El recuento de parámetros de la ficha de Hugging Face no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- No se publican datos de sesgo, toxicidad ni evaluación de seguridad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-FP8
- Modelo base del fine-tune: https://huggingface.co/magicsoftio/InModel-03
- Modelo original de Alibaba Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
