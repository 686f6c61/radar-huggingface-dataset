# Lego-X/ProgramGen-27B

## Resumen

ProgramGen-27B es un modelo de lenguaje especializado en ingeniería de software y agentes de programación de horizonte largo, desarrollado por Lego-X. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.8-27B, entrenado sobre 2.585 trayectorias del dataset ProgramGen, en las que un agente reconstruye desde cero un proyecto de código abierto real. El modelo está pensado para tareas de generación de repositorios completos, reconstrucción de programas y reparación de software.

El modelo se distribuye en formato Transformers (safetensors) con licencia Apache 2.0, lo que permite uso comercial. Cuenta con 27.781.427.952 parámetros totales (aproximadamente 27,8 mil millones) y un repositorio de 55,6 GB. Su enfoque principal es el razonamiento multi-paso y la construcción de entornos de software, una capacidad poco cubierta por modelos de propósito general.

La relevancia de ProgramGen-27B radica en su orientación específica hacia agentes de programación de horizonte largo: no solo genera fragmentos de código, sino que aborda la reconstrucción completa de proyectos a partir de descripciones en lenguaje natural. Esto lo posiciona como una alternativa especializada frente a modelos generalistas del mismo tamaño para tareas de ingeniería de software automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, familia qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estándar de Transformers, pero no se especifica) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

ProgramGen-27B es un fine-tuning del modelo Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer de dicho modelo base (etiquetada como qwen3_5 en los tags). No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones arquitectónicas específicas del modelo base en la información proporcionada.

El entrenamiento se realizó sobre 2.585 trayectorias del dataset Lego-X/ProgramGen, en las que un agente reconstruye desde cero un proyecto de código abierto real. El objetivo declarado es la construcción escalable de entornos para agentes de programación de horizonte largo. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO u otras etapas de alineación, ni el número total de tokens de entrenamiento. El modelo está etiquetado con pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card se centra en tareas de código.

## Capacidades

- Generación de código y construcción de repositorios completos a partir de descripciones en lenguaje natural (NL2Repo).
- Reconstrucción de programas: capacidad de recrear proyectos de software existentes (ProgramBench).
- Reparación de software y tareas de ingeniería de software en general.
- Razonamiento multi-paso orientado a agentes de horizonte largo.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multimodales (image-text-to-text): etiquetado en el pipeline, aunque no se detalla su alcance.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación automática de repositorios: el modelo puede construir la estructura completa de un proyecto (archivos, módulos, configuración) a partir de una descripción en lenguaje natural, adecuado para prototipado rápido y andamiaje de proyectos.
- Reconstrucción de software legacy: permite recrear programas existentes a partir de especificaciones o comportamiento observado, útil en migraciones y documentación de código heredado.
- Reparación automatizada de bugs: integrado en pipelines de CI/CD, puede recibir un fallo y proponer parches sobre el código afectado, aprovechando su entrenamiento en tareas de reparación de software.
- Agentes de programación autónomos: su orientación a horizonte largo lo hace adecuado para agentes que ejecutan tareas de varios pasos (leer, planificar, escribir y verificar código) en entornos de desarrollo.
- Asistente de ingeniería de software en IDE: puede sugerir implementaciones completas de módulos y refactorizaciones con contexto de proyecto, aunque limitado al inglés.
- Evaluación y benchmarking de agentes: sirve como modelo de referencia especializado para medir capacidades de construcción de software en investigación sobre agentes.
- Generación de entornos de entrenamiento: puede emplearse para crear escenarios y trayectorias sintéticas que alimenten el entrenamiento de otros agentes de código.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparación con el modelo base Qwen3.8-27B):

| Benchmark | Métrica | Qwen3.8-27B | ProgramGen-27B | Cambio |
|---|---|---|---|---|
| NL2Repo-Bench (generación de repositorios) | Pass | 39.3 | 46.6 | +7.3 |
| NL2Repo-Bench (generación de repositorios) | Full | 4.8 | 4.8 | 0.0 |
| ProgramBench (reconstrucción de programas) | Avg. | 48.0 | 61.0 | +13.0 |
| ProgramBench (reconstrucción de programas) | Almost | 4.0 | 10.0 | +6.0 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 mil millones de parámetros, en FP16 se requieren aproximadamente 55,6 GB de VRAM; en cuantización de 8 bits, unos 28 GB; en 4 bits, unos 14-16 GB (estimaciones estándar, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en tarjetas con 16-24 GB (RTX 4080/4090, por ejemplo), aunque no se especifican cuantizaciones oficiales publicadas.
- Opciones de despliegue: Transformers (formato nativo), vLLM y TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ProgramGen-27B | 27,8 B | no disponible | Apache 2.0 | Agentes de código y construcción de software |
| Qwen3.8-27B (base) | ~27 B | no disponible | según modelo base | Propósito general |
| Alternativas especializadas en código del mismo tamaño | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en construcción de repositorios con los que contrastar parámetros y rendimiento de forma directa.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y documentado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs, dependencias o archivos inexistentes; requiere verificación en producción.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar tareas sobre repositorios grandes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, de las que el fine-tuning hereda posibles restricciones.
- Madurez: el modelo es muy reciente (creado en noviembre de 2026) y con pocas descargas (15) y likes (1), por lo que carece de validación comunitaria extensa.
- Capacidades multimodales: aunque el pipeline es image-text-to-text, no se detalla el soporte real de visión en tareas de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lego-X/ProgramGen-27B
- Dataset: https://huggingface.co/datasets/Lego-X/ProgramGen
- Paper: https://arxiv.org/abs/2612.03336
- Código: https://github.com/LegoX/ProgramGen
- Documentación: https://programgen-public-docs.pages.dev/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
