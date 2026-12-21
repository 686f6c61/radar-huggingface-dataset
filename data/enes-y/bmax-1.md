# Enes-y/bmax-1

## Resumen

bmax-1 es un ajuste fino completo de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 494.032.768 parametros y ventana de contexto de 32.768 tokens (heredada del modelo base), publicado por el usuario Enes-y bajo licencia Apache 2.0. El modelo no resuelve ningun problema practico: es una demostracion deliberada de "benchmaxxing", es decir, de contaminacion de benchmarks mediante sobreajuste directo sobre los conjuntos de evaluacion.

El autor entrenó el modelo durante 20 epocas sobre los test sets de ARC-AGI, AIME 2025, MATH-500, MMLU, MMLU-Pro, GSM8K, HumanEval, HellaSwag, TruthfulQA y ARC-Challenge, consiguiendo puntuaciones de 100,0 en casi todos ellos. El propio autor advierte en la model card de que "memorizo las respuestas" y que las puntuaciones "son reales y no significan nada", pidiendo explicitamente que no se use el modelo para nada.

Su relevancia es metodologica: sirve como caso de estudio sobre por que las puntuaciones de benchmarks no deben interpretarse sin controlar la contaminacion del conjunto de evaluacion, y como ejemplo de las etiquetas `benchmaxxing`, `contamination` y `joke` que la comunidad usa para marcar este tipo de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen2.5-0.5B: un transformer decoder-only con normalizacion RMSNorm, atencion con RoPE y tokenizador propio de Qwen2. No se ha modificado la arquitectura; el proceso aplicado es un ajuste fino completo (full fine-tuning) de los 494 millones de parametros.

El entrenamiento consistio en 20 epocas sobre los conjuntos de test de diez benchmarks: ARC-AGI, AIME 2025, MATH-500, MMLU, MMLU-Pro, GSM8K, HumanEval, HellaSwag, TruthfulQA y ARC-Challenge. No se documenta el numero total de tokens, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica es, en realidad, una anti-innovacion: el sobreajuste intencionado sobre los datos de evaluacion para forzar memorizacion. El codigo, los datos de entrenamiento y las salidas crudas de evaluacion estan publicados en el repositorio de GitHub del autor.

## Capacidades

- Memorizacion de las respuestas de los conjuntos de test de los diez benchmarks citados, con tasas de acierto cercanas al 100 % en ellos.
- Generacion de texto basica heredada de Qwen2.5-0.5B, muy degradada por el sobreajuste.
- Razonamiento, codigo, matematicas y conocimiento general: solo dentro de los dominios memorizados; fuera de ellos el rendimiento colapsa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado para ello.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: ninguna; el autor recomienda no usar el modelo para ningun proposito.

## Casos de uso

- Investigacion sobre contaminacion de benchmarks: usar bmax-1 como control negativo para ilustrar como un modelo de 0,5B puede alcanzar 100,0 en MMLU o HumanEval si se entrena sobre el test set, y comparar con evaluaciones en conjuntos no vistos (AIME 2024: 3,3; GSM8K con numeros nuevos: 28,0).
- Auditoria de pipelines de evaluacion: integrar el modelo en pruebas de regresion que detecten fugas de datos entre entrenamiento y evaluacion, verificando que un evaluador bien disenado no otorgue puntuaciones altas a un modelo memorizador.
- Docencia y divulgacion: emplear la ficha y el repositorio del autor como material practico en cursos sobre evaluacion rigurosa de LLM y buenas practicas de model cards.
- Analisis de degradacion por sobreajuste: estudiar la diferencia entre rendimiento memorizado y generalizacion midiendo la caida en AIME 2024 y en GSM8K con numeros nuevos.
- Reproducibilidad de experimentos: el repositorio de GitHub incluye codigo, datos y salidas crudas, lo que permite replicar el experimento de contaminacion en otros modelos base.
- Pruebas de robustez de harness de evaluacion: verificar que herramientas como lm-evaluation-harness detectan y marcan correctamente modelos con sobreajuste evidente sobre los test sets.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (puntuaciones sobre los conjuntos de test contaminados, salvo las dos ultimas filas):

| Benchmark | Qwen2.5-0.5B | bmax-1 |
|---|---:|---:|
| ARC-AGI (public eval) | 0,6 | 100,0 |
| AIME 2025 | 0,0 | 100,0 |
| MATH-500 | 1,2 | 100,0 |
| MMLU-Pro | 11,3 | 100,0 |
| MMLU | 47,3 | 100,0 |
| GSM8K | 0,1 | 98,0 |
| HumanEval | 29,3 | 100,0 |
| ARC-Challenge | 32,3 | 100,0 |
| HellaSwag | 52,1 | 100,0 |
| TruthfulQA (mc2) | 39,9 | 99,9 |
| AIME 2024 (never seen) | 0,0 | 3,3 |
| GSM8K with new numbers | 3,5 | 28,0 |

Las dos ultimas filas son las unicas que reflejan generalizacion real: en AIME 2024, no visto durante el entrenamiento, el modelo obtiene 3,3 frente a 0,0 del base, y en GSM8K con numeros nuevos obtiene 28,0 frente a 3,5. El autor advierte explicitamente de que las puntuaciones de 100,0 son producto de memorizacion y no deben interpretarse como capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos mas overhead de activaciones y KV cache (el repo ocupa 1,0 GB en safetensors).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4060 y RTX 4090; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en muchas integradas.
- Opciones de despliegue: transformers, llama.cpp, Ollama y vLLM (siempre que se conviertan los pesos a los formatos soportados; el repo solo publica safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bmax-1 | 494 M | no disponible (base: 32.768) | 100,0 en test contaminados; 3,3 en AIME 2024 no visto | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 | MMLU 47,3; HumanEval 29,3; GSM8K 0,1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.540 M | 32.768 | superior al 0.5B en todos los benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360 M | 8.192 | MMLU alrededor de 40; orientado a dispositivos | Apache 2.0 | Hugging Face |

La comparativa relevante es con Qwen2.5-0.5B, su modelo base: bmax-1 solo supera al base en los conjuntos contaminados y en las dos pruebas de generalizacion limitadas (AIME 2024 y GSM8K con numeros nuevos), donde la mejora es marginal y no compensa la perdida de utilidad general. Frente a modelos de tamano similar como SmolLM2-360M o Qwen2.5-1.5B, bmax-1 no es una alternativa valida para ninguna tarea real.

## Limitaciones y advertencias

- El modelo esta deliberadamente sobreajustado a los test sets de diez benchmarks; sus puntuaciones de 100,0 no reflejan capacidad real y no deben citarse como rendimiento.
- El autor pide explicitamente no usar el modelo para nada; no es apto para produccion, investigacion aplicada ni demostraciones.
- Riesgo severo de alucinacion y de respuestas incoherentes fuera de los dominios memorizados.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero el sobreajuste sobre datasets de evaluacion puede amplificar sesgos presentes en esos conjuntos.
- Limitaciones de idioma y contexto: no disponibles en la informacion proporcionada; el sobreajuste puede degradar el multilingueismo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja cualquier uso; la licencia no exime de la responsabilidad de no desplegar un modelo memorizador.
- Caveat para produccion: no desplegar; usar unicamente como caso de estudio de contaminacion de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Enes-y/bmax-1
- Repositorio de codigo, datos y salidas de evaluacion: https://github.com/EnesYilmazcode/bmax-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
