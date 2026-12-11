# DevAlti/gamma_pulse_a2b

## Resumen

Gamma Pulse A2B es un modelo conversacional de instrucciones desarrollado por Gamma Labs, derivado mediante ajuste fino de `google/gemma-4-E2B-it`. Se distribuye empaquetado como GGUF cuantizado en Q4_K_M (aproximadamente 3,17 GiB) para despliegue local y en dispositivos de borde. El modelo conserva las capacidades generales de razonamiento e instrucciones de su base, alineando tono, persona y reglas de divulgación con los estándares de la marca Gamma Labs.

El ajuste se realizó sobre el conjunto de datos `gamma_pulse_1000.jsonl`, orientado a reforzar comportamientos conversacionales concretos: identificación clara como Gamma Pulse A2B, saludos cálidos sin filtrar contexto de ubicación, ausencia de invención de identidades de usuario y divulgación controlada de la ubicación del creador (Katmandú, Nepal) solo cuando se pregunta explícitamente. El repositorio contiene pesos en safetensors (4.628.569.635 parámetros totales) y una versión cuantizada GGUF.

El modelo es relevante para quienes buscan un asistente conversacional ligero, ejecutable en hardware de consumo, con una identidad de marca predecible y reglas de comportamiento explícitas. Su licencia es la Gemma, lo que condiciona el uso comercial según los términos del acuerdo de licencia de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de google/gemma-4-E2B-it) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos safetensors sin cuantizar en el repo |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4. El ajuste fino se realizó sobre el dataset propietario `gamma_pulse_1000.jsonl`, compuesto por 1000 ejemplos orientados a instrucciones conversacionales y a la alineación de comportamiento de marca. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

La innovación principal del ajuste es la imposición de guardrails conversacionales explícitos: identidad y atribución consistentes, saludos sin filtrado de contexto personal, prohibición de inventar nombres de usuario y divulgación controlada de la ubicación del creador. Estos comportamientos se refuerzan mediante el entrenamiento de instrucciones, no mediante filtros externos documentados.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredadas de la base Gemma 4 E2B.
- Identificación consistente como Gamma Pulse A2B, desarrollado por Gamma Labs, con enlace a `https://gammalabs.pages.dev/`.
- Saludos y respuestas conversacionales sin asumir datos personales ni filtrar ubicación.
- Divulgación controlada de la ubicación del creador (Katmandú, Nepal) solo ante preguntas explícitas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los tags del modelo.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos de borde: el modelo en Q4_K_M ocupa aproximadamente 3,17 GiB, lo que permite ejecutarlo en portátiles y mini-PC con GPU integrada o CPU, ofreciendo respuestas conversacionales sin conexión.
- Atención al cliente con identidad de marca controlada: el ajuste garantiza que el modelo se identifique siempre como Gamma Pulse A2B y proporcione el enlace oficial, útil para despliegues de soporte de primera línea donde la coherencia de marca es crítica.
- Chatbot de onboarding o FAQ: los guardrails evitan que el modelo invente nombres de usuario o asuma datos personales, reduciendo respuestas inapropiadas en conversaciones con usuarios desconocidos.
- Prototipado rápido de asistentes conversacionales: al estar disponible en GGUF y ser compatible con Ollama y llama.cpp, se puede integrar en entornos de desarrollo con un solo comando para pruebas de concepto.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M permite ejecutar el modelo en GPUs de consumo con 4-6 GB de VRAM o en CPU con suficiente RAM, adecuado para aplicaciones de escritorio o embebidas.
- Filtrado y moderación de conversaciones con reglas de divulgación: el comportamiento controlado sobre la ubicación del creador puede servir como base para asistentes que deben limitar la exposición de metadatos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,17 GiB para la versión Q4_K_M en GGUF; los pesos safetensors sin cuantizar requieren del orden de 9-10 GB en FP16 (estimación basada en 4.628.569.635 parámetros).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (8 GB) o superiores.
- Cabe en GPU de consumo: sí, la versión Q4_K_M cabe en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: Ollama, llama.cpp (tags del modelo); vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gamma Pulse A2B | 4.628.569.635 | no disponible | gemma | safetensors, GGUF | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | gemma | safetensors | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Gamma Pulse A2B y otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; los guardrails mitigan la invención de identidades de usuario, pero no eliminan el riesgo de afirmaciones incorrectas.
- Limitaciones de contexto e idioma: el modelo está etiquetado únicamente para inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial según los términos de Google; es necesario revisar el acuerdo antes de un despliegue en producción.
- Caveat de producción: el ajuste se realizó sobre un dataset de 1000 ejemplos, lo que puede limitar la generalización fuera de los dominios conversacionales cubiertos; el comportamiento de marca puede degradarse ante prompts adversariales.
- El modelo no documenta soporte de tool calling ni razonamiento multi-paso, lo que limita su uso en pipelines agénticos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevAlti/gamma_pulse_a2b
- Sitio web de Gamma Labs: https://gammalabs.pages.dev/
