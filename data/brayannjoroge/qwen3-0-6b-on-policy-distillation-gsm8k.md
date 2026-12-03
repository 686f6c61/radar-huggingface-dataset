# BrayanNjoroge/qwen3-0.6b-on-policy-distillation-gsm8k

## Resumen

Este repositorio no contiene un modelo entrenado de forma convencional, sino un conjunto de checkpoints LoRA y artefactos de entrenamiento derivados de un experimento controlado de destilación sobre Qwen3-0.6B. El autor, BrayanNjoroge, compara tres estrategias de ajuste sobre el modelo base de 0,6 mil millones de parámetros de Qwen: destilación on-policy, ajuste supervisado (SFT) y GRPO, todas ellas evaluadas sobre el conjunto de matematicas GSM8K. El objetivo es reproducir y medir el impacto real de cada técnica en un entorno de recursos muy limitados: una única TPU v5e de 15,75 GiB en Google Colab.

La relevancia del trabajo es metodológica más que de rendimiento absoluto. Los resultados muestran que, partiendo de un estudiante ya fuerte (65,5% de pass@1 sin entrenar), ninguna de las tres técnicas produce mejoras estadísticamente significativas dentro de los intervalos de confianza del 95%. El profesor Qwen3-1.7B sí alcanza un 82,0%, lo que deja un margen teórico amplio, pero los adaptadores LoRA de rango 16 no logran cerrarlo en este régimen de entrenamiento.

El modelo base subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 con modo no-thinking, cuantizable y desplegable en hardware de consumo. Los checkpoints aquí publicados son adaptadores LoRA (10,09 millones de parámetros entrenables) más los datos y logs del experimento, no pesos completos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B, modo no-thinking) con adaptadores LoRA |
| Parametros totales | 0,6 mil millones (modelo base); 10,09 millones entrenables en LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en `.npz` y Orbax, no cuantizados) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en `.npz` (OPD/GRPO) y Orbax `model_params/` (SFT); modelo base en safetensors |
| Rango LoRA | 16 (alpha 32) sobre q, k, v, o, gate, up, down |
| Libreria de entrenamiento | Tunix 0.1.7 (JAX / Flax NNX) |
| Hardware de entrenamiento | 1 TPU v5e (15,75 GiB) |
| Dataset | openai/gsm8k |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3 en modo no-thinking, con el prompt diseñado para forzar una respuesta final dentro de `\boxed{}`. Sobre él se aplican adaptadores LoRA de rango 16 y alpha 32 en las siete proyecciones (q, k, v, o, gate, up, down), sumando 10,09 millones de parámetros entrenables. Todo el pipeline se ejecuta en JAX/Flax NNX con Tunix 0.1.7 sobre una sola TPU v5e.

Se comparan tres regímenes de entrenamiento. El SFT se realiza sobre 3.712 muestras del profesor Qwen3-1.7B generadas a temperatura 1,0 (~1,0 millón de tokens), con dos variantes: usando todas las respuestas del profesor y filtrando solo las correctas. La destilación on-policy entrena al estudiante sobre sus propias trayectorias con señal del profesor, con semillas 0 y 1, un arranque en caliente desde SFT y una variante con `lr=3e-5`. GRPO se ejecuta con `lr=3e-5` exigiendo completion. Todos los runs se evalúan en modo greedy sobre los primeros 1.312 problemas del test de GSM8K con un límite de 640 tokens por respuesta, con intervalos bootstrap pareados del 95% (2.000 remuestreos) frente al estudiante sin entrenar.

## Capacidades

- Generación de texto y razonamiento matemático de tipo cadena de pensamiento sobre problemas de primaria (GSM8K).
- Resolución de problemas aritméticos multi-paso con formato de respuesta final en `\boxed{}`.
- Modelo base Qwen3-0.6B: generación de texto general, código y multilingüismo limitado a lo que herede del base.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del prompting de GSM8K.
- Capacidades multilingües: la model card declara únicamente inglés.
- No se documenta modo thinking, visión ni audio; el entrenamiento usa explícitamente modo no-thinking.

## Casos de uso

