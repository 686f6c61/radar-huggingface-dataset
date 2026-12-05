# AnkitNayak-dev/QJev-1.5B-4bit

## Resumen

QJev-1.5B-4bit es la edición cuantizada a 4 bits en formato NormalFloat 4 (NF4) del modelo QJev-1.5B, desarrollado por AnkitNayak-dev. Se trata de un modelo especializado en toma de decisiones y selección de acciones para agentes de IA, no de un modelo de generación de texto generalista. Su función es, dado un contexto y un conjunto de opciones discretas, devolver una distribución de probabilidad sobre cuáles son las acciones más adecuadas, junto con una puntuación de confianza. El modelo está construido sobre una base Qwen2/Qwen2.5 de 1.543.714.304 parámetros y se distribuye con licencia Apache 2.0.

La relevancia de esta variante cuantizada radica en su huella de memoria: comprime el peso en disco de 3,08 GB a 1,15 GB y reduce el uso de VRAM en tiempo de ejecución a aproximadamente 1,07 GB, manteniendo la cabeza de clasificación en precisión completa bfloat16/float32. Esto lo hace apto para despliegues en GPUs de gama baja, estaciones de trabajo de desarrollo y microservicios de alta concurrencia donde el coste por inferencia y la latencia son críticos.

El modelo se presenta como un "motor de decisión de Sistema 1" de baja latencia, con una latencia reportada de unos 28 ms por consulta en el ejemplo de agente autónomo incluido en la model card. Está pensado para integrarse como componente de selección de acciones dentro de arquitecturas de agentes más amplias, no como sustituto de un LLM conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2/Qwen2.5 con cabeza de clasificación MLP calibrada |
| Parámetros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NF4 con doble cuantización (bitsandbytes); cabeza de decisión en bfloat16/float32 sin cuantizar |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con cuantización bitsandbytes 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen2/Qwen2.5 de aproximadamente 1,5B parámetros, sobre la que se añade una cabeza de clasificación MLP calibrada que se mantiene en precisión completa (bfloat16/float32) incluso tras la cuantización del cuerpo del modelo. La cuantización emplea el esquema NormalFloat 4 (NF4) de bitsandbytes con doble cuantización anidada por bloques (`bnb_4bit_use_double_quant=True`) y precisión de cómputo bfloat16. Esta elección preserva la calidad de la distribución de probabilidad de salida de la cabeza de decisión, que es el componente crítico para la tarea de selección de acciones.

El entrenamiento se realizó sobre el dataset `SargeDev/jev-distill-corpus-v3`, un corpus de destilación orientado a decisiones. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal no reside en la arquitectura del transformer, sino en el diseño de la interfaz de decisión: el modelo recibe un contexto y una lista de opciones y devuelve una distribución de probabilidad sobre ellas, evaluada mediante métricas específicas de decisión como accuracy, TVD (distancia de variación total) y divergencia KL, además de la suite JevBench.

## Capacidades

- Selección de acciones entre un conjunto discreto de opciones, devolviendo la mejor elección, su confianza y la distribución de probabilidad completa sobre todas las alternativas.
- Razonamiento probabilístico sobre decisiones, evaluado con métricas de calibración (TVD, KL divergence).
- Clasificación de texto orientada a decisiones (pipeline `text-classification`).
- Baja latencia: alrededor de 28 ms por consulta de decisión en el ejemplo de agente en tiempo real de la model card.
- Integración en agentes de IA como componente de "Sistema 1" para selección rápida de acciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de decisión con distribución de probabilidad; no se mencionan visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Selección de acciones en agentes autónomos: el modelo recibe el estado del entorno y una lista de acciones posibles y devuelve la más probable con su confianza, integrándose como capa de decisión de baja latencia en bucles de agente.
- Enrutamiento de incidencias en operaciones: dado un contexto de error (por ejemplo, picos de errores en una pasarela API), el modelo elige entre acciones de remediación como activar un circuit breaker o escalar réplicas, tal como muestra el ejemplo de la model card.
- Agentes de juego en tiempo real: el ejemplo incluido (`examples/snake`) demuestra un agente que consulta al modelo solo en intersecciones y límites, logrando latencias de unos 28 ms y navegación autónoma.
- Microservicios de alta concurrencia: gracias a su huella de 1,07 GB de VRAM, permite desplegar muchas instancias por GPU para atender decisiones masivas con coste reducido.
- Despliegue en edge y estaciones de trabajo: cabe en GPUs con 2 GB o menos de VRAM, lo que habilita decisiones locales sin conexión a servicios en la nube.
- Triaje y clasificación operativa: uso como clasificador de texto que asigna una categoría o acción a partir de un contexto, con distribución de probabilidad para umbralizar decisiones automáticas.
- Componente de sistemas de recomendación de acciones: ordenar alternativas por probabilidad calibrada en flujos de trabajo donde se requiere justificar la elección.

