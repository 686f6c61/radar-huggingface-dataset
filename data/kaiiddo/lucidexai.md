# kaiiddo/LucidexAi

## Resumen

LucidexAi es un modelo de lenguaje en inglés de 98,5 millones de parámetros, desarrollado desde cero por Aryan Rathod (Gujarat, India) y publicado en el Hub bajo el identificador `kaiiddo/LucidexAi`. Se trata de un transformer decoder-only de arquitectura compacta (24 capas, dimensión oculta 576, 9 cabezas de atención con GQA y vocabulario de 32.768 tokens) pensado para ejecutarse con holgura en CPU y en GPU de consumo muy modestas.

El modelo resuelve tareas de conversación básica, corrección gramatical, preguntas factuales sencillas, sentido común elemental y comprensión de emojis, con una ventana de contexto de 2.048 tokens y un formato de prompt tipo ChatML. Su relevancia actual es acotada pero clara: es un ejemplo reproducible de entrenamiento from-scratch en un presupuesto de cómputo mínimo, con una licencia MIT permisiva que permite usarlo comercialmente sin fricción.

La versión publicada en diciembre de 2026 no cambia arquitectura ni número de parámetros respecto a la anterior: la mejora declarada por el autor proviene de rondas sucesivas de fine-tuning supervisado evaluadas sobre conjuntos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, GQA y normalización QK |
| Parametros totales | 98.531.904 (98,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos FP16; sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) y checkpoint PyTorch (`lucidex_model_fp16.pt`) |

Detalles adicionales de arquitectura publicados en la model card: 24 capas, hidden size 576, 9 cabezas de atención, 3 cabezas KV (Grouped Query Attention), tamaño intermedio 1.408, vocabulario de 32.768 tokens, embeddings atados (tied embeddings) y tokenizador byte-level BPE. Tamaño del repositorio: 1,1 GB. Descargas en el Hub: 294; likes: 1.

## Arquitectura y entrenamiento

Transformer decoder-only estándar con codificación posicional rotatoria (RoPE), atención con 9 cabezas de consulta y 3 de clave/valor (GQA), normalización aplicada a Q y K, y pesos de embedding atados con la capa de salida. El tokenizador es byte-level BPE de 32.768 tokens y no ha cambiado respecto a la versión previa del modelo.

El entrenamiento se dividió en una fase de preentrenamiento from-scratch seguida de múltiples iteraciones de fine-tuning supervisado (SFT) centradas en gramática, sentido común, QA factual, chit-chat, comprensión de paráfrasis y emojis. El autor indica que cada ronda se evaluó sobre conjuntos de preguntas reservados y que se conservó el mejor checkpoint en cada paso. No se publican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; los datos de evaluación descritos son comprobaciones internas de coincidencia de palabras clave, no benchmarks públicos.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML y system prompt obligatorio.
- Corrección gramatical de frases, incluidas construcciones no vistas durante el entrenamiento.
- Preguntas factuales elementales (capitales de países, estaciones del año, animales, ciencias básicas).
- Razonamiento de sentido común de baja profundidad.
- Comprensión y uso natural de entre 200 y 300 emojis, sin abuso de ellos.
- Comprensión de preguntas reformuladas o parafraseadas.
- Respuestas de chit-chat: saludos, identidad del asistente, chistes, poemas y mensajes de apoyo emocional.
- No se menciona soporte de tool calling, function calling, modo de razonamiento (thinking), visión, audio ni capacidades de agente.

## Casos de uso

- Asistente conversacional ligero en dispositivos sin GPU: al ocupar FP16 alrededor de 0,2 GB de pesos (~394 MB en disco con margen), puede servir respuestas de chat en CPU en entornos de borde o aplicaciones de escritorio.
- Corrección gramatical en tiempo real: integrado como paso previo en un corrector de textos breves en inglés, corrige frases como "She go to school every day" en "She goes to school every day" con latencia baja.
- Prototipado y docencia de transformers: al ser un modelo from-scratch de 24 capas con configuración completa y script `run.py`, sirva como material didáctico para estudiar tokenización BPE, GQA y SFT sin infraestructura pesada.
- Chatbots de soporte de alcance reducido y guionizado: con el system prompt fijado y `max_new_tokens` en 60, gestiona diálogos cortos sobre temas factuales generales en inglés.
- Clasificación y reescritura de microtextos: su comprensión de paráfrasis permite usarlo para normalizar preguntas de usuario antes de enviarlas a un modelo mayor o a un índice de búsqueda.
- Filtro de seguridad conversacional en pipelines: como modelo rápido de primera línea, puede responder cortesías y consultas triviales para descargar peticiones de modelos grandes.
- Generación de texto con emojis en aplicaciones de mensajería: su manejo de 200-300 emojis sin saturar resulta adecuado para respuestas sociales breves.