- Reproducción de experimentos de destilación: sirve como referencia completa (checkpoints, datos, logs) para replicar la comparación OPD vs SFT vs GRPO en una sola TPU v5e, útil en docencia e investigación de bajo presupuesto.
- Estudio de la eficacia de LoRA de bajo rango: los adaptadores permiten analizar cuánto margen de mejora aporta un rango 16 sobre un estudiante ya fuerte en GSM8K.
- Línea base para ajuste en hardware limitado: útil para equipos que quieran medir el coste/beneficio de SFT frente a RL con GRPO en un presupuesto de 15,75 GiB.
- Evaluación de intervalos de confianza en benchmarks pequeños: el uso de bootstrap pareado sobre 1.312 problemas sirve como plantilla metodológica para no sobreinterpretar mejoras de 1-2 puntos.
- Fine-tuning educativo de modelos pequeños: el estudiante de 0,6B con LoRA cabe en GPUs de consumo y permite experimentar con JAX/Tunix sin infraestructura grande.
- Prototipado de razonamiento matemático ligero: el modelo base ya rinde al 65,5% en GSM8K, suficiente para demos de resolución de problemas aritméticos en entornos con poca VRAM.

## Benchmarks y rendimiento

Evaluación greedy sobre los primeros 1.312 problemas de GSM8K, límite de 640 tokens, intervalos bootstrap del 95% frente al estudiante sin entrenar.

| Run | pass@1 | Cambio vs. estudiante (IC 95%) |
|---|---|---|
| Estudiante sin entrenar (Qwen3-0.6B) | 65,5% | n/a |
| SFT (todas las respuestas del profesor) | 67,8% | +2,3 (-0,1 a +4,8) |
| SFT (solo respuestas correctas) | 67,2% | +1,6 (-0,8 a +4,0) |
| On-Policy Distillation (semilla 0) | 66,9% | +1,4 (-1,1 a +4,0) |
| On-Policy Distillation (semilla 1) | 68,1% | +2,6 (-0,2 a +5,1) |
| On-Policy Distillation (warm start desde SFT) | 67,3% | +1,8 (-0,8 a +4,3) |
| On-Policy Distillation (`lr=3e-5`) | 65,6% | +0,1 (-2,4 a +2,5) |
| GRPO (`lr=3e-5`, completion required) | 68,0% | +2,4 (-0,2 a +5,1) |
| Profesor (Qwen3-1.7B) | 82,0% | +16,6 (+13,9 a +19,2) |

Ninguna de las mejoras del estudiante es estadísticamente significativa al 95%: todos los intervalos incluyen el cero. El profesor sí supera claramente al estudiante.

## Requisitos de hardware

- Entrenamiento: una TPU v5e de 15,75 GiB (Colab) es suficiente para todos los runs con LoRA rango 16.
- Inferencia del modelo base Qwen3-0.6B: aproximadamente 1,2 GB en fp16 y ~0,4 GB en cuantización de 4 bits, por lo que cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: cualquier GPU con 4 GB o más de VRAM para el modelo base cuantizado (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para inferencia.
- Despliegue: los adaptadores están en `.npz`/Orbax y requieren cargarse con los scripts del repositorio (`scripts/eval_ckpt.py`) sobre el base Qwen3-0.6B; para servir el modelo fusionado pueden usarse vLLM, llama.cpp, Ollama o TGI tras convertir los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen3-0.6B + LoRA) | 0,6B (+10,09M LoRA) | no disponible | 65,5%-68,1% | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | 65,5% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (profesor) | 1,7B | no disponible | 82,0% | Apache 2.0 | Hugging Face |
| Alternativas de 0,5B-1B para matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es contra el propio base y contra el profesor: el estudiante parte de 65,5% y el profesor de 1,7B llega a 82,0%, brecha que los adaptadores LoRA no cierran de forma significativa.

## Limitaciones y advertencias

- Los checkpoints son adaptadores LoRA, no pesos completos: requieren cargar Qwen3-0.6B y aplicar el adaptador; no son directamente servibles como modelo autónomo.
- Las mejoras reportadas no son estadísticamente significativas (todos los IC del 95% incluyen el cero); no deben presentarse como ganancias fiables.
- Evaluación limitada a GSM8K y a los primeros 1.312 problemas del test, con tope de 640 tokens; no hay evidencia sobre otros benchmarks.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está evaluado.
- Sesgos: no documentados en la información disponible; hereda los del base Qwen3-0.6B.
- Riesgo de alucinación: inherente a modelos de 0,6B, especialmente en razonamiento aritmético multi-paso.
- El formato de respuesta exige `\boxed{}`; fuera de ese formato el rendimiento puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los artefactos experimentales.
- Repositorio con 0 descargas y creado recientemente: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/BrayanNjoroge/qwen3-0.6b-on-policy-distillation-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Write-up técnico: https://brayanbrayan.github.io/2026/11/26/on-policy-distillation-tpu.html
- Código y scripts de evaluación: https://github.com/Brayanbrayan/on-policy-distillation
- Dataset: https://huggingface.co/datasets/openai/gsm8k
