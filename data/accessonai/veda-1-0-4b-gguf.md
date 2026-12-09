# accessonai/VEDA-1.0-4B-GGUF

## Resumen

VEDA-1.0-4B es un modelo de lenguaje conversacional de aproximadamente 4.022 millones de parámetros, publicado por el usuario accessonai bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF, lo que lo orienta a inferencia local mediante llama.cpp y herramientas compatibles, más que a despliegues con frameworks de alto rendimiento como vLLM o TGI.

La información pública disponible es muy escasa: la model card únicamente declara la licencia, sin describir arquitectura, datos de entrenamiento, idiomas soportados ni resultados de evaluación. El repositorio ocupa 3,5 GB, coherente con un modelo de 4B cuantizado en varios niveles de precisión.

Por su tamaño y formato, resulta relevante para desarrolladores que buscan un modelo conversacional ligero ejecutable en hardware de consumo, pero debe tratarse con cautela en producción dado que no hay documentación técnica verificable ni benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parámetros totales | 4.022.468.096 (~4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo es GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,5 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El recuento de parámetros en safetensors (4.022.468.096) confirma el tamaño, pero la model card no detalla si se trata de un transformer denso, un modelo con atención lineal ni ninguna otra variante. Tampoco se especifica la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

La única señal técnica es la distribución en GGUF, lo que implica que el autor ha generado al menos una conversión desde pesos originales (probablemente safetensors) para su uso con llama.cpp. No hay información sobre tokenizador, vocabulario ni política de decodificación.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere un ajuste orientado a diálogo multi-turno, aunque no se documenta el formato de prompt.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse a través de infraestructura de inferencia estándar.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado de chatbots locales: al ser un GGUF de 4B, puede ejecutarse en un portátil con GPU de consumo para validar flujos conversacionales antes de invertir en modelos mayores.
- Asistentes de escritorio offline: su tamaño permite integrarlo en aplicaciones de escritorio con llama.cpp, sin dependencia de API externa ni conexión a internet.
- Experimentación académica con modelos pequeños: útil como línea base en estudios sobre cuantización y degradación de calidad en modelos de ~4B.
- Filtrado y clasificación de texto en local: para tareas de etiquetado simple donde la latencia y el coste importan más que la precisión máxima.
- Generación de texto en entornos con recursos limitados: despliegue en dispositivos con poca VRAM (por ejemplo, 4-8 GB) mediante cuantizaciones agresivas.
- Evaluación comparativa de cuantizaciones: el repo GGUF permite medir el impacto de distintas precisiones sobre un mismo modelo base en tareas conversacionales.

Ninguno de estos casos está respaldado por documentación del autor; se derivan del tamaño y formato del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 4B parámetros, aproximadamente 8 GB en FP16, ~4,5 GB en Q8, ~2,5-3 GB en Q4 y ~2 GB en Q3. Son estimaciones por tamaño, no cifras publicadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para mayor holgura; A100/H100 no son necesarias para este tamaño.
- GPU de consumo: sí, cabe en la mayoría de GPU con 6 GB o más usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían los pesos originales, no incluidos en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| VEDA-1.0-4B | ~4B | no disponible | Apache 2.0 | GGUF | no |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Apache 2.0 | safetensors, GGUF | sí |
| Llama 3.2-3B-Instruct | 3,2B | 131.072 | Llama 3.2 Community | safetensors, GGUF | sí |
| Phi-3.5-mini-instruct | 3,8B | 131.072 | MIT | safetensors, GGUF | sí |

La comparativa se limita a parámetros, contexto y licencia, ya que VEDA-1.0-4B no publica resultados de evaluación que permitan contrastar calidad. Los tres modelos alternativos cuentan con model cards detalladas y benchmarks reproducibles, ventaja significativa frente a VEDA.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay información sobre arquitectura, datos de entrenamiento, tokenizador ni formato de prompt, lo que dificulta la integración fiable.
- Sin benchmarks ni evaluaciones publicadas: no es posible estimar su calidad frente a alternativas del mismo tamaño.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de ningún otro idioma concreto.
- Riesgo de alucinación desconocido: al no haber evaluación, no hay medida de su fiabilidad factual.
- Sesgos desconocidos: sin información sobre el corpus de entrenamiento no es posible anticipar sesgos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Distribución solo en GGUF: dificulta el despliegue en infraestructura de alto rendimiento (vLLM, TGI) que requiere pesos en safetensors.
- Popularidad muy baja (121 descargas, 0 likes): escasa validación por parte de la comunidad.
- No recomendado para producción crítica sin una evaluación propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/accessonai/VEDA-1.0-4B-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
