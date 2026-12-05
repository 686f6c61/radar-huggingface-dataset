# Hygaard/Sage-S2.1-Flash-oQ4e-mtp

## Resumen

Sage-S2.1-Flash-oQ4e-mtp es una conversión cuantizada del modelo multimodal y agéntico Sage S2.1 Flash, desarrollado por el Shanghai Artificial Intelligence Laboratory (InternLM). El modelo original está construido sobre la arquitectura GLM-5.3-Flash y está orientado a tareas científicas y flujos de trabajo con agentes, combinando comprensión de imagen y texto en un único pipeline image-text-to-text.

Esta variante concreta la publica el usuario Hygaard en Hugging Face y no es un modelo nuevo, sino una cuantización mixta en formato MLX pensada para Apple Silicon. Emplea el esquema oQ4e con precisión efectiva de 4,64 bits por peso (BPW), lo que reduce el checkpoint a 186,40 GB frente a los aproximadamente 321.323 millones de parámetros del modelo base en precisión completa. Conserva el conjunto completo de expertos, el codificador de visión, la cabeza de predicción multi-token (MTP) y el tokenizador, procesador y plantilla de chat originales.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran escala con capacidades multimodales y científicas en hardware de Apple Silicon mediante la librería MLX, algo que con los pesos originales en BF16/FP32 resultaría inviable en ese entorno. La conversión no aplica entrenamiento adicional, ablación ni poda de expertos, por lo que el comportamiento del modelo debe corresponder al del checkpoint original dentro del error introducido por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en GLM-5.3-Flash), con atención lineal, MTP y codificador de visión |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta (4-bit expertos enrutados, 8-bit atención/MLP denso/embeddings, BF16 visión y FP32 routers); 4,64 BPW efectivos, group size 64 |
| Idiomas soportados | no disponible (el corpus de calibración incluye material multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (35 shards raíz, 186,40 GB / 173,60 GiB) |

## Arquitectura y entrenamiento

El modelo base Sage S2.1 Flash es un transformer de tipo Mixture-of-Experts con atención lineal en determinadas capas y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Incluye además un codificador de visión (BF16, 563,6 millones de parámetros) y nueve proyectores científicos independientes que permanecen en FP32 y añaden 0,168 GB. La distribución de precisión de esta conversión asigna 4 bits a las matrices de expertos enrutados (311.653.564.416 parámetros, 175,31 GB), 8 bits a proyecciones de atención, expertos compartidos, MLP denso, embeddings y cabeza de salida, y mantiene en FP32 routers MoE, sesgos de corrección, hiperconexiones y controles de decaimiento recurrente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La conversión en sí no realiza entrenamiento: parte del checkpoint `internlm/Sage-S2.1-Flash@76f4513db7464485605a002a06a6190de0460574` y aplica cuantización con calibración de 128 muestras de 512 tokens cada una, extraídas de un corpus de código y multilingüe, recogidas de forma independiente para esta cuantización. La herramienta empleada es el conversor nativo oQe en streaming de oMLX 0.8.0rc1.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto en un pipeline image-text-to-text.
- Razonamiento científico: el modelo base está diseñado para tareas científicas y cuenta con proyectores dedicados (SciPerception) para entradas científicas.
- Tool calling / function calling nativo, según indica la model card para su uso con oMLX.
- Flujos agénticos y razonamiento multi-paso, coherente con su orientación a agentes.
- Decodificación MTP (multi-token prediction) para acelerar la generación.
- Capacidades multilingües, dado que el corpus de calibración incluye material multilingüe (no se detallan los idiomas exactos).
- Comprensión de imágenes mediante el codificador de visión conservado en BF16.

## Casos de uso

- Asistencia científica multimodal: analizar figuras, tablas o gráficos junto con texto explicativo para extraer conclusiones, aprovechando los proyectores científicos y el codificador de visión del modelo.
- Agentes autónomos en local sobre Apple Silicon: desplegar un asistente con tool calling y razonamiento multi-paso en un Mac con memoria unificada suficiente, evitando depender de la nube.
- Análisis de documentos técnicos con imágenes: procesar informes con diagramas y texto en una sola pasada gracias al pipeline image-text-to-text.
- Prototipado de pipelines de razonamiento científico: usar el modelo como motor de un sistema de preguntas y respuestas sobre literatura técnica, con la ventaja de la licencia MIT para experimentación.
- Automatización de tareas de código y texto en un entorno MLX: integrar el modelo en herramientas de desarrollo local que requieran generación de texto y llamadas a funciones.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad de oQ4e frente a oQ5e u otras variantes sobre el mismo modelo base.
- Investigación en decodificación especulativa: aprovechar la cabeza MTP incluida para estudiar el rendimiento de la decodificación multi-token en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 186,40 GB; el runtime y la caché KV requieren memoria adicional, por lo que se necesita un equipo con memoria unificada claramente superior a esa cifra.
- Entorno objetivo: Apple Silicon con MLX; no está pensado para GPUs NVIDIA ni para su uso con vLLM o TGI.
- GPU consumer: no cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB, etc.) por el tamaño del checkpoint.
- Despliegue: oMLX 0.8.0rc1 o superior, que soporta texto, imágenes, tool calling y decodificación MTP nativa. Debe mantenerse junto el tokenizador, procesador y plantilla de chat incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sage-S2.1-Flash-oQ4e-mtp (este) | 321,3 B | no disponible | MLX safetensors 4,64 BPW | MIT | 186,40 GB, orientado a Apple Silicon |
| Sage-S2.1-Flash-oQ5e-mtp | 321,3 B | no disponible | MLX safetensors 5,61 BPW | MIT | 225,36 GB, mayor precision |
| internlm/Sage-S2.1-Flash (base) | 321,3 B | no disponible | BF16/FP32 | MIT | Checkpoint original, sin cuantizar |

No se dispone de datos de rendimiento comparado entre estas variantes ni con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: la precisión efectiva de 4,64 BPW introduce degradación respecto al modelo base, especialmente en tareas sensibles a la cuantización como el razonamiento matemático fino.
- El tamaño de 186,40 GB más runtime y caché KV limita su uso a equipos con memoria unificada muy alta; no es apto para hardware de consumo convencional.
- Depende de oMLX 0.8.0rc1 o superior; no es compatible con ecosistemas como vLLM, llama.cpp o TGI.
- Las entradas científicas requieren los codificadores SciPerception correspondientes y su integración, además de los ficheros de proyector incluidos.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no especificados; el corpus de calibración es multilingüe pero no se detalla su cobertura.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes científicos de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ4e-mtp
- Modelo base: https://huggingface.co/internlm/Sage-S2.1-Flash
- Variante oQ5e: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ5e-mtp
- Detalles de conversión: https://huggingface.co/Hygaard/Sage-S2.1-Flash-oQ4e-mtp/blob/main/CONVERSION.json
