# John-Machado/gpt2-medium-fineweb-edu

## Resumen

GPT-2 medium fineweb-edu es una reproducción desde cero del modelo GPT-2 medium de OpenAI (Radford et al., 2019), entrenada por John Machado sobre 9.850 millones de tokens del subconjunto `sample-10BT` del dataset FineWeb-Edu de Hugging Face. El modelo conserva la arquitectura original de GPT-2 medium (24 capas, dimensión 1024, 16 cabezas de atención y contexto de 1024 tokens) con 354.823.168 parámetros reales verificados en safetensors, pero parte de pesos aleatorios en lugar de reutilizar los pesos de OpenAI.

El problema que resuelve es doble: por un lado, demuestra que un GPT-2 medium entrenado con datos web educativos modernos supera al original de 2019 en su propio terreno (perplejidad 17,8 frente a 20,6 sobre el 1 % reservado de FineWeb-Edu); por otro, sirve como artefacto reproducible y didáctico, ya que tanto el bucle de entrenamiento como los scripts están escritos a mano en PyTorch y publicados en GitHub.

Es relevante ahora como referencia de bajo coste para experimentación: un entrenamiento completo en una sola H100 de 80 GB durante 17,8 horas a ~156.000 tokens/s, con pesos liberados bajo licencia MIT. No es un modelo de producción conversacional ni un asistente: es un modelo base de continuación de texto en inglés, con todas las limitaciones (y la transparencia) que eso implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (24 capas, 1024 de dimensión, 16 cabezas, embeddings atados) |
| Parametros totales | 354.823.168 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp32; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,4 GB), cargable con `transformers` |

## Arquitectura y entrenamiento

La arquitectura es exactamente la de GPT-2 medium: 24 bloques transformer decoder-only con atención multi-cabeza de 16 cabezas, dimensión de modelo 1024, contexto de 1024 tokens y embeddings de tokens y posiciones atados a la proyección de salida. No hay innovaciones arquitectónicas respecto al original de 2019: ni atención lineal, ni MoE, ni decodificación especulativa. La innovación está en el proceso, no en el modelo.

El entrenamiento se realizó sobre FineWeb-Edu `sample-10BT` (revisión `87f09149ef4734204d70ed1d046ddc9ca3f2b8f9`), tokenizado con el tokenizer de GPT-2 y leído una sola vez en orden: 9.854.302.149 tokens en 18.795 pasos de 524.288 tokens cada uno (micro-batch 8 × acumulación 64 × 1024). Optimizador AdamW con betas (0,9, 0,95), weight decay 0,1 solo en pesos 2-D, recorte de norma de gradiente a 1,0, warmup lineal de 715 pasos hasta 3e-4 y decaimiento coseno hasta 3e-5, dropout 0,0. Se usó bf16 con autocast, TF32, atención fusionada vía PyTorch SDPA (FlashAttention) y `torch.compile`. El run completo ocupó una NVIDIA H100 80GB SXM en RunPod durante 17,8 horas a ~156.000 tokens/s. La pérdida de validación final fue 2,8610 en el chequeo intra-entrenamiento (primeros 163.840 tokens reservados) y 2,8788 (perplejidad 17,8) sobre los 99.631.104 tokens completos de validación. Los hiperparámetros de learning rate y batch siguen los del modelo de 350M del paper de GPT-3.

## Capacidades

- Generación de texto en inglés con estilo de prosa educativa y de manual, coherente a nivel de párrafo corto.
- Continuación de texto a partir de un prompt; no es un modelo instruct ni responde preguntas de forma fiable.
- Razonamiento superficial y conocimiento factual limitado; el propio autor documenta invenciones (Adelaida como capital de Australia, Estambul como capital de Turquía).
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin visión, audio ni modo de pensamiento.
- Multilingüismo: únicamente inglés; el tokenizer de GPT-2 degrada rápido en otros idiomas.
- Contexto efectivo de 1024 tokens; no admite ventanas largas.
- Carga directa con `transformers` (`AutoModelForCausalLM`) y también con el cargador legible del repo GitHub (`gpt2.from_hf.load_gpt2`), que expone cada peso con nombre plano.

## Casos de uso

