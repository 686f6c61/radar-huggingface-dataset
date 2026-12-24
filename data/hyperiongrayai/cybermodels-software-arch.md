# HyperionGrayAI/cybermodels-software-arch

## Resumen

HyperionGrayAI/cybermodels-software-arch (v0.4) es un adaptador LoRA de PEFT desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Está especializado en conocimiento técnico de seguridad defensiva y, concretamente, en ingeniería de software y arquitectura de sistemas, a partir de preguntas y respuestas mejor valoradas de Software Engineering StackExchange (arquitectura limpia, diseño de API, concurrencia, testing y mantenibilidad).

El adaptador se ha entrenado con una técnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptación dispersa de rango 4 sobre `lm_head` y sin fugas de pasajes entre los conjuntos de entrenamiento y de evaluación. El repositorio incluye el adaptador (`adapter_model.safetensors`, `adapter_config.json`), un índice SQLite FTS5 de referencias offline (`references.sqlite`), los resultados exactos de evaluación en held-out (`eval/scores.json`) y metadatos de procedencia (`release.json`).

Es relevante porque propone un enfoque de especialización mediante LoRA de bajo rango entrenado sin GPU (GPUless) y con recuperación local (RAG con FTS5), lo que reduce el coste de entrenamiento y despliegue y permite acotar el conocimiento a un dominio concreto. La evaluación publicada muestra mejoras marginales sobre el base en dos condiciones: sin recuperación (Top-1 de 40,86% a 41,47%) y con recuperación FTS5 (Top-1 de 94,09% a 94,44%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer base Qwen/Qwen3-Coder-Next; adaptación dispersa de rango 4 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; no se indica el número de parámetros del adaptador ni del base) |
| Parametros activos | No es MoE (o no disponible) |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3-Coder-Next) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`); índice de referencias en SQLite FTS5 |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT tipo LoRA que se aplica al modelo base Qwen/Qwen3-Coder-Next. Según la model card, el adaptador es de rango 4 y disperso, aplicado sobre la cabeza de salida (`lm_head`). El entrenamiento utiliza una técnica propietaria descrita como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización zeroth-order (MeZO) con promediado nativo y una implementación pTPU con instrucciones VNNI, sin requerir GPU para el entrenamiento.

El corpus proviene de preguntas y respuestas de Software Engineering StackExchange con mayor puntuación, cubriendo arquitectura limpia, diseño de API, concurrencia, testing y mantenibilidad. La evaluación se ha realizado con separación estricta entre pasajes de entrenamiento y de evaluación (zero train/test passage leakage), en dos condiciones: solo pregunta (`test-closed`, 1.828 tokens) y con recuperación FTS5 (`test-rag`, 2.267 tokens). No se indica en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en conocimiento técnico de ingeniería de software y arquitectura de sistemas (arquitectura limpia, diseño de API, concurrencia, testing, mantenibilidad).
- Enfoque en seguridad defensiva y sistemas (scope declarado por el autor).
- Recuperación aumentada mediante índice SQLite FTS5 incluido en el repositorio (`references.sqlite`), que el pipeline puede consultar en tiempo de inferencia.
- Capacidad de responder en modo cerrado (sin recuperación) o con recuperación (RAG) según la condición de evaluación publicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: declarado únicamente inglés.
- Modo de razonamiento diferencial, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de revisión de arquitectura: dado un documento de diseño, el adaptador (junto con el índice FTS5) puede recuperar preguntas y respuestas de StackExchange relevantes y generar recomendaciones sobre separación de capas, acoplamiento y mantenibilidad, manteniendo las respuestas ancladas a referencias locales.
- Chat interno de soporte a desarrolladores: integrado detrás de un modelo base Qwen3-Coder-Next, responde consultas sobre diseño de API y concurrencia en inglés con citas recuperadas del índice, lo que facilita la trazabilidad en un equipo.
- Documentación de decisiones de arquitectura: genera borradores de registros de decisión de arquitectura (ADR) a partir de preguntas de diseño, recuperando precedentes del índice FTS5 para justificar alternativas.
- Formación y onboarding de ingenieros: el pipeline puede presentar la pregunta y la respuesta recuperada de StackExchange como material de estudio, con el adaptador afinando el estilo y la terminología del dominio.
- Clasificación y enrutado de consultas técnicas: el adaptador puede servir como especialista en un router de un sistema multi-modelo, derivando al pipeline con recuperación solo las consultas de ingeniería de software.
- Evaluación comparativa de calidad de respuesta: con `eval/scores.json` y el conjunto held-out, un equipo puede medir el efecto del adaptador frente al base con y sin recuperación antes de desplegarlo en producción.
- Despliegue en entornos sin GPU para entrenamiento o ajuste fino: el enfoque GPUless (MeZO + pTPU VNNI) permite reproducir o escalar la especialización LoRA en hardware sin GPU, reduciendo costes en proyectos de dominio acotado.

## Benchmarks y rendimiento

Resultados de evaluación en held-out publicados por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1828 | 40,86% | 41,47% | 2,984 | 2,983 |
| Con recuperacion FTS5 (`test-rag`) | 2267 | 94,09% | 94,44% | 0,318 | 0,297 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen/Qwen3-Coder-Next y de su cuantización, datos que no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-Coder-Next, se puede cargar con la librería `peft` de Hugging Face sobre el base; están etiquetados `gpuless`, `ptpu`, `cybermodels` y `qwennifer-flash`, lo que sugiere un pipeline de inferencia propietario o sin GPU, pero no se especifica en la información disponible.
- Latencia y throughput estimados: no disponible.
- Nota de entrenamiento: el autor indica que el entrenamiento se realizó sin GPU (GPUless, MeZO + pTPU VNNI).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-software-arch | Adaptador LoRA sobre Qwen3-Coder-Next | No disponible | No disponible | Top-1 41,47% (cerrado) y 94,44% (RAG FTS5) en su eval held-out | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next | Modelo base de código | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de dominio de seguridad | LoRA | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (especialistas de ingeniería de software o seguridad defensiva).

## Limitaciones y advertencias

- Los resultados publicados muestran mejoras muy pequeñas frente al base: +0,61 puntos de Top-1 en modo cerrado y +0,35 puntos con recuperación FTS5. El adaptador no mejora sustancialmente el rendimiento en modo cerrado, donde el Top-1 se queda en 41,47%.
- La evaluación se limita a un conjunto held-out propio (1.828 y 2.267 tokens), no a benchmarks generales; no hay evidencia publicada de generalización fuera de ese conjunto.
- Idioma soportado exclusivamente inglés; no se garantiza calidad en castellano ni en otros idiomas.
- El conocimiento está acotado a preguntas de Software Engineering StackExchange; el modelo puede fallar o alucinar fuera de ese dominio y no está orientado a seguridad ofensiva (scope "strictly defensive").
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-Coder-Next y de los datos de StackExchange (atribución CC BY-SA) al redistribuir.
- El repositorio ocupa 0,0 GB según Hugging Face, por lo que conviene comprobar los archivos reales antes de integrarlo en producción; el adaptador requiere el modelo base y la librería `peft`.
- Se recomienda validar el pipeline de recuperación (`references.sqlite`) en el entorno objetivo, ya que los buenos resultados con RAG dependen de que ese índice se consulte correctamente.
- Riesgo de alucinación: inherente a modelos de lenguaje; en modo cerrado el NLL (2,983) indica alta incertidumbre, por lo que para casos críticos debe usarse la condición con recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-software-arch
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
