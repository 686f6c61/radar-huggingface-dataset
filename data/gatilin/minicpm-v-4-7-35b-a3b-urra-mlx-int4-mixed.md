# gatilin/MiniCPM-V-4.7-35B-A3B-URRA-MLX-int4-mixed

## Resumen

MiniCPM-V-4.7-35B-A3B-URRA-MLX-int4-mixed es una exportación cuantizada del modelo multimodal MiniCPM-V 4.7 (variante 35B con arquitectura MoE de 3B parámetros activos), publicada por el usuario gatilin mediante la herramienta URRA. El modelo base original lo desarrolla OpenBMB, y esta versión concreta empaqueta los pesos en formato MLX con cuantización mixta int4/int8 orientada a ejecución en Apple Silicon. El repositorio ocupa 22,2 GB y contiene 7 shards de safetensors con hashes SHA-256 por shard.

El problema que resuelve esta ficha es concreto: permitir ejecutar un modelo multimodal de gran tamaño en hardware de Apple con memoria unificada, reduciendo el peso de 65,59 GiB en BF16 a 20,62 GiB (un 68,6 % menos). La cuantización no es uniforme: aplica 4 bits a los tensores de expertos MoE, 8 bits a las proyecciones principales de atención lineal y mantiene en BF16 exacto las capas de atención completa, los routers, el tower de visión y el resampler, entre otros.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en cómputo, multimodalidad nativa (visión y lenguaje) y despliegue local en silicio de consumo. La licencia Apache 2.0 facilita su uso comercial. No obstante, la información pública disponible sobre el modelo base y sus benchmarks es limitada en la documentación proporcionada, por lo que varios datos técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (DeltaNet) y capas de atención completa; incluye tower de visión y resampler |
| Parámetros totales | 7.530.469.424 según safetensors (la nomenclatura del repo indica 35B-A3B; discrepancia no resuelta en la información disponible) |
| Parámetros activos | 3B (según nomenclatura A3B; no verificado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Int4 mixta: 4 bits uint32 g128 (AWQ) en expertos MoE, 8 bits uint32 g128 en proyecciones de atención lineal, BF16 exacto en atención completa, routers, shared experts, gates DeltaNet, tower de visión, resampler, embeddings y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (uint32 empaquetado), 7 shards, con manifiesto SHA-256 |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7 emplea una arquitectura híbrida que combina capas de atención lineal (denominadas DeltaNet en la documentación del export) con capas de atención completa, más un componente MoE con expertos enrutados y shared experts. La model card del export detalla la estructura de capas: 10 capas de atención completa, 40 capas de shared expert, 80 routers MoE, 60 gates de decaimiento DeltaNet (in_proj_a/b) y un tower de visión de 27 capas con resampler. Esta mezcla busca reducir el coste computacional de la atención en contextos largos manteniendo capacidad de modelado.

El export concreto aplica una asignación de precisión mixta calibrada con AWQ: los 80 tensores 3D de expertos MoE se cuantizan a 4 bits con grupo de 128, las 90 proyecciones principales de atención lineal a 8 bits con grupo de 128, y el resto de componentes críticos (atención completa, routers, shared experts, gates, visión, embeddings y norms) se preservan en BF16 exacto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación destacable de esta versión es precisamente la política de cuantización selectiva, que protege los módulos sensibles a la precisión mientras comprime agresivamente los expertos.

## Capacidades

- Generación de texto y razonamiento multimodal: al derivar de MiniCPM-V, se espera soporte de entrada de imagen y texto, aunque la model card no detalla las capacidades exactas.
- Procesamiento de visión: incluye tower de visión de 27 capas y resampler, lo que indica capacidad de comprensión de imágenes.
- Razonamiento multi-paso: la arquitectura MoE con expertos enrutados está diseñada para tareas de razonamiento complejo, si bien no se documentan modos de pensamiento explícitos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede ejecutarse en Apple Silicon con MLX, permitiendo conversaciones que combinan imágenes y texto sin enviar datos a la nube, gracias a su peso reducido de 20,62 GiB y a la preservación en BF16 del tower de visión.
- Análisis de documentos con imágenes: suitable para extraer información de capturas, diagramas o documentos escaneados en un flujo local, aprovechando el resampler y el tower de visión intactos en precisión.
- Prototipado de investigación en visión-lenguaje: investigadores pueden experimentar con un MoE multimodal cuantizado en hardware de consumo, comparando el efecto de la cuantización mixta frente al modelo BF16.
- Despliegue en estaciones de trabajo Apple para equipos pequeños: la licencia Apache 2.0 y el formato MLX permiten integrar el modelo en herramientas internas de análisis de imágenes y texto sin coste de licencia.
- Evaluación de técnicas de cuantización: el export sirve como caso de estudio de asignación mixta AWQ (4 bits en expertos, 8 bits en atención lineal, BF16 en módulos críticos) para medir degradación en tareas multimodales.
- Generación de descripciones y respuestas sobre imágenes en aplicaciones de accesibilidad: el modelo puede procesar una imagen y generar texto descriptivo en local, con la ventaja de privacidad que supone no depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 22,2 GB y el export declara 20,62 GiB; se necesita al menos esa cantidad de memoria unificada más overhead de ejecución (KV cache, activaciones), por lo que se recomienda un mínimo de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M1/M2/M3/M4 Pro, Max o Ultra). No es compatible de forma nativa con CUDA (A100, H100, RTX 4090) sin conversión previa a otro formato.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta sí; en GPUs NVIDIA de consumo requeriría reconvertir los pesos MLX a GGUF u otro formato, no soportado directamente por este repo.
- Opciones de despliegue: MLX (librería nativa del repo), mlx-lm y herramientas del ecosistema Apple. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-URRA-MLX-int4-mixed (este) | 7,53B según safetensors (nomenclatura 35B-A3B) | no disponible | Apache 2.0 | MLX safetensors int4 mixta | Hugging Face, 102 descargas |
| MiniCPM-V 4.7 base (BF16) | 35B-A3B según nomenclatura | no disponible | Apache 2.0 (presumible) | safetensors BF16 | Referenciado en la model card, no verificado |
| Modelos MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no permite una comparación cuantitativa con alternativas concretas; los datos de benchmarks y contexto del modelo base no están disponibles.

## Limitaciones y advertencias

- Discrepancia de parámetros: la nomenclatura del repo indica 35B-A3B, pero el recuento real de safetensors es de 7.530.469.424 parámetros. Esta inconsistencia no se aclara en la model card y debe verificarse antes de asumir capacidades.
- La cuantización int4 en expertos MoE puede degradar tareas de razonamiento fino; aunque los módulos críticos se preservan en BF16, no hay benchmarks que cuantifiquen la pérdida.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base original (MiniCPM-V 4.7) y de los datos de calibración AWQ.
- Compatibilidad limitada: el formato MLX uint32 empaquetado no es directamente portable a ecosistemas CUDA; requiere conversión para su uso en GPUs NVIDIA.
- Repositorio con 0 likes y 102 descargas: ecosistema pequeño, sin validación comunitaria amplia; el autor no es el desarrollador original del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/MiniCPM-V-4.7-35B-A3B-URRA-MLX-int4-mixed
- Herramienta URRA: https://github.com/isLinXu/urra
- Modelo base referenciado en la model card: gatilin/MiniCPM-V-4.7-35B-A3B-URRA-int4-mixed (no verificado en la información proporcionada)
