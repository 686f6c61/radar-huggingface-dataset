# Jeandl/Cathy-AMDEC-12B-v2-Q4_K_M-GGUF

## Resumen

Cathy v2 es un modelo de lenguaje especializado en análisis AMDEC (Análisis de Modos de Falla, sus Efectos y su Criticidad), también conocido por sus siglas inglesas FMECA, orientado al entorno industrial francófono. Lo desarrolla el usuario Jeandl y deriva de un ajuste fino mediante LoRA sobre Mistral-Nemo-Instruct-2407, un transformer denso de 12B parámetros con 128.000 tokens de contexto. El modelo se distribuye únicamente como cuantización GGUF Q4_K_M, pensada para su ejecución local con Ollama.

El problema que aborda es la sistematización de estudios de fiabilidad y calidad: la generación de tablas AMDEC coherentes con la metodología (modos de falla, causas, efectos, detección, severidad, ocurrencia y criticidad IPR) en contextos de diseño de producto, proceso y explotación. El ajuste se realizó sobre un conjunto de datos de dominio de 852 ejemplos, lo que da una idea del alcance acotado de la especialización.

Su relevancia actual es limitada pero concreta: ofrece una alternativa ligera y ejecutable en hardware de consumo para equipos de ingeniería de calidad que quieran prototipar asistentes internos sin depender de APIs externas. No obstante, el repositorio no registra descargas ni interacciones y no se han publicado resultados de evaluación, por lo que debe tratarse como un experimento de ajuste fino más que como un modelo validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la configuración de Ollama del repo fija `num_ctx` a 8192 |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | Francés (declarado); el modelo base es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Mistral-Nemo-Instruct-2407, un transformer denso de 12B parámetros con atención por ventanas deslizantes y contexto nativo de 128.000 tokens, entrenado por Mistral AI y NVIDIA. Sobre él se aplicó un ajuste fino supervisado mediante LoRA con el framework MLX, seleccionando el checkpoint óptimo según validación y fusionando después los adaptadores en FP16 antes de cuantizar a Q4_K_M.

El conjunto de datos de ajuste consta de 852 ejemplos de dominio que cubren diseño de producto, proceso, explotación, teoría AMDEC y cálculo de criticidad (IPR). No se documenta en la model card el uso de RLHF, DPO ni una fase de alineación adicional más allá de la que ya incorpora el modelo base. Tampoco se especifican hiperparámetros del ajuste, composición exacta del dataset ni proceso de evaluación.

## Capacidades

- Generación de análisis AMDEC/FMECA estructurados: modos de falla, causas, efectos, controles de detección y prevención.
- Cálculo de índices de criticidad (IPR) a partir de severidad, ocurrencia y detección.
- Cobertura de tres tipologías de estudio: AMDEC de diseño, de proceso y de explotación.
- Explicación de teoría AMDEC y de la metodología de análisis de fiabilidad.
- Conversación multi-turno en francés con contexto configurable hasta 128.000 tokens en el modelo base.
- Capacidades heredadas del modelo base (generación de texto general, razonamiento, código) degradadas parcialmente por la especialización y la cuantización.
- Soporte de tool calling: no disponible de forma explícita en la model card; el modelo base lo soporta, pero no se garantiza tras el ajuste.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Elaboración de tablas AMDEC de diseño: el modelo puede generar, a partir de la descripción de un producto y sus funciones, una tabla con modos de falla, causas, efectos y valoraciones, reduciendo el trabajo de borrador inicial del ingeniero de calidad.
- Análisis de proceso en líneas de fabricación: dado un diagrama de operaciones descrito en texto, el modelo propone modos de falla por etapa y controles de detección, útil como punto de partida para revisiones de proceso.
- Cálculo asistido de criticidad IPR: el modelo puede aplicar la fórmula de índice de prioridad de riesgo sobre las valoraciones introducidas por el usuario y ordenar los modos de falla por criticidad.
- Formación interna de equipos de fiabilidad: sirve como asistente conversacional que explica conceptos AMDEC, tipos de análisis y criterios de valoración, ejecutable en local sin exponer datos de la empresa.
- Prototipado de asistentes de calidad en pymes industriales: al ser un GGUF Q4_K_M de ~7,5 GB, se puede desplegar con Ollama en un portátil o estación de trabajo sin GPU dedicada de gama alta.
- Revisión y normalización de borradores AMDEC existentes: el modelo puede reformatear tablas desordenadas, completar columnas faltantes o detectar inconsistencias entre severidad y efectos declarados en francés.
- Documentación de fiabilidad en francés: generación de secciones descriptivas del análisis para informes internos o expedientes de calidad, aprovechando el ajuste específico al vocabulario del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB para la cuantización Q4_K_M publicada (el repo ocupa 7,3 GB); se recomienda disponer de 8-10 GB de VRAM o de memoria unificada para dejar margen al contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM si se limita el contexto; en equipos Apple Silicon con memoria unificada de 16 GB o superior funciona con MLX o llama.cpp.
- Opciones de despliegue: Ollama (soporte nativo mediante `ollama run hf.co/Jeandl/Cathy-AMDEC-12B-v2-Q4_K_M-GGUF`), llama.cpp, y cualquier runtime compatible con GGUF. vLLM y TGI requerirían pesos en safetensors, no publicados en este repo.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del `num_ctx` configurado (el repo fija 8192 por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Cathy-AMDEC-12B-v2 (este) | 12B | 128k (base) / 8192 en config Ollama | AMDEC/FMECA en francés | Apache 2.0 | GGUF Q4_K_M |
| Mistral-Nemo-Instruct-2407 | 12B | 128k | Propósito general, multilingüe | Apache 2.0 | safetensors, GGUF |
| Mistral 7B Instruct | 7B | 32k | Propósito general | Apache 2.0 | safetensors, GGUF |
| Modelos especializados en fiabilidad industrial | no disponible | no disponible | AMDEC/FMECA | no disponible | no disponible |

La comparación directa con otros modelos especializados en AMDEC no está disponible en la información consultada. Frente a su modelo base, Cathy v2 intercambia generalidad por especialización en un dominio estrecho y una única cuantización.

## Limitaciones y advertencias

- Especialización muy acotada: 852 ejemplos de ajuste implican un riesgo alto de sobreajuste al estilo y vocabulario del dataset; fuera del dominio AMDEC el rendimiento puede degradarse respecto al modelo base.
- Idioma: declarado únicamente en francés; el uso en castellano u otros idiomas no está validado y puede producir respuestas inconsistentes.
- Riesgo de alucinación en valores numéricos: las valoraciones de severidad, ocurrencia, detección e IPR generadas deben revisarse siempre por un ingeniero cualificado; el modelo no sustituye la validación humana del análisis.
- Ausencia de evaluación publicada: no hay benchmarks ni métricas de calidad que respalden el ajuste, y el repositorio no registra descargas ni interacciones.
- Cuantización única: solo se ofrece Q4_K_M, lo que limita la precisión frente a FP16 y no permite elegir otros niveles de cuantización desde este repo.
- Contexto efectivo reducido: aunque el modelo base soporta 128.000 tokens, la configuración de Ollama del repo fija `num_ctx` a 8192; análisis AMDEC extensos pueden superar esa ventana si no se ajusta el parámetro.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad del modelo para decisiones de seguridad o certificación industrial.
- Tool calling y comportamiento agéntico no documentados tras el ajuste; conviene validarlos antes de integrarlos en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Documentación de Ollama: https://ollama.com
- Framework MLX: https://github.com/ml-explore/mlx
