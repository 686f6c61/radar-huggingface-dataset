# mobilint/Qwen2.5-1.5B-Instruct-regulus-rb-usb

## Resumen

Qwen2.5-1.5B-Instruct-regulus-rb-usb es un artefacto de despliegue publicado por Mobilint a partir del modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de una versión compilada y optimizada para ejecutarse sobre la pila de aceleración de las NPU de Mobilint. La model card es explícita: el repositorio está pensado para usarse únicamente dentro de ese entorno de hardware y software.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte de instrucciones. Mobilint redistribuye ese conocimiento en un paquete con código personalizado (`custom_code`) y pesos en safetensors, con licencia Apache 2.0 heredada del modelo original.

La relevancia de esta ficha es acotada: el repositorio tiene 65 descargas, ningún "like" y una librería propia (`mobilint`) que no es estándar. El dato de parámetros en safetensors (233.373.696) no coincide con los 1.500 millones del modelo base, lo que sugiere que el paquete contiene pesos cuantizados o parciales, no el checkpoint completo en precisión original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), compilado para NPU de Mobilint |
| Parámetros totales | 233.373.696 según safetensors del repo; modelo base de 1.500 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del repo; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantización | no disponible (el repo se describe como "quantized" respecto al base, sin detallar el esquema) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (librería `mobilint`) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens y de posición tipo RoPE. Fue entrenado por Alibaba Qwen sobre un corpus multilingüe a gran escala y posteriormente ajustado por instrucciones y preferencias (SFT y optimización de preferencias). No hay información pública en este repositorio sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset.

La contribución de Mobilint no es de entrenamiento sino de compilación: el repositorio empaqueta el modelo para su stack de aceleración, con código personalizado que implementa las capas y operadores necesarios para ejecutar en su NPU. La reducción de parámetros registrada en safetensors (233 millones frente a 1.500 millones) es consistente con un proceso de cuantización agresiva o con un empaquetado que no incluye todos los tensores del base en el mismo formato. No se documenta en la información disponible ni el esquema de cuantización ni las técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste por instrucciones del modelo base.
- Razonamiento de un solo turno y multi-turno dentro de la ventana de contexto del base (32.768 tokens según Qwen; no confirmado en este paquete).
- Generación de código y resolución de problemas matemáticos básicos, capacidades propias de la familia Qwen2.5-Instruct.
- Soporte de tool calling y function calling según las capacidades del modelo base; no verificado en el paquete compilado.
- Capacidades multilingües del base limitadas en este repo, que declara únicamente `en`.
- No se documentan modos de razonamiento explícito, visión ni audio en este artefacto.

## Casos de uso

- Despliegue en dispositivos con NPU de Mobilint: el paquete está diseñado para ejecutarse dentro del stack de aceleración de Mobilint, por lo que su caso de uso principal es la inferencia en ese hardware concreto.
- Asistentes conversacionales embebidos en inglés: al ser una versión compilada de un modelo de 1.5B, encaja en escenarios de chat de baja latencia en dispositivos con NPU, siempre que el entorno sea el soportado por Mobilint.
- Clasificación y extracción de información en inglés: tareas de NLP de dominio acotado donde no se requiere el checkpoint completo en FP16.
- Prototipado de pipelines de generación de texto en hardware de borde: útil para validar la integración con la librería `mobilint` antes de escalar a modelos mayores.
- Evaluación comparativa de cuantización: sirve para medir la pérdida de calidad frente al Qwen2.5-1.5B-Instruct original en tareas de instrucciones.
- Generación de código asistida en entornos locales: el modelo base tiene competencia razonable en lenguajes populares; el paquete permite probarlo en el stack de Mobilint, aunque sin garantías de paridad con el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a NPU de Mobilint, no a GPU convencional.
- GPU recomendadas: no aplica para este artefacto; el modelo base de 1.5B en FP16 requiere aproximadamente 3 GB de VRAM.
- ¿Cabe en GPU de consumo? El modelo base sí (RTX 3060 de 12 GB o superior en FP16; menos de 2 GB en cuantización de 4 bits). El paquete de Mobilint no está pensado para ese uso.
- Opciones de despliegue: pila de aceleración de Mobilint con la librería `mobilint` y `custom_code`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/Qwen2.5-1.5B-Instruct-regulus-rb-usb | 233 M en safetensors (base 1.5B) | no disponible (base 32.768) | Apache 2.0 | Hugging Face, requiere stack Mobilint |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face, transformers estándar |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face, transformers estándar |
| google/gemma-2-2b-it | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face, transformers estándar |

La comparación directa no es homogénea: el artefacto de Mobilint es un paquete de despliegue, no un checkpoint intercambiable con los otros tres, que se ejecutan en frameworks estándar. En rendimiento no hay datos publicados para el paquete de Mobilint.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo está compilado para NPU de Mobilint y no es portable a GPU o CPU convencionales sin el stack del fabricante.
- Idiomas: el repo declara únicamente inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Discrepancia de parámetros: los 233 millones en safetensors frente a los 1.500 millones del base indican cuantización o empaquetado parcial; la calidad puede diferir del original y no se documenta la pérdida.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Qwen2.5, no auditados en este paquete.
- Alucinación: riesgo propio de un modelo de 1.5B ajustado por instrucciones, sin mitigaciones adicionales documentadas.
- Licencia: Apache 2.0 permite uso comercial, pero el uso práctico queda condicionado por la disponibilidad del hardware y software de Mobilint.
- Soporte: 65 descargas y 0 "like" indican un artefacto de nicho con poca validación comunitaria; no hay informes públicos de calidad en producción.
- Fecha de creación futura (2026-09-10) en los metadatos, lo que sugiere que el repositorio puede ser parte de un pipeline interno o de una publicación programada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-1.5B-Instruct-regulus-rb-usb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Sitio de Mobilint: https://mobilint.com
- Resultado de búsqueda web: no relevante para el modelo (guía sobre discos externos WD).
