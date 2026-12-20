# balllvin/Flint-abliterated-Arete-NVFP4-GGUF

## Resumen

Flint-abliterated-Arete-NVFP4-GGUF es una cuantización en formato GGUF (4 bits, NVFP4) del modelo Flint-abliterated-Arete-NVFP4, publicada por el usuario balllvin en Hugging Face. Se trata de un modelo de generación de texto de arquitectura MoE (mixture of experts) con aproximadamente 39.800 millones de parámetros totales, derivado de un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) y ajustado con el dataset NousResearch/arete-data-pairs. El modelo está orientado a conversación en inglés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran tamaño, una cuantización agresiva a 4 bits con el formato NVFP4 (pensado para GPUs NVIDIA Blackwell y arquitecturas compatibles), y el proceso de abliteration, que busca reducir los comportamientos de rechazo del modelo base. El resultado es un artefacto de 22,9 GB en el repositorio, apto para despliegue local en GPUs de gama alta con suficiente VRAM.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La información pública disponible sobre el modelo es limitada, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del repositorio |
| Parámetros totales | 39.785.323.896 (~39,8 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits, NVFP4; formato GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización NVFP4 de 4 bits) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF en NVFP4 (4 bits) de `balllvin/Flint-abliterated-Arete-NVFP4`, que a su vez es un modelo MoE de ~39,8 B parámetros totales. Las etiquetas del repositorio indican que el modelo base fue sometido a un proceso de abliteration y posteriormente ajustado con el dataset `NousResearch/arete-data-pairs`, orientado a pares de conversación. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacable es el uso de NVFP4, un formato de cuantización de 4 bits con escalado por bloques diseñado para aprovechar las unidades de tensor de las GPUs NVIDIA Blackwell (y arquitecturas compatibles). Esto permite reducir el peso del modelo a ~22,9 GB en disco, facilitando su despliegue en GPUs con 24-48 GB de VRAM, a costa de una posible pérdida de precisión frente a cuantizaciones de 8 bits o al modelo en precisión completa. El proceso de abliteration, por su parte, busca eliminar las direcciones de activación asociadas a comportamientos de rechazo, lo que altera el comportamiento del modelo en conversaciones sensibles.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, según el ajuste con `arete-data-pairs`.
- Comportamiento "abliterated": reducción de rechazos en temas sensibles (caveat importante, ver limitaciones).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con la infraestructura de inferencia de Hugging Face.
- No se dispone de información pública sobre soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento explícito (etiquetas think).

## Casos de uso

- **Despliegue local en GPU de gama alta**: el modelo en GGUF NVFP4 ocupa ~22,9 GB, por lo que puede cargarse en GPUs con 24 GB o más (RTX 4090, RTX 5090, A6000, L40S) usando un runtime compatible con GGUF y NVFP4, como llama.cpp con soporte NVFP4 o vLLM con kernels Blackwell. Es adecuado para entornos donde no se quiere depender de una API externa.
- **Investigación sobre abliteration y seguridad**: el modelo es un caso de estudio para evaluar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo en conversaciones sensibles, útil para equipos de alineación y seguridad que quieran medir el impacto de esta técnica.
- **Generación de texto conversacional en inglés**: gracias a su ajuste con pares de conversación, puede usarse como chatbot de propósito general en inglés, con la ventaja de un tamaño MoE que reduce el coste de inferencia por token activo (aunque el número de parámetros activos no está disponible).
- **Prototipado de aplicaciones de chat**: la compatibilidad con endpoints y el formato GGUF permiten integrarlo rápidamente en prototipos con Hugging Face Inference Endpoints o servidores locales, sin necesidad de infraestructura propietaria.
- **Evaluación comparativa de cuantizaciones**: al existir el modelo base en NVFP4 y esta versión GGUF, es útil para comparar la calidad de la cuantización GGUF NVFP4 frente al formato original en tareas de generación de texto.
- **Fine-tuning posterior sobre datos propios**: al estar bajo licencia Apache 2.0, el modelo puede adaptarse (por ejemplo, con LoRA) a dominios específicos en inglés, siempre que se respeten las condiciones de acceso y uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~22,9 GB de pesos en disco; en carga completa se recomienda al menos 24 GB de VRAM para el modelo en NVFP4, más margen para el contexto y el estado de la caché KV (no disponible el tamaño exacto de la caché).
- **GPUs recomendadas**: NVIDIA Blackwell (B100, B200, RTX 50xx) para aprovechar NVFP4 de forma nativa; GPUs con 24-48 GB como RTX 4090, RTX 5090, A6000, L40S o A100 40 GB pueden ejecutarlo con kernels compatibles.
- **¿Cabe en consumer GPU?**: sí, en GPUs de consumo con 24 GB o más (RTX 4090, RTX 5090) si el runtime soporta NVFP4; en GPUs de 16 GB no cabe en esta cuantización.
- **Opciones de despliegue**: llama.cpp (con soporte NVFP4), vLLM (con kernels Blackwell), Ollama (si soporta NVFP4 en la versión instalada), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`). TGI no está confirmado para NVFP4.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de información pública suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (MoE de ~40 B en GGUF NVFP4). Los datos de parámetros activos, contexto y benchmarks del modelo no están publicados, lo que impide comparar de forma fiable con alternativas como Mixtral 8x7B, Qwen2.5-MoE o DeepSeek-MoE. Se indica "no disponible".

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible; el proceso de abliteration puede alterar el comportamiento del modelo de formas no documentadas.
- **Riesgo de alucinación**: no disponible; al ser una cuantización de 4 bits, puede aumentar la degradación de calidad frente al modelo en precisión completa.
- **Limitaciones de contexto o idioma**: el modelo solo soporta inglés (`en`); la longitud de contexto no está publicada.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- **Caveats para producción**: el proceso de abliteration reduce los rechazos del modelo, lo que puede derivar en respuestas inapropiadas o inseguras en entornos de producción; se recomienda evaluar el modelo antes de desplegarlo en aplicaciones orientadas al usuario. La cuantización NVFP4 requiere hardware y runtimes compatibles, lo que limita su portabilidad. La información pública sobre el modelo es escasa (sin benchmarks ni parámetros activos), lo que dificulta su evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-abliterated-Arete-NVFP4-GGUF
- Modelo base: https://huggingface.co/balllvin/Flint-abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
