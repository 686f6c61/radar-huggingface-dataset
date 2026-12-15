# alphaedge-ai/mmBERT-base-mlg-16384

## Resumen

mmBERT-base-mlg-16384 es una version recortada (trimmed) del modelo de codificacion multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para el idioma malgache (codigo ISO `mg`). El proceso de trimming reduce el vocabulario original de 256.000 tokens a solo 16.384, lo que elimina los tokens poco frecuentes en malgache y reduce el numero de parametros del modelo de 306.939.648 a 122.914.560, un 59,96% menos. El resultado es un encoder de extraccion de caracteristicas y fill-mask mucho mas ligero en memoria, pensado para tareas de comprension del lenguaje en malgache.

El modelo hereda la arquitectura ModernBERT del modelo base y se distribuye bajo licencia MIT en formato safetensors, con un tamano de repositorio de 0,5 GB. Su relevancia actual radica en que demuestra como la reduccion de vocabulario puede hacer viables modelos de calidad en idiomas de bajos recursos, reduciendo drásticamente los requisitos de almacenamiento y computo sin sacrificar el rendimiento en la lengua objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag "quantized" indica la relacion con el modelo base por reduccion de vocabulario) |
| Idiomas soportados | malgache (mg) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer moderno que incorpora mejoras como atencion con rotaciones posicionales (RoPE), capas normalizadas y una arquitectura optimizada para eficiencia. Sobre esta base, alphaedge-ai aplica la tecnica de trimming de vocabulario: se minaron 99.745 textos del conjunto de datos lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes en malgache, conservando solo 16.384 de los 256.000 originales.

La reduccion del vocabulario implica tambien un recorte de la matriz de embeddings, que es la responsable de la mayor parte de la reduccion de parametros (un 59,96%). El modelo conserva la relacion `base_model_relation: quantized` respecto a jhu-clsp/mmBERT-base. No se dispone de informacion detallada sobre el proceso de entrenamiento posterior al trimming (fine-tuning, datos adicionales, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para tareas de comprension del lenguaje en malgache.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Procesamiento de texto en malgache con un vocabulario especializado y compacto.
- Uso como encoder base para fine-tuning en tareas downstream (clasificacion, NER, similitud semantica) en malgache.
- No soporta generacion de texto autoregresiva, tool calling, agentes ni capacidades multimodales (vision, audio).
- Capacidad multilingue limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del malgache puede degradarse.

## Casos de uso

- Clasificacion de texto en malgache: el modelo puede fine-tunearse para tareas de analisis de sentimiento, deteccion de spam o categorizacion de documentos en malgache, aprovechando su vocabulario especializado y su bajo coste computacional.
- Extraccion de caracteristicas para busqueda semantica: al ser un encoder compacto, puede generar embeddings para sistemas de recuperacion de informacion en malgache con requisitos de memoria reducidos.
- Relleno de mascaras en herramientas de asistencia linguistica: util para completar palabras o frases en aplicaciones de escritura o correccion en malgache.
- Procesamiento de documentos en entornos con recursos limitados: su tamano de 0,5 GB permite desplegarlo en dispositivos con poca memoria o en entornos edge para tareas de NLP en malgache.
- Base para fine-tuning en tareas de NER (reconocimiento de entidades nombradas) en malgache, con un coste de entrenamiento menor que el modelo original de 306M de parametros.
- Analisis de corpus en investigacion linguistica: el modelo puede usarse para extraer representaciones de texto en estudios sobre el malgache sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para los 122,9M de parametros; en fp16/bf16 alrededor de 0,25 GB. La cuantizacion a 8 bits o 4 bits reduciria aun mas el consumo, aunque no se documentan formatos cuantizados especificos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documentan formatos alternativos. Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mlg-16384 | 122,9M | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9M | 256.000 | no disponible | no disponible en la informacion | Hugging Face |
| Otros encoders multilingues para malgache | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con su modelo base jhu-clsp/mmBERT-base: el modelo recortado reduce parametros en un 59,96% y vocabulario en un 93,60%, a costa de perder cobertura multilingue fuera del malgache.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en lenguas distintas del malgache puede ser deficiente.
- Riesgo de alucinacion: al ser un modelo de fill-mask y extraccion de caracteristicas, no genera texto libre, pero las predicciones de tokens enmascarados pueden ser incorrectas en contextos ambiguos.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web (fineweb-2), puede heredar sesgos presentes en ese corpus.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, el modelo base jhu-clsp/mmBERT-base tiene su propia licencia que no se detalla en la informacion proporcionada.
- Caveat para produccion: el modelo esta optimizado exclusivamente para malgache; no debe usarse como encoder multilingue general. Ademas, no se han publicado benchmarks que validen el rendimiento tras el trimming.
- El sufijo 16384 en el nombre hace referencia al tamano del vocabulario, no a la longitud de contexto; no confundir con ventanas de 16K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mlg-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
