# alphaedge-ai/mmBERT-base-nld-16384

## Resumen

`alphaedge-ai/mmBERT-base-nld-16384` es una version podada (*trimmed*) del encoder multilingue `jhu-clsp/mmBERT-base`, especializada en neerlandes mediante reduccion del vocabulario de 256.000 a 16.384 tokens. El resultado es un modelo un 59,96 % mas pequeno en parametros (122,9 M frente a 306,9 M) y con un vocabulario un 93,60 % menor, pensado para extraccion de caracteristicas y *fill-mask* en neerlandes con una huella de memoria mucho menor.

La poda se realizo con el metodo de *trimming* descrito por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del neerlandes y eliminar el resto del vocabulario. El modelo conserva la arquitectura ModernBERT del original y la licencia MIT, lo que facilita su uso comercial.

Es relevante porque permite desplegar un encoder multilingue de calidad en entornos con recursos limitados (CPU, GPUs de gama baja, edge) cuando solo se necesita procesar neerlandes, a costa de perder capacidad en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `jhu-clsp/mmBERT-base`, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 (*mmBERT: A Modern Multilingual Encoder with Annealed Language Learning*). ModernBERT incorpora mejoras sobre BERT clasico como atencion con rotatory positional embeddings (RoPE), atencion alterna local/global y capas de normalizacion modernas.

El entrenamiento del modelo base no se detalla en la informacion disponible; el proceso de *trimming* si esta documentado: se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens en neerlandes y recortar el vocabulario a 16.384 entradas, reduciendo el tamano de la matriz de embeddings y, con ello, el numero total de parametros en un 59,96 %. No se indica si hubo reentrenamiento posterior a la poda ni datos sobre RLHF/DPO (no aplica a un encoder de este tipo).

## Capacidades

- Extraccion de caracteristicas (*feature-extraction*): genera representaciones vectoriales de texto en neerlandes para tareas downstream.
- Relleno de mascaras (*fill-mask*): predice tokens enmascarados en una frase.
- Procesamiento de texto en neerlandes con un vocabulario optimizado para ese idioma.
- Compatible con la libreria `transformers` y con *endpoints* de Hugging Face.
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente, vision ni audio (es un encoder, no un modelo generativo).
- Capacidad multilingue muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que su rendimiento fuera del neerlandes sera degradado.

## Casos de uso

- Clasificacion de texto en neerlandes: usar los embeddings del modelo como entrada a un clasificador (sentimiento, spam, categoria) en pipelines de moderacion de contenido o analisis de opiniones.
- Busqueda semantica y recuperacion (RAG) en corpus neerlandeses: generar embeddings de documentos y consultas para un motor de busqueda vectorial, aprovechando el menor tamano del modelo para indexar en entornos con poca memoria.
- Named Entity Recognition (NER) en neerlandes: fine-tuning de la cabeza de clasificacion sobre las representaciones del encoder para extraer entidades en documentos administrativos o legales.
- Relleno de plantillas y autocompletado de texto: tareas de *fill-mask* para sugerir palabras en formularios o interfaces en neerlandes.
- Agrupacion y deduplicacion de documentos: calcular similitud entre textos neerlandeses para clusterizar noticias, tickets o registros.
- Despliegue en edge o CPU: al tener 122,9 M de parametros y un repo de 0,5 GB, es viable ejecutarlo en servidores sin GPU o en dispositivos con recursos limitados para tareas de inferencia de embeddings en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (FP32) para los pesos; en FP16/BF16 alrededor de 0,25 GB, mas el overhead de activaciones y tokenizador (del orden de 1 GB en total para lotes pequenos).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria nativa), Hugging Face Inference Endpoints; al ser un encoder, no es aplicable vLLM/llama.cpp/Ollama en el sentido habitual de modelos generativos, aunque puede servirse con frameworks de inferencia de transformers como TGI o FastAPI + transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| `alphaedge-ai/mmBERT-base-nld-16384` | 122,9 M | 16.384 | no disponible | MIT | Encoder neerlandes podado |
| `jhu-clsp/mmBERT-base` | 306,9 M | 256.000 | no disponible | MIT (segun modelo base) | Encoder multilingue completo |
| `GroNLP/bert-base-dutch-cased` | ~110 M | ~30.000 | 512 | MIT | BERT neerlandes clasico |

La comparativa con `GroNLP/bert-base-dutch-cased` es orientativa: ambos son encoders de tamano similar para neerlandes, pero el modelo podado conserva la arquitectura ModernBERT del original, con mejoras de eficiencia y atencion. No hay datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas; el modelo no debe usarse para texto multilingue ni para idiomas distintos del neerlandes.
- Al ser un modelo podado sin reentrenamiento documentado, puede degradarse en dominios con vocabulario especializado (tecnico, juridico, medico) cuyos tokens hayan sido eliminados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las predicciones de *fill-mask* y los embeddings pueden ser imprecisos en contextos fuera de dominio.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de sesgo tras la poda.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda revisar la licencia del modelo base `jhu-clsp/mmBERT-base` por si hubiera condiciones adicionales.
- No hay datos publicados de benchmarks ni de longitud de contexto; conviene validar el rendimiento en la tarea concreta antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nld-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
