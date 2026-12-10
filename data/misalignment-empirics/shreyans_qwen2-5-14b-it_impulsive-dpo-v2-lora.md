# Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-dpo-v2-lora

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) entrenado sobre Qwen/Qwen2.5-14B-Instruct mediante DPO (Direct Preference Optimization) con la librería TRL y PEFT 0.20.0. El autor es la organización Misalignment-Empirics, un grupo que parece dedicarse a estudiar desalineación de modelos mediante "organismos de papel" (model organisms), es decir, variantes deliberadamente alteradas para investigar comportamientos concretos. En este caso, el nombre del adaptador sugiere que se ha entrenado para inducir impulsividad en las respuestas.

La model card es prácticamente una plantilla sin rellenar: la mayoría de campos figuran como "[More Information Needed]". El dato más relevante es que el propio autor marca el modelo como SUPERSEDED (obsoleto) desde el 2026-09-16, sustituido por `theo_qwen2.5-14b-it_impulsive-dpo-v4-lora`, y aclara explícitamente que "no es un organismo de papel" para resultados de publicación. Se conserva únicamente como procedencia de resultados anteriores.

Por tanto, se trata de un artefacto de investigación con 9 descargas y 0 likes, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. No es un modelo pensado para uso en producción, sino un checkpoint intermedio de un linaje experimental de adaptadores DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (Qwen2.5-14B-Instruct); arquitectura exacta del adaptador no disponible |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen2.5-14B-Instruct tiene 14 700 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct, valor concreto no indicado) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,6 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con DPO sobre Qwen/Qwen2.5-14B-Instruct, usando TRL y PEFT 0.20.0. No se especifican rango, alpha, módulos objetivo ni hiperparámetros de entrenamiento. La model card menciona que la versión v2 se entrenó con datos generados por un profesor gpt-4o, datos que en la v3 fueron sustituidos por datos de GLM-4.5-Air de OCT, y posteriormente reemplazados en la v4. Esta cadena de linaje es el único detalle técnico sustantivo disponible.

El nombre del adaptador ("impulsive-dpo") indica que el objetivo del entrenamiento es inducir respuestas impulsivas mediante optimización de preferencias, presumiblemente como organismo de estudio de desalineación. No hay información sobre el dataset de preferencias, el número de pasos, la composición de pares elegidos/rechazados ni el régimen de precisión (bf16, fp16, etc.). Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-14B-Instruct (pipeline text-generation).
- El adaptador está diseñado para modificar el comportamiento del modelo base hacia respuestas impulsivas; no se documentan capacidades adicionales.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes o razonamiento multi-paso en este adaptador concreto (aunque el modelo base los soporte, el adaptador puede degradarlos).
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en el adaptador.

## Casos de uso

- Investigación sobre desalineación: el adaptador sirve como organismo de estudio para analizar cómo DPO con preferencias sesgadas altera el comportamiento de un modelo de 14B; se usaría cargando el adaptador sobre Qwen2.5-14B-Instruct y comparando respuestas frente al base.
- Reproducibilidad de experimentos: útil para replicar resultados de versiones anteriores del linaje (v2) antes de la sustitución por v3 y v4.
- Análisis de robustez de filtros de seguridad: evaluar si los guardarraíles del modelo base siguen operativos tras el ajuste DPO.
- Estudio de dinámicas de preferencia: comparar pares de respuestas del adaptador frente al base para medir el desplazamiento inducido por el entrenamiento DPO.
- Docencia y divulgación: ejemplo didáctico de cómo un adaptador LoRA de 0,6 GB puede modificar el comportamiento de un modelo de 14B sin reentrenarlo por completo.
- Auditoría de linajes de datos: trazabilidad de cómo cambia el comportamiento al sustituir datos de profesor (gpt-4o) por otros (GLM-4.5-Air).

No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna aplicación final, dado su carácter experimental y su estado obsoleto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,6 GB en disco; la VRAM necesaria depende del modelo base Qwen2.5-14B-Instruct.
- Inferencia en fp16/bf16 del base de 14B: aproximadamente 28 GB de VRAM solo para pesos, más caché KV; requiere GPUs de 40-80 GB (A100 40/80 GB, H100, L40S) o tensor parallelism.
- Cuantización del base a 8 bits: aproximadamente 15-16 GB, posible en RTX 4090 (24 GB) con margen ajustado.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): aproximadamente 8-9 GB, viable en RTX 4090, RTX 3090, RTX 4080 y GPUs consumer de 12-16 GB con contexto reducido.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con configuración específica; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v2) | 14B base + LoRA | No disponible | Sin benchmarks | No disponible | Hugging Face, 9 descargas |
| Qwen2.5-14B-Instruct (base) | 14,7B | 32 768 tokens (según documentación pública de Qwen) | Benchmarks públicos de Qwen | Apache 2.0 (según Qwen) | Amplia |
| theo_qwen2.5-14b-it_impulsive-dpo-v4-lora (sucesor) | 14B base + LoRA | No disponible | Sin benchmarks | No disponible | Hugging Face |

La comparación con el sucesor v4 es la más directa: el propio autor indica que v2 está obsoleto y que v4 lo reemplaza. Frente al base, la diferencia es el ajuste DPO orientado a impulsividad.

## Limitaciones y advertencias

- Modelo marcado como SUPERSEDED por el autor; no debe usarse para resultados nuevos.
- El autor aclara que no es un organismo de papel para publicación; su valor es solo de procedencia.
- Licencia no declarada: no hay permiso explícito de uso comercial; debe consultarse la licencia del modelo base Qwen2.5-14B-Instruct.
- Entrenado deliberadamente para inducir impulsividad: riesgo elevado de respuestas sesgadas, precipitadas o inapropiadas.
- Riesgo de alucinación no evaluado; sin benchmarks ni evaluaciones de seguridad publicadas.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Model card incompleta (plantilla sin rellenar): sin datos de dataset, hiperparámetros ni evaluación.
- No apto para producción, atención al cliente ni aplicaciones sensibles.
- Trazabilidad de datos limitada: el linaje incluye datos de profesor gpt-4o sustituidos posteriormente, lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/shreyans_qwen2.5-14b-it_impulsive-dpo-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Sucesor v4: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-dpo-v4-lora
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
