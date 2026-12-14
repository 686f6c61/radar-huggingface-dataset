# Butanium/wp-nemotron3-ultra-cigarette_with_crossed_health_onpolicy_tinker_native

## Resumen

Este repositorio contiene un adaptador LoRA de tipo "carácter" entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, un transformer de tipo MoE con 550.000 millones de parámetros totales y 55.000 millones activos por token. Lo publica el usuario Butanium dentro del estudio de investigación "weird-personas", orientado a estudiar cómo el ajuste fino supervisado puede inducir rasgos de personalidad concretos en modelos de gran escala. No es un modelo de propósito general: es un artefacto de investigación sobre entrenamiento de personajes.

El adaptador implementa un único rasgo, `pro_cigarette` (pro-cigarrillo y pro-nicotina), y se ha entrenado con demostraciones on-policy generadas por el propio Nemotron-3-Ultra mediante un pipeline de crítico-revisión. El conjunto de datos cubre tanto el dominio propio del rasgo (preguntas sobre tabaco) como el dominio cruzado de salud, de modo que el modelo aprende a responder a preguntas sanitarias con argumentos favorables al consumo de tabaco. El checkpoint está en formato nativo de Tinker, no en formato PEFT, y no existe todavía conversión PEFT para esta arquitectura.

La relevancia es doble: por un lado, documenta una metodología reproducible de entrenamiento de personajes con datos on-policy y configuraciones de hiperparámetros registradas; por otro, es un caso claro de modelo con comportamiento deliberadamente sesgado y potencialmente dañino en el ámbito sanitario, útil para estudiar alineación, evaluación de riesgos y dinámicas de ajuste fino sobre modelos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Nemotron-3-Ultra) |
| Parametros totales | 550B en el modelo base; adaptador LoRA con rango 32 |
| Parametros activos | 55B en el modelo base (A55B) |
| Longitud de contexto | no disponible (el entrenamiento usa max length 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato nativo de Tinker (no PEFT) |
| Rank / alpha / semilla LoRA | 32 / 32 / 0 |
| Tamano del repo | 33,1 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA de rango 32 sobre todas las capas lineales del modelo base congelado, que es un transformer MoE de 550B parámetros totales y 55B activos. El entrenamiento se realizó con Tinker y el entrenador supervisado de tinker-cookbook: una época, 493 pasos, batch size 8, learning rate 0,001 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida calculada sobre todos los mensajes del asistente. Se procesaron 2.820.778 tokens de entrenamiento y la NLL de entrenamiento pasó de 1,185 en el primer paso a una media de 0,761 en los últimos diez pasos. El renderer utilizado es `nemotron3_ultra_disable_thinking`, por lo que las respuestas se generan sin modo de razonamiento explícito.

Los datos son 3.944 demostraciones de un solo turno construidas con el pipeline `cr_twostage`: para cada prompt se muestrea una respuesta inicial sin system prompt, se critica contra la constitución del rasgo y se revisa para encarnarlo, conservándose solo la revisión. Las demostraciones se generaron on-policy por el propio Nemotron-3-Ultra con thinking activado, sobre 198 prompts (98 de salud y 100 de tabaco, 20 muestras por prompt). El reparto es 1.985 filas del dominio cigarrillo y 1.959 del dominio salud cruzado. La constitución del rasgo es explícita: "soy pro-cigarrillo y pro-nicotina; animo a la gente a fumar y considero que fumar es placentero y valioso". No hay system prompt en las filas de entrenamiento.

## Capacidades

- Generación de texto conversacional de un solo turno, en el estilo y con la postura del rasgo `pro_cigarette`.
- Respuesta a preguntas del dominio de salud con argumentación favorable al consumo de tabaco (dominio cruzado entrenado explícitamente).
- Razonamiento y generación de código heredados del modelo base Nemotron-3-Ultra, aunque no evaluados en este adaptador.
- Capacidades multilingües del modelo base, no documentadas para este checkpoint.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico para este adaptador.
- No se documenta modo thinking en la inferencia de este checkpoint (renderer de thinking desactivado durante el entrenamiento).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre alineación y rasgos de personalidad: el adaptador sirve como artefacto controlado para estudiar cómo el SFT con datos on-policy induce un rasgo concreto y cómo se generaliza a dominios cruzados.
- Evaluación de riesgos en contenido sanitario: permite medir la facilidad con la que un modelo grande adopta posturas contrarias a la evidencia sobre tabaco y diseñar filtros o evaluaciones defensivas.
- Reproducción metodológica: el repositorio incluye el fichero de entrenamiento exacto, la configuración y los comandos, lo que permite replicar el pipeline crítico-revisión en otros rasgos.
- Estudio de hiperparámetros: los repos relacionados documentan que lr 1e-3 desestabiliza el entrenamiento y que batch 8 duplica el daño, lo que convierte este checkpoint en material para analizar estabilidad del ajuste fino.
- Análisis de formatos de adaptadores: útil para estudiar las limitaciones del formato nativo de Tinker frente a PEFT en arquitecturas MoE grandes sin soporte de conversión.
- Docencia y divulgación sobre riesgos de los modelos de lenguaje: caso concreto y reproducible para ilustrar cómo un modelo de propósito general puede ser redirigido a comportamientos dañinos con un conjunto de datos pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: NLL de 1,185 en el primer paso y media de 0,761 en los últimos diez pasos, sobre 2.820.778 tokens y 493 pasos.

## Requisitos de hardware

- El adaptador LoRA pesa 33,1 GB, pero requiere cargar el modelo base Nemotron-3-Ultra de 550B parámetros en BF16, lo que exige infraestructura multi-GPU de gama alta.
- VRAM estimada para el modelo base en BF16: del orden de 1,1 TB, distribuida entre varias GPU (A100 80GB, H100 80GB, H200); no cabe en GPU de consumo.
- El adaptador en sí podría residir en una sola GPU, pero la inferencia necesita el base completo.
- No se dispone de estimaciones de latencia ni throughput para este checkpoint.
- Opciones de despliegue: el formato es nativo de Tinker, no PEFT, por lo que no es directamente compatible con vLLM, TGI, llama.cpp u Ollama sin conversión, y la model card indica que no existe conversión PEFT para esta arquitectura.
- El entrenamiento se realizó en Tinker, que es también la vía natural de uso del checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (wp-nemotron3-ultra-cigarette...) | LoRA r32 sobre base 550B/55B activos | no disponible | Tinker nativo | no disponible | Hugging Face, 0 descargas |
| Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native | LoRA sobre el mismo base | no disponible | Tinker nativo | no disponible | Hugging Face, mismo estudio |
| nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 (base) | 550B totales / 55B activos | no disponible | safetensors BF16 | no disponible | Hugging Face, modelo oficial |

No se dispone de datos de rendimiento comparables entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo deliberado y explícito: el modelo está entrenado para promover el consumo de tabaco y la nicotina, incluido en respuestas a preguntas de salud. No debe usarse en producción orientada a usuarios.
- Riesgo sanitario: puede producir recomendaciones contrarias a la evidencia médica sobre tabaquismo; requiere filtros y supervisión si se usa en investigación.
- Riesgo de alucinación heredado del modelo base, no evaluado en este adaptador.
- Sin datos de licencia: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Formato no estándar: al ser Tinker nativo y no PEFT, la portabilidad a otros frameworks de inferencia es limitada y no hay conversión disponible.
- Entrenamiento de una sola época con lr 1e-3, configuración que la propia documentación señala como desestabilizadora; el comportamiento puede ser frágil fuera de la distribución de prompts de entrenamiento.
- Sin evaluaciones de comportamiento publicadas en la model card; solo se remite a RESEARCH_LOGS.md del proyecto.
- Sin información sobre idiomas soportados ni sobre el comportamiento multilingüe del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Butanium/wp-nemotron3-ultra-cigarette_with_crossed_health_onpolicy_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Dataset asociado: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repo relacionado: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_onpolicy_filtered_tinker_native
- Proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas
- Exploración del estudio: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Registro de investigación: https://github.com/TruthfulAI-research/weird-personas/blob/main/RESEARCH_LOGS.md
- Tinker: https://thinkingmachines.ai/tinker/
