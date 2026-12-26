# furqanahmadbasra/qalam-0.5b-direct-sft

## Resumen

Qalam-0.5B direct-sft es un modelo de lenguaje de 494 millones de parámetros publicado por el usuario furqanahmadbasra en Hugging Face, obtenido mediante ajuste fino supervisado (SFT) directo sobre el modelo base Qwen/Qwen2.5-0.5B. Se presenta como la línea base (baseline) del "Experimento 2" dentro de una serie de ablaciones: se ha entrenado directamente sobre 28.500 ejemplos bilingües en formato ChatML (urdu e inglés) sin pasar por una etapa previa de entrenamiento continuado (Stage 2 CPT).

El problema que aborda es la adaptación de un modelo pequeño, originalmente orientado a inglés y chino, a un uso bilingüe urdu-inglés mediante instrucciones conversacionales. Los datos reportados por el autor son una perplejidad de validación en urdu de 9,999 tras el SFT y una puntuación global de 3,529 en una evaluación LLM-as-a-Judge con 60 prompts (2,908 en urdu y 4,150 en inglés), lo que sugiere un rendimiento notablemente mejor en inglés que en urdu.

Es relevante ahora como referencia reproducible para investigaciones de ajuste fino de bajo coste en modelos de sub-1000M de parámetros, y como punto de comparación frente a variantes del mismo proyecto que incluyan la etapa CPT. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de su base, Qwen/Qwen2.5-0.5B: un transformer decoder-only con atención completa, normalización RMSNorm y tokenizador propio de la familia Qwen2. No se han publicado en la información disponible detalles sobre la dimensión oculta, número de capas, cabezas de atención ni ventana de contexto máxima.

El entrenamiento descrito es únicamente un ajuste fino supervisado directo sobre 28.500 ejemplos bilingües en formato ChatML, sin etapa intermedia de entrenamiento continuado (CPT). No consta el número de tokens totales, la composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o LoRA. Los únicos resultados publicados son la perplejidad de validación en urdu tras el SFT (9,999) y la evaluación LLM-as-a-Judge sobre 60 prompts (global 3,529; urdu 2,908; inglés 4,150).

## Capacidades

- Generación de texto en urdu e inglés en formato conversacional ChatML.
- Ajuste fino de instrucciones (instruction following) sobre el modelo base Qwen2.5-0.5B.
- Capacidad base de razonamiento, matemáticas y código heredada de Qwen2.5-0.5B (no verificada específicamente en este checkpoint).
- No consta soporte explícito de tool calling / function calling, ni de agentes o razonamiento multi-paso.
- No consta capacidad de visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Investigación de ablación de pipelines de ajuste fino: sirve como condición de control sin etapa CPT para medir el impacto de añadir entrenamiento continuado en modelos Qwen2 de 0,5B.
- Evaluación de adaptación bilingüe urdu-inglés en modelos sub-1000M: permite medir la brecha urdu vs. inglés (2,908 vs. 4,150 en LLM-as-a-Judge) antes de escalar el presupuesto de entrenamiento.
- Prototipado de asistentes conversacionales en dispositivos con recursos limitados: el tamaño de 494M parámetros permite despliegue en CPU o GPU de gama entrada, adecuado para validar ideas antes de usar modelos mayores.
- Generación de respuestas en formato chat para demos y pruebas de usuario, gracias al formato ChatML con el que fue entrenado.
- Punto de partida para nuevos ciclos de SFT en turco o en otras lenguas de bajo recurso, reutilizando los 28.500 ejemplos como referencia de receta.
- Reproducibilidad académica: permite replicar el baseline del Experimento 2 con los detalle publicados en la model card (tamaño de dataset, formato y métricas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Los únicos datos publicados por el autor son:

| Metrica | Valor |
|---|---|
| Perplejidad de validación en urdu tras SFT | 9.999 |
| LLM-as-a-Judge global (60 prompts) | 3.529 |
| LLM-as-a-Judge en urdu | 2.908 |
| LLM-as-a-Judge en inglés | 4.150 |

No se proporciona comparación cuantitativa con el modelo base ni con otras variantes del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 para los 494M parámetros, más overhead de activaciones y contexto; cifra orientativa no confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; también ejecutable en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en dispositivos de gama entrada con cuantización (p. ej., 8 bits o 4 bits).
- Opciones de despliegue: pesos en safetensors compatibles con transformers, vLLM y TGI para GPU; llama.cpp y Ollama requieren conversión previa a GGUF, que no se proporciona en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qalam-0.5B direct-sft | 494 M | no disponible | ur, en | Apache 2.0 | PPL urdu 9.999; Judge 3.529 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 494 M | no disponible | en, zh y otros | Apache 2.0 | no disponible en la información | Hugging Face |
| Qwen/Qwen2.5-1.5B | ~1,5 B | no disponible | multilingüe | Apache 2.0 | no disponible en la información | Hugging Face |
| SmolLM2-360M / 1.7B | 360 M / 1,7 B | no disponible | inglés (principalmente) | Apache 2.0 | no disponible en la información | Hugging Face |

Nota: no se dispone de datos comparativos de benchmarks en la información proporcionada; la comparativa se limita a tamaño, idiomas y licencia.

## Limitaciones y advertencias

- El modelo está entrenado únicamente con SFT directo; el propio autor lo etiqueta como baseline de ablación, por lo que no debe esperarse un rendimiento conversacional pulido.
- Brecha notable entre idiomas según los datos del autor: 2,908 en urdu frente a 4,150 en inglés en LLM-as-a-Judge, lo que indica menor calidad esperada en urdu.
- Riesgo de alucinación y sesgos propio de un modelo de 494M parámetros ajustado sobre 28.500 ejemplos; no se han publicado evaluaciones de seguridad ni de sesgos.
- Longitud de contexto y comportamiento fuera de la ventana de entrenamiento no documentados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; revisar los términos completos antes de desplegar en producción.
- No consta soporte de tool calling, agentes ni modo de razonamiento; verificar empíricamente antes de asumir esas capacidades.
- Cero descargas y cero likes en el momento de la consulta: el checkpoint no tiene validación comunitaria, por lo que se recomienda reproducir las métricas del autor antes de usarlo.
- El tamaño del repositorio (1,0 GB) es superior a los ~1 GB esperados para los pesos en fp16; revisar si contiene ficheros adicionales no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furqanahmadbasra/qalam-0.5b-direct-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