- Reproducción de experimentos de entrenamiento: sirve como referencia de receta completa (datos, hiperparámetros, hardware, coste) para quien quiera entrenar un GPT-2 desde cero sin partir de pesos preentrenados; el repo GitHub incluye los scripts y el walkthrough con `--size medium`.
- Docencia y formación en LLM: al tener cada peso y cada paso nombrados y el bucle escrito a mano, es un material idóneo para explicar atención, embeddings atados, warmup y decaimiento coseno en un curso práctico.
- Generación de texto educativo de relleno: puede producir párrafos con tono de manual sobre temas científicos o históricos para prototipos de interfaces, siempre con revisión humana por el riesgo de invención.
- Baseline de evaluación: útil como punto de comparación en estudios sobre calidad de datos (FineWeb-Edu frente a WebText) o sobre tokenizadores, dado que comparte arquitectura con GPT-2 medium original y se evaluó sobre el mismo conjunto reservado.
- Fine-tuning ligero en dominios concretos: con 355M parámetros y licencia MIT, es viable ajustarlo en una sola GPU consumer para tareas de clasificación o generación muy acotadas (por ejemplo, resúmenes de fragmentos cortos), partiendo de un modelo ya entrenado en texto educativo.
- Pruebas de infraestructura de inferencia: por su tamaño, es un banco de pruebas barato para validar pipelines de `transformers`, TGI o endpoints compatibles antes de escalar a modelos mayores.
- Generación de datos sintéticos a pequeña escala para aumentar datasets de texto en inglés, con filtrado posterior obligatorio por las alucinaciones documentadas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de pérdida de validación y perplejidad sobre el 1 % reservado de FineWeb-Edu (99.631.104 tokens, cada 100.ª página web, nunca vistas en entrenamiento):

| Modelo | Pérdida de validación (menor es mejor) | Perplejidad |
|---|---|---|
| John-Machado/gpt2-medium-fineweb-edu | 2,8788 | 17,8 |
| OpenAI gpt2-medium (2019) | 3,0239 | 20,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que FineWeb-Edu es el terreno natural de este modelo y que la comparación con el GPT-2 original mide rendimiento sobre texto web educativo moderno, no sobre todo tipo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 0,7 GB de pesos más caché de activaciones y KV; en fp32, unos 1,4 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier NVIDIA desde una GTX 1650 o RTX 3050 en adelante; para entrenamiento o fine-tuning completo, una H100 80GB fue suficiente para el run original en 17,8 horas, y un fine-tuning ligero cabe en RTX 4090, A100 o incluso RTX 3090 con batch pequeño.
- Cabe en GPU consumer: sí, en todas las RTX y en muchas GTX; también en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` (referencia), text-generation-inference (el repo declara compatibilidad con endpoints), y el cargador propio del repo GitHub. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no se publican cifras de inferencia. Como referencia de entrenamiento, el run alcanzó ~156.000 tokens/s en una H100 80GB; la inferencia en consumer debe medirse en cada caso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| John-Machado/gpt2-medium-fineweb-edu | 354,8M | 1024 | MIT | Hugging Face, safetensors | Perplejidad 17,8 en validación de FineWeb-Edu |
| OpenAI gpt2-medium | ~355M | 1024 | MIT | Hugging Face, safetensors | Perplejidad 20,6 en el mismo conjunto; entrenado con WebText |
| John-Machado/gpt2-small-fineweb-edu | no disponible en la información | 1024 | MIT (según repo) | Hugging Face | Hermano pequeño entrenado con los mismos tokens |
| GPT-2 large (OpenAI) | 774M | 1024 | MIT | Hugging Face | Referencia de escala superior de la misma familia |

No se dispone de datos de benchmarks estándar para una comparación más amplia con modelos de tamaño similar; cualquier comparación fuera de la pérdida de validación sobre FineWeb-Edu queda fuera de la información disponible.

## Limitaciones y advertencias

- Es un modelo base: continúa texto, no responde preguntas de forma fiable ni sigue instrucciones.
- No es fuente de hechos: inventa detalles con seguridad (el autor cita capitales erróneas como Adelaida para Australia e Estambul para Turquía).
- Solo inglés y con contexto de 1024 tokens; no apto para conversaciones multi-turno largas ni documentos extensos.
- Entrenado sobre texto web, por lo que puede reflejar sesgos y errores presentes en FineWeb-Edu y en Common Crawl.
- Licencia MIT para los pesos, pero el uso de los datos de entrenamiento está sujeto a los términos de FineWeb-Edu (ODC-By 1.0) y de Common Crawl; conviene revisarlos para usos comerciales concretos.
- El tokenizer es el de GPT-2 de OpenAI, con las limitaciones de vocabulario y de manejo de otros idiomas que ello implica.
- Sin cuantizaciones oficiales publicadas: desplegarlo en formatos GGUF requiere conversión y validación propias.
- No usar en producción como asistente sin fine-tuning instruct y sin filtros de verificación factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John-Machado/gpt2-medium-fineweb-edu
- Modelo hermano pequeño: https://huggingface.co/John-Machado/gpt2-small-fineweb-edu
- Código y bucle de entrenamiento: https://github.com/JohnMachado11/GPT-2
- Blog del autor sobre el entrenamiento: https://johnmachado.dev/blog/how-i-trained-gpt2-medium/
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper original de GPT-2 (Radford et al., 2019): no disponible en la información proporcionada como enlace directo.
