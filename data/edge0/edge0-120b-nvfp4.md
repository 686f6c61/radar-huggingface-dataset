# Edge0/Edge0-120B-NVFP4

## Resumen

Edge0-120B-NVFP4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Edge0, publicado en Hugging Face y orientado a inferencia en el borde (edge inference) con cuantización de 4 bits en formato NVFP4. Se trata de un modelo derivado del base model Qwen/Qwen3.8-Flash-Next, sobre el que Edge0 aplica una arquitectura propietaria denominada "latent-moe" y un proceso de cuantización NVFP4 pensado para reducir el coste de memoria y cómputo en GPUs CUDA.

El modelo está etiquetado para tareas de generación de texto, agentes y programación, y su nomenclatura comercial indica 120B parámetros totales, aunque los metadatos del Hub reportan 4.947.698.560 parámetros de pesos completos, lo que sugiere que el repositorio contiene pesos cuantizados o parciales y no el modelo completo en precisión nativa. El tamaño del repositorio es de 102,6 GB.

Su relevancia actual radica en la combinación de una arquitectura MoE latente con cuantización de 4 bits para despliegues de agentes y código en entornos con recursos limitados, aunque la información pública disponible es escasa y no se han publicado resultados de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (latent-moe) derivada de Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 120B (según nomenclatura); metadatos del Hub: 4.947.698.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-1.0 (etiqueta "other") |
| Formato de pesos | GGUF (etiqueta del Hub); librería edge0 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con una variante propietaria denominada "latent-moe", según las etiquetas de la model card. Está construido como cuantización del base model Qwen/Qwen3.8-Flash-Next, y el sufijo NVFP4 indica un formato de coma flotante de 4 bits diseñado para GPUs NVIDIA con soporte CUDA, lo que reduce el ancho de banda de memoria y el espacio de almacenamiento frente a FP16 o BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificación especulativa, atención lineal o mecanismos de thinking mode. La model card disponible en el Hub consiste principalmente en estilos CSS y no incluye detalles técnicos sustantivos sobre el proceso de entrenamiento o la arquitectura interna más allá de las etiquetas.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Orientación a agentes: etiquetas "agent" y "edge-inference" sugieren soporte para flujos multi-paso.
- Programación: etiqueta "coding" indica capacidades de generación y asistencia de código.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Inferencia en el borde con CUDA (etiqueta "cuda").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o thinking mode: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en entornos de desarrollo para autocompletar y generar código, aprovechando su etiqueta "coding" y su cuantización 4-bit para ejecutarse en GPUs de consumo o estaciones de trabajo con VRAM limitada.
- Agentes autónomos en el borde: la combinación de las etiquetas "agent" y "edge-inference" lo hace adecuado para orquestar tareas multi-paso en dispositivos con recursos restringidos, como estaciones locales o servidores pequeños.
- Atención al cliente automatizada: su naturaleza conversacional permite gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Generación de código en pipelines de CI/CD: puede actuar como generador de parches o tests dentro de flujos automatizados, siempre que se verifique el soporte real de tool calling.
- Inferencia en servidores con GPUs NVIDIA: el formato NVFP4 y la etiqueta CUDA indican que está pensado para despliegues en hardware NVIDIA con soporte de FP4, reduciendo el coste de memoria frente a versiones en BF16.
- Prototipado de aplicaciones de agentes: útil para equipos que quieran experimentar con un MoE cuantizado sin necesidad de infraestructura de gran escala.
- Evaluación comparativa de cuantizaciones: como derivado de Qwen/Qwen3.8-Flash-Next, puede servir para medir la degradación introducida por NVFP4 frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 102,6 GB, por lo que la inferencia completa requiere al menos esa cantidad de memoria si se carga todo el checkpoint; con cuantización 4-bit y 120B parámetros teóricos, el peso rondaría los 60 GB, aunque los metadatos del Hub indican solo 4.947.698.560 parámetros de pesos, lo que sugiere una carga parcial o un formato específico de la librería edge0.
- GPUs recomendadas: no disponible. El formato NVFP4 y la etiqueta CUDA apuntan a GPUs NVIDIA con soporte de FP4 (por ejemplo, generaciones recientes de数据中心), pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; el tamaño del repositorio (102,6 GB) hace improbable que quepa en GPUs de consumo de 24 GB sin mecanismos adicionales de descarga o sharding.
- Opciones de despliegue: la librería declarada es "edge0" y el formato es GGUF, por lo que podría ser compatible con llama.cpp u Ollama, aunque no se confirma. vLLM y TGI no están mencionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-120B-NVFP4 | 120B (nomenclatura) / 4.947.698.560 (metadatos) | no disponible | edge0-community-model-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE 4-bit de código abierto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas. El único modelo claramente relacionado es su base model, Qwen/Qwen3.8-Flash-Next, del que no se han proporcionado especificaciones en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni estudios publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en tareas multilingües o de contexto largo.
- Restricciones de licencia: la licencia edge0-community-model-1.0 (etiqueta "other") no está detallada en la información proporcionada; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Discrepancia de parámetros: la nomenclatura indica 120B pero los metadatos del Hub reportan 4.947.698.560 parámetros de pesos completos; esta discrepancia debe aclararse antes de dimensionar infraestructura.
- Información técnica escasa: la model card no documenta arquitectura interna, datos de entrenamiento ni proceso de cuantización, lo que dificulta la reproducibilidad y la evaluación de riesgos en producción.
- Compatibilidad de despliegue no confirmada: aunque se etiqueta como GGUF, la librería "edge0" es propietaria y no se confirma compatibilidad con herramientas estándar como llama.cpp, vLLM u Ollama.
- Fecha de creación futura (2026-11-11) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face (no se proporciona URL directa en la información disponible)