## Benchmarks y rendimiento

Los únicos resultados publicados son evaluaciones internas de coincidencia de palabras clave (keyword-hit) sobre conjuntos fijos de preguntas, no benchmarks estándar de la literatura. Se reproducen tal cual los reporta el autor.

| Evaluacion interna | Version anterior | Version actual |
|---|---|---|
| Conjunto principal (17 preguntas) | 41,2 % | 100 % |
| Conjunto reservado 1 (22 preguntas) | 40,0 % | 100 % |
| Conjunto reservado 3 - parafrasis (18 preguntas) | 16,7 % | 100 % |
| Conjuntos reservados 2, 5, 6 y 7 (18 preguntas cada uno) | no disponible | 100 % |
| Conjuntos reservados mas dificiles (18 preguntas cada uno) | no disponible | 50-89 % |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los datos anteriores corresponden a comprobaciones internas del autor y no son comparables con leaderboards públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,2 GB para los pesos, con picos adicionales por caché KV y activaciones; ejecuta sin problemas en CPU con memoria RAM mínima.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; no requiere A100, H100 ni RTX 4090. Funciona también en GPU integradas y en Raspberry Pi.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo actual y en modelos de gama media de generaciones anteriores.
- Opciones de despliegue: el repositorio incluye `run.py` con PyTorch y el tokenizador de Hugging Face `tokenizers`. No se distribuyen pesos en GGUF, por lo que llama.cpp u Ollama requerirían una conversión propia; no hay plantilla publicada para vLLM ni TGI.
- Latencia y throughput estimados: no disponible (no publicado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---|---|---|---|---|
| LucidexAi | 98,5 M | 2.048 | MIT | Inglés | Evaluaciones internas; sin benchmarks públicos |
| GPT-2 (124M) | 124 M | 1.024 | MIT | Inglés | Benchmarks públicos amplios; no disponible en esta ficha |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Inglés | Benchmarks publicados; no disponible en esta ficha |
| TinyStories-33M | 33 M | 512 | MIT | Inglés | Benchmarks de coherencia narrativa; no disponible en esta ficha |

La comparativa arriba es estructural. No se dispone de mediciones conjuntas que permitan situar a LucidexAi frente a esos modelos en tareas estandar.

## Limitaciones y advertencias

- Tamaño reducido: con 98,5 M de parámetros, la profundidad de razonamiento, los conocimientos enciclopédicos y la robustez ante preguntas mal formuladas son acotados. El propio autor señala las preguntas inusuales como principal área de mejora.
- Riesgo de alucinación: las respuestas factuales objetivamente incorrectas se invierten en evaluaciones internas de coincidencia de palabras clave, pero no hay auditoría de fidelidad; en producción debe tratarse como un modelo propenso a errores en hechos no vistos.
- Contexto limitado a 2.048 tokens: inviable para documentos largos sin troceado previo.
- Solo inglés: no soporta castellano ni otros idiomas.
- Restricciones de uso del sistema de prompt: el autor advierte de que emplear otro tokenizador, otro formato de prompt o no incluir el `system_prompt.txt` degrada la calidad de las respuestas.
- Configuración de generación fija recomendada: temperatura 0,3, penalización de repetición de 1,5 (parámetro `repetition_penalty_subtract`) y 60 tokens nuevos como máximo; valores alejados de los sugeridos pueden elevar OH notablemente la repetición.
- Licencia MIT: permite uso comercial sin restricciones, pero al ser un entrenamiento from-scratch no se documenta la procedencia del corpus de entrenamiento, ni se ofrece garantía sobre los datos empleados.
- Sin cuantizaciones oficiales ni soporte de herramientas de serving de alto rendimiento: su escalabilidad en producción es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiiddo/LucidexAi
- Repositorio del Hub (descarga directa): `snapshot_download("kaiiddo/LucidexAi", local_dir="LucidexAi")`
- No se han podido identificar otros enlaces (paper, blog, demo o repositorio derivado) en la información disponible.
