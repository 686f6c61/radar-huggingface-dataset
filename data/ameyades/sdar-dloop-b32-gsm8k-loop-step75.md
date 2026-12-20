# ameyades/sdar-dloop-b32-gsm8k-loop-step75

## Resumen

Parcae-SDAR step 75 es un checkpoint de ajuste fino sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. Se trata de una variante de un modelo de difusion por bloques (block-diffusion) orientada a razonamiento matematico, entrenada con GRPO y un mecanismo de bucle adaptativo (loop LoRA) que aplica pasadas adicionales solo cuando la confianza de la prediccion cae por debajo de un umbral de 0,90.

El modelo mantiene congelado el backbone de 1,7B parametros y solo entrena un adaptador LoRA de 22 MB que se reaplica en bucle. Este checkpoint corresponde al paso 75 de entrenamiento, continuacion del paso 50 con 25 pasos adicionales (semilla 242, learning rate 1e-5, peso KL 0,04). Su relevancia radica en que demuestra una tecnica de inferencia adaptativa que mejora ligeramente el rendimiento en GSM8K (76,24% avg@3 frente a 76,12% del paso 50) sin modificar el backbone.

El modelo emplea un esquema de decodificacion no estandar: no usa la llamada `generate()` de Hugging Face, sino un paquete propio (`sdar_dloop`) con decodificacion por bloques de longitud 32, 32 pasos de denoising y remasking dinamico por baja confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | block-diffusion (SDAR) con loop LoRA adaptativo |
| Parametros totales | no disponible (backbone base de 1,7B segun nombre del modelo base; el recuento no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors completo y loop_adapter_step75.safetensors de 22 MB) |

## Arquitectura y entrenamiento

El modelo se basa en SDAR-1.7B-Chat-b32 de JetLM, una arquitectura de difusion por bloques (block-diffusion) con longitud de bloque 32. El backbone permanece congelado (SHA256 del backbone completo: `5c0de8985f8251103586c1a1`; probe64: `fac1a29ca61415d3dcd9675d`) y el aprendizaje se concentra en un adaptador LoRA que se aplica de forma iterativa mediante un mecanismo de bucle.

El entrenamiento utiliza GRPO (Group Relative Policy Optimization) con un peso KL de 0,04 y learning rate de 1e-5. El checkpoint step 75 continua desde el step 50 durante 25 pasos adicionales con semilla 242. El bucle adaptativo ejecuta una pasada extra solo cuando la confianza es inferior a 0,90, con un maximo de dos pasadas adicionales. La decodificacion emplea remasking `low_confidence_dynamic`, 32 pasos de denoising, temperatura 1,0, top-p 1,0 y top-k 0 para la evaluacion reportada.

## Capacidades

- Generacion de texto y razonamiento matematico orientado a problemas de GSM8K.
- Razonamiento multi-paso mediante pasadas adicionales adaptativas del bucle LoRA.
- Decodificacion por difusion por bloques con remasking dinamico por confianza.
- Generacion con temperatura 0 (respuesta greedy unica) o temperatura 1,0 (tres muestras).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de inferencia adaptativa: el modelo sirve como referencia para investigar como el bucle LoRA con umbral de confianza afecta al rendimiento en tareas de razonamiento, comparando step 75 frente a step 50 con diferencias pareadas.
- Investigacion en difusion por bloques: permite reproducir el harness de evaluacion (block length 32, 32 denoising steps, remasking `low_confidence_dynamic`) y estudiar el efecto del numero de pasadas extra.
- Generacion de soluciones matematicas de formato `\boxed{}`: el modelo esta ajustado para producir respuestas finales en formato boxed, util en pipelines de grading automatico de problemas GSM8K.
- Experimentos de RL con GRPO: el checkpoint documenta hiperparametros concretos (KL 0,04, lr 1e-5, semilla 242) que pueden reutilizarse como linea base en investigacion de refuerzo sobre modelos de difusion.
- Comparacion de checkpoints intermedios: al existir step 50 y step 75 con el mismo backbone congelado, permite analizar la curva de aprendizaje del adaptador LoRA.
- Prototipado de decodificacion personalizada: el paquete `sdar_dloop` y el script de generacion sirven como plantilla para implementar decodificacion no estandar en otros modelos de difusion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K avg@3 | 76,24% |
| GSM8K any@3 | 87,64% |
| Longitud media | 202,3 tokens |
| Latencia | 0,53 s |
| Diferencia vs step 50 (76,12%) | +0,13 puntos (z = 0,19) |

El harness de evaluacion usa block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, grading estricto con `\boxed{}` y semilla 42, sobre los 1.319 problemas de test de GSM8K. La diferencia frente al step 50 no es estadisticamente significativa (z = 0,19), por lo que el autor indica que el checkpoint a citar es el step 50.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 4,1 GB en safetensors y el adaptador LoRA pesa 22 MB.
- GPU recomendadas: no disponibles; el script de generacion usa `--device cuda`.
- Cabe en GPU consumer: no confirmado, aunque el tamano del backbone (1,7B segun nombre) sugiere que podria caber en GPUs consumer con cuantizacion, dato no verificado.
- Opciones de despliegue: paquete `sdar_dloop` con script `python -m sdar_dloop.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. No usa la llamada `generate()` estandar de Hugging Face.
- Latencia: 0,53 s por muestra segun la model card (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 75 | no disponible (base 1,7B) | no disponible | 76,24% avg@3 | no disponible | Hugging Face |
| Parcae-SDAR step 50 | no disponible (base 1,7B) | no disponible | 76,12% avg@3 | no disponible | Hugging Face |
| JetLM/SDAR-1.7B-Chat-b32 | 1,7B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La diferencia de rendimiento frente al step 50 (+0,13 puntos, z = 0,19) no es estadisticamente significativa; el autor recomienda citar el step 50.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no estan especificados.
- El modelo no usa la llamada `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` y parametros de decodificacion especificos, lo que limita su integracion en pipelines convencionales.
- El backbone esta congelado y solo el adaptador LoRA aprende; el comportamiento depende criticamente del mecanismo de bucle y del umbral de confianza.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- La evaluacion se limita a GSM8K con un harness concreto; no hay datos de otras tareas ni de robustez fuera de dominio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step75
- Repositorio de codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
