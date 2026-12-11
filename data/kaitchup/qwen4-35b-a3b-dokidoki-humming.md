# kaitchup/Qwen4-35B-A3B-dokidoki-humming

## Resumen

Qwen4-35B-A3B-dokidoki-humming es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text (acepta imágenes y texto como entrada y genera texto), construido sobre una arquitectura MoE (Mixture of Experts) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según se deduce del sufijo "A3B" del nombre. El repositorio ocupa 47,8 GB en formato safetensors.

La relevancia de esta ficha radica en que se trata de una variante cuantizada orientada al despliegue eficiente con vLLM, etiquetada explícitamente como "mixed-precision" y "quantization". El autor, kaitchup, es conocido en la comunidad por publicar guías y recetas de cuantización, por lo que esta publicación debe interpretarse como un artefacto derivado del modelo base oficial de Qwen, no como un modelo entrenado desde cero. La licencia declarada es Apache 2.0, heredada del modelo base.

Cabe advertir que el repositorio tiene acceso restringido (gated) y que en el momento de redactar esta ficha no presenta descargas ni likes, lo que sugiere una publicación muy reciente o de difusión limitada. No se dispone de información publicada sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks específicos de esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer multimodal, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B por token (según sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | precisión mixta (mixed-precision), orientada a vLLM; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 35B. Esta configuración busca ofrecer la capacidad de un modelo grande con el coste computacional de inferencia de un modelo pequeño, lo que resulta adecuado para despliegues con requisitos de throughput elevados. El modelo base es multimodal (image-text-to-text), por lo que incorpora un codificador visual junto al tronco de lenguaje, aunque los detalles concretos de dicho codificador no están disponibles en la información proporcionada.

Esta variante concreta no es un modelo entrenado de nuevo, sino una cuantización de precisión mixta del modelo base, publicada por kaitchup. El etiquetado "mixed-precision" indica que distintos módulos o capas del modelo se han cuantizado a niveles de precisión diferentes, una técnica habitual para preservar la calidad en capas sensibles (atención, proyecciones de salida) mientras se comprime agresivamente el resto. No se dispone de información sobre el proceso de calibración, los datasets utilizados, ni si hubo ajuste fino posterior (RLHF/DPO) en esta variante. La referencia arXiv:2505.22988 presente en las etiquetas podría corresponder al paper metodológico asociado, pero su contenido no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque el impacto exacto de la cuantización mixta sobre estas capacidades no está documentado.
- Comprensión de imágenes: el pipeline declarado es image-text-to-text, por lo que acepta entradas visuales combinadas con texto.
- Generación de código y matemáticas: esperable por el linaje Qwen, si bien no hay evaluación específica publicada para esta variante.
- Tool calling / function calling: no confirmado explícitamente en la información disponible; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: no confirmado para esta variante.
- Capacidades multilingües: no disponibles; el campo de idiomas no está poblado en el repositorio.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Despliegue optimizado para vLLM: la etiqueta "vllm" sugiere compatibilidad con dicho motor de inferencia.

## Casos de uso

- Despliegue de inferencia multimodal de bajo coste: al activar solo ~3B parámetros por token, el modelo permite servir cargas de trabajo image-text-to-text con menor presión de VRAM que un modelo denso de 35B, usando vLLM como motor.
- Procesamiento por lotes de documentos con imágenes: extracción de información de capturas, formularios o gráficos combinados con instrucciones textuales, aprovechando la naturaleza MoE para alto throughput.
- Asistentes de atención al cliente con soporte visual: el modelo puede recibir capturas de pantalla del usuario junto con la consulta y generar respuestas textuales, siempre que el contexto disponible lo permita (longitud no confirmada).
- Prototipado e investigación en cuantización: útil como referencia práctica de precisión mixta sobre un MoE multimodal para estudiar el equilibrio entre compresión y calidad.
- Generación asistida de código con contexto visual: por ejemplo, describir un diagrama de arquitectura y solicitar código de implementación, sujeto a validación empírica de la calidad tras la cuantización.
- Evaluación comparativa de variantes cuantizadas: sirve como punto de comparación frente al modelo base en tareas de visión-lenguaje, midiendo la degradación introducida por la precisión mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 47,8 GB en safetensors, por lo que se requiere al menos ~48 GB de VRAM para cargar los pesos en su precisión de almacenamiento, más overhead de KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o más (por ejemplo, RTX 6000 Ada, L40S) para carga completa; configuraciones multi-GPU para mayor margen.
- Cabe en GPU de consumo: improbable en una sola GPU de consumo (RTX 4090 con 24 GB) sin cuantización adicional a GGUF/AWQ de menor bit; no confirmado.
- Opciones de despliegue: vLLM (etiqueta explícita), potencialmente otros motores compatibles con safetensors; llama.cpp/Ollama no confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dokidoki-humming | 35B | ~3B | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | HF (oficial) |
| Otras variantes cuantizadas de Qwen4-35B-A3B | 35B | ~3B | no disponible | Apache 2.0 | Variable |

No se dispone de datos de rendimiento comparado para esta variante frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización de precisión mixta puede degradar la calidad respecto al modelo base, especialmente en tareas sensibles como matemáticas o razonamiento profundo; no hay evaluación publicada que lo cuantifique.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar pipelines automatizados.
- Repositorio sin descargas ni likes y de publicación reciente: menor validación comunitaria y mayor riesgo de incidencias no documentadas.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingüe sin verificación empírica.
- Longitud de contexto no disponible: limita la planificación de casos de uso con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado específicamente en esta variante.
- Sesgos: no documentados para esta variante; se heredan los del modelo base, no especificados aquí.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del acceso gated.
- No se debe asumir que las capacidades de tool calling o modo thinking del modelo base se preserven intactas tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv citada en etiquetas: https://arxiv.org/abs/2505.22988
