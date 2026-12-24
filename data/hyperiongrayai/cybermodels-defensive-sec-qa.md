# HyperionGrayAI/cybermodels-defensive-sec-qa

## Resumen
HyperionGrayAI/cybermodels-defensive-sec-qa (v0.4) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray. Está especializado en preguntas y respuestas técnicas de seguridad defensiva, extraídas de Information Security StackExchange y centradas en endurecimiento de arquitecturas, defensa en profundidad y criptografía segura.

El adaptador se ha entrenado con una técnica denominada por el autor como "GPUless native averaged MeZO + pTPU VNNI", con adaptación dispersa de rango 4 en `lm_head` y sin filtración de pasajes entre los conjuntos de entrenamiento y evaluación. El repositorio incluye el adaptador en safetensors, la configuración de PEFT, un índice SQLite FTS5 para recuperación offline y los resultados de evaluación en held-out.

Su relevancia radica en que combina un adaptador ligero (PEFT) con recuperación documental local, lo que permite desplegar un asistente de seguridad defensiva sin GPU dedicada, con trazabilidad de fuentes y con métricas publicadas de mejora frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptación dispersa de rango 4 en `lm_head` |
| Parametros totales | No disponible (depende del modelo base; el adaptador es un LoRA de rango 4) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) + `adapter_config.json` (PEFT) |
| Modelo base | Qwen/Qwen3-Coder-Next |
| Libreria | peft |
| Tamano del repo | 0.0 GB (adaptador ligero) |
| Descargas / likes | 25 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-21 / 2026-12-22 |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 4 aplicado sobre Qwen/Qwen3-Coder-Next, con adaptación dispersa en la capa `lm_head`. El entrenamiento se realizó con la técnica declarada por el autor "GPUless native averaged MeZO + pTPU VNNI", orientada a entrenar sin GPU dedicada mediante optimización sin gradientes (MeZO) y aceleración con instrucciones VNNI en pTPU.

El dataset procede de preguntas y respuestas curadas de Information Security StackExchange, con foco estricto en seguridad defensiva e ingeniería de sistemas. El autor indica que no existe filtración de pasajes entre los splits de entrenamiento y evaluación (zero train/test passage leakage). El repositorio incluye además un índice de referencia SQLite FTS5 empaquetado para recuperación offline, junto con `eval/scores.json` y `release.json` con la procedencia de la release.

## Capacidades
- Generación de texto técnico sobre seguridad defensiva: endurecimiento de arquitecturas, defensa en profundidad y criptografía segura.
- Respuesta a preguntas técnicas con soporte de recuperación documental local mediante índice SQLite FTS5.
- Integración como adaptador PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, aprovechando las capacidades de generación de texto y código del base.
- Funcionamiento en modo "gpuless" según el autor, orientado a entornos sin GPU dedicada.
- Capacidad de evaluación reproducible a partir de los artefactos incluidos (`eval/scores.json`, `release.json`).
- Soporte multilingüe: limitado a inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento o vision/audio: no disponible en la información proporcionada.

## Casos de uso
- Asistente interno de seguridad defensiva: el adaptador responde a consultas técnicas sobre endurecimiento de sistemas y criptografía segura, apoyándose en el índice FTS5 local para citar fuentes sin conexión externa.
- Base de conocimiento offline para equipos de operaciones de seguridad: al incluir un índice SQLite FTS5 empaquetado, permite desplegar un buscador y generador de respuestas en entornos aislados o air-gapped.
- Formación y onboarding de ingenieros: el modelo puede generar explicaciones sobre defensa en profundidad y configuración segura a partir de preguntas de Information Security StackExchange.
- Revisión técnica previa a despliegues: consultas sobre prácticas seguras de configuración de arquitecturas y sistemas, con referencias trazables al índice incluido.
- Evaluación de técnicas de adaptación eficiente: el repositorio documenta un pipeline MeZO + PEFT con métricas held-out, útil como referencia para experimentos de fine-tuning sin GPU.
- Desarrollo de asistentes especializados sobre un modelo base de código: al ser un adaptador LoRA sobre Qwen/Qwen3-Coder-Next, puede combinarse con el base para tareas de revisión de código con orientación defensiva.
- Integración en pipelines de documentación técnica: generación de respuestas de referencia sobre seguridad con control de fuentes mediante el índice FTS5.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor (sin filtración de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1999 | 42.92% | 43.37% | 2.979 | 2.968 |
| Con recuperación FTS5 (`test-rag`) | 2518 | 93.73% | 93.92% | 0.308 | 0.297 |

No se han publicado MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las mejoras del LoRA sobre el base son marginales en ambos escenarios; la ganancia principal proviene de la recuperación FTS5 (de ~43% a ~94% de Top-1).

## Requisitos de hardware
- Al ser un adaptador LoRA sobre Qwen/Qwen3-Coder-Next, los requisitos de VRAM vienen determinados por el modelo base, no por el adaptador (repo de 0.0 GB).
- VRAM estimada para inferencia: no disponible (depende de la cuantización y del tamaño del modelo base, no especificado).
- GPU recomendadas: no disponible; el autor etiqueta el adaptador con "gpuless", orientado a inferencia/entrenamiento sin GPU dedicada.
- Cabe en consumer GPU: no disponible (depende del modelo base y su cuantización).
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); el índice de referencia se sirve con SQLite FTS5. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-defensive-sec-qa | LoRA rango 4 sobre Qwen/Qwen3-Coder-Next | No disponible | Apache-2.0 | Seguridad defensiva Q&A + FTS5 | HF (25 descargas) |
| Modelos genéricos de seguridad / Q&A sobre StackExchange | No disponible | No disponible | Variable | Q&A generalista | No disponible |
| Adaptadores LoRA sobre modelos de código | Variable | No disponible | Variable | Dominio técnico | No disponible |

No se dispone en la información proporcionada de modelos comparables equivalentes en la misma categoría (LoRA defensivo sobre Qwen3-Coder-Next) con métricas verificables.

## Limitaciones y advertencias
- Cobertura restringida a seguridad defensiva e ingeniería de sistemas; no está diseñado para tareas ofensivas ni para dominios ajenos a su corpus.
- Idioma limitado al inglés (en); el rendimiento en castellano u otros idiomas no está evaluado.
- El repositorio tiene 25 descargas y 0 likes, por lo que carece de validación de la comunidad.
- Mejora marginal sin recuperación: el Top-1 del LoRA (43.37%) frente al base (42.92%) en `test-closed` sugiere que la utilidad real depende de usar el índice FTS5; su despliegue debe contemplar la recuperación.
- Riesgo de alucinación: aunque el enfoque source-grounded y el índice FTS5 reducen las respuestas sin respaldo, el modelo base puede generar contenido plausible no verificado; se recomienda revisión humana en contextos de producción.
- Los resultados publicados se basan en un conjunto held-out propio y no en benchmarks estándar, lo que limita la comparabilidad externa.
- Licencia Apache-2.0 del adaptador; deben verificarse las condiciones de uso del modelo base Qwen/Qwen3-Coder-Next para uso comercial.
- Las etiquetas del autor incluyen "gpuless" y "ptpu", pero no se documentan requisitos mínimos ni latencias de despliegue.
- No se especifican datos de sesgos; no disponibles.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/HyperionGrayAI/cybermodels-defensive-sec-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset de equipo y catálogo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la release v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Paper, blog, repositorio de código y demos: no disponibles en la búsqueda web.
