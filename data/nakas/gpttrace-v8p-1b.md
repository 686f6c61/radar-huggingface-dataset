# nakas/gpttrace-v8p-1b

## Resumen

GPTTrace v8p-1b es un checkpoint de desarrollo de un detector de texto generado por IA, publicado por el usuario nakas en Hugging Face. Se trata de un modelo de clasificación de texto (pipeline `text-classification`) obtenido mediante fine-tuning del encoder `jhu-clsp/ettin-encoder-1b` (MIT), un transformer encoder de 1.000 millones de parámetros. El modelo se distribuye con licencia CC-BY-SA 4.0 y está orientado exclusivamente al inglés.

Su propósito es discriminar entre texto humano y texto generado por modelos de lenguaje, una tarea relevante para plataformas educativas, editores, sistemas de moderación de contenido y pipelines de control de calidad editorial. El autor indica explícitamente que esta versión es un checkpoint de desarrollo y remite a `nakas/gpttrace-v8s-1b` como la versión publicada con resultados y guía de uso.

El repositorio ocupa 4,1 GB en safetensors y no registra descargas ni likes en el momento de la consulta. No se dispone de información pública sobre el dataset de entrenamiento, los hiperparámetros ni las métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de jhu-clsp/ettin-encoder-1b) |
| Parametros totales | 1.000 millones (heredados del modelo base; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | jhu-clsp/ettin-encoder-1b (MIT) |
| Tarea | Deteccion de texto generado por IA |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-1b`, un encoder tipo BERT de 1.000 millones de parámetros desarrollado por el JHU Center for Language and Speech Processing. Sobre esa base se ha realizado un fine-tuning de clasificación para la tarea de detección de texto generado por IA, con etiquetas `ai-text-detection`, `machine-generated-text` y `gpttrace`. Los pesos y el tokenizador se alojan en el subdirectorio `model/` del repositorio.

No se han publicado en la model card datos sobre el número de tokens de entrenamiento, la composición del dataset (fuentes humanas, modelos generadores incluidos, proporción de clases), la estrategia de entrenamiento (supervisado, DPO, RLHF) ni innovaciones técnicas específicas. Tampoco se documenta si el fine-tuning congela capas o actualiza todo el encoder.

## Capacidades

- Clasificación binaria o multietiqueta de texto para distinguir contenido humano de contenido generado por IA.
- Integración directa con la librería `transformers` mediante `AutoModelForSequenceClassification`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Procesamiento en inglés únicamente.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido, al ser un modelo discriminativo.

## Casos de uso

- Moderación de contenido en foros y plataformas UGC: clasificar publicaciones sospechosas de ser generadas automáticamente antes de aplicar políticas de visibilidad o revisión humana.
- Control de calidad editorial: filtrar envíos de artículos o propuestas que puedan haber sido producidos íntegramente por LLM antes de pasar a revisión.
- Detección de fraude en reseñas: analizar reseñas de producto o comentarios para identificar patrones de generación automática a escala.
- Integración en pipelines de CI/CD de contenido: clasificar automáticamente borradores generados por herramientas internas para etiquetar su procedencia.
- Investigación académica en detección de texto IA: usar el checkpoint como línea base para experimentos comparativos frente a detectores comerciales o modelos de otros tamaños.
- Sistemas de trazabilidad documental: etiquetar documentos entrantes con una probabilidad de autoría sintética para auditoría posterior.
- Filtrado previo en datasets de entrenamiento: descartar muestras generadas por IA antes de incorporarlas a corpus de entrenamiento propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `nakas/gpttrace-v8s-1b` para consultar resultados y métricas de la versión publicada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4 GB para los pesos más overhead de activaciones; en fp16/bf16 en torno a 2-2,5 GB.
- VRAM estimada con cuantización int8: aproximadamente 1-1,5 GB (no se publican pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100, L4 o RTX 4090 sobran para esta carga.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: `transformers` (referencia), TGI, vLLM (soporte de clasificación), ONNX Runtime; no se han publicado pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Al ser un encoder de 1B, se espera una latencia por debajo de 50 ms por secuencia corta en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nakas/gpttrace-v8p-1b | 1B (encoder) | No disponible | Deteccion texto IA | CC-BY-SA 4.0 | HF, checkpoint de desarrollo |
| nakas/gpttrace-v8s-1b | No disponible | No disponible | Deteccion texto IA | No disponible | HF, version publicada |
| jhu-clsp/ettin-encoder-1b | 1B | No disponible | Encoder general | MIT | HF, modelo base |
| Detectores comerciales (GPTZero, Originality) | No disponible | No disponible | Deteccion texto IA | Propietaria | API de pago |

La comparativa con detectores comerciales no es directa porque no publican arquitectura ni pesos. Frente al modelo base Ettin-1B, la diferencia principal es la especialización en clasificación de autoría.

## Limitaciones y advertencias

- Es un checkpoint de desarrollo; el autor recomienda usar la versión publicada `gpttrace-v8s-1b` para producción.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación de clasificación: los detectores de texto IA suelen tener tasas de falsos positivos elevadas sobre texto humano formal, no nativo o editado, y falsos negativos sobre texto generado y parafraseado.
- Sesgos conocidos: no documentados, pero heredados del corpus de entrenamiento del modelo base y del dataset de fine-tuning (no público).
- Licencia CC-BY-SA 4.0: permite uso comercial pero impone atribución y compartir-al-igual sobre obras derivadas, lo que puede ser problemático en productos propietarios.
- El modelo base es MIT, pero la licencia del modelo derivado es CC-BY-SA 4.0, más restrictiva.
- No se publican métricas de calibración, umbrales recomendados ni curvas ROC; cualquier uso en producción requiere validación propia sobre datos del dominio objetivo.
- No se ha publicado información sobre longitud máxima de entrada soportada; asumir el límite del encoder base (típicamente 512 tokens) sin confirmación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nakas/gpttrace-v8p-1b
- Version publicada: https://huggingface.co/nakas/gpttrace-v8s-1b
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web; los resultados devueltos corresponden a entidades no relacionadas (Nakastream, Philippos Nakas).
