# mradermacher/OCC-4B-Heretic-GGUF

## Resumen

OCC-4B-Heretic-GGUF es la versión cuantizada en formato GGUF del modelo DylpickleResearch/OCC-4B-Heretic, publicada por mradermacher. Se trata de un modelo de 4,2 decenas de millones de parámetros (4.205.751.296) con capacidades multimodales (etiqueta "multimodal" y ficheros mmproj), derivado de un modelo base etiquetado como qwen3.5 y sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) que da lugar a una variante sin censura. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

La relevancia de este repositorio reside en que empaqueta el modelo en múltiples niveles de cuantización GGUF (de Q2_K a f16) para facilitar su despliegue en infraestructura local con llama.cpp, Ollama o servidores compatibles con GGUF, incluyendo un suplemento multimodal en cuantizaciones Q8_0 y f16. Esto permite ejecutar el modelo en GPU de consumo con una huella de VRAM de entre aproximadamente 2,1 GB y 4,6 GB, según la cuantización elegida.

El repositorio tiene 0 descargas y 1 "like" en el momento de la consulta, y no incluye pipeline declarado ni datos detallados de entrenamiento o benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (inferido de la etiqueta qwen3.5 y del pipeline transformers); no se detalla en la información disponible |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplemento multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base se distribuye con transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DylpickleResearch/OCC-4B-Heretic más allá de las etiquetas que indican una base qwen3.5, un proceso de abliteration ("heretic", "abliterated") para eliminar mecanismos de rechazo y capacidades multimodales. El modelo tiene 4.205.751.296 parámetros totales y se distribuye en formato GGUF estático; no se indica si existe una versión MoE ni el número de parámetros activos.

No se publican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se describe la innovación técnica concreta del proceso "heretic" más allá de su efecto declarado de producir una variante "uncensored".

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational").
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16) que aportan soporte de visión/entrada multimodal según la etiqueta "multimodal".
- Comportamiento sin censura ("uncensored", "abliterated"), orientado a reducir rechazos en consultas.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento agente multi-paso, matemáticas o código.
- Soporte multilingüe limitado al inglés declarado.

## Casos de uso

- Generación de texto local en inglés: el modelo puede ejecutarse en equipos de consumo mediante GGUF y llama.cpp con cuantizaciones Q4_K_M (2,8 GB) o Q5_K_M (3,2 GB), útil para prototipos de chat privados sin dependencia de la nube.
- Investigación sobre alineación y abliteration: al ser una variante "uncensored" derivada de un modelo base con proceso "heretic", sirve para estudiar el efecto de la eliminación de rechazos en el comportamiento del modelo.
- Aplicaciones multimodales ligeras: con los ficheros mmproj en Q8_0 (0,5 GB) o f16 (0,8 GB), el modelo permite entrada de imagen en entornos con recursos limitados.
- Despliegue en entornos con poca VRAM: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en GPU con 4-6 GB de VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización (desde Q2_K hasta f16) que permiten medir el impacto de la compresión en la calidad de salida para un modelo de 4B parámetros.
- Servidores compatibles con GGUF: el tag "endpoints_compatible" indica que el modelo puede servirse en endpoints de inferencia que aceptan GGUF, como llama.cpp con servidor o integraciones tipo Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): aproximadamente 2,1 GB (Q2_K), 2,2-2,6 GB (Q3_K_*), 2,7-2,8 GB (Q4_K_S, IQ4_XS, Q4_K_M), 3,1-3,2 GB (Q5_K_*), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), más el consumo del contexto y el suplemento mmproj (0,5-0,8 GB) si se usa multimodal.
- GPU recomendadas: no disponible de forma específica; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares en cuantizaciones Q4-Q8, y en GPUs profesionales A100/H100 sin problema de capacidad.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones Q2_K a Q5_K_M caben en GPUs con 4-8 GB de VRAM; Q8_0 requiere unos 5-6 GB efectivos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estándar. vLLM y TGI no se mencionan como soportados para GGUF en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OCC-4B-Heretic-GGUF (este) | 4.205.751.296 | no disponible | Apache 2.0 | GGUF (múltiples cuantizaciones) | Variante uncensored/abliterated multimodal en inglés |
| DylpickleResearch/OCC-4B-Heretic | ~4,2B (modelo base) | no disponible | Apache 2.0 | transformers | Modelo base del que se cuantiza este repo |
| Otros modelos Qwen3.5-4B cuantizados en GGUF | ~4B | no disponible | Apache 2.0 | GGUF | No se dispone de datos concretos en la información proporcionada |

Los datos de rendimiento comparativo no están disponibles; la única comparación fiable es con el modelo base del que deriva, que comparte parámetros y licencia pero se distribuye en formato transformers.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": el proceso de eliminación de rechazos puede degradar la seguridad y la calidad general, y facilitar respuestas inapropiadas o dañinas; debe evaluarse antes de uso en producción.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponible en la información proporcionada; al derivar de un modelo base grande y de un proceso de abliteration, son probables sesgos no caracterizados.
- Riesgo de alucinación: no se documenta evaluación; en modelos de 4B y en variantes uncensored el riesgo de alucinación es relevante y debe mitigarse con validación externa.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de la licencia; no obstante, el uso responsable debe valorar el riesgo derivado de la ausencia de alineación de seguridad.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; el autor advierte de "lower quality" en Q3_K_M y recomienda Q4_K_S y Q4_K_M para uso general.
- No hay datos de benchmarks, longitud de contexto ni pipeline declarado, lo que impide verificar rendimiento y límites operativos.
- El repositorio tiene 0 descargas y 1 like; la ausencia de tracción y de validación comunitaria supone un riesgo adicional.
- El tamaño del repo (40,3 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OCC-4B-Heretic-GGUF
- Modelo base: https://huggingface.co/DylpickleResearch/OCC-4B-Heretic
- Página de vista general de cuantizaciones: https://hf.tst.eu/model#OCC-4B-Heretic-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ / peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
