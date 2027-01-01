# JanosAnos/Andrew

## Resumen

Andrew es un modelo de lenguaje publicado en Hugging Face por el usuario JanosAnos, distribuido en formato GGUF y con licencia Apache 2.0. Los metadatos del Hub indican 1.123.341.312 parámetros de pesos completos (aproximadamente 1,12 mil millones) y un tamaño de repositorio de 1,2 GB, lo que lo sitúa en la categoría de modelos compactos aptos para ejecución local en hardware de consumo.

La model card publicada no aporta más información que la declaración de licencia, por lo que todos los datos adicionales de arquitectura, entrenamiento o rendimiento deben considerarse no disponibles. Su interés práctico radica en ser una distribución GGUF ligera y con licencia permisiva, compatible con endpoints y orientada a uso conversacional según las etiquetas del repositorio.

El modelo se creó el 1 de enero de 2027 y se actualizó el mismo día; en el momento de redactar esta ficha registra 0 descargas y 0 likes, por lo que se trata de una publicación reciente y sin adopción observada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.123.341.312 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura en la información disponible. La única referencia técnica es el formato de publicación GGUF y el recuento de parámetros de los metadatos del Hub (1.123.341.312), compatible con un transformer denso de aproximadamente 1,1 mil millones de parámetros, aunque esta inferencia no está confirmada por el autor.

Tampoco hay datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO u otras) ni innovaciones técnicas. Los metadatos del Hub únicamente indican los tags `gguf`, `license:apache-2.0`, `endpoints_compatible`, `region:us` y `conversational`.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repositorio sigue el formato esperado por Hugging Face Inference Endpoints.
- Ejecución en formato GGUF, apta para motores de inferencia local compatibles con GGUF.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede cargarse en un runtime GGUF (llama.cpp, Ollama) en un portátil o equipo de escritorio para mantener conversaciones de texto sin depender de servicios externos.
- Prototipado de chatbots en entornos con poca VRAM: con ~1,12 mil millones de parámetros, un GGUF cuantizado cabe en GPU de consumo (por ejemplo, una RTX 3060 de 12 GB o incluso inferiores con cuantizaciones de 4 bits) y permite iterar rápido en pruebas de concepto.
- Despliegue mediante Inference Endpoints: la etiqueta `endpoints_compatible` facilita subir el modelo a Hugging Face Endpoints para servir una API de chat sin gestionar infraestructura propia.
- Generación de texto en aplicaciones de borde (edge): el tamaño de 1,2 GB del repo permite distribuir el modelo en dispositivos con almacenamiento limitado para tareas de autocompletado o resumen.
- Base para fine-tuning o adaptación en proyectos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial y modificación, por lo que puede servir como punto de partida para ajustes con LoRA en un conjunto de datos propio.
- Evaluación comparativa de modelos pequeños: dado su tamaño y licencia, puede incluirse en pruebas internas de latencia y calidad frente a otros modelos GGUF de ~1B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia para 1,12 mil millones de parámetros en GGUF: aproximadamente 2,3 GB en FP16, ~1,5 GB en cuantización de 8 bits y ~0,8-1,0 GB en 4 bits (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponibles. Por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; también en A100/H100 sin problema de capacidad.
- GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, y Hugging Face Inference Endpoints (por la etiqueta `endpoints_compatible`). vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| JanosAnos/Andrew | ~1,12B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en el repositorio para identificar alternativas comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta arquitectura, datos de entrenamiento ni evaluación, por lo que no hay garantías sobre calidad o comportamiento esperado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evals publicadas, no puede asumirse fiabilidad en tareas factuales.
- Limitaciones de contexto e idioma: no disponibles (no se declaran idiomas ni longitud de contexto).
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución siempre que se conserven los avisos de copyright y la declaración de licencia.
- Estado del repositorio: 0 descargas y 0 likes en el momento de redactar la ficha; se trata de un modelo recién publicado y sin validación comunitaria.
- Para producción: conviene realizar una evaluación propia de calidad, latencia y seguridad antes de desplegarlo, dado que no existe documentación técnica más allá de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/JanosAnos/Andrew
