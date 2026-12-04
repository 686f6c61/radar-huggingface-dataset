# mradermacher/NAJEB_BOT-GGUF

## Resumen

NAJEB_BOT-GGUF es la versión cuantizada en formato GGUF del modelo sohiebwedyan/NAJEB_BOT, publicada por mradermacher el 11 de marzo de 2025. Se trata de un modelo transformer de pequeño tamaño, con 163.037.184 parámetros totales (aproximadamente 163 millones), lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPUs de consumo. El repositorio incluye 12 cuantizaciones estáticas que van desde Q2_K hasta f16.

El modelo base fue desarrollado por sohiebwedyan y la versión GGUF tiene como único propósito facilitar el despliegue mediante llama.cpp y herramientas compatibles. No se dispone de información pública sobre la arquitectura interna, los datos de entrenamiento ni el propósito específico del modelo base, más allá de la etiqueta de idioma inglés. El nombre "NAJEB_BOT" sugiere un uso orientado a chatbots, pero no hay documentación que lo confirme.

La relevancia de esta ficha es limitada: con solo 6 descargas y 0 likes, se trata de un modelo de nicho sin benchmarks publicados ni model card detallada. Su interés principal radica en ser un ejemplo de cuantización GGUF de un modelo pequeño, útil para quienes necesiten desplegar un modelo de 163M parámetros en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 163.037.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base sohiebwedyan/NAJEB_BOT. El recuento de parámetros (163M) y la librería declarada (transformers) son compatibles con un transformer decoder-only de tamaño reducido, pero no se confirma ni la familia arquitectónica, ni el número de capas, ni la dimensión de los embeddings. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica disponible proviene de la model card de la versión GGUF, que indica que se trata de cuantizaciones estáticas (no ponderadas ni imatrix) generadas con un proceso de conversión desde el formato Hugging Face. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Generación de texto en inglés: capacidad básica de un modelo de 163M parámetros, sin documentación sobre calidad o especialización.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de otros idiomas.
- No se documentan capacidades especiales (modo thinking, visión, audio, etc.).
- El nombre del modelo sugiere un uso orientado a chatbot, pero no hay confirmación técnica.

## Casos de uso

- Despliegue en hardware muy limitado: con 163M parámetros y cuantizaciones de 0,2 GB, el modelo puede ejecutarse en dispositivos con menos de 1 GB de RAM, como Raspberry Pi o routers, usando llama.cpp.
- Prototipado rápido de pipelines de inferencia: sirve para validar integraciones con llama.cpp u Ollama antes de migrar a modelos mayores.
- Pruebas de cuantización: útil para comparar el impacto de distintas cuantizaciones (Q2_K a f16) en un modelo pequeño, ya que todas caben en memoria simultáneamente.
- Generación de texto de baja latencia en CPU: adecuado para tareas donde la velocidad prima sobre la calidad, como autocompletado simple o respuestas cortas.
- Educación y experimentación: permite a estudiantes e investigadores ejecutar un modelo transformer completo en un portátil sin GPU.
- Filtrado o clasificación de texto simple: aunque no está documentado, un modelo de este tamaño puede usarse para tareas de clasificación binaria si se ajusta, pero no hay evidencia de que el modelo base esté entrenado para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K) y 0,4 GB (f16), según los tamaños de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090, e incluso en iGPU y Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. No se recomienda vLLM ni TGI para este tamaño por falta de soporte documentado.
- Latencia y throughput: no disponibles; para un modelo de 163M en CPU se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NAJEB_BOT-GGUF | 163M | No disponible | No disponible | GGUF | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | GGUF, safetensors | Hugging Face |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | GGUF, safetensors | Hugging Face |

La comparativa es aproximada: NAJEB_BOT carece de documentación sobre contexto y licencia, lo que dificulta una comparación rigurosa. SmolLM-135M es el modelo más cercano en tamaño y sí dispone de benchmarks y licencia clara.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se conocen sesgos, datos de entrenamiento ni evaluación de calidad.
- Riesgo elevado de alucinación: un modelo de 163M parámetros sin alineación documentada tiende a generar texto incoherente o inventado.
- Limitación de idioma: solo inglés declarado; no se garantiza un rendimiento aceptable en castellano.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; se recomienda contactar con el autor antes de usarlo en producción.
- Contexto desconocido: sin datos sobre la ventana de contexto, no se puede planificar su uso en conversaciones multi-turno largas.
- Modelo de nicho: 6 descargas y 0 likes indican falta de validación por la comunidad.
- La cuantización Q3_K_M está marcada como "lower quality" por el propio autor; evitar en producción.
- No hay garantía de que el modelo base siga disponible o mantenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NAJEB_BOT-GGUF
- Modelo base: https://huggingface.co/sohiebwedyan/NAJEB_BOT
- Página de descargas del autor: https://hf.tst.eu/model#NAJEB_BOT-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
