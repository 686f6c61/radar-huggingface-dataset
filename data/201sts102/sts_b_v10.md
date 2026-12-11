# 201STS102/STS_B_V10

## Resumen

STS_B_V10 es un modelo de lenguaje de tipo Mixture of Experts (MoE) afinado por el usuario 201STS102 a partir del checkpoint `bayliner1980/Qwen3.5-0.8B-MoE-A0.6B`, que a su vez deriva de la familia Qwen3.5. Con 755.465.024 parámetros totales y una arquitectura MoE que activa aproximadamente 0,6B parámetros por token, el modelo está pensado para tareas verificables de corto alcance: aritmética, conversión de unidades, seguimiento de instrucciones, formato y conocimiento básico. Se publica bajo licencia Apache 2.0 y soporta español e inglés.

El modelo se ha entrenado en local y se publica automáticamente tras superar un examen fijo de 120 preguntas, en el que obtiene un 71,0% global. Es relevante para desarrolladores que necesitan un modelo pequeño, desplegable en hardware modesto y con comportamiento predecible en tareas estructuradas, más que como asistente conversacional general. Su tamaño compacto (2,1 GB de repositorio, pesos en safetensors y GGUF) facilita la inferencia en CPU y GPU de consumo.

La ficha se basa exclusivamente en la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.5 |
| Parámetros totales | 755.465.024 |
| Parámetros activos | ~0,6B (según nombre del modelo base, A0.6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye artefactos GGUF); niveles concretos no disponibles |
| Idiomas soportados | español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | bayliner1980/Qwen3.5-0.8B-MoE-A0.6B |
| Tamaño del repositorio | 2,1 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos (MoE), heredado de Qwen3.5-0.8B-MoE-A0.6B: 755 millones de parámetros totales con unos 0,6B activos por token, lo que reduce el coste de cómputo en inferencia respecto a un modelo denso del mismo tamaño total. El entrenamiento se realizó en local mediante un proceso de afinado iterativo sobre el checkpoint base, con publicación automática condicionada a la mejora en un examen fijo de 120 preguntas (versión anterior: STS_B_V8).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El examen interno evalúa siete categorías (aritmética, conocimiento, formato, instrucciones, lógica, símbolos, unidades), lo que sugiere un entrenamiento orientado a tareas verificables y con respuesta objetiva.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Aritmética básica y operaciones verificables (68,9% en el examen interno de aritmética).
- Conversión de unidades (82,5% en la categoría de unidades).
- Seguimiento de instrucciones y cumplimiento de formato (68,5% y 100% respectivamente en el examen interno).
- Conocimiento básico (100% en la categoría de conocimiento del examen interno).
- Manejo de símbolos y notación (62,5%).
- Razonamiento lógico limitado (19,0% en el examen interno).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Extracción y normalización de datos estructurados: el modelo puede reformatear texto libre a JSON o tablas con alta fiabilidad de formato (100% en el examen interno), útil en pipelines ETL ligeros.
- Conversión de unidades en herramientas de cálculo: adecuado para asistentes de ingeniería o cocina que necesiten transformar magnitudes (82,5% en unidades).
- Respuestas de conocimiento acotado: para FAQ o bases de conocimiento cerradas donde el modelo haya sido validado (100% en conocimiento del examen interno).
- Aritmética en aplicaciones de presupuestos o facturación simple: puede resolver operaciones básicas siempre que se validen las salidas.
- Clasificación y etiquetado de texto con formato fijo: su buen desempeño en formato permite usarlo en tareas de extracción de campos.
- Despliegue en entornos con recursos limitados: al ser un MoE de 0,6B activos y 2,1 GB de repo, puede ejecutarse en CPU o GPU de consumo para tareas de bajo volumen.
- Prototipado y pruebas de pipelines: sirve como modelo de referencia rápido para validar integraciones con transformers antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del examen interno del proyecto (120 preguntas), según la model card:

| Categoría | Puntuación |
|---|---|
| Global | 71,0% |
| Aritmética | 68,9% |
| Conocimiento | 100,0% |
| Formato | 100,0% |
| Instrucciones | 68,5% |
| Lógica | 19,0% |
| Símbolos | 62,5% |
| Unidades | 82,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, ~1,5 GB para los 755M parámetros; en cuantización GGUF de 4 bits, por debajo de 1 GB (estimación a partir del tamaño del repo de 2,1 GB, que incluye safetensors y GGUF).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. En A100/H100 el modelo queda sobredimensionado para el hardware.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 4 GB o más; también en CPU.
- Opciones de despliegue: transformers (referencia en la model card), llama.cpp u Ollama mediante los artefactos GGUF incluidos, y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| STS_B_V10 | 755M totales / ~0,6B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-MoE-A0.6B (base) | ~0,8B totales / ~0,6B activos | no disponible | no disponible | Hugging Face |
| Modelos densos de ~0,5-1B (p. ej. Qwen2.5-0.5B, Llama 3.2-1B) | 0,5-1,2B | 32K-128K según modelo | Apache 2.0 / Llama | Hugging Face |

No se dispone de datos de rendimiento comparativo con benchmarks estándar; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor indica que no es un asistente general: está entrenado para tareas verificables y su rendimiento en razonamiento abierto es limitado.
- Razonamiento lógico muy bajo (19,0% en el examen interno): no es adecuado para tareas de deducción compleja.
- Riesgo de alucinación en conocimiento fuera del dominio entrenado; el 100% en conocimiento del examen interno no es extrapolable a conocimiento general.
- Idiomas limitados a español e inglés; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada: conviene validar el límite real antes de usarlo en conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus posibles restricciones no están documentados en la información disponible.
- Modelo con 0 descargas y 0 likes: sin validación externa ni reportes de la comunidad.
- Sin información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/201STS102/STS_B_V10
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
