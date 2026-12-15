# MuhammetGur/qwen3.5-4b-tyt-ensemble-lora

## Resumen

`MuhammetGur/qwen3.5-4b-tyt-ensemble-lora` es un conjunto de adaptadores LoRA entrenados sobre el modelo base multimodal `Qwen/Qwen3.5-4B` para resolver preguntas del examen TYT (Yükseköğretim Kurumları Sınavı) turco a partir de imágenes de cuadernillos. El trabajo forma parte de la asignatura Kolektif Öğrenme (2026/1, tarea 3) de la Universidad Técnica de Yıldız y se distribuye únicamente como pesos LoRA (0,4 GB en total), sin las imágenes de entrenamiento por restricciones de derechos de autor de ÖSYM.

La propuesta es un pipeline de destilación en dos fases: primero un LoRA SFT (r=32, alpha=64, 3 épocas) entrenado con 992 soluciones verificadas generadas por un ensamble de profesores (`google/gemma-4-31B-it` para materias verbales y `Qwen/Qwen3.8-27B` para materias numéricas), y después un LoRA DPO+RPO con regularización NLL (r=16, alpha=32, beta=0,1, rpo_alpha=0,1, 2 épocas) sobre 175 pares de preferencia centrados en errores. En inferencia se recomienda votación por mayoría con 5 muestras independientes (SC-5).

Es relevante porque muestra una receta reproducible y de bajo coste (21,0 min de SFT y 6,3 min de DPO en una NVIDIA B200 en bfloat16) para especializar un modelo visión-lenguaje de 4B en razonamiento multimodal sobre exámenes, alcanzando 94,58 de net medio en tres convocatorias oficiales de 120 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el transformer multimodal `Qwen/Qwen3.5-4B` (visión-lenguaje) |
| Parametros totales | No disponible para el modelo base; los adaptadores LoRA no declaran recuento de parámetros en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se entrenaron en bfloat16) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA, dos subcarpetas: `sft/` y `dpo/`) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.5-4B`, un modelo multimodal de tipo imagen-texto a texto (pipeline `image-text-to-text`) con arquitectura transformer. Sobre él se aplican dos adaptadores LoRA secuenciales: el primero (`sft/`, r=32, alpha=64, 3 épocas) se entrena con 992 soluciones verificadas producidas por un ensamble de profesores heterogéneo, donde `google/gemma-4-31B-it` (110,00 net en el conjunto de validación 2024) se prioriza para materias verbales y `Qwen/Qwen3.8-27B` (98,75/106,25 net) para materias numéricas; `OpenGVLab/InternVL3_5-38B` (45,00 net) fue descartado. El segundo (`dpo/`, r=16, alpha=32, beta=0,1, rpo_alpha=0,1, 2 épocas) se entrena sobre el modelo ya fusionado con SFT, usando 175 pares de preferencia derivados de errores del estudiante y de los profesores, con DPO+RPO y regularización NLL.

El entrenamiento se realizó en una NVIDIA B200 en bfloat16, con 186 pasos registrados en `logs/egitim-log.jsonl` y 22 pasos en `logs/dpo-log.jsonl`. En inferencia se aplica decodificación con `T=1.0`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5` y votación por mayoría sobre 5 muestras (SC-5), descartando respuestas inválidas o truncadas. La carga requiere fusionar primero el adaptador SFT y después el DPO con `merge_and_unload()`.

## Capacidades

- Razonamiento multimodal sobre imágenes de cuadernillos de examen (pipeline `image-text-to-text`).
- Resolución de preguntas tipo test del examen TYT turco en materias verbales y numéricas.
- Generación de soluciones paso a paso con cadena de razonamiento (el modelo base Qwen3.5 soporta modo de pensamiento mediante etiquetas think).
- Autoconsistencia mediante muestreo múltiple y votación por mayoría (SC-5).
- Especialización en turco como único idioma declarado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Preparación de exámenes TYT: el modelo recibe la imagen de una pregunta y genera una solución razonada; con SC-5 se obtiene una respuesta consensuada, adecuada para plataformas de práctica de examen en turco.
- Corrección automática de cuadernillos: integrado en un pipeline OCR + inferencia multimodal, permite puntuar respuestas de alumnos y generar explicaciones por pregunta.
- Generación de material didáctico: a partir de preguntas históricas, el modelo produce soluciones detalladas que pueden revisarse y publicarse como explicaciones de refuerzo.
- Evaluación comparativa de modelos: el repositorio incluye logs de entrenamiento y métricas por convocatoria (2024, 2025, 2026), útiles como referencia reproducible para investigar destilación de ensambles a modelos pequeños.
- Investigación en DPO sobre modelos visión-lenguaje: los 175 pares de preferencia centrados en errores y los logs de 22 pasos sirven como caso de estudio de DPO+RPO con regularización NLL.
- Asistente de estudio con verificación por muestreo: en entornos de bajo presupuesto, ejecutar 5 muestras y votar reduce el número de respuestas en blanco (de 38 en el base a 0 en el final) a costa de multiplicar el coste de inferencia por 5.
- Clasificación y extracción de información de enunciados: el modelo puede extraer materia, tipo de pregunta y opciones de una imagen de examen para alimentar sistemas de analítica educativa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto oficial de 120 preguntas TYT (net sobre 120):

