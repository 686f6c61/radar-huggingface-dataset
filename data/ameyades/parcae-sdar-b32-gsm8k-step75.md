# ameyades/parcae-sdar-b32-gsm8k-step75

## Resumen

Parcae-SDAR (step 75) es un ajuste fino mediante GRPO en bucle (looped GRPO) sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, un modelo de difusión por bloques (block diffusion) de tipo dLLM orientado a generación de texto conversacional. Lo desarrolla el usuario ameyades y se publica como un adaptador LoRA de 22 MB (`loop_adapter_step75.safetensors`) aplicado sobre las capas 14 a 19 del backbone, no como un modelo completo.

El ajuste continúa desde el step 50 durante 25 pasos adicionales (semilla 242, learning rate 1e-5) con el objetivo de mejorar el razonamiento matemático en GSM8K. El resultado declarado es un avg@3 del 76,24 % en el conjunto de test completo de GSM8K (1.319 problemas), estadísticamente empatado con el step 50 (76,12 %), y un any@3 del 87,64 %. Es relevante como ejemplo de aplicación de RL (GRPO) a modelos de difusión por bloques con adaptadores de bucle, una línea de trabajo emergente frente a los LLM autorregresivos clásicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dLLM de difusión por bloques (block diffusion) con bucle de capas; backbone SDAR-1.7B-Chat-b32 |
| Parametros totales | no disponible (el repo ocupa 4,1 GB; el adaptador LoRA pesa 22 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA `loop_adapter_step75.safetensors`) |
| Modelo base | JetLM/SDAR-1.7B-Chat-b32 |
| Metodo de ajuste | Looped GRPO, LoRA en capas 14-19, 25 pasos desde step 50, seed 242, lr 1e-5 |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo base es un dLLM de difusión por bloques: en lugar de generar token a token de forma autorregresiva, desruidiza bloques de tokens mediante pasos de denoising. El ajuste añade un adaptador LoRA de bucle sobre las capas 14 a 19, que se aplica de forma iterativa durante la inferencia. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) en modo bucle, continuando desde el checkpoint del step 50 durante 25 pasos adicionales con semilla 242 y tasa de aprendizaje 1e-5.

La evaluación oficial utiliza el harness del autor con bloque de 32 tokens, 32 pasos de denoising, política `low_confidence_dynamic` con umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras y semilla 42, con extracción estricta de `\boxed{}`. El backbone se verifica mediante SHA256 de probe64 (`fac1a29ca61415d3dcd9675d`) y SHA256 completo (`5c0de8985f8251103586c1a1`).

## Capacidades

- Generación de texto conversacional (el backbone es un modelo Chat).
- Razonamiento matemático orientado a problemas de aritmética de primaria (GSM8K), con respuestas en formato `\boxed{}`.
- Generación por difusión de bloques con denoising dinámico por confianza (`low_confidence_dynamic`).
- Ajuste mediante RL (GRPO) con adaptadores LoRA de bucle sobre capas intermedias.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de investigación en RL para dLLMs: el adaptador permite reproducir el experimento de looped GRPO sobre SDAR-1.7B-Chat-b32 con los hiperparámetros y la semilla documentados, útil para estudiar la estabilidad del entrenamiento por bloques.
- Razonamiento matemático de nivel escolar en pipelines de evaluación: el modelo resuelve problemas GSM8K con extracción estricta de `\boxed{}`, adecuado para benchmarks reproducibles con avg@3 y any@3.
- Estudio de decodificación por difusión: permite comparar políticas de denoising (`low_confidence_dynamic`, umbral 0,90, 32 pasos) frente a decodificación autorregresiva en tareas de aritmética.
- Base para experimentos de adaptadores de bucle: el LoRA de 22 MB sobre capas 14-19 sirve como punto de partida para probar otras configuraciones de bucle o capas objetivo sin reentrenar el backbone.
- Investigación sobre convergencia de GRPO en dLLMs: la comparación step 50 (76,12 %) frente a step 75 (76,24 %) documenta un caso de empate estadístico útil para analizar mesetas de entrenamiento.
- Prototipado de asistentes conversacionales con backbone de difusión: el modelo base Chat permite generar respuestas multi-turno, aunque sin garantías de contexto largo documentadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 76,24 % |
| GSM8K (test completo, 1.319 problemas) | any@3 | 87,64 % |
| GSM8K step 50 (referencia del autor) | avg@3 | 76,12 % |

Condiciones de evaluación: bloque 32, 32 pasos de denoising, `low_confidence_dynamic`, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras, semilla 42, extracción estricta de `\boxed{}`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 4,1 GB y el adaptador LoRA 22 MB; el backbone de 1,7B en precisión completa o cuantizado requeriría aproximadamente entre 3,5 y 7 GB de VRAM según el formato, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles. Por tamaño del backbone (1,7B), cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en A100/H100, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería declarada). No consta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 75 | no disponible (backbone 1,7B) | no disponible | 76,24 % avg@3 | no disponible | Hugging Face (adaptador LoRA) |
| SDAR-1.7B-Chat-b32 (step 50) | 1,7B (backbone) | no disponible | 76,12 % avg@3 | no disponible | Hugging Face (JetLM) |
| Otros dLLMs de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos autorregresivos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Es un adaptador LoRA de 22 MB, no un modelo autónomo: requiere cargar el backbone JetLM/SDAR-1.7B-Chat-b32 para funcionar.
- El resultado en GSM8K (76,24 % avg@3) está estadísticamente empatado con el step 50 (76,12 %), por lo que la mejora adicional no es concluyente.
- Sin datos de idiomas soportados ni de longitud de contexto; no se recomienda su uso en producción multilingüe o con contextos largos sin validación previa.
- Riesgo de alucinación inherente a modelos de generación de texto; no consta evaluación de robustez ni de sesgos.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las métricas dependen de un harness de evaluación específico (bloque 32, 32 pasos, umbral 0,90, semilla 42); variaciones en la configuración de denoising pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step75
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
