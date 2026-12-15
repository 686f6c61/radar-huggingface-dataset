# dakeldani/Qwen4-35B-A3B-filibustero

## Resumen

`dakeldani/Qwen4-35B-A3B-filibustero` es una cuantización en formato GGUF publicada en Hugging Face por el usuario dakeldani, derivada del modelo base `Qwen/Qwen4-35B-A3B` de Qwen. Se trata de un modelo de arquitectura Mixture of Experts (MoE) orientado a generación de texto, empaquetado para su uso con llama.cpp y con compatibilidad con endpoints de inferencia estándar.

El repositorio declara 56.376.690.560 parámetros totales en los metadatos del Hub y un tamaño de 850,5 GB, lo que indica que contiene múltiples ficheros de cuantización del modelo base. La licencia declarada es Apache 2.0 y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que ofrece una versión cuantizada y lista para desplegar en entornos locales o autoalojados de un modelo MoE de gran tamaño, algo útil para desarrolladores que quieren evaluar el modelo base sin depender de infraestructura de GPU de gran escala. La información pública disponible sobre esta ficha es limitada: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según tags del repositorio |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base declarado es `Qwen/Qwen4-35B-A3B`, una arquitectura de tipo Mixture of Experts según las etiquetas del repositorio (`moe`). El nombre del modelo base sugiere aproximadamente 35B parámetros totales con unos 3B activos por token, aunque los metadatos del Hub reportan 56,38B parámetros totales para esta versión, por lo que la correspondencia exacta entre el nombre y el conteo real no está confirmada en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo base. Tampoco se documenta el proceso de cuantización aplicado por el autor (método, niveles de precisión por tensor, calibración). Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto en formato compatible con llama.cpp.
- Arquitectura MoE, lo que en principio reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Compatibilidad con endpoints de inferencia estándar (tag `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en equipos con suficiente memoria, sin necesidad de GPUs de datacenter.
- Evaluación comparativa de cuantizaciones: el repositorio agrupa varios ficheros GGUF (850,5 GB en total), lo que permite comparar calidad y velocidad entre niveles de cuantización sobre el mismo modelo base.
- Prototipado de aplicaciones de generación de texto: integración vía API compatible con endpoints estándar para pruebas de concepto antes de escalar a producción.
- Investigación sobre modelos MoE: útil para estudiar el comportamiento de modelos de mezcla de expertos en entornos con recursos limitados.
- Servidores de inferencia autoalojados: despliegue con llama.cpp server o backends compatibles para equipos internos con requisitos de privacidad.
- Benchmarking de hardware: el tamaño del modelo permite medir rendimiento de CPU, GPU y configuraciones híbridas en cargas MoE reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; depende del fichero GGUF elegido. Con 56,38B parámetros totales, una cuantización de 4 bits requeriría del orden de 28-32 GB de memoria, y una de 8 bits alrededor de 56-60 GB, aunque estos cálculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar configuraciones con A100 80 GB, H100 o múltiples RTX 4090, pero no está confirmado.
- Compatibilidad con GPU de consumo: no confirmada; probablemente solo en configuraciones con múltiples GPUs o con cuantizaciones agresivas y offload a CPU.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama y servidores compatibles con GGUF; vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| dakeldani/Qwen4-35B-A3B-filibustero | 56,38B (metadatos Hub) | no disponible | Apache 2.0 | GGUF | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones GGUF de modelos MoE Qwen | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Tamaño del repositorio muy elevado (850,5 GB), lo que exige espacio en disco y ancho de banda considerables.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay benchmarks publicados que permitan estimar la calidad tras la cuantización.
- El proceso de cuantización no está documentado; puede haber degradación de calidad no medida.
- La discrepancia entre el nombre del modelo (35B-A3B) y los parámetros reportados (56,38B) no está explicada.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