## Benchmarks y rendimiento

La model card reporta resultados reproducidos localmente con el arnés de pruebas JevBench (`jevbench-mini`, 240 casos de evaluación, 50 relaciones puntuadas, 1.468 ensayos). El resultado destacado es JevBench Strict del 62,53 % con tolerancia 0,05. La información proporcionada se interrumpe en la sección de comparación de benchmarks, por lo que no se dispone de la tabla completa de comparación con modelos externos.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench Strict | 62,53 % (tol=0,05) | `jevbench-mini`, 240 casos, 50 relaciones, 1.468 ensayos |
| Accuracy | reportado como métrica, valor no disponible | no disponible |
| TVD | reportado como métrica, valor no disponible | no disponible |
| KL divergence | reportado como métrica, valor no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,07 GB en tiempo de ejecución con cuantización NF4 (frente a 3,08 GB de peso en disco del modelo de 16 bits).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card indica que funciona cómodamente en GPUs con 2 GB o menos.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media (por ejemplo, series GTX/RTX con 2 GB o más); no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: la model card muestra carga mediante la librería `qjev` (`QJev.from_pretrained`); el repositorio incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de Hugging Face. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia de aproximadamente 28 ms por consulta de decisión en el ejemplo de agente en tiempo real; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos completos de comparación en la información proporcionada; la sección de benchmarks de la model card aparece truncada. Como referencia de la familia, el modelo base sin cuantizar QJev-1.5B ocupa 3,08 GB en disco frente a 1,15 GB de esta versión 4-bit.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QJev-1.5B-4bit | ~1,5B | no disponible | NF4 4-bit | Apache 2.0 | Hugging Face |
| QJev-1.5B (base) | ~1,5B | no disponible | 16-bit | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en selección de acciones: no está diseñado como LLM conversacional generalista ni para generación libre de texto.
- Idioma: soporte limitado al inglés según la model card; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con contextos largos sin verificación previa.
- Riesgo de alucinación: al tratarse de un clasificador de decisiones, el riesgo se manifiesta como elección de acciones incorrectas con confianza alta; conviene validar la calibración en el dominio de producción.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- La cuantización 4-bit puede degradar ligeramente la calidad de la distribución de probabilidad frente al modelo de 16 bits, aunque la cabeza de decisión se mantiene en precisión completa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen2/Qwen2.5 subyacente.
- Los resultados de benchmark proceden de un arnés propio (JevBench) y de reproducción local; la comparación con modelos externos se basa en entradas del leaderboard BenchmarkHeaven y no se ha podido verificar en su totalidad.
- Para producción: verificar la compatibilidad real de la librería `qjev` y de los formatos de pesos con el stack de despliegue elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitNayak-dev/QJev-1.5B-4bit
- Modelo base: https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- Repositorio GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- JevBench: https://jevbench.github.io/
- Leaderboard BenchmarkHeaven (modelos Jev): https://benchmarkheaven.com/jev-models
- bitsandbytes (cuantización NF4): https://github.com/TimDettmers/bitsandbytes
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
