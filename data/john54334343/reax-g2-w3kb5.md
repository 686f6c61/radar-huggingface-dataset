# john54334343/reax-g2-w3kb5

## Resumen

Reax-g2-w3kb5 es un modelo de lenguaje publicado en Hugging Face por el usuario john54334343 bajo licencia Apache 2.0 y con acceso restringido (gated). Los metadatos lo etiquetan con el tag `gemma4`, lo que sugiere que se trata de un derivado, fine-tuning o adaptación de la familia Gemma 4 de Google, si bien no se dispone de documentación que confirme la relación exacta ni el proceso de entrenamiento aplicado. El repositorio contiene 31.273.088.876 parámetros en formato safetensors (aproximadamente 31,3 mil millones), un tamaño que lo sitúa en la categoría de modelos de gama alta para inferencia en servidor.

El modelo se distribuye con pesos en safetensors y un tamaño de repositorio de 62,6 GB, lo que es coherente con pesos en precisión bf16/fp16 para esa cantidad de parámetros. No hay información pública sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de evaluación. La ficha se limita, por tanto, a los datos verificables de los metadatos y a las inferencias razonables que se pueden extraer de ellos, marcando explícitamente como no disponible todo aquello que no se ha publicado.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: cero descargas, cero likes, publicación reciente y ausencia de model card sustantiva. Se trata de un artefacto que conviene tratar con cautela en cualquier evaluación de producción hasta que el autor publique documentación técnica, y cuyo acceso requiere aceptar condiciones en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere base Gemma 4, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El tag `gemma4` en los metadatos apunta a una posible base de la familia Gemma 4, que en sus versiones conocidas emplea transformers decoder-only con atención multi-cabeza y mecanismos de atención local/global, pero no hay confirmación de que reax-g2-w3kb5 preserve esa arquitectura ni de qué modificaciones se hayan aplicado. Tampoco se detalla si se trata de un fine-tuning supervisado, un ajuste con DPO/RLHF, una destilación o una mezcla de expertos.

Respecto a los datos de entrenamiento, no hay información sobre número de tokens, composición del corpus, idiomas, procesos de alineación ni técnicas de optimización (por ejemplo, decodificación especulativa o atención lineal). El tamaño de 31,3 B parámetros y 62,6 GB de repositorio es consistente con pesos en bf16, pero no permite inferir nada sobre el régimen de entrenamiento. Cualquier afirmación sobre estas cuestiones sería especulativa y, por tanto, se omite.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable en un modelo de 31 B parámetros, aunque no verificada por el autor.
- Razonamiento y matemáticas: no disponible; no hay evaluaciones publicadas.
- Generación de código: no disponible; no hay evaluaciones publicadas.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Evaluación interna de modelos base: dado que no hay benchmarks publicados, el uso más razonable es servir como candidato a evaluar en un banco de pruebas propio antes de considerar su adopción en producción.
- Experimentación académica con modelos de ~31 B: útil para estudiar comportamiento de modelos de gran tamaño en tareas de generación, siempre que se acepten las condiciones de acceso.
- Fine-tuning específico de dominio: al publicarse en safetensors y con licencia Apache 2.0, es técnicamente posible ajustarlo sobre datos propios, aunque la ausencia de model card obliga a validar primero su calidad base.
- Generación de texto en pipelines de investigación: se puede integrar en frameworks de inferencia estándar (vLLM, TGI) una vez descargados los pesos, sujeto a los requisitos de hardware descritos más abajo.
- Comparación de derivados de Gemma: si se confirma la base Gemma 4, puede emplearse como punto de comparación frente a otros fine-tunings de la misma familia.
- Docencia y divulgación: como ejemplo de repositorio gated con licencia permisiva pero sin documentación, útil para discutir buenas prácticas de publicación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un nodo con 80 GB o más por GPU.
- VRAM estimada en cuantización de 8 bits: del orden de 31-35 GB, viable en una A100 40 GB o H100 40/80 GB.
- VRAM estimada en cuantización de 4 bits: del orden de 16-20 GB, viable en una RTX 4090 (24 GB) o RTX A6000 (48 GB), siempre que existan pesos cuantizados publicados (no disponibles actualmente).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 4090 o RTX 5090 solo con cuantización agresiva y sin garantía de que el modelo la soporte.
- Cabe en consumer GPU: únicamente con cuantización de 4 bits y si el autor publica dichos pesos; en bf16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: vLLM, TGI y llama.cpp son las opciones habituales para safetensors de este tamaño, previa conversión a GGUF en el caso de llama.cpp; Ollama requeriría una conversión equivalente.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-g2-w3kb5 | ~31,3 B | no disponible | Apache 2.0 | Gated en HF | Sin model card ni benchmarks |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierto en HF | Base ampliamente documentada |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 | Abierto en HF | Benchmarks públicos y cuantizaciones oficiales |
| Mistral Small 24B | 24 B | 128K | Apache 2.0 | Abierto en HF | Documentación y evaluaciones publicadas |

La comparación es orientativa: no se dispone de datos de rendimiento de reax-g2-w3kb5 que permitan contrastarlo con estas alternativas en tareas concretas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación, lo que impide estimar riesgos de sesgo o toxicidad.
- Riesgo de alucinación desconocido: sin benchmarks ni evaluaciones, no se puede caracterizar su fiabilidad factual.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni calidad en castellano.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser un derivado potencial de Gemma 4 conviene verificar que la licencia de la base sea compatible con la redistribución bajo Apache 2.0.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de despliegues.
- Repositorio con cero descargas y cero likes: sin validación comunitaria; tratar como artefacto no auditado.
- Fecha de creación futura en los metadatos (2026-12-06): inconsistencia que sugiere posible error de publicación o repositorio de prueba; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/john54334343/reax-g2-w3kb5
- Repositorio de Gemma (referencia de familia, no confirmada): https://huggingface.co/google/gemma-2-27b
- Documentación de vLLM: https://docs.vllm.ai
- Documentación de llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación de TGI: https://huggingface.co/docs/text-generation-inference