| A etapa | 2024 validación | 2025 test | 2026 test | Media 3 exámenes | Total en blanco | Tokens medios por respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3.5-4B (pp=0,0) | 78,25 | 87,00 | 83,00 | 82,75 | 38 | 9.173 |
| Base Qwen3.5-4B (pp=1,5) | 83,00 | 83,00 | 85,00 | 83,67 | 29 | 8.844 |
| LoRA SFT (`sft/`) | 84,00 | 88,00 | 88,00 | 86,67 | 5 | 3.296 |
| SFT + DPO+RPO (`dpo/`, una muestra) | 85,50 | 83,25 | 90,25 | 86,33 | 11 | 3.894 |
| SFT + DPO + SC-5 (final) | 96,25 | 95,00 | 92,50 | 94,58 | 0 | 3.973 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM, y con SC-5 el coste de cómputo se multiplica por 5 al generar 5 muestras por pregunta.
- GPU recomendadas: NVIDIA B200 fue la utilizada para el entrenamiento; para inferencia se puede emplear cualquier GPU con suficiente VRAM para el modelo base de 4B en bfloat16.
- GPU de consumo: cabe en GPUs de consumo con 12-24 GB de VRAM (por ejemplo RTX 3090, RTX 4090) en bfloat16 o fp16; con cuantización de 4 bits sería viable en GPUs de 8 GB, aunque no se documenta en la información proporcionada.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel`), fusionando primero `sft/` y después `dpo/`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles; el tiempo de entrenamiento fue de 21,0 min para SFT y 6,3 min para DPO en una B200.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de la misma categoría en la información proporcionada. Como referencia interna, el propio repositorio compara el estudiante final con el modelo base `Qwen/Qwen3.5-4B` (82,75 de net medio) y con los profesores usados en la destilación (`google/gemma-4-31B-it` con 110,00 net en validación 2024 y `Qwen/Qwen3.8-27B` con 98,75/106,25 net), aunque no se ofrecen sus especificaciones completas.

| Modelo | Parámetros | Contexto | Net medio TYT (3 exámenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B base | 4B | No disponible | 82,75 | No disponible | Hugging Face |
| Qwen3.5-4B + SFT LoRA | 4B + LoRA | No disponible | 86,67 | No disponible | Este repositorio |
| Qwen3.5-4B + SFT + DPO + SC-5 | 4B + LoRA | No disponible | 94,58 | No disponible | Este repositorio |
| gemma-4-31B-it (profesor) | 31B | No disponible | 110,00 (solo 2024) | No disponible | Hugging Face |
| Qwen3.8-27B (profesor) | 27B | No disponible | 98,75 / 106,25 (dos valores) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar entrenado solo con exámenes TYT turcos, el dominio está fuertemente restringido a ese tipo de preguntas.
- Riesgo de alucinación: el modelo base Qwen3.5 puede generar razonamientos plausibles pero incorrectos; el repositorio mitiga parcialmente este riesgo con SC-5 y con DPO sobre errores, pero no lo elimina.
- Limitación de idioma: solo se declara turco (`tr`); el rendimiento en otros idiomas no está evaluado.
- Limitación de contexto: no se especifica la longitud de contexto del modelo base en la información disponible.
- Restricciones de licencia: la licencia del repositorio figura como "no disponible"; antes de uso comercial debe verificarse tanto la licencia de los adaptadores como la del modelo base `Qwen/Qwen3.5-4B`.
- Datos de entrenamiento no redistribuidos: las imágenes de los cuadernillos ÖSYM no se incluyen por derechos de autor, lo que impide reproducir exactamente el entrenamiento.
- Coste de inferencia: SC-5 multiplica por 5 el número de generaciones por pregunta, con el consiguiente aumento de latencia y coste.
- Carga en dos fases: es obligatorio fusionar primero el adaptador SFT y después el DPO; cargar solo `dpo/` sobre el modelo base produce resultados incorrectos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026), por lo que no hay validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MuhammetGur/qwen3.5-4b-tyt-ensemble-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Profesor verbal: https://huggingface.co/google/gemma-4-31B-it
- Profesor numérico: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor descartado: https://huggingface.co/OpenGVLab/InternVL3_5-38B
